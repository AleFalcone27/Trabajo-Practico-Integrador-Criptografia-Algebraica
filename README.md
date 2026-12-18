# Trabajo Práctico Integrador · Criptografía Algebraica

**Matemática Discreta: Cifrado de Hill, Aritmética Modular y Auditoría Crítica de IA**

Trabajo Práctico Integrador de Matemática Discreta (Licenciatura en Sistemas), instancia de evaluación final regular. Se entrega un informe en PDF y se defiende en forma oral.

| | |
|---|---|
| **Integrantes** | Alejo Falcone · Sofia Castro |
| **Profesora** | Jesica Robles |
| **Instructora** | Micaela Martínez |

- **Consigna:** [`consigna/TP_Final_Matematica_Discreta.pdf`](consigna/TP_Final_Matematica_Discreta.pdf)
- **Último PDF del informe:** [Releases → borrador](https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica/releases/tag/borrador) (se regenera solo con cada cambio en `main`)

## De qué se trata

El cifrado de Hill cifra bloques de letras multiplicándolos por una matriz clave módulo *n*. El TP usa ese cifrado para integrar los temas de la materia: aritmética en ℤₙ, mcd e identidad de Bézout, conteo de matrices invertibles, Teorema Chino del Resto y álgebra lineal modular. Además pide usar IA como herramienta y auditarla: encontrar y documentar al menos dos errores matemáticos que cometa.

## Estructura del repositorio

```
.
├── consigna/                     Enunciado oficial (PDF)
├── informe/                      Fuente LaTeX del informe → se compila a PDF
│   ├── main.tex                  Documento principal: arma las 4 secciones
│   ├── preambulo.tex             Paquetes y macros (\Zn{27}, \mcd, \adj, \pmodulo{n}, ...)
│   ├── datos.tex                 Datos de la carátula (integrantes, universidad, fecha)
│   ├── secciones/
│   │   ├── 0-caratula.tex
│   │   ├── 1-desarrollo/         Sección 1: Módulos 1, 2 y 4
│   │   ├── 2-casos-prueba/       Sección 2: Módulo 3
│   │   ├── 3-bitacora.tex        Sección 3: Bitácora de auditoría crítica de IA
│   │   └── 4-anexo.tex           Sección 4: Anexo de trazabilidad de IA
│   ├── figuras/                  Capturas de evidencia (Módulo 3)
│   └── anexo-ia/                 Conversaciones con IA exportadas a PDF
├── historial-ia/                 Historial de los chats con Claude (se genera solo)
├── herramientas/                 Script que arma el historial
├── planillas/                    Excel / Sheets (herramienta de Hill del Módulo 3)
├── presentacion/                PowerPoint para la defensa (Módulo 4 paso a paso)
├── .claude/settings.json         Hook que actualiza el historial al final de cada respuesta
└── .github/workflows/            Compilación automática del PDF
```

## Mapa de la consigna

El informe sigue el orden que pide la consigna (punto 4): primero los módulos 1, 2 y 4, después el 3.

| Sección del PDF | Punto | Tema | Archivo | Responsable |
|---|---|---|---|---|
| 1. Desarrollo matemático | 1.1 · 1.2 | Teorema de invertibilidad modular · \|GL₂(ℤₙ)\| en ℤ₂₆ y ℤ₂₇ | `secciones/1-desarrollo/modulo1.tex` | |
| | 2.1 · 2.2 · 2.3 | Cifrar "DATO" en ℤ₂₇ · K⁻¹ y descifrado · experimento sin Ñ | `secciones/1-desarrollo/modulo2.tex` | |
| | 4.1 · 4.2 | Criptoanálisis 3×3: singularidad · ventana deslizante | `secciones/1-desarrollo/modulo4.tex` | |
| 2. Casos de prueba extremos | 3.1 a 3.4 | Casos A–D sobre la herramienta (planilla o Colab) | `secciones/2-casos-prueba/modulo3.tex` | |
| 3. Bitácora de auditoría | — | Mínimo 2 errores de la IA (hay tres, más el experimento del 2.3) | `secciones/3-bitacora.tex` | |
| 4. Anexo de trazabilidad | — | Todas las conversaciones con IA, completas | `secciones/4-anexo.tex` | |

## Cómo trabajamos

### El informe: LaTeX → PDF

El informe se escribe en LaTeX, que maneja bien matrices y congruencias, y GitHub lo compila a PDF:

- **Push a `main`** que toque `informe/`: se genera el PDF y se publica en [Releases → borrador](https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica/releases/tag/borrador).
- **Pull Request**: también se compila. El PDF queda en la ejecución del check *Compilar informe* (pestaña *Actions* → la ejecución → *Artifacts* → `informe-pdf`), para revisarlo antes de mergear.
- Si el check sale en rojo hay un error de LaTeX; el log de *Actions* muestra el archivo y la línea.

No hace falta instalar nada: se pueden editar los `.tex` desde la web de GitHub o desde cualquier editor. Para compilar en la compu (opcional):

```bash
brew install --cask mactex-no-gui    # una sola vez
cd informe && latexmk -pdf main.tex
```

Con VS Code, la extensión *LaTeX Workshop* compila al guardar y muestra el PDF al lado.

**Convenciones**

- Cada punto de la consigna arranca con su enunciado en una caja `consigna`; abajo va el desarrollo.
- `\pendiente` marca lo que falta (aparece en naranja en el PDF). Antes de entregar no tiene que quedar ninguno: `grep -rn '\\pendiente' informe/`.
- Macros: `\Zn{27}` → ℤ₂₇ · `\pmodulo{27}` → (mód 27) · `\mcd(a,n)` · `\adj(K)` · `\GL_2(\Zn{26})`.
- Los datos de la carátula se cambian en un solo lugar: `informe/datos.tex`.

### Flujo con Git

Cada uno trabaja en su rama y se mergea a `main` con un Pull Request que revisa la otra persona. Así los dos conocemos todo el informe, que es lo que evalúan en la defensa.

```bash
git switch main && git pull
git switch -c modulo-2               # rama para la tarea
# ... editar ...
git add -A && git commit -m "Módulo 2: cifrado de DATO"
git push -u origin modulo-2          # y abrir el PR en GitHub
```

Cada módulo está en su propio archivo, así que trabajar en paralelo en módulos distintos no genera conflictos.

### Planillas (Excel)

Van en `planillas/`. Un `.xlsx` es binario y git no puede combinar dos versiones editadas en paralelo: hay que avisar antes de editar una planilla. Las capturas que van al informe se guardan en `informe/figuras/`.

### Historial de los chats con Claude

Las conversaciones con Claude (Claude Code o T3 Code abiertos en esta carpeta) quedan registradas solas en [`historial-ia/`](historial-ia/), un archivo Markdown por conversación. Cada intercambio tiene fecha, hora, modelo, prompt y respuesta.

- Lo hace un hook de Claude Code (`.claude/settings.json`): al terminar cada respuesta corre `herramientas/historial_ia.py`, que lee la transcripción local de la sesión y agrega los intercambios nuevos. Sólo registra respuestas completas y no guarda el razonamiento interno ni las herramientas usadas, sólo lo que se ve en el chat.
- Para actualizarlo a mano: `python3 herramientas/historial_ia.py` (o `--sesion <id>` para sumar una sesión nueva).
- Se puede editar o borrar un registro a mano y no vuelve a aparecer. Lo único que no hay que tocar es la línea `<!-- historial-ia: ... -->` de cada archivo, que marca hasta dónde se exportó.
- Los cambios del historial se suben con un commit, como cualquier otro archivo.
- El historial arranca con el repo ya armado: lo anterior (configuración del repositorio) no se registra. Ver [`historial-ia/README.md`](historial-ia/README.md).

Las conversaciones con otras IA (ChatGPT, Codex, Gemini, etc.) se exportan desde la propia plataforma. Si la exportación es texto o Markdown, va completa a `historial-ia/` como `AAAA-MM-DD_<herramienta>_<tema>.md`; si es PDF, va a `informe/anexo-ia/`. En los dos casos se suma una fila a la tabla del anexo.

### Uso de IA (condición de aprobación)

1. **Trazabilidad:** exportar cada conversación completa a PDF en `informe/anexo-ia/` (`NN_AAAA-MM-DD_modelo_tema.pdf`) y sumarla a la tabla del anexo. Ver [`informe/anexo-ia/README.md`](informe/anexo-ia/README.md). Los chats con Claude ya quedan en `historial-ia/`.
2. **Bitácora:** cada error de la IA se anota apenas aparece, con la respuesta textual del modelo. Mínimo 2 hallazgos.
3. **Dominio:** no entra nada al informe que no podamos resolver en el pizarrón.

## Entrega y defensa

- **Entrega:** un único PDF `Apellido1_Apellido2_TPFinal_Hill.pdf`, **al menos 96 horas antes** de la mesa.
- **Defensa oral** (15 min, individual dentro del grupo):
  - Min. 1–5: exposición (Módulo 1, Módulo 4 y hallazgos de la bitácora).
  - Min. 6–10: pizarrón en vivo. Matriz 2×2 nueva o cambio de módulo (por ejemplo ℤ₂₉): verificar coprimalidad y calcular la inversa a mano.
  - Min. 11–15: preguntas individuales (divisores de cero, aritmética modular, difusión por bloques, vulnerabilidad lineal de Hill).

## Pendientes

- [x] Apellido de Sofia: `informe/datos.tex`, `PDF_NAME` en `.github/workflows/compilar-informe.yml` y este README
- [x] Nombre de la universidad y logo para la carátula
- [x] Fecha de la mesa: lunes 21/12/2026 (la entrega vence 96 h antes)
- [ ] La consigna pide grupos de 3 a 4 integrantes: confirmar con la cátedra si se puede hacer de a 2
