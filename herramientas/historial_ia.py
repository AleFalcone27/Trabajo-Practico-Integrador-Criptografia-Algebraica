#!/usr/bin/env python3
"""Historial de conversaciones con Claude (Claude Code / T3 Code) -> historial-ia/*.md

Lee la transcripción local de cada sesión (~/.claude/projects/*/<sesion>.jsonl) y agrega
al archivo Markdown de esa sesión un registro por intercambio: fecha, hora, modelo,
prompt y respuesta.

- Sólo AGREGA registros nuevos (posteriores a la marca "hasta" del archivo). Si se borra
  un registro a mano, no vuelve a aparecer. No borrar la línea <!-- historial-ia: ... -->.
- Un intercambio se registra recién cuando la respuesta terminó.
- No se registra nada anterior a la fecha de inicio de historial-ia/README.md.

Uso:
  python3 herramientas/historial_ia.py --hook            (lo llama el hook Stop de Claude Code)
  python3 herramientas/historial_ia.py --sesion <id>     (exportar una sesión a mano)
  python3 herramientas/historial_ia.py                   (actualizar todas las sesiones ya registradas)
"""
import argparse
import glob
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA = os.path.join(RAIZ, "historial-ia")
TRANSCRIPCIONES = os.path.expanduser("~/.claude/projects")
MARCA = re.compile(r"<!-- historial-ia: sesion=(\S+) hasta=(\S*) -->")
# Fecha de inicio del historial (en historial-ia/README.md): no se registra nada anterior
DESDE = re.compile(r"<!-- historial-ia-desde: (\S+) -->")

# Metadatos que agrega la app al prompt (no los escribió la persona)
ETIQUETAS_OCULTAS = re.compile(r"<(t3_context|system-reminder)\b[^>]*>.*?</\1>", re.S)
ADJUNTO_GUARDADO = re.compile(r'\[Attached file "([^"]+)" is saved at: [^\]]+\]')
ADJUNTO_REF = re.compile(r"\[File: ([^;\]]+)(;[^\]]*)?\]")


# --------------------------------------------------------------------------- lectura
def leer_jsonl(ruta):
    filas = []
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if linea:
                try:
                    filas.append(json.loads(linea))
                except json.JSONDecodeError:
                    pass  # línea a medio escribir
    return filas


def texto_de_prompt(contenido):
    """Devuelve el texto escrito por la persona, o None si no es un prompt real."""
    if isinstance(contenido, str):
        bloques = [contenido]
    else:
        if any(b.get("type") == "tool_result" for b in contenido):
            return None
        bloques = [b.get("text", "") for b in contenido if b.get("type") == "text"]
    texto = "\n\n".join(bloques)
    adjuntos = ADJUNTO_GUARDADO.findall(texto)
    texto = ADJUNTO_GUARDADO.sub("", texto)
    texto = ADJUNTO_REF.sub("", texto)
    texto = ETIQUETAS_OCULTAS.sub("", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip()
    if texto.startswith("<") and re.fullmatch(r"(<[^>]+>.*?</[^>]+>\s*)+", texto, re.S):
        return None  # notificaciones internas (comandos, tareas en segundo plano)
    if adjuntos:
        texto += "\n\n" + "\n".join(f"(Adjunto: {a})" for a in adjuntos)
    return texto or None


def intercambios(filas):
    """Agrupa la transcripción en intercambios: prompt(s) + respuesta hasta end_turn."""
    nombres = {}  # modelId -> nombre comercial
    for r in filas:
        a = r.get("attachment") or {}
        if a.get("type") == "model":
            ident = a.get("identity") or {}
            if ident.get("modelId"):
                nombres[ident["modelId"]] = ident.get("marketingName") or ident["modelId"]

    lista, actual = [], None
    for r in filas:
        if r.get("isSidechain") or r.get("isMeta") or r.get("type") not in ("user", "assistant"):
            continue
        msg = r.get("message") or {}
        if r["type"] == "user":
            texto = texto_de_prompt(msg.get("content", ""))
            if texto is None:
                continue
            if actual is None or actual["respuesta"] or actual["completo"]:
                if actual is not None:
                    actual["completo"] = True  # llegó un prompt nuevo: el anterior terminó
                actual = {"prompts": [], "respuesta": [], "modelos": [], "completo": False}
                lista.append(actual)
            actual["prompts"].append((r["timestamp"], texto))
        elif actual is not None:
            modelo = msg.get("model")
            if modelo and modelo not in actual["modelos"]:
                actual["modelos"].append(modelo)
            contenido = msg.get("content") or []
            if isinstance(contenido, str):
                contenido = [{"type": "text", "text": contenido}]
            for b in contenido:
                if b.get("type") == "text" and b.get("text", "").strip():
                    actual["respuesta"].append(b["text"].strip())
            if msg.get("stop_reason") == "end_turn":
                actual["completo"] = True
    return lista, nombres


# --------------------------------------------------------------------------- formato
def hora_local(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone()


def nombre_modelo(mid, nombres):
    nombre = nombres.get(mid, mid)
    if not nombre.lower().startswith("claude"):
        nombre = "Claude " + nombre
    return f"{nombre} (`{mid}`)"


def formatear(it, nombres):
    inicio = hora_local(it["prompts"][0][0])
    modelos = ", ".join(nombre_modelo(m, nombres) for m in it["modelos"]) or "desconocido"
    partes = [
        "---",
        "",
        f"### {inicio:%d/%m/%Y · %H:%M}",
        "",
        f"- **Fecha y hora:** {inicio:%d/%m/%Y %H:%M:%S} (UTC{inicio:%z})",
        f"- **Modelo:** {modelos}",
        "",
        "**Prompt**",
        "",
    ]
    for i, (ts, texto) in enumerate(it["prompts"]):
        if i:
            partes += [f"> _({hora_local(ts):%H:%M:%S})_", ">"]
        partes += [("> " + l) if l else ">" for l in texto.splitlines()]
        partes.append(">" if i < len(it["prompts"]) - 1 else "")
    partes += ["**Respuesta**", "", "\n\n".join(it["respuesta"]) or "_(sin texto)_", ""]
    return "\n".join(partes)


def encabezado(sesion, primero, entrypoint):
    herramienta = "Claude Code (T3 Code)" if entrypoint == "t3-code" else "Claude Code"
    return "\n".join([
        f"# Conversación con Claude · {primero:%d/%m/%Y}",
        "",
        f"- **Herramienta:** {herramienta}",
        f"- **Sesión:** `{sesion}`",
        f"- **Inicio:** {primero:%d/%m/%Y %H:%M} (UTC{primero:%z})",
        "",
        "Registro generado automáticamente desde la transcripción de la sesión",
        "(`herramientas/historial_ia.py`). Cada bloque es un intercambio: prompt y respuesta.",
        "",
    ])


# --------------------------------------------------------------------------- exportar
def leer_desde():
    try:
        with open(os.path.join(CARPETA, "README.md"), encoding="utf-8") as f:
            m = DESDE.search(f.read())
        return m.group(1) if m else ""
    except OSError:
        return ""


def archivo_de_sesion(sesion):
    for ruta in glob.glob(os.path.join(CARPETA, "*.md")):
        with open(ruta, encoding="utf-8") as f:
            m = MARCA.search(f.read())
        if m and m.group(1) == sesion:
            return ruta
    return None


def transcripcion_de_sesion(sesion):
    rutas = glob.glob(os.path.join(TRANSCRIPCIONES, "*", f"{sesion}.jsonl"))
    return rutas[0] if rutas else None


def exportar(transcripcion, esperar=0.0):
    sesion = os.path.splitext(os.path.basename(transcripcion))[0]
    limite = time.time() + esperar
    while True:
        filas = leer_jsonl(transcripcion)
        lista, nombres = intercambios(filas)
        if not lista or lista[-1]["completo"] or time.time() >= limite:
            break
        time.sleep(0.5)  # la última respuesta todavía se está escribiendo
    desde = leer_desde()
    completos = [
        it for it in lista if it["completo"] and it["respuesta"] and it["prompts"][0][0] >= desde
    ]
    if not completos:
        return None

    ruta = archivo_de_sesion(sesion)
    if ruta:
        with open(ruta, encoding="utf-8") as f:
            contenido = f.read()
        hasta = MARCA.search(contenido).group(2)
    else:
        primero = hora_local(completos[0]["prompts"][0][0])
        entry = next((r.get("entrypoint") for r in filas if r.get("entrypoint")), "")
        os.makedirs(CARPETA, exist_ok=True)
        ruta = os.path.join(CARPETA, f"{primero:%Y-%m-%d}_claude_{sesion[:8]}.md")
        hasta = ""
        contenido = encabezado(sesion, primero, entry) + f"\n<!-- historial-ia: sesion={sesion} hasta= -->\n"

    nuevos = [it for it in completos if it["prompts"][0][0] > hasta]
    if not nuevos:
        return None
    contenido = contenido.rstrip("\n") + "\n\n" + "\n".join(formatear(it, nombres) for it in nuevos)
    contenido = MARCA.sub(
        f"<!-- historial-ia: sesion={sesion} hasta={nuevos[-1]['prompts'][0][0]} -->", contenido, count=1
    )
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido.rstrip("\n") + "\n")
    return ruta, len(nuevos)


def sesiones_registradas():
    ids = []
    for ruta in glob.glob(os.path.join(CARPETA, "*.md")):
        with open(ruta, encoding="utf-8") as f:
            m = MARCA.search(f.read())
        if m:
            ids.append(m.group(1))
    return ids


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hook", action="store_true", help="leer el evento del hook Stop por stdin")
    p.add_argument("--sesion", help="id de sesión a exportar")
    a = p.parse_args()

    transcripciones = []
    if a.hook:
        try:
            evento = json.load(sys.stdin)
            if evento.get("transcript_path"):
                transcripciones.append((os.path.expanduser(evento["transcript_path"]), 5.0))
        except Exception:
            pass
    if a.sesion:
        t = transcripcion_de_sesion(a.sesion)
        if not t:
            sys.exit(f"No encontré la transcripción de la sesión {a.sesion}")
        transcripciones.append((t, 0.0))
    for sesion in sesiones_registradas():  # ponerse al día con sesiones anteriores
        t = transcripcion_de_sesion(sesion)
        if t and all(t != x for x, _ in transcripciones):
            transcripciones.append((t, 0.0))

    for t, espera in transcripciones:
        try:
            r = exportar(t, espera)
            if r and not a.hook:
                print(f"{os.path.relpath(r[0], RAIZ)}: +{r[1]} registro(s)")
        except Exception as e:  # el hook nunca debe cortar la sesión
            if not a.hook:
                print(f"Error con {t}: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
