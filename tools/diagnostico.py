"""Integra el cuestionario en public y corrige solo las CTA de diagnóstico."""
from pathlib import Path
import base64
import re
ROOT=Path(__file__).resolve().parent.parent

def integrar():
    public=ROOT/'public'
    source=ROOT/'assets-banteq/diagnostico'
    # La entrevista completa solo se sirve desde la función autenticada.
    (public/'diagnostico.html').write_text((source/'acceso.html').read_text())
    for p in public.rglob('*'):
        if p.suffix not in ('.html','.mjs') or p.name=='diagnostico.html':continue
        t=p.read_text();old=t
        if p.suffix=='.html':
            def link(m):
                visible=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m[0])).strip()
                if re.fullmatch(r'(?:Solicitar diagnóstico\s*){1,2}',visible):
                    return re.sub(r'href="[^"]*"','href="/diagnostico"',m[0])
                # «Quiero mejorar» abre su ventana; sin JS baja, como «Realizar diagnóstico avanzado», al formulario (/diagnostico es privado).
                if re.fullmatch(r'(?:(?:Quiero mejorar|Realizar diagnóstico avanzado)\s*){1,2}',visible):
                    return re.sub(r'href="[^"]*"','href="#hablemos"',m[0])
                if visible=='Hablemos':
                    return re.sub(r'href="[^"]*"','href="#hablemos"',m[0])
                return m[0]
            t=re.sub(r'<a\b[^>]*>.*?</a>',link,t,flags=re.S)
        else:
            # Propiedad del botón en los módulos Framer; no cambia las CTA de contacto.
            def prop(m):
                return re.sub(r'fLS9iwM5O:(?:`[^`]*`|e\[\d\])','fLS9iwM5O:`/diagnostico`',m[0])
            t=re.sub(r'\{fLS9iwM5O:[^{}]{0,280}q0dQpavo3:`(?:Solicitar diagnóstico)`[^{}]{0,150}\}',prop,t)
            t=re.sub(r'overrides:\{tIuLSDdLr:\{fLS9iwM5O:e\[1\]\},tVeeAf4hB:\{fLS9iwM5O:e\[2\]\}\}[^{}]{0,100}children:g\(wt,\{[^{}]{0,240}q0dQpavo3:`(?:Solicitar diagnóstico)`', lambda m: m[0].replace('fLS9iwM5O:e[1]','fLS9iwM5O:`/diagnostico`').replace('fLS9iwM5O:e[2]','fLS9iwM5O:`/diagnostico`'),t)
            # La tarjeta «¿No sabes por dónde empezar?» baja al formulario: /diagnostico es privado.
            t=re.sub(r'\{fLS9iwM5O:[^{}]{0,280}q0dQpavo3:`Realizar diagnóstico avanzado`[^{}]{0,150}\}',lambda m:re.sub(r'fLS9iwM5O:(?:`[^`]*`|e\[\d\])','fLS9iwM5O:`#hablemos`',m[0]),t)
            t=re.sub(r'overrides:\{tIuLSDdLr:\{fLS9iwM5O:e\[1\]\},tVeeAf4hB:\{fLS9iwM5O:e\[2\]\}\}[^{}]{0,100}children:g\(wt,\{[^{}]{0,240}q0dQpavo3:`Realizar diagnóstico avanzado`',lambda m:m[0].replace('fLS9iwM5O:e[1]','fLS9iwM5O:`#hablemos`').replace('fLS9iwM5O:e[2]','fLS9iwM5O:`#hablemos`'),t)
        if old!=t:p.write_text(t)

if __name__=='__main__':integrar()
