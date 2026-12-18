#!/usr/bin/env python3
"""Conversaciones de historial-ia/*.md -> informe/anexo-ia/*.pdf (para incluirlas en el informe)

Convierte cada registro Markdown a HTML y lo imprime a PDF con Google Chrome sin ventana.
El anexo (informe/secciones/4-anexo.tex) incluye esos PDF con \\includepdf, así que las
conversaciones quedan completas dentro del PDF del informe.

Volver a correrlo cada vez que cambie un registro del historial:
  python3 herramientas/anexo_pdf.py

Necesita Google Chrome instalado (en macOS, en /Applications). La lista de archivos y su
orden es la de la tabla del anexo (CONVERSACIONES, más abajo).
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORIAL = os.path.join(RAIZ, "historial-ia")
SALIDA = os.path.join(RAIZ, "informe", "anexo-ia")
CHROME = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chromium-browser",
]

# (N.º del anexo, archivo de historial-ia, nombre del PDF)
CONVERSACIONES = [
    (1, "2026-12-13_claude_d35f94f2.md", "01_2026-12-13_claude_modulo1.pdf"),
    (2, "2026-12-17_codex_modulo2.md", "02_2026-12-17_codex_modulo2.pdf"),
    (3, "2026-12-17_claude_b8c845f7.md", "03_2026-12-17_claude_modulos2-3-4.pdf"),
    (4, "2026-12-17_gemini_modulo3.md", "04_2026-12-17_gemini_modulo3.pdf"),
    (5, "2026-12-18_claude_6a1ff3fd.md", "05a_2026-12-18_claude_revision.pdf"),
    (5, "2026-12-18_claude_subagentes.md", "05b_2026-12-18_claude_revision-subagentes.pdf"),
    (6, "2026-12-18_claude_8e2fbb1e.md", "06_2026-12-18_claude_experimento-2-3.pdf"),
    (7, "2026-12-18_claude_481c6a08.md", "07a_2026-12-18_claude_segunda-revision.pdf"),
    (7, "2026-12-18_claude_subagentes_481c6a08.md", "07b_2026-12-18_claude_segunda-revision-subagentes.pdf"),
]

CSS = """
@page { size: A4; margin: 16mm 15mm; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 9.5pt;
       line-height: 1.4; color: #111; }
h1 { font-size: 15pt; margin: 0 0 8pt; } h2 { font-size: 13pt; margin: 14pt 0 6pt; }
h3 { font-size: 11pt; margin: 12pt 0 4pt; } h4, h5, h6 { font-size: 10pt; margin: 10pt 0 4pt; }
h3 { break-after: avoid; }
p { margin: 4pt 0; } ul, ol { margin: 3pt 0; padding-left: 18pt; } li { margin: 1pt 0; }
code { font-family: Menlo, "DejaVu Sans Mono", monospace; font-size: 8.5pt;
       background: #f2f2f2; padding: 0 2pt; border-radius: 2pt; }
pre { background: #f5f5f5; border: 0.5pt solid #ddd; padding: 5pt; white-space: pre-wrap;
      word-break: break-word; font-size: 8pt; }
pre code { background: none; padding: 0; font-size: 8pt; }
blockquote { margin: 4pt 0; padding: 3pt 8pt; border-left: 3pt solid #8a1c2b;
             background: #faf5f6; }
table { border-collapse: collapse; margin: 5pt 0; font-size: 8.5pt; }
th, td { border: 0.5pt solid #bbb; padding: 2pt 4pt; vertical-align: top; text-align: left; }
th { background: #eee; }
hr { border: none; border-top: 0.75pt solid #999; margin: 10pt 0; }
a { color: #8a1c2b; text-decoration: none; word-break: break-all; }
"""

# ------------------------------------------------------------------- Markdown -> HTML
def inline(t):
    codigos = []

    def guardar(m):
        codigos.append("<code>" + html.escape(m.group(2)) + "</code>")
        return f"\x00{len(codigos) - 1}\x00"

    t = re.sub(r"(`+)(.+?)\1", guardar, t)
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"__(.+?)__", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<em>\1</em>", t)
    return re.sub(r"\x00(\d+)\x00", lambda m: codigos[int(m.group(1))], t)


LISTA = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
FENCE = re.compile(r"^\s*(```|~~~)")


def sangria(linea):
    return len(linea) - len(linea.lstrip(" "))


def celdas(linea):
    linea = linea.strip()
    if linea.startswith("|"):
        linea = linea[1:]
    if linea.endswith("|") and not linea.endswith("\\|"):
        linea = linea[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", linea)]


def bloques(lineas):
    out, i, n = [], 0, len(lineas)
    while i < n:
        l = lineas[i]
        s = l.strip()
        if not s:
            i += 1
            continue
        if s.startswith("<!--"):
            while i < n and "-->" not in lineas[i]:
                i += 1
            i += 1
            continue
        if FENCE.match(l):
            marca = FENCE.match(l).group(1)
            i += 1
            codigo = []
            while i < n and not lineas[i].strip().startswith(marca):
                codigo.append(lineas[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(codigo)) + "</code></pre>")
            continue
        if s.startswith(">"):
            cita = []
            while i < n and lineas[i].strip().startswith(">"):
                c = lineas[i].strip()[1:]
                cita.append(c[1:] if c.startswith(" ") else c)
                i += 1
            out.append("<blockquote>" + bloques(cita) + "</blockquote>")
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            k = len(m.group(1))
            out.append(f"<h{k}>{inline(m.group(2))}</h{k}>")
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            out.append("<hr>")
            i += 1
            continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\s*\|?\s*:?-{2,}", lineas[i + 1]):
            cab = celdas(l)
            i += 2
            filas = []
            while i < n and lineas[i].strip().startswith("|"):
                filas.append(celdas(lineas[i]))
                i += 1
            t = "<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cab) + "</tr>"
            for f in filas:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in f) + "</tr>"
            out.append(t + "</table>")
            continue
        if LISTA.match(l):
            j = i
            base = sangria(l)
            bloque = []
            while j < n:
                lj = lineas[j]
                if not lj.strip():
                    k = j + 1
                    while k < n and not lineas[k].strip():
                        k += 1
                    if k < n and (sangria(lineas[k]) > base or
                                  (LISTA.match(lineas[k]) and sangria(lineas[k]) == base)):
                        bloque.append("")
                        j += 1
                        continue
                    break
                if sangria(lj) < base or (sangria(lj) == base and not LISTA.match(lj)):
                    break
                bloque.append(lj)
                j += 1
            out.append(lista(bloque, base))
            i = j
            continue
        par = []
        while i < n:
            lj = lineas[i]
            sj = lj.strip()
            if (not sj or FENCE.match(lj) or sj.startswith(">") or re.match(r"^#{1,6}\s", sj)
                    or LISTA.match(lj) or (sj.startswith("|") and par == [])
                    or re.match(r"^(-{3,}|\*{3,}|_{3,})$", sj)):
                break
            par.append(sj)
            i += 1
        if par:
            out.append("<p>" + "<br>".join(inline(p) for p in par) + "</p>")
        else:
            out.append("<p>" + inline(s) + "</p>")
            i += 1
    return "\n".join(out)


def lista(lineas, base):
    ordenada = bool(re.match(r"^\s*\d", lineas[0]))
    items, cortes = [], []
    for l in lineas:
        m = LISTA.match(l)
        if m and sangria(l) == base:
            items.append([m.group(3)])
            cortes.append(m.start(3))
        else:
            items[-1].append(l[min(cortes[-1], sangria(l)):] if l.strip() else "")
    tag = "ol" if ordenada else "ul"
    inicio = ""
    if ordenada:
        num = int(re.match(r"^\s*(\d+)", lineas[0]).group(1))
        inicio = f' start="{num}"' if num != 1 else ""
    partes = []
    for it in items:
        cuerpo = bloques(it)
        if cuerpo.count("<p>") == 1 and cuerpo.startswith("<p>"):
            cuerpo = cuerpo[3:].replace("</p>", "", 1)
        partes.append(f"<li>{cuerpo}</li>")
    return f"<{tag}{inicio}>" + "".join(partes) + f"</{tag}>"


def a_html(md, titulo):
    cuerpo = bloques(md.splitlines())
    return (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f"<title>{html.escape(titulo)}</title><style>{CSS}</style></head>"
            f"<body>{cuerpo}</body></html>")


# ------------------------------------------------------------------- HTML -> PDF
def chrome():
    for c in CHROME:
        if os.path.exists(c) or shutil.which(c):
            return c if os.path.exists(c) else shutil.which(c)
    sys.exit("No encontré Google Chrome o Chromium para imprimir los PDF.")


def main():
    exe = chrome()
    os.makedirs(SALIDA, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        perfil = os.path.join(tmp, "perfil")
        for num, md, pdf in CONVERSACIONES:
            texto = open(os.path.join(HISTORIAL, md), encoding="utf-8").read()
            h = os.path.join(tmp, md.replace(".md", ".html"))
            open(h, "w", encoding="utf-8").write(a_html(texto, md))
            destino = os.path.join(SALIDA, pdf)
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-first-run",
                            f"--user-data-dir={perfil}", "--no-pdf-header-footer",
                            f"--print-to-pdf={destino}", "file://" + h],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"{num}: {md} -> informe/anexo-ia/{pdf}")


if __name__ == "__main__":
    main()
