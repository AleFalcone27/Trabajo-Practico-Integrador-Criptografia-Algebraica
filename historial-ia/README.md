# Historial de IA

Registro de las conversaciones con Claude usadas durante la resolución del TP. Hay un archivo por conversación, y cada bloque es un intercambio con fecha, hora, modelo, prompt y respuesta. Se genera solo desde la transcripción de cada sesión (`herramientas/historial_ia.py`).

**Conversaciones con otras IA.** Las conversaciones con otros modelos (Codex, ChatGPT, etc.) que se exportan como texto también se guardan acá, completas y sin cambios, con el nombre `AAAA-MM-DD_<herramienta>_<tema>.md` y un encabezado con herramienta, modelo, quién la hizo y fecha. Se agregan a mano y el script no las toca.

**Subagentes.** Cuando una conversación con Claude lanza subagentes, el registro automático guarda sólo la conversación principal. El pedido y el informe final de cada subagente se agregan a mano en un archivo aparte, `AAAA-MM-DD_claude_subagentes.md` (si hay más de uno el mismo día, con el id de la sesión al final), junto con la tabla de lo que se encontró y qué se hizo con cada cosa.

**El historial empieza con el repositorio ya armado.** Las conversaciones previas sobre la configuración del repositorio no se incluyen: estructura de carpetas, compilación del PDF, nombre del repo y el armado de este mismo registro. No tratan el contenido de la consigna y sólo agregarían ruido al historial del trabajo.

**Tampoco están los intercambios operativos.** Se borraron a mano los pedidos que no tratan los temas del TP ni la redacción del informe: subir los cambios a GitHub, mergear ramas, el diseño de la carátula, abrir archivos, preparar las capturas de pantalla, adaptar la planilla del Módulo 3 para que funcione en Excel, consultar qué faltaba para la entrega y, el 18/12, revisar los cambios pendientes y limpiar este historial antes de subirlo. En la respuesta del 17/12 a las 16:24 (redacción del punto 4.1) se borraron sólo los párrafos operativos: el formato de las tablas, la rama, los commits y el registro en este historial. Entre los intercambios borrados está el del 18/12 a las 14:37, en el que Claude preparó las capturas de la bitácora y borró de la captura del alfabeto (`informe/figuras/hallazgo2-alfabeto.png`) un cartel de Excel que tapaba el borde de la tabla, sin tocar los datos; el epígrafe de la figura lo aclara. También se borraron los resúmenes automáticos que Claude Code agrega cuando compacta una conversación larga, porque el registro los tomaba como prompts.

**Una conversación que no se incluye.** La del 18/12 a las 16:09 (sesión `eb4c39c5`, Claude Opus 5.5) fue un intento del experimento 2.3 en el que la imagen de la consigna ya traía la tabla de ℤ₂₇ con la Ñ y la clave K. El modelo cifró DATO como OJVM, igual que en 2.1, así que no servía como contraste y se descartó. El experimento se repitió en la conversación `8e2fbb1e`. El anexo del informe también lo declara.

**La consigna está en el repositorio.** El enunciado completo en PDF está en [`consigna/TP_Final_Matematica_Discreta.pdf`](../consigna/TP_Final_Matematica_Discreta.pdf), para que los modelos de IA que trabajan sobre el repositorio tengan acceso al enunciado original.

Registros desde: **13/12/2026 15:35** (hora de Argentina).

<!-- historial-ia-desde: 2026-12-13T18:35:24.348Z -->
