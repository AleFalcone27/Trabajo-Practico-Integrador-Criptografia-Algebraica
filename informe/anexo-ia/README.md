# Conversaciones con IA en PDF (Anexo de trazabilidad)

Los PDF de esta carpeta son los registros de [`historial-ia/`](../../historial-ia/) impresos para incluirlos completos al final del informe (`informe/secciones/4-anexo.tex`, con `\includepdf`). No se editan a mano: se generan con

```
python3 herramientas/anexo_pdf.py
```

que necesita Google Chrome. Hay que volver a correrlo cada vez que cambia un registro del historial.

Para agregar una conversación:

1. Guardar el registro en `historial-ia/` (los de Claude se generan solos; los de otras IA se agregan a mano).
2. Sumarlo a la lista `CONVERSACIONES` de `herramientas/anexo_pdf.py` y correr el script.
3. Agregar una fila a la tabla de `informe/secciones/4-anexo.tex` y una línea `\conversacion{...}{...}` al final de ese archivo.
4. Si la IA cometió un error, registrarlo también en la Bitácora (`informe/secciones/3-bitacora.tex`).
