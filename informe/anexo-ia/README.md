# Conversaciones con IA (Anexo de trazabilidad)

> Los chats con Claude no hace falta exportarlos: se registran solos en [`historial-ia/`](../../historial-ia/). Las exportaciones en texto o Markdown de otras IA también van ahí. Esta carpeta es para las exportaciones en PDF de las demás IA (ChatGPT, Gemini, etc.).

Acá va la exportación **completa** en PDF de cada conversación con una IA usada para el TP: prompts iniciales, repreguntas y correcciones. La consigna lo pone como condición de aprobación.

Nombre de archivo: `NN_AAAA-MM-DD_modelo_tema.pdf`, por ejemplo `01_2026-12-13_chatgpt_modulo2.pdf`.

Por cada archivo nuevo:

1. Agregar una fila a la tabla de `informe/secciones/4-anexo.tex`.
2. Agregar al final de ese archivo la línea `\includepdf[pages=-, scale=0.9, frame]{anexo-ia/NN_...pdf}` para que quede dentro del PDF final.
3. Si la IA cometió un error, registrarlo también en la Bitácora (`informe/secciones/3-bitacora.tex`).
