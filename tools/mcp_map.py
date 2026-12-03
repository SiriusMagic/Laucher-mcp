#!/usr/bin/env python3
"""
Mapa MCP de la familia: lee los repos locales (no los toca) y reescribe `MCP-MAPA.md` con, por app, cada herramienta MCP,
si cambia algo y la intención de Arka que la usa (con su frase de ejemplo). Lo escrito a mano entre las marcas
`<!-- a mano -->` y `<!-- /a mano -->` (las funciones de cada pantalla que aún no tienen herramienta) se conserva.

    python3 tools/mcp_map.py            # reescribe MCP-MAPA.md
    python3 tools/mcp_map.py --check    # falla si alguna herramienta no tiene intención (ni orden de Lucía)

Las herramientas se leen de las declaraciones `Tool("nombre", "descripción…", escribe, …)` de cada app; las intenciones,
de `Skill(…)` y `Examples.kt` en Arka (gateway-hub-mcp).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HOME = os.path.dirname(REPO)
OUT = os.path.join(REPO, "MCP-MAPA.md")
ARKA = os.path.join(HOME, "gateway-hub-mcp/android/app/src/main/java/com/zirakusa/gatewayhub")

# Carpeta del repo → (app, módulo). Stone y Stone Video tienen su propio catálogo (ver NOTES).
APPS = [
    ("galer-a-mcp", "Luma", "gallery_"), ("calculadora.mcp", "Calculadora", "calc_"), ("notas.mcp", "Notas", "notes_"),
    ("filem.mcp", "Filem", "files_"), ("br-jula-mcp...", "Brújula", "compass_"), ("nivel-burbuja-mcp", "Nivel", "level_"),
    ("reloj-mcp", "Reloj", "clock_"), ("calendario-mcp", "Calendario", "calendar_"), ("laucher-mcp", "Inicio", "launcher_"),
    ("grabadora-mcp", "Grabadora", "rec_"), ("qr-mcp", "QR", "qr_"), ("clima-mcp", "Clima", "weather_"),
    ("analizador-de-redes-mcp", "Redes", "network_"), ("c-mara-mcp", "Cámara", "camera_"), ("tel-fono.mcp", "Teléfono", "phone_ · contacts_"),
    ("sms", "SMS", "sms_"),
]
NOTES = {
    "Stone": "Catálogo propio y grande (música, cola, letras, etiquetas, ecualizador): [`Stone/docs/MCP.md`](../Stone/docs/MCP.md).",
    "Stone Video": "Sin Modo MCP propio por ahora.",
    "Tienda": "Sin Modo MCP a propósito: instalar o actualizar siempre lo toca la persona.",
}
# Lo que Lucía ya hace de viva voz con una orden directa suya (sin pasar por la herramienta): la frase.
VOICE = {
    "notes_create": "anota comprar pan",
    "clock_alarm_create": "pon una alarma a las 7 y media",
    "sms_send_request": "manda un mensaje a Ana que llego en 10 minutos",
    "phone_call_request": "llama a Luis",
    "calc_add": "suma dos más dos",
    "calc_subtract": "resta 3 a 10",
    "calc_multiply": "multiplica 6 por 7",
    "calc_divide": "divide 100 entre 8",
}
# Herramientas pensadas solo para otras IA (no para la voz): por qué.
NOT_FOR_VOICE = {
    "rec_audio": "audio por partes para que un modelo lo transcriba",
    "calc_type": "escribe en la pantalla de la Calculadora (lo pide una IA, no la voz)",
    "qr_parse": "una IA le pasa el texto de un código para entenderlo",
    "qr_make": "una IA pide el dibujo de un código",
    "phone_call": "una llamada concreta del registro, por id",
    "contacts_get": "un contacto por id (tras contacts_search)",
    "network_speed_result": "una prueba por id (tras network_speed_history)",
    "qr_item": "un elemento del historial por id (tras qr_history)",
    "files_read_text": "una IA lee el texto de un archivo",
    "files_info": "una IA pasa la ruta exacta (tras files_list o files_search)",
    "files_copy": "una IA pasa las rutas exactas; Lucía no adivina rutas",
    "files_move": "una IA pasa las rutas exactas; Lucía no adivina rutas",
    "gallery_info": "una foto por id (tras gallery_recent o gallery_search)",
    "gallery_favorite": "una foto por id (tras gallery_recent o gallery_search)",
    "qr_delete": "un elemento del historial por id (tras qr_history)",
    "weather_place_add": "necesita las coordenadas de weather_search; por voz se busca y se guarda en Clima",
    "camera_shot": "una foto o video por id (tras camera_recent)",
}

TOOL = re.compile(r'Tool\(\s*"([a-z][a-z0-9_]+)"\s*,\s*((?:"(?:[^"\\]|\\.)*"\s*\+?\s*)+)\s*,\s*(true|false)?', re.S)
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')
HAND = re.compile(r"<!-- a mano -->.*?<!-- /a mano -->", re.S)


def sources(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in ("build", "test", "node_modules", ".git", ".gradle")]
        for f in files:
            if f.endswith(".kt"):
                with open(os.path.join(d, f), encoding="utf-8", errors="ignore") as h:
                    yield h.read()


def tools(repo):
    found = {}
    for src in sources(os.path.join(HOME, repo)):
        for m in TOOL.finditer(src):
            desc = " ".join(STRING.findall(m.group(2))).replace('\\"', '"').replace("\\n", " ")
            found.setdefault(m.group(1), (desc, m.group(3) == "true"))
    return found


def arka():
    skills, examples = {}, {}
    for src in sources(ARKA):
        for m in re.finditer(r'Skill\(\s*"([a-z0-9_]+)"\s*,\s*"[^"]*"\s*,\s*"([^"]*)"(?:\s*,\s*"([a-z0-9_]+)")?', src):
            skills.setdefault(m.group(3) or m.group(1), []).append((m.group(1), m.group(2)))
    path = os.path.join(ARKA, "assistant/Examples.kt")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as h:
            examples = dict(re.findall(r'"([a-z]+_[a-z0-9_]+)" to "([^"]+)"', h.read()))
    return skills, examples


def intent(name, skills, examples):
    """(texto de la columna, ¿tiene?)."""
    if name in skills:
        ids = [i for i, _ in skills[name]]
        phrases = [examples[i] for i in ids if i in examples]
        label = ", ".join(sorted({l for _, l in skills[name]}))
        return (f"✅ {label}" + (f" · «{phrases[0]}»" if phrases else "")), True
    if name in VOICE:
        return f"🔸 Lucía lo hace por su cuenta · «{VOICE[name]}»", True
    if name in NOT_FOR_VOICE:
        return f"➖ solo para IA ({NOT_FOR_VOICE[name]})", True
    return "❌ falta", False


def short(text, n=150):
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= n else text[: n - 1].rsplit(" ", 1)[0] + "…"


def build(previous):
    skills, examples = arka()
    rows, sections, missing = [], [], []
    for repo, app, module in APPS:
        if not os.path.isdir(os.path.join(HOME, repo)):
            continue
        t = tools(repo)
        lines = [f"### {app} (`{module}`)", "", "| Herramienta | Tipo | Intención en Arka | Qué hace |", "|---|---|---|---|"]
        with_intent = 0
        for name, (desc, write) in sorted(t.items()):
            text, ok = intent(name, skills, examples)
            with_intent += ok
            if not ok:
                missing.append(f"{app}: {name}")
            lines.append(f"| `{name}` | {'escribe' if write else 'lee'} | {text} | {short(desc).replace('|', '/')} |")
        rows.append(f"| {app} | {len(t)} | {sum(w for _, w in t.values())} | {with_intent} | {len(t) - with_intent} |")
        sections.append("\n".join(lines))
    hand = HAND.search(previous or "")
    hand = hand.group(0) if hand else "<!-- a mano -->\n_(por escribir)_\n<!-- /a mano -->"
    notes = "\n".join(f"- **{k}:** {v}" for k, v in NOTES.items())
    doc = f"""# Mapa MCP de la familia

Cada función de cada app, acción por acción: su **herramienta MCP** (lo que una IA puede pedir) y su **intención en
Arka** (lo que Lucía entiende de viva voz). La regla está en [`FAMILIA.md`](FAMILIA.md) §13: **toda función nueva llega
con su herramienta y su intención**, o con el motivo por el que no la tiene (p. ej. la IA nunca hace fotos).

La parte de herramientas se genera: `python3 tools/mcp_map.py` (lee los repos locales) y `--check` falla si alguna
herramienta no tiene intención. La lista de funciones sin herramienta se escribe a mano y el script la conserva.

✅ tiene intención · 🔸 Lucía lo hace con una orden propia (sin la herramienta) · ➖ pensada solo para otra IA · ❌ falta

## Resumen

| App | Herramientas | Escriben | Cubiertas (✅ 🔸 ➖) | Faltan (❌) |
|---|---|---|---|---|
{chr(10).join(rows)}

{notes}

## Funciones de cada pantalla que aún no tienen herramienta

{hand}

## Herramientas por app

{chr(10).join(s + chr(10) for s in sections)}"""
    return doc, missing


def main():
    previous = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None
    doc, missing = build(previous)
    if "--check" in sys.argv:
        if missing:
            print("Herramientas sin intención en Arka:\n  " + "\n  ".join(missing))
            sys.exit(1)
        print("Todas las herramientas tienen intención (o el motivo de no tenerla).")
        return
    with open(OUT, "w", encoding="utf-8") as h:
        h.write(doc)
    print(f"{OUT}: {len(missing)} herramientas sin intención")


if __name__ == "__main__":
    main()
