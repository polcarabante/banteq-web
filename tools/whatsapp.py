"""Enlaces de WhatsApp contextuales, en los tres idiomas (2026-12-05).

Cada enlace es una redirección 302 de vercel.json a wa.me con el mensaje ya escrito en el idioma de la
página (el teléfono solo está allí, nunca en el HTML ni en el JS público). La web en castellano usa
/whatsapp/…; en catalán /whatsapp/ca/… y en inglés /whatsapp/en/…. Los mensajes viven en vercel.json
(destination); esta tabla solo dice qué ruta corresponde a cada idioma.

- Las páginas escritas a mano en catalán/inglés (contenido_ca.py, contenido_en.py,
  servicio_software.py) usan directamente la ruta de su idioma.
- La portada (selector de necesidades) se genera una vez en castellano: en /ca y /en,
  banteq-i18n.js reescribe cada href con pares_ruta() (build.py lo añade a «enlaces») y build.py
  hace el mismo cambio en las instantáneas prerenderizadas.
- Cuántas veces se usa cada enlace: tools/whatsapp_clics.py (registros del CDN de Vercel, sin rastreo).
"""

# clave → idioma → ruta. «general» es el WhatsApp sin necesidad concreta.
RUTAS = {
    "general": {"es": "/whatsapp", "ca": "/whatsapp/ca", "en": "/whatsapp/en"},
    "automatizar": {"es": "/whatsapp/automatizar", "ca": "/whatsapp/ca/automatitzar", "en": "/whatsapp/en/automate"},
    "software": {"es": "/whatsapp/software", "ca": "/whatsapp/ca/programari", "en": "/whatsapp/en/software"},
    "web": {"es": "/whatsapp/web", "ca": "/whatsapp/ca/web", "en": "/whatsapp/en/web"},
}


def ruta(clave, idioma):
    return RUTAS[clave][idioma]


def pares_ruta(idioma):
    """Ruta en castellano → ruta en `idioma` (para reescribir enlaces de la portada y de las instantáneas)."""
    return {r["es"]: r[idioma] for r in RUTAS.values()}
