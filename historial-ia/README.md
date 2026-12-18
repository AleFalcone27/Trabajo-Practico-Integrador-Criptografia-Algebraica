# Historial de IA

Registro de las conversaciones con Claude usadas durante la resolución del TP. Hay un archivo por conversación, y cada bloque es un intercambio con fecha, hora, modelo, prompt y respuesta. Se genera solo desde la transcripción de cada sesión (`herramientas/historial_ia.py`).

**Conversaciones con otras IA.** Las conversaciones con otros modelos (Codex, ChatGPT, etc.) que se exportan como texto también se guardan acá, completas y sin cambios, con el nombre `AAAA-MM-DD_<herramienta>_<tema>.md` y un encabezado con herramienta, modelo, quién la hizo y fecha. Se agregan a mano y el script no las toca.

**Subagentes.** Cuando una conversación con Claude lanza subagentes, el registro automático guarda sólo la conversación principal. El pedido y el informe final de cada subagente se agregan a mano en un archivo aparte, `AAAA-MM-DD_claude_subagentes.md`, junto con la tabla de lo que se encontró y qué se hizo con cada cosa.

**El historial empieza con el repositorio ya armado.** Las conversaciones previas sobre la configuración del repositorio no se incluyen: estructura de carpetas, compilación del PDF, nombre del repo y el armado de este mismo registro. No tratan el contenido de la consigna y sólo agregarían ruido al historial del trabajo.

**Tampoco están los intercambios operativos.** Se borraron a mano los pedidos que no tratan los temas del TP ni la redacción del informe: subir los cambios a GitHub, mergear ramas, el diseño de la carátula, abrir archivos, preparar las capturas de pantalla, adaptar la planilla del Módulo 3 para que funcione en Excel y consultar qué faltaba para la entrega. En la respuesta del 17/12 a las 16:24 (redacción del punto 4.1) se borraron sólo los párrafos operativos: el formato de las tablas, la rama, los commits y el registro en este historial. También se borraron los resúmenes automáticos que Claude Code agrega cuando compacta una conversación larga, porque el registro los tomaba como prompts.

**La consigna está en el repositorio.** El enunciado completo en PDF está en [`consigna/TP_Final_Matematica_Discreta.pdf`](../consigna/TP_Final_Matematica_Discreta.pdf), para que los modelos de IA que trabajan sobre el repositorio tengan acceso al enunciado original.

Registros desde: **13/12/2026 15:35** (hora de Argentina).

<!-- historial-ia-desde: 2026-12-13T18:35:24.348Z -->
