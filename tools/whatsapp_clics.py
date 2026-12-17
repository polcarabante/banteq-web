"""Cuenta los clics en los enlaces de WhatsApp contextuales (/whatsapp, /whatsapp/ca/web…) por día.

Herramienta PRIVADA (tools/ no se publica: .vercelignore). No añade nada a la web: las 12 rutas siguen
siendo redirecciones 302 de vercel.json a wa.me y la web no lleva ningún script, cookie ni píxel.

De dónde salen los datos: de los registros de peticiones del CDN que Vercel ya guarda de cada visita
(«vercel logs requests», los mismos que se ven en Logs del panel). Cada clic en un enlace de WhatsApp
es una petición a /whatsapp/… que Vercel responde con la redirección 302. Con el plan actual (Hobby,
sin Observability Plus) Vercel solo deja consultar las últimas 12 horas: para no perder días hay que
ejecutar esta herramienta al menos cada 12 horas con --acumulado (ver README, «Clics en WhatsApp»).

Qué guarda: solo recuentos por día (hora de Madrid) y ruta; la ruta ya dice la necesidad y el
idioma (tools/whatsapp.py). Los registros de Vercel traen también país, navegador (user-agent),
región, ids de petición…: se leen en memoria y se descartan; nunca se escriben a disco. El
user-agent solo se mira para separar los robots conocidos (buscadores, vistas previas de enlaces),
que se cuentan aparte y nunca suman como clics.

Uso:

    python3 tools/whatsapp_clics.py --vercel                       # últimas 12 h, sin guardar nada
    python3 tools/whatsapp_clics.py --vercel --acumulado ~/Documents/BANTEQ/whatsapp-clics.json
    python3 tools/whatsapp_clics.py --acumulado ~/Documents/BANTEQ/whatsapp-clics.json   # solo ver lo guardado
    python3 tools/whatsapp_clics.py export.jsonl [otro.json …]     # desde un export (JSON Lines o JSON)
    python3 tools/whatsapp_clics.py … --csv                        # tabla en CSV por la salida estándar

--vercel usa la CLI de Vercel ya iniciada en este ordenador (VERCEL_BIN, «vercel» o «npx vercel»)
y solo LEE registros del proyecto banteq-web de su equipo de Vercel (--proyecto/--equipo para otros). No
cambia nada en Vercel ni necesita «vercel link».

--acumulado suma al archivo sin contar dos veces: guarda hasta qué momento ya está contado y salta
lo anterior; si entre una ejecución y otra han pasado más de 12 h, apunta el hueco en «huecos».
Guárdalo fuera de public/ (mejor fuera del repositorio): son recuentos, pero no son para publicar.
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from whatsapp import RUTAS as RUTAS_COMUNES  # noqa: E402

RUTAS = {**RUTAS_COMUNES, "chatbot": {"es": "/whatsapp/chatbot"}}

ZONA = ZoneInfo("Europe/Madrid")
RETENCION_HORAS = 12  # registros de peticiones del CDN consultables sin Observability Plus (comprobado 2026-12-06)
PROYECTO = "banteq-web"


def equipo_por_defecto():
    """Equipo de Vercel del proyecto: BANTEQ_VERCEL_EQUIPO o el orgId de la copia enlazada
    (.vercel/project.json, aquí o en ../banteq-web). Así no se escribe en el repo."""
    if os.environ.get("BANTEQ_VERCEL_EQUIPO"):
        return os.environ["BANTEQ_VERCEL_EQUIPO"]
    raiz = Path(__file__).resolve().parent.parent
    for f in (raiz / ".vercel" / "project.json", raiz.parent / "banteq-web" / ".vercel" / "project.json"):
        try:
            return json.loads(f.read_text(encoding="utf-8"))["orgId"]
        except (OSError, ValueError, KeyError):
            continue
    return None

# ruta → (clave, idioma)
RUTA_A_CLAVE = {r: (clave, idioma) for clave, por_idioma in RUTAS.items() for idioma, r in por_idioma.items()}
ORDEN_IDIOMAS = {"es": 0, "ca": 1, "en": 2}
ORDEN_CLAVES = {c: i for i, c in enumerate(RUTAS)}

# Robots conocidos: se cuentan aparte. El user-agent se usa solo aquí y no se guarda. Ojo con los
# navegadores integrados de apps («LinkedInApp», «Instagram», «FBAN»): son personas y no deben entrar.
ROBOT = re.compile(
    r"bot\b|bot/|crawl|spider|slurp|preview|facebookexternalhit|embedly|^whatsapp/|"
    r"curl/|wget/|python-|python/|go-http|node-fetch|axios|okhttp|headless|lighthouse|pingdom|uptime|monitor",
    re.IGNORECASE,
)


def utc(valor):
    """Marca de tiempo (ISO o milisegundos) → datetime en UTC, o None."""
    if valor is None or valor == "":
        return None
    if isinstance(valor, (int, float)) or (isinstance(valor, str) and valor.isdigit()):
        n = float(valor)
        return dt.datetime.fromtimestamp(n / 1000 if n > 1e11 else n, dt.timezone.utc)
    try:
        t = dt.datetime.fromisoformat(str(valor).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def iso(t):
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def normalizar_ruta(valor):
    """Solo la ruta: sin dominio, consulta ni fragmento, sin barra final."""
    r = str(valor or "")
    r = re.sub(r"^https?://[^/]+", "", r).split("?")[0].split("#")[0].lower()
    return r.rstrip("/") or "/"


def leer_registro(obj):
    """Un registro de petición → (instante UTC, ruta, entorno, es_robot) si es un clic contable; si no, None.

    Acepta el formato de «vercel logs requests --json» ({"type":"request","data":{…}}) y registros
    planos con nombres parecidos (requestPath/path, httpStatus/statusCode, timestamp/timestampInMs).
    """
    if not isinstance(obj, dict) or obj.get("type") not in (None, "request"):
        return None
    d = obj.get("data") if isinstance(obj.get("data"), dict) else obj
    ruta = normalizar_ruta(d.get("requestPath") or d.get("path") or (d.get("request") or {}).get("path"))
    if ruta not in RUTA_A_CLAVE:
        return None
    estado = d.get("httpStatus", d.get("statusCode", d.get("responseStatusCode")))
    if estado not in (None, "") and str(estado).strip() != "302":
        return None  # p. ej. 304/404/5xx: no llegó a WhatsApp por esta redirección
    metodo = str(d.get("requestMethod") or d.get("method") or "GET").upper()
    if metodo != "GET":
        return None  # HEAD/OPTIONS: comprobaciones automáticas, no clics
    entorno = d.get("environment")
    t = utc(d.get("timestamp", d.get("timestampInMs", d.get("time"))))
    if t is None:
        return None
    agente = d.get("clientUserAgent") or d.get("userAgent") or d.get("user_agent") or ""
    return t, ruta, entorno, bool(ROBOT.search(agente))


def leer_archivo(ruta_archivo):
    """Objetos JSON de un archivo JSON Lines (una línea por registro) o JSON (lista u objeto)."""
    texto = sys.stdin.read() if ruta_archivo == "-" else Path(ruta_archivo).read_text(encoding="utf-8")
    texto = texto.strip()
    if not texto:
        return []
    if texto[0] == "[":
        return json.loads(texto)
    try:
        uno = json.loads(texto)
        return uno if isinstance(uno, list) else [uno]
    except json.JSONDecodeError:
        pass
    objetos = []
    for n, linea in enumerate(texto.splitlines(), 1):
        linea = linea.strip()
        if not linea or linea.startswith(("#", "//")):
            continue
        try:
            objetos.append(json.loads(linea))
        except json.JSONDecodeError:
            print(f"Aviso: {ruta_archivo}, línea {n}: no es JSON, se ignora.", file=sys.stderr)
    return objetos


# --- Vercel CLI (solo lectura) ------------------------------------------------------------------------

def comando_vercel():
    if os.environ.get("VERCEL_BIN"):
        return [os.environ["VERCEL_BIN"]]
    if shutil.which("vercel"):
        return ["vercel"]
    return ["npx", "vercel"]


def pedir_vercel(argumentos):
    """Ejecuta «vercel logs requests …--json» y devuelve los objetos JSON de la salida."""
    entorno = dict(os.environ, VERCEL_TELEMETRY_DISABLED="1")
    r = subprocess.run(comando_vercel() + argumentos, capture_output=True, text=True, env=entorno, timeout=300)
    objetos = []
    for linea in r.stdout.splitlines():
        try:
            objetos.append(json.loads(linea))
        except json.JSONDecodeError:
            pass
    if r.returncode != 0:
        # Solo el motivo (estado, mensaje): ni registros ni credenciales.
        motivo = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else f"código {r.returncode}"
        try:
            e = json.loads(motivo)
            motivo = f"{e.get('reason', '')}: {e.get('message', '')} {(e.get('data') or {}).get('serverMessage', '')}".strip()
        except (json.JSONDecodeError, AttributeError):
            pass
        sys.exit(f"La CLI de Vercel ha fallado ({motivo}). ¿Sesión iniciada («vercel whoami»)?")
    return objetos


def desde_vercel(equipo, proyecto, desde, hasta):
    """Todos los registros de /whatsapp* en producción entre desde y hasta, siguiendo las páginas."""
    objetos = pedir_vercel([
        "logs", "requests", "--scope", equipo, "--project", proyecto, "--environment", "production",
        "--since", iso(desde), "--until", iso(hasta), "--query", "requestPath:/whatsapp*",
        "--limit", "10000", "--json",
    ])
    for _ in range(50):
        resumen = next((o for o in reversed(objetos) if isinstance(o, dict) and o.get("type") == "summary"), None)
        pagina = (resumen or {}).get("pagination") or {}
        if not (pagina.get("hasMore") and pagina.get("next")):
            break
        objetos = [o for o in objetos if o is not resumen] + pedir_vercel(["logs", "requests", "--scope", equipo, "--next", pagina["next"], "--json"])
    return objetos


# --- Recuento -------------------------------------------------------------------------------------------

def contar(objetos, cubierto_hasta=None, todos_entornos=False):
    """Recuentos {día: {ruta: {"clics": n, "bots": n}}} de los registros posteriores a cubierto_hasta.

    Devuelve también la ventana que cubren los registros (del resumen de la CLI si lo hay; si no, del
    primer y último registro), si esa ventana es exacta (resumen completo de la CLI) y cuántos registros
    se han saltado por estar ya contados.
    """
    recuentos, saltados = {}, 0
    instantes = []
    ventana = None
    completo = True
    for obj in objetos:
        if isinstance(obj, dict) and obj.get("type") == "summary":
            rango = obj.get("timeRange") or {}
            if rango.get("start") and rango.get("end"):
                ventana = (utc(rango["start"]), utc(rango["end"]))
            if (obj.get("pagination") or {}).get("hasMore"):
                completo = False
            continue
        registro = leer_registro(obj)
        if not registro:
            continue
        t, ruta, entorno, robot = registro
        if entorno and entorno != "production" and not todos_entornos:
            continue
        instantes.append(t)
        if cubierto_hasta and t <= cubierto_hasta:
            saltados += 1
            continue
        dia = t.astimezone(ZONA).date().isoformat()
        celda = recuentos.setdefault(dia, {}).setdefault(ruta, {"clics": 0, "bots": 0})
        celda["bots" if robot else "clics"] += 1
    exacta = bool(ventana) and completo
    if ventana and not completo and instantes:
        ventana = (ventana[0], max(instantes))  # no se han leído todas las páginas: solo hasta lo visto
    if not ventana and instantes:
        ventana = (min(instantes), max(instantes))
    return recuentos, ventana, exacta, saltados


def sumar(destino, recuentos):
    for dia, rutas in recuentos.items():
        for ruta, celda in rutas.items():
            d = destino.setdefault(dia, {}).setdefault(ruta, {"clics": 0, "bots": 0})
            d["clics"] += celda["clics"]
            d["bots"] += celda["bots"]


def filas(recuentos):
    salida = []
    for dia in sorted(recuentos):
        for ruta, celda in recuentos[dia].items():
            clave, idioma = RUTA_A_CLAVE[ruta]
            salida.append((dia, clave, idioma, ruta, celda["clics"], celda["bots"]))
    return sorted(salida, key=lambda f: (f[0], ORDEN_CLAVES[f[1]], ORDEN_IDIOMAS[f[2]]))


def imprimir(recuentos, como_csv=False):
    tabla = filas(recuentos)
    if como_csv:
        w = csv.writer(sys.stdout)
        w.writerow(["dia", "clave", "idioma", "ruta", "clics", "bots"])
        w.writerows(tabla)
        return
    if not tabla:
        print("Sin clics en los enlaces de WhatsApp en el periodo leído.")
        return
    print(f"{'día':<10}  {'clave':<11}  {'idioma':<6}  {'ruta':<26}  {'clics':>5}  {'bots':>4}")
    for dia, clave, idioma, ruta, clics, bots in tabla:
        print(f"{dia:<10}  {clave:<11}  {idioma:<6}  {ruta:<26}  {clics:>5}  {bots:>4}")
    print()
    por_clave, por_idioma = {}, {}
    for _, clave, idioma, _, clics, _ in tabla:
        por_clave[clave] = por_clave.get(clave, 0) + clics
        por_idioma[idioma] = por_idioma.get(idioma, 0) + clics
    total = sum(por_clave.values())
    print("Total clics (sin robots):", total)
    print("  por necesidad:", ", ".join(f"{c} {n}" for c, n in sorted(por_clave.items(), key=lambda x: ORDEN_CLAVES[x[0]])))
    print("  por idioma:   ", ", ".join(f"{i} {n}" for i, n in sorted(por_idioma.items(), key=lambda x: ORDEN_IDIOMAS[x[0]])))


# --- Archivo acumulado ----------------------------------------------------------------------------------

def leer_acumulado(ruta):
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    return {
        "nota": "Clics en los enlaces de WhatsApp de banteq.com: solo recuentos por día (hora de Madrid) y ruta, "
                "sin datos personales. Lo mantiene tools/whatsapp_clics.py; no publicar.",
        "cubierto_desde": None,
        "cubierto_hasta": None,
        "huecos": [],
        "recuentos": {},
    }


def guardar_acumulado(ruta, datos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    datos["recuentos"] = {dia: dict(sorted(datos["recuentos"][dia].items())) for dia in sorted(datos["recuentos"])}
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    temporal.replace(ruta)


def main():
    p = argparse.ArgumentParser(description="Clics en los enlaces de WhatsApp por día y ruta, desde los registros de Vercel.")
    p.add_argument("archivos", nargs="*", help="exports de registros (JSON Lines o JSON); «-» = entrada estándar")
    p.add_argument("--vercel", action="store_true", help=f"leer las últimas {RETENCION_HORAS} h con la CLI de Vercel (solo lectura)")
    p.add_argument("--proyecto", default=PROYECTO, help=f"proyecto de Vercel (por defecto {PROYECTO})")
    p.add_argument("--equipo", default=None, help="equipo de Vercel (por defecto BANTEQ_VERCEL_EQUIPO o el de .vercel/project.json)")
    p.add_argument("--acumulado", type=Path, help="archivo JSON privado donde se van sumando los recuentos")
    p.add_argument("--todos-entornos", action="store_true", help="contar también Preview (por defecto, solo producción)")
    p.add_argument("--csv", action="store_true", help="tabla en CSV por la salida estándar")
    a = p.parse_args()

    acumulado = leer_acumulado(a.acumulado.expanduser()) if a.acumulado else None
    cubierto_hasta = utc(acumulado["cubierto_hasta"]) if acumulado else None
    lotes = []  # (nombre, objetos)

    if a.vercel:
        ahora = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        limite = ahora - dt.timedelta(hours=RETENCION_HORAS)
        desde = max(cubierto_hasta, limite) if cubierto_hasta else limite
        if cubierto_hasta and cubierto_hasta < limite:
            print(f"Aviso: entre {iso(cubierto_hasta)} y {iso(limite)} Vercel ya no guarda registros; ese tramo queda sin contar.", file=sys.stderr)
        lotes.append((f"Vercel ({iso(desde)} → {iso(ahora)})", desde_vercel(a.equipo or equipo_por_defecto() or sys.exit("No sé el equipo de Vercel: usa --equipo o BANTEQ_VERCEL_EQUIPO."), a.proyecto, desde, ahora)))
    for archivo in a.archivos:
        lotes.append((archivo, leer_archivo(archivo)))

    total = {}
    for nombre, objetos in lotes:
        recuentos, ventana, exacta, saltados = contar(objetos, cubierto_hasta, a.todos_entornos)
        sumar(total, recuentos)
        aviso = f" ({saltados} ya contados antes, saltados)" if saltados else ""
        print(f"Leído: {nombre}{aviso}", file=sys.stderr)
        if acumulado is not None and ventana:
            inicio, fin = ventana
            if exacta and cubierto_hasta and inicio > cubierto_hasta:
                acumulado["huecos"].append({"desde": iso(cubierto_hasta), "hasta": iso(inicio)})
            if not acumulado["cubierto_desde"]:
                acumulado["cubierto_desde"] = iso(inicio)
            if not cubierto_hasta or fin > cubierto_hasta:
                cubierto_hasta = fin
                acumulado["cubierto_hasta"] = iso(fin)

    if acumulado is not None:
        sumar(acumulado["recuentos"], total)
        if lotes:
            guardar_acumulado(a.acumulado.expanduser(), acumulado)
            print(f"Acumulado en {a.acumulado} (contado hasta {acumulado['cubierto_hasta']}).", file=sys.stderr)
        if acumulado["huecos"]:
            print(f"Ojo: {len(acumulado['huecos'])} tramo(s) sin datos (ver «huecos» en el archivo).", file=sys.stderr)
        imprimir(acumulado["recuentos"], a.csv)
    elif lotes:
        imprimir(total, a.csv)
    else:
        p.error("indica --vercel, uno o más archivos o --acumulado")


if __name__ == "__main__":
    main()
