# Planillas

Planillas de cálculo del TP (Excel / Google Sheets). La principal es la herramienta de cifrado/descifrado de Hill 2×2 que se audita en el **Módulo 3** (casos A a D).

- `Hill_2x2_calculadora_y_auditoria.xlsx`: la planilla auditada en el Módulo 3, tal como se exportó de Google Sheets (sin cambios). La calculadora está en la hoja *Herramienta Hill 2x2*. La planilla la armó Sofia Castro con Gemini en Google Sheets, que escribió también las hojas *Auditoría Matemática*, *Informe* e *Informe de Prompts*. Sus errores están en la bitácora (hallazgos 2 y 3), y la conversación está en [`historial-ia/2026-12-17_gemini_modulo3.md`](../historial-ia/2026-12-17_gemini_modulo3.md).
- `Hill_2x2_calculadora_y_auditoria_excel.xlsx`: la misma planilla preparada para Excel, que es la que se usó para las capturas del informe. El archivo exportado de Google Sheets no funciona tal cual en Excel: `SEQUENCE`, `TEXTJOIN` y `REGEXREPLACE` quedaron sin el prefijo `_xlfn.` (Excel muestra `#NAME?`), la celda E19 quedó fija en `SEGURIDADX`, Excel calcula H22 y H31 como matrices antiguas (traduce sólo el primer bloque) y las fórmulas del sexto bloque (G24 y G33) ocupan una sola celda en lugar de dos, así que un texto de 11 o 12 letras no se traduce. La copia corrige sólo eso, sin cambiar el texto de las fórmulas. Se genera con `python3 herramientas/planilla_excel.py`, y con `--casos <carpeta>` arma una copia por caso de prueba, con los datos ya cargados.

- Un `.xlsx` es un archivo binario y git no puede combinar dos versiones editadas en paralelo. Antes de editar una planilla, avisarle a la otra persona.
- Las capturas que van al informe se guardan en `informe/figuras/`.
