#!/usr/bin/env python3
"""Copia de la planilla del Módulo 3 que funciona en Excel.

La planilla se armó en Google Sheets y el .xlsx exportado no funciona tal cual en Excel.
Este script sólo corrige cómo quedaron guardadas las fórmulas, sin cambiar su texto:
1. SEQUENCE, TEXTJOIN y REGEXREPLACE se guardaron sin el prefijo _xlfn. con que Excel
   reconoce las funciones nuevas (sin él, Excel muestra #NAME?). Se agrega el prefijo.
2. E19 quedó envuelta en IFERROR(__xludf.DUMMYFUNCTION("..."),"SEGURIDADX") y en Excel
   queda fija en SEGURIDADX. Se restaura la fórmula original de Google Sheets.
3. H22 y H31 (TEXTJOIN con VLOOKUP sobre un rango) se marcan como matriz dinámica, que es
   como las calcula Google Sheets. Como matriz antigua, Excel traduce sólo el primer bloque.
4. G24 y G33 (sexto bloque del cifrado y del descifrado) quedaron como matriz de una sola
   celda, mientras que las de los bloques 1 a 5 ocupan dos filas (B24:B25, ...). Así G25 y
   G34 quedan vacías y un texto de 11 o 12 letras da #N/A en H22 y H31. Se extienden a
   G24:G25 y G33:G34, como las demás.
Además, Excel recalcula todo al abrir el archivo y se borran los valores guardados de las
fórmulas de la calculadora.

Uso:
  python3 herramientas/planilla_excel.py                 (genera planillas/..._excel.xlsx)
  python3 herramientas/planilla_excel.py --casos <dir>   (una copia por caso de prueba, con
                                                          los datos ya cargados)
"""
import argparse, html, os, re, zipfile

CELDA = re.compile(r'<c\b[^>]*/>|<c\b[^>]*>.*?</c>', re.S)
DINAMICAS = ("H22", "H31")
MATRICES_2x1 = {"G24": "G24:G25", "G33": "G33:G34"}
METADATA = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<metadata xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
    'xmlns:xda="http://schemas.microsoft.com/office/spreadsheetml/2017/dynamicarray">'
    '<metadataTypes count="1"><metadataType name="XLDAPR" minSupportedVersion="120000" copy="1" '
    'pasteAll="1" pasteValues="1" merge="1" splitFirst="1" rowColShift="1" clearFormats="1" '
    'clearComments="1" assign="1" coerce="1" cellMeta="1"/></metadataTypes>'
    '<futureMetadata name="XLDAPR" count="1"><bk><extLst><ext uri="{bdbb8cdc-fa1e-496e-a857-3c3f30c029c3}">'
    '<xda:dynamicArrayProperties fDynamic="1" fCollapsed="0"/></ext></extLst></bk></futureMetadata>'
    '<cellMetadata count="1"><bk><rc t="1" v="0"/></bk></cellMetadata></metadata>')

def prefijos(xml):
    return re.sub(r'(?<![\w.])(SEQUENCE|TEXTJOIN|REGEXREPLACE)\(', r'_xlfn.\1(', xml)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def ref_de(celda):
    return re.match(r'<c r="([A-Z]+\d+)"', celda).group(1)

def arreglar_celda(c, caso):
    ref = ref_de(c)
    if caso and ref in caso:
        attrs = re.sub(r' t="\w+"', '', re.match(r'<c\b([^>]*?)/?>', c).group(1))
        v = caso[ref]
        if isinstance(v, str):
            return '<c%s t="inlineStr"><is><t>%s</t></is></c>' % (attrs, esc(v))
        return '<c%s><v>%s</v></c>' % (attrs, v)
    if '<f' not in c:
        return c
    if ref == "E19":
        f = html.unescape(re.search(r'<f>(.*?)</f>', c, re.S).group(1))
        pre, post = 'IFERROR(__xludf.DUMMYFUNCTION("', '"),"SEGURIDADX")'
        assert f.startswith(pre) and f.endswith(post)
        f = prefijos(f[len(pre):-len(post)].replace('""', '"'))
        c = re.sub(r'<f>.*?</f>', lambda m: '<f>' + esc(f) + '</f>', c, flags=re.S)
    c = re.sub(r'<v>.*?</v>', '', c, flags=re.S)          # valor en caché
    c = re.sub(r'^(<c\b[^>]*?) t="(str|e|b|n)"', r'\1', c)  # tipo del valor en caché
    if ref in DINAMICAS:
        c = re.sub(r'^<c\b([^>]*?)>', r'<c\1 cm="1">', c)
    if ref in MATRICES_2x1:
        assert c.count('ref="%s"' % ref) == 1
        c = c.replace('ref="%s"' % ref, 'ref="%s"' % MATRICES_2x1[ref])
    return c

def construir(src, dst, caso=None):
    zin = zipfile.ZipFile(src)
    zout = zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED)
    for item in zin.infolist():
        if item.filename == "xl/calcChain.xml":
            continue
        data = zin.read(item.filename)
        n = item.filename
        if n.startswith("xl/worksheets/sheet") or n in ("xl/workbook.xml", "[Content_Types].xml", "xl/_rels/workbook.xml.rels"):
            s = data.decode("utf-8")
            if n == "xl/workbook.xml":
                s = re.sub(r'<calcPr[^>]*/>', '<calcPr fullCalcOnLoad="1"/>', s)
            elif n == "[Content_Types].xml":
                s = re.sub(r'<Override[^>]*calcChain[^>]*/>', '', s)
                s = s.replace('</Types>', '<Override ContentType="application/vnd.openxmlformats-officedocument.'
                              'spreadsheetml.sheetMetadata+xml" PartName="/xl/metadata.xml"/></Types>')
            elif n == "xl/_rels/workbook.xml.rels":
                s = re.sub(r'<Relationship[^>]*calcChain[^>]*/>', '', s)
                s = s.replace('</Relationships>', '<Relationship Id="rId100" Type="http://schemas.openxmlformats.org/'
                              'officeDocument/2006/relationships/sheetMetadata" Target="metadata.xml"/></Relationships>')
            else:
                s = prefijos(s)
                if n == "xl/worksheets/sheet1.xml":
                    s = CELDA.sub(lambda m: arreglar_celda(m.group(0), caso), s)
            data = s.encode("utf-8")
        zout.writestr(item, data)
    zout.writestr("xl/metadata.xml", METADATA)
    zout.close()

def caso_de(m, k, texto):
    return {"B5": m, "B8": k[0], "C8": k[1], "B9": k[2], "C9": k[3], "B19": texto}

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGINAL = os.path.join(RAIZ, "planillas", "Hill_2x2_calculadora_y_auditoria.xlsx")
COPIA = os.path.join(RAIZ, "planillas", "Hill_2x2_calculadora_y_auditoria_excel.xlsx")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--casos", metavar="DIR", help="generar una copia por caso de prueba en DIR")
    a = p.parse_args()
    if not a.casos:
        construir(ORIGINAL, COPIA)
        print(os.path.relpath(COPIA, RAIZ))
        raise SystemExit
    os.makedirs(a.casos, exist_ok=True)
    casos = {
        "caso-a-mod27": (27, (5, 2, 3, 4), "SEGURIDAD"),
        "caso-a-mod26": (26, (5, 2, 3, 4), "SEGURIDAD"),
        "caso-a-mod26-colision": (26, (5, 2, 3, 4), "DADN"),
        "caso-b": (27, (6, 9, 4, 6), "AADY"),
        "caso-c": (27, (2, 5, 3, 4), "SEGURIDAD"),
        "hallazgo-alfabeto-26": (26, (3, 3, 2, 5), "HOLA"),
        "texto-12-letras": (27, (5, 2, 3, 4), "CRIPTOGRAFIA"),   # seis bloques: SXRHVMMJKTNX
    }
    for nombre, (m, k, t) in casos.items():
        construir(ORIGINAL, os.path.join(a.casos, nombre + ".xlsx"), caso_de(m, k, t))
        print(os.path.join(a.casos, nombre + ".xlsx"))
