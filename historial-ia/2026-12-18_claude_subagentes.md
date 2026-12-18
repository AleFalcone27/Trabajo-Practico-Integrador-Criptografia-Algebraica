# Subagentes de la revisión del informe · 18/12/2026

- **Herramienta:** Claude Code (T3 Code), subagentes `general-purpose`
- **Modelo:** Claude Opus 5.5 (`claude-opus-5-5`)
- **Sesión principal:** `6a1ff3fd-83e6-4d2e-bb58-cd7708b632b8`, registrada en [`2026-12-18_claude_6a1ff3fd.md`](2026-12-18_claude_6a1ff3fd.md)
- **Fecha:** 18/12/2026, de 16:15 a 16:27 (UTC-0300)
- **Tema:** revisión de todo el informe, en busca de errores de cálculo y de redacción

El registro automático (`herramientas/historial_ia.py`) guarda sólo la conversación principal. En esa sesión se pidió revisar el trabajo con subagentes, y la sesión principal lanzó cuatro en paralelo, cada uno con una parte del informe. Este archivo tiene, para cada subagente, el pedido que le mandó la sesión principal y su informe final, sin cambios salvo las rutas absolutas de la máquina, que se acortaron a rutas relativas al repositorio (`<scratchpad>` es la carpeta temporal de la sesión). No están los pasos intermedios: lecturas de archivos y scripts de verificación. Lo agregó a mano la sesión principal, a partir de las transcripciones de los subagentes.

## Descubrimientos

Los subagentes no editaron archivos: reportaron cada hallazgo con el texto original y un reemplazo propuesto. La sesión principal comprobó los importantes y aplicó las correcciones en el informe. El estado es al 18/12/2026. La numeración es la de esta tabla, no la de cada informe.

### Módulo 1

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 1.1 | media | La demostración usa adj(K)·K = det(K)·I, pero sólo se justificaba K·adj(K). | Corregido: se agregó el razonamiento por columnas. |
| 1.2 | media | El argumento de por qué la identidad de la adjunta y det(AB) = det(A)·det(B) valen en ℤ no se seguía de la premisa. | Corregido. |
| 1.3 | media | La definición de vectores linealmente independientes no era la usual, y la consigna pide contar columnas linealmente independientes. | Corregido: definición usual y su equivalencia en ℤₚ. |
| 1.4 | baja | «Comparten el factor 2, es decir, mcd ≥ 2» planteaba una equivalencia que no existe. | Corregido («en particular»). |
| 1.5 | baja | «La cantidad de pruebas es la misma, y hasta puede ser menor» se contradice. | Corregido. |
| 1.6 | baja | En el vínculo entre Bézout y la adjunta se llamaba «igualdades» a congruencias. | Corregido. |
| 1.7 | baja | «Los primos que dividen a 26 y a 27»: no hay ninguno que divida a los dos. | Corregido («o»). |
| 1.8 | baja | «No son múltiplo uno del otro» (concordancia). | Corregido («múltiplos»). |
| 1.9 | baja | «Unas diez millones de veces» (concordancia con «millón»). | Corregido («unos»). |
| 1.10 | baja | «log₂ de las claves»: es el logaritmo de la cantidad de claves. | Corregido. |
| 1.11 | baja | Un cofactor es un determinante de 3 × 3 salvo el signo. | Corregido. |
| 1.12 | baja | Lo que se muestra es la contrarrecíproca de la parte (⇒) del lema del inverso. | Corregido. |
| 1.13 | baja | «Si y solo si» sin tilde, cuando el resto del informe escribe «sólo». | Corregido en todo el informe, salvo la cita literal de la consigna. |

### Módulos 2 y 4

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 2.1 | **alta** | 4.1: el texto decía que hay 8 claves posibles. De las 8 soluciones de K·P ≡ C sólo 4 son invertibles (det ≡ 25); las otras 4 tienen det ≡ 12 y no sirven como clave. | Corregido en el párrafo de las ocho soluciones, en la interpretación y en la referencia del 4.2. La conclusión (la clave no queda única) se mantiene. |
| 2.2 | media | 4.2: que DAT no se repita entre HLO y GIN no alcanza para la independencia módulo 2; falta descartar la suma de los dos. | Corregido. |
| 2.3 | media | 4.1: presentaba como condición necesaria para despejar K lo que vale para la fórmula K ≡ C·P⁻¹. | Corregido. |
| 2.4 | baja | «Basta con desplazarla» generalizaba de más. | Corregido. |
| 2.5 | baja | «El divisor de cero 2·13 ≡ 0»: los divisores de cero son 2 y 13. | Corregido. |
| 2.6 | baja | Módulo 2: «la Ñ ocupa el lugar 14» (es el símbolo n.º 15; lo que vale 14 es su número). | Corregido. |
| 2.7 | baja | «x·P es múltiplo de 2 y de 13»: lo son sus coordenadas. | Corregido. |
| 2.8 | baja | K′ = K + E es una congruencia módulo 26, no una igualdad. | Corregido. |
| 2.9 | baja | 4.2: «las ocho candidatas» (cuatro no son claves). | Corregido («soluciones»). |
| 2.10 | baja | Las letras A = 0, …, Z = 25 salían en cursiva matemática, como variables. | Corregido. |

### Módulo 3

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 3.1 | media | Decía que el grupo corrió numpy.linalg.inv; según el historial (conversación 3 del anexo) lo corrió Claude. | Corregido. |
| 3.2 | media | La conclusión hablaba de «los cuatro casos» (el D no se cargó en la calculadora) y de cifrar «sin advertirlo», aunque la planilla muestra «NO VÁLIDA». | Corregido. |
| 3.3 | media | «Un criptograma que nadie puede descifrar»: no se puede descifrar de manera única (cada bloque tiene dos preimágenes). | Corregido. |
| 3.4 | media | Tabla comparativa, Caso B: «27 textos» eran 27 bloques. | Corregido. |
| 3.5 | media | Caso A: que 14 y 26 sean pares no prueba que el mcd sea 2. | Corregido. |
| 3.6 | baja | Caso C: «=» donde va «≡». | Corregido. |
| 3.7 | baja | «p vuelve como 27 − p» no vale para la A (p = 0). | Corregido. |
| 3.8 | baja | El operador % no «trunca hacia cero»: lo hace el cociente. | Corregido. |
| 3.9 | baja | «Usar la matriz en el cifrado»: la inversa se usa para descifrar. | Corregido. |
| 3.10 | baja | «Para cada caso se cargaron los datos en la calculadora» (el D no). | Corregido. |
| 3.11 | baja | Faltaba una coma en «la fórmula original de E19 y H22 y H31». | Corregido. |
| 3.12 | baja | «…del determinante, K⁻¹, …» se leía como aposición. | Corregido. |
| 3.13 | baja | En el PDF quedaba «por el Teorema 9 K», con el número pegado a la K. | Corregido. |
| 3.14 | baja | «Igual cifra» es coloquial. | Corregido («Aun así»). |
| 3.15 | baja | La tabla comparativa no remitía a las capturas de evidencia que pide la consigna. | Corregido: referencias a las Figuras 1 a 5. |
| 3.16 | baja | Copia para Excel: G24 y G33 (bloque 6) siguen como matrices antiguas; un texto de 11 o 12 letras daría #N/A. | Corregido: `planilla_excel.py` extiende G24 y G33 a G24:G25 y G33:G34, como los bloques 1 a 5, y se regeneró la copia; documentado en `planillas/README.md` y en el Método del Módulo 3. Falta abrirla en Excel con un texto de 12 letras (caso `texto-12-letras` de `--casos`, debe dar SXRHVMMJKTNX). |

### Bitácora, anexo y transversal

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 4.1 | **alta** | Faltan en el anexo las conversaciones del 18/12 (`eb4c39c5`, `8e2fbb1e`, `fbb74dfa`). | Corregido: `8e2fbb1e` (experimento 2.3) es la conversación N.º 6 del anexo. `eb4c39c5` y `fbb74dfa` no se agregan porque el grupo pidió quitarlas. |
| 4.2 | **alta** | El anexo decía «exportación íntegra», pero el README de esta carpeta declara que se borraron intercambios operativos. | Corregido: el anexo dice qué se quitó y remite al README. |
| 4.3 | media | La exportación de Gemini no trae los pedidos con que se armó la planilla. | Sin cambios: ya está declarado en el anexo. |
| 4.4 | media | Hallazgo 2: el rótulo «Anillo activo:» está en C5; D5 muestra «ℤ₂₆ (A–Z)». | Corregido. |
| 4.5 | media | Hallazgo 2: análisis del grupo («Pero…») dentro de la caja de la respuesta original, y la fórmula citada es un fragmento sin aclararlo. | Corregido. |
| 4.6 | media | Hallazgo 2: ZORRO → AORROX sólo pasa con una clave invertible como K′, no con la del Caso A. | Corregido. |
| 4.7 | media | «Con la clave del Caso A no se nota» contradecía cómo se detectó el error. | Corregido. |
| 4.8 | media | No decía con qué clave se rehízo el cifrado de SEGURIDAD. | Corregido. |
| 4.9 | media | La tabla de letras se corrió con el primer prompt de Gemini, no con el segundo. | Corregido. |
| 4.10 | media | «El alfabeto es parte de la clave»: la tabla de letras es pública; la clave es K. | Corregido, con otra redacción que la propuesta. |
| 4.11 | media | Epígrafe: «Idempotencia matricial» está en la columna «Comportamiento esperado», no en el criterio de validación. | Corregido. |
| 4.12 | media | Anexo, fila 1: no mencionaba la demostración del teorema del 1.1. | Corregido. |
| 4.13 | media | Hallazgo 3: «idempotencia» escrito con «=» y «la otra hoja» ambiguo. | Corregido. |
| 4.14 | baja | Cita no literal: la planilla dice «Previo a la sesión». | Corregido. |
| 4.15 | baja | «La autoverificación no detecta el error» chocaba con el ejemplo de ZORRO. | Corregido. |
| 4.16 | baja | Oración sin verbo sobre MID, y c sin definir. | Corregido. |
| 4.17 | baja | «Criptografia» sin tilde en el título del PDF. | Corregido. |
| 4.18 | baja | Fecha de la conversación con Codex pendiente. | Pendiente: la exportación no trae fecha. |
| 4.19 | consigna | Hallazgo 1 (experimento 2.3) pendiente, fecha de mesa pendiente y grupo de 2 integrantes cuando la consigna pide 3 o 4. | Hallazgo 1: completado con la conversación `8e2fbb1e` (el modelo dedujo la Ñ del «en 7»; la corrección calcula qué daría el alfabeto A–Z: PJTJ, con cuatro preimágenes en ℤ₂₆ y LUPX al descifrar en ℤ₂₇), y la conclusión quedó también en el punto 2.3. Fecha de mesa: lunes 21/12/2026, cargada el 18/12. Grupo: falta confirmarlo con la cátedra. |

### Sesión principal

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| S.1 | media | Presentación del Módulo 4: las diapositivas 14, 15 y 30 dicen «8 claves» (la 15 ya marca cuáles son válidas). | Corregido: 14 «Ocho matrices que cifran igual»; 15 «8 matrices cifran AUTHLOGIN igual, y 4 de ellas son claves válidas»; 30 «4 claves válidas cifran igual AUTHLOGIN». |

### Comprobaciones de la sesión principal

- **4.1 (n.º 2.1):** se recorrieron con Python todas las soluciones de K·P ≡ C módulo 26. Son 8; cuatro tienen det ≡ 25 y son invertibles, y cuatro tienen det ≡ 12.
- **NumPy (n.º 3.1):** en `2026-12-17_claude_b8c845f7.md`, Claude dice «corrí la inversión decimal con NumPy» en el resumen del Caso D.
- **Celdas de la planilla (n.º 4.4 y 4.11):** se confirmaron en las capturas `hallazgo-alfabeto-26.png` y `hallazgo3-auditoria.png`.
- **Prompts de Gemini (n.º 4.9):** en `2026-12-17_gemini_modulo3.md`, la respuesta al primer prompt dice que corrió las letras O–Z a los índices 15–26.
- **Compilación:** después de las correcciones, el informe compila sin referencias rotas.

### Error de la IA que surgió de la revisión

El «8 claves» del 4.1 viene de la conversación 3 del anexo (`2026-12-17_claude_b8c845f7.md`). En la explicación del 17/12 a las 16:11, Claude abrió con «hay **8 claves distintas** que cifran `AUTHLOGIN` exactamente igual». En la misma respuesta escribió «son exactamente 8, y 4 de ellas son invertibles», pero al redactar el punto en el informe, a las 16:24, dejó «las otras siete» y «las 2³ = 8 claves posibles». Omitió una hipótesis: una clave de Hill tiene que ser invertible. A las 17:04, al armar la presentación, volvió a anotar «Solo 4 de las 8 lo son», y tampoco corrigió el informe. El error siguió ahí hasta esta revisión.

Se documentó como **Hallazgo 4** de la bitácora (18/12/2026), con una corrección general: si E tiene k filas iguales a m, det(K + E) ≡ 25 + 13k (mód 26). Las matrices con k impar tienen determinante par y no son claves.

---

## Subagente 1: Revisar Módulo 1

- **Parte revisada:** `informe/secciones/1-desarrollo/modulo1.tex`
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 16:15 a 16:24 (UTC-0300), 12 llamadas a herramientas
- **Identificador:** `a25688394832d0b4e`

**Pedido de la sesión principal**

> Sos revisor de un Trabajo Práctico Integrador de Matemática Discreta (universidad argentina, UNLa) sobre el cifrado de Hill. El informe está en LaTeX, en el repo ``. La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leela primero, con la herramienta Read).
>
> **Tu parte: `informe/secciones/1-desarrollo/modulo1.tex`** (Módulo 1: 1.1 demostración del teorema de invertibilidad modular, K invertible mód n ⟺ mcd(det K, n) = 1, con Bézout y K·adj(K) ≡ det(K)·I; 1.2 cardinalidad |GL₂(ℤ₂₆)| vs |GL₂(ℤ₂₇)| con conteo de columnas linealmente independientes y Teorema Chino del Resto, y análisis de fuerza bruta). Las macros están en `informe/preambulo.tex` y `informe/datos.tex`; miralas si hace falta entender algo.
>
> Buscá dos tipos de errores:
>
> 1. **Cálculos y matemática**: recalculá TODOS los números del texto de forma independiente (usá Python con `python3 -I -c ...` o scripts en `<scratchpad>/`): determinantes, inversos modulares, productos, conteos, potencias, tiempos de búsqueda, porcentajes, etc. Revisá también la lógica de la demostración: que las dos direcciones del "si y sólo si" estén bien probadas, que no falten hipótesis (p. ej. conmutatividad del anillo, det(AB)=det A·det B en ℤₙ), que el conteo por columnas esté bien justificado para ℤ_p, que el paso a ℤ₂₆ por TCR y a ℤ₂₇ (que NO es producto de cuerpos: 27 = 3³) sea correcto, y que las afirmaciones sobre la búsqueda exhaustiva sean coherentes con los números. Si hay código Python citado en el texto, corrélo y verificá que dé lo que dice el texto.
> 2. **Redacción**: ortografía, tildes, puntuación, concordancia de género/número, oraciones mal construidas o ambiguas, palabras repetidas o faltantes, frases que se contradicen, notación inconsistente (p. ej. "mód" vs "mod", ℤ_n vs Z_n escrito de dos formas), referencias cruzadas (\ref, \label) rotas o que apuntan a otra cosa. Español rioplatense formal. NO marques preferencias de estilo ni reescrituras opcionales: sólo errores reales o frases que un docente marcaría como incorrectas o confusas.
>
> Reglas:
> - **No edites ningún archivo del repo.** Sólo leé y reportá.
> - No toques ni revises `historial-ia/` (son exportaciones literales de chats).
> - En LaTeX, el signo "¿" se escribe `\textquestiondown` a propósito; no lo marques como error.
> - Compará también que lo que se demuestra o calcula responda a lo que pide la consigna en 1.1 y 1.2; si falta algo que la consigna pide explícitamente, reportalo como hallazgo aparte.
>
> **Formato del informe final** (es lo único que voy a ver, así que tiene que ser autosuficiente): una lista de hallazgos, del más grave al más leve. Para cada uno:
> - `archivo:línea`
> - Tipo: cálculo / lógica / redacción / referencia / consigna
> - Gravedad: alta (error matemático o dato falso) / media (confuso, impreciso) / baja (errata)
> - Texto original exacto (copiado tal cual del .tex, suficiente para ubicarlo de forma única)
> - Qué está mal y cómo lo verificaste (para cálculos, el valor correcto y el cálculo)
> - Reemplazo propuesto, exacto, en LaTeX
> Al final, una línea con los cálculos que verificaste y dieron bien (para saber qué quedó cubierto). Si no encontrás errores en alguna categoría, decilo.

**Informe final del subagente**

> Revisé `informe/secciones/1-desarrollo/modulo1.tex` completo contra la consigna. No edité nada.
>
> **Resumen.** No hay errores de gravedad alta: todos los números del texto dan bien recalculados por separado, y el programa citado reproduce exactamente su salida. Encontré 3 huecos de rigor de gravedad media en las demostraciones y 10 hallazgos de gravedad baja (redacción, concordancia y precisión). No hay referencias rotas y no falta nada de lo que pide la consigna.
>
> ---
>
> ### Hallazgos de gravedad media
>
> **1. `modulo1.tex:391-394`**
> - **Tipo:** lógica. **Gravedad:** media.
> - **Texto original:**
>   ```
>   se obtiene al reemplazar la fila $j$ de $K$ por la fila $i$; esa matriz tiene dos filas
>   iguales, así que su determinante es $0$.
>   ```
> - **Qué está mal:** se afirma $K\cdot\adj(K)=\adj(K)\cdot K=\det(K)\,I$, pero sólo se justifica $K\cdot\adj(K)$, por filas. La otra mitad, $\adj(K)\cdot K=d\,I$, se usa en la demostración del teorema (línea 451, para obtener $L\cdot K\equiv I$) y queda sin justificar. Lo verifiqué así: $(\adj(K)K)_{ij}=\sum_k C_{ki}K_{kj}$ es el desarrollo por la columna $i$ de la matriz con la columna $i$ reemplazada por la $j$. También lo comprobé numéricamente con matrices de 3×3.
> - **Reemplazo** (agregar a continuación del texto citado):
>   ```latex
>   iguales, así que su determinante es $0$. Para $\adj(K) \cdot K$ se razona igual por
>   columnas: la entrada $(i,i)$ es el desarrollo de $\det(K)$ por la columna $i$, y la entrada
>   $(i,j)$ con $i \neq j$ es el desarrollo por la columna $i$ de la matriz que se obtiene al
>   reemplazar la columna $i$ de $K$ por la columna $j$, que tiene dos columnas iguales.
>   ```
>
> **2. `modulo1.tex:396-397`**
> - **Tipo:** lógica. **Gravedad:** media.
> - **Texto original:**
>   ```
>   Esta identidad y la propiedad $\det(AB) = \det(A)\det(B)$ sólo usan sumas y productos de
>   enteros. Por eso valen en $\Z$ y, al reducir, también módulo $n$.
>   ```
> - **Qué está mal:** la conclusión no se sigue de la premisa. Que las fórmulas "sólo usen sumas y productos" explica por qué se pueden reducir módulo $n$, no por qué valen en $\Z$. Valen en $\Z$ porque las matrices enteras son matrices reales, y para esas las dos propiedades ya se conocen. La consigna pide justificar justamente $\det(AB)=\det A\det B$ en $\Zn{n}$, y esa justificación está acá.
> - **Reemplazo:**
>   ```latex
>   Esta identidad y la propiedad $\det(AB) = \det(A)\det(B)$ valen para matrices reales y, en
>   particular, para matrices de entradas enteras, donde son igualdades entre enteros. Como las
>   dos se calculan sólo con sumas y productos de entradas, al reducir módulo $n$ siguen
>   valiendo (Lema~\ref{lema:compatibilidad}).
>   ```
>
> **3. `modulo1.tex:601-603`**
> - **Tipo:** lógica (también toca la consigna). **Gravedad:** media.
> - **Texto original:**
>   ```
>   Sea $p$ primo. Dos vectores $u, v \in \Zn{p}^2$ son \emph{linealmente independientes} si
>   $u \neq 0$ y $v$ no es múltiplo de $u$, o sea, si $v \neq \lambda u$ para todo
>   $\lambda \in \Zn{p}$.
>   ```
> - **Qué está mal:** esa no es la definición usual de independencia lineal ($\alpha u+\beta v=0 \Rightarrow \alpha=\beta=0$), y el texto no dice que en $\Zn{p}$ son equivalentes. La consigna pide expresamente contar "vectores columna linealmente independientes", así que conviene partir de la definición usual. Comprobé por fuerza bruta que en $\Zn{2}$, $\Zn{3}$ y $\Zn{5}$ las dos definiciones coinciden. En $\Zn{27}$ no coinciden: con el ejemplo del Paso 3, $(1,0)$ y $(0,3)$ son "independientes" según la definición del texto, pero dependientes según la usual, porque $9\cdot(0,3)=0$.
> - **Reemplazo:**
>   ```latex
>   Sea $p$ primo. Dos vectores $u, v \in \Zn{p}^2$ son \emph{linealmente independientes} si
>   la única combinación con $\alpha u + \beta v = 0$ es $\alpha = \beta = 0$. Como en $\Zn{p}$
>   todo elemento no nulo es invertible, eso equivale a que $u \neq 0$ y $v$ no sea múltiplo de
>   $u$, o sea, a que $v \neq \lambda u$ para todo $\lambda \in \Zn{p}$: si $\beta \neq 0$, de
>   $\alpha u + \beta v = 0$ sale $v = -\beta^{-1}\alpha\, u$, y si $\beta = 0$, $\alpha u = 0$
>   con $u \neq 0$ obliga a $\alpha = 0$.
>   ```
>
> ---
>
> ### Hallazgos de gravedad baja
>
> **4. `modulo1.tex:107-108`**
> - **Tipo:** lógica. **Gravedad:** baja.
> - **Texto original:** `significa que comparten el factor $2$, es decir, que`
> - **Qué está mal:** "es decir" plantea una equivalencia que no existe. Que los dos sean pares implica $\mcd\ge 2$, pero no al revés: por ejemplo, $\mcd(3,9)=3$ con los dos impares.
> - **Reemplazo:**
>   ```latex
>   Que $a$ y $n$ sean pares significa que comparten el factor $2$; en particular,
>   $\mcd(a, n) \geq 2$.
>   ```
>
> **5. `modulo1.tex:825-826`**
> - **Tipo:** redacción (contradicción). **Gravedad:** baja.
> - **Texto original:**
>   ```
>   La cantidad de pruebas es la
>       misma, y hasta puede ser menor:
>   ```
> - **Qué está mal:** la frase dice a la vez que la cantidad "es la misma" y que "puede ser menor".
> - **Reemplazo:**
>   ```latex
>   La cantidad de pruebas no
>       aumenta, y hasta puede ser mucho menor:
>   ```
>
> **6. `modulo1.tex:497-499`**
> - **Tipo:** lógica / precisión. **Gravedad:** baja.
> - **Texto original:**
>   ```
>   vínculo se recorre al revés: el determinante convierte la igualdad matricial
>   $K L \equiv I$ en la igualdad numérica $d \cdot \det(L) \equiv 1$, que es una combinación de
>   Bézout igual a $1$.
>   ```
> - **Qué está mal:** las dos expresiones son congruencias, no igualdades. Además, una congruencia no "es" una combinación de Bézout: equivale a una, la ecuación $d\det L + n(-k)=1$ de la línea 462.
> - **Reemplazo:**
>   ```latex
>   vínculo se recorre al revés: el determinante convierte la congruencia matricial
>   $K L \equiv I$ en la congruencia numérica $d \cdot \det(L) \equiv 1$, que equivale a la
>   combinación de Bézout $d \cdot \det(L) + n \cdot (-k) = 1$.
>   ```
>
> **7. `modulo1.tex:634`**
> - **Tipo:** redacción (ambigüedad). **Gravedad:** baja.
> - **Texto original:** `Para los primos que dividen a $26$ y a $27$:`
> - **Qué está mal:** leído al pie de la letra en un texto de matemática, son los primos que dividen a los dos números a la vez, y no hay ninguno.
> - **Reemplazo:** `Para los primos que dividen a $26$ o a $27$:`
>
> **8. `modulo1.tex:707`**
> - **Tipo:** redacción (concordancia). **Gravedad:** baja.
> - **Texto original:** `no son múltiplo uno del otro,`
> - **Qué está mal:** el sujeto es plural ("$u$ y $v$"), así que corresponde el plural.
> - **Reemplazo:** `no son múltiplos uno del otro,`
>
> **9. `modulo1.tex:835`**
> - **Tipo:** redacción (concordancia). **Gravedad:** baja.
> - **Texto original:** `unas diez millones de veces más`
> - **Qué está mal:** "millón" es un sustantivo masculino y el determinante concuerda con él, no con "veces" (lo dice el DPD).
> - **Reemplazo:** `unos diez millones de veces más`
>
> **10. `modulo1.tex:765`**
> - **Tipo:** redacción (precisión). **Gravedad:** baja.
> - **Texto original:** `Tamaño en bits ($\log_2$ de las claves)`
> - **Qué está mal:** se toma el logaritmo de la cantidad de claves, no de las claves.
> - **Reemplazo:** `Tamaño en bits ($\log_2$ de la cantidad de claves)`
>
> **11. `modulo1.tex:307-308`**
> - **Tipo:** lógica / precisión. **Gravedad:** baja.
> - **Texto original:**
>   ```
>   y cada cofactor es un
>   determinante de $3 \times 3$ que se calcula con Sarrus.
>   ```
> - **Qué está mal:** según la definición de la línea 244, $C_{ij}=(-1)^{i+j}\det(A_{ij})$, es decir, un determinante de 3×3 salvo el signo.
> - **Reemplazo:**
>   ```latex
>   y cada cofactor es, salvo el
>   signo, un determinante de $3 \times 3$ que se calcula con Sarrus.
>   ```
>
> **12. `modulo1.tex:120-121`**
> - **Tipo:** lógica / precisión. **Gravedad:** baja.
> - **Texto original:**
>   ```
>   resto es siempre múltiplo de $g$, que es la parte ($\Rightarrow$) del
>   Lema~\ref{lema:inverso}.
>   ```
> - **Qué está mal:** lo que se muestra ($\mcd>1 \Rightarrow$ no invertible) es la contrarrecíproca de la parte ($\Rightarrow$), no la parte en sí.
> - **Reemplazo:**
>   ```latex
>   resto es siempre múltiplo de $g$, que es la contrarrecíproca de la parte ($\Rightarrow$) del
>   Lema~\ref{lema:inverso}.
>   ```
>
> **13. Uso de "solo/sólo": líneas 65, 88, 237 (dos veces), 428, 565, 586, 608 y 716**
> - **Tipo:** redacción (inconsistencia ortográfica). **Gravedad:** baja.
> - **Texto original:** `si y solo si`
> - **Qué está mal:** el mismo adverbio aparece sin tilde en "si y solo si" (10 veces) y con tilde en otras 15 (líneas 124, 303, 351, 396, 420, 465, 568, 700, 711, 770, 772, 826, 827 y 849). El resto del informe también escribe "sólo" (Módulo 3 y la bitácora).
> - **Reemplazo:** `si y sólo si` en esas líneas. La línea 12 conviene dejarla como está, porque reproduce la consigna literal. Lo mismo pasa fuera de mi parte, en `modulo4.tex:35` y `modulo3.tex:319`. La otra opción es sacar todas las tildes de "sólo", como recomienda la RAE.
>
> ---
>
> ### Por categoría
>
> - **Cálculo:** sin errores.
> - **Referencias:** sin errores. Los 10 `\ref` y `\eqref` apuntan a etiquetas que existen en el mismo archivo, del tipo correcto (Lema, Teorema, Tabla, Ejemplo), y no hay etiquetas duplicadas en todo `informe/`. `teo:chino` y `ej:no-invertible` están definidas pero nadie las cita; no es un error.
> - **Notación:** "mód" es consistente en todo el texto (`\pmodulo` y `\text{mód}`), no aparece ningún "mod" sin tilde fuera del código, y no hay ℤ escrito a mano en lugar de `\Zn`.
> - **Consigna:** la 1.1 está completa: la demostración vale para $m\times m$, prueba las dos direcciones, usa Bézout y la adjunta, y tiene la tabla que las vincula. La 1.2 también: conteo por columnas en ℤ_p, TCR para ℤ₂₆, explicación de por qué no se aplica a ℤ₂₇ = 3³ y del levantamiento módulo 3, y análisis de fuerza bruta. Las referencias a otros módulos (2.2, 3.1, 3.4, Caso A con SEGURIDADX → VSRUYFOJJX, las "doce letras" del Módulo 4) coinciden con lo que dicen esos archivos.
>
> ---
>
> **Cálculos verificados que dieron bien:**
> - **Aritmética modular:** 29≡2, 55≡1 y −7≡20 mód 27; la división de Euclides de 26 y 11 y Bézout 11·(−7)+26·3=1; 11⁻¹≡19 mód 26 (209=8·26+1); 28 = 26+2 = 27+1; 25² y 26² como autoinversos; 11⁻¹≡5 y 14⁻¹≡2 mód 27.
> - **Tabla de colisiones ×14 mód 26:** las 13 filas completas; los restos pares; 182 = 7·26.
> - **Unidades e inversos:** φ(26)=12, φ(27)=18 y φ(29)=28; las dos tablas de inversos, completas.
> - **Determinantes e inversas:** det(5 2;3 4)=14; el ejemplo de Sarrus da 40−39=1; el de 4×4 da C₁₁=5, C₃₁=9 y det=23; cada paso de Gauss-Jordan y A·A⁻¹=I.
> - **Matriz M:** M·adj(M)=11I; −7·adj(M) y 19·adj(M) se reducen a (3 9;14 5); M·M⁻¹ da (79 52;104 53); −77=1−78.
> - **Matriz T:** det=2 y T(13,13)=(78,52).
> - **Conteo en 1.2:** 26⁴, 27⁴ y 29⁴; |GL₂| de ℤ₂, ℤ₃ y ℤ₁₃ = 6, 48 y 26 208; la lista de las 6 matrices de ℤ₂; la correspondencia TCR 13→(1,0), 14→(0,1) y 13r+14s; 6·26 208 = 157 248; K mód 2 y K mód 13; 729, 81, 648 y 486 (además, contados por fuerza bruta); 648·486 = 48·9⁴ = 314 928.
> - **Fórmula general:** el factor por cada potencia de primo y los valores para 26, 27 y 29; |GL₂(ℤ₂₉)| = 682 080.
> - **Proporciones:** 34,4 %, 59,3 % y 96,4 %; 17,3, 18,3 y 19,4 bits; +16 % de matrices y ×2,003 de claves; 37,5 %, 59,3 % y 91,8 %; 0,375·0,918 ≈ 0,344.
> - **Fuerza bruta:** 2¹²⁸ ≈ 3,4·10³⁸; 2·729 = 1458; |GL₃(ℤ₂)| = 168 y |GL₃(ℤ₁₃)| = 9 726 417 792; producto ≈ 1,6·10¹² ≈ 2^40,6, unas 1,04·10⁷ veces más que en 2×2; al ritmo del programa, 10,8 días ("más de diez").
> - **Programa:** corrido tres veces en esta máquina (Python 3.15.3, Apple M2 Pro). Da exactamente la salida citada: 157248, 314928, `[(5, 2, 3, 4)]` y 0.18 s.
>
> Los scripts quedaron en `<scratchpad>/m1/checks.py` y `<scratchpad>/m1/prog.py`.

---

## Subagente 2: Revisar Módulos 2 y 4

- **Parte revisada:** `informe/secciones/1-desarrollo/modulo2.tex` y `modulo4.tex`
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 16:15 a 16:21 (UTC-0300), 15 llamadas a herramientas
- **Identificador:** `af847698304081534`

**Pedido de la sesión principal**

> Sos revisor de un Trabajo Práctico Integrador de Matemática Discreta (universidad argentina, UNLa) sobre el cifrado de Hill. El informe está en LaTeX, en el repo ``. La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leela primero, con la herramienta Read).
>
> **Tu parte: `informe/secciones/1-desarrollo/modulo2.tex` y `informe/secciones/1-desarrollo/modulo4.tex`.**
> - Módulo 2: alfabeto de 27 símbolos con Ñ (A=0 … N=13, Ñ=14, O=15 … Z=26), K = [[5,2],[3,4]]; 2.1 cifrar "DATO" en dos bloques columna; 2.2 K⁻¹ mód 27 por adjunta e inverso del determinante, verificar K·K⁻¹ ≡ I y descifrar; 2.3 experimento con IA (puede estar como pendiente).
> - Módulo 4: alfabeto inglés ℤ₂₆ (A=0 … Z=25), Hill 3×3, criptograma "FQBIRRHYJLVH...", encabezado conocido "AUTHLOGINDAT"; 4.1 demostrar que con "AUTHLOGIN" (bloques 1–3) la matriz P es singular mód 26 y K no queda única; 4.2 ventana deslizante con "HLOGINDAT" (bloques 2–4), P⁻¹ mód 26 y K ≡ C·P⁻¹ mód 26.
> Las macros están en `informe/preambulo.tex` y `informe/datos.tex`.
>
> Buscá dos tipos de errores:
>
> 1. **Cálculos y matemática**: recalculá TODOS los números del texto de forma independiente con Python (`python3 -I -c ...` o scripts en `<scratchpad>/`): conversión letra↔número, cada producto matricial y cada reducción modular intermedia, determinantes (enteros y reducidos), inversos modulares, adjuntas/cofactores (ojo con los signos), cada entrada de K·K⁻¹, descifrado, P y C armados con los bloques correctos (columnas vs filas), det P mód 26 y su mcd con 26, la cantidad de claves posibles que afirme el texto en 4.1 (verificala por fuerza bruta si es necesario), P⁻¹ mód 26, K final, y verificá que la K final cifre TODO el encabezado "AUTHLOGINDAT" en "FQBIRRHYJLVH". Revisá también la lógica de cada argumento (p. ej. que "no única" esté bien demostrado, que se justifique por qué un det no coprimo con 26 impide invertir, etc.).
> 2. **Redacción**: ortografía, tildes, puntuación, concordancia, oraciones mal construidas o ambiguas, palabras repetidas o faltantes, contradicciones, notación inconsistente (p. ej. "mód" vs "mod"), referencias cruzadas (\ref, \label) rotas o que apuntan a otra cosa, nombres de bloques/letras mal citados. Español rioplatense formal. NO marques preferencias de estilo ni reescrituras opcionales: sólo errores reales o frases que un docente marcaría como incorrectas o confusas.
>
> Reglas:
> - **No edites ningún archivo del repo.** Sólo leé y reportá.
> - No revises `historial-ia/` (son exportaciones literales de chats), salvo para chequear una cita puntual si el texto dice textualmente lo que respondió una IA.
> - En LaTeX, el signo "¿" se escribe `\textquestiondown` a propósito; no lo marques como error.
> - Si algo que la consigna pide explícitamente falta, reportalo como hallazgo aparte (el 2.3 puede figurar como pendiente a propósito; en ese caso sólo verificá que esté redactado de forma coherente).
>
> **Formato del informe final** (es lo único que voy a ver, así que tiene que ser autosuficiente): una lista de hallazgos, del más grave al más leve. Para cada uno:
> - `archivo:línea`
> - Tipo: cálculo / lógica / redacción / referencia / consigna
> - Gravedad: alta (error matemático o dato falso) / media (confuso, impreciso) / baja (errata)
> - Texto original exacto (copiado tal cual del .tex, suficiente para ubicarlo de forma única)
> - Qué está mal y cómo lo verificaste (para cálculos, el valor correcto y el cálculo)
> - Reemplazo propuesto, exacto, en LaTeX
> Al final, una línea con los cálculos que verificaste y dieron bien (para saber qué quedó cubierto). Si no encontrás errores en alguna categoría, decilo.

**Informe final del subagente**

> Revisé `modulo2.tex` y `modulo4.tex` contra la consigna y recalculé todos los números con Python. Las cuentas están todas bien, pero hay una afirmación falsa en 4.1: el texto dice que hay 8 claves posibles y en realidad sólo 4 de las 8 matrices son claves válidas. El resto son detalles de lógica y redacción. No edité nada del repo.
>
> ## Hallazgos (del más grave al más leve)
>
> **1. `informe/secciones/1-desarrollo/modulo4.tex:103-104`** (y el mismo dato en las líneas 131 y 339)
> - **Tipo:** cálculo / lógica. **Gravedad:** alta (dato falso).
> - **Texto original:** `Con
> esos nueve caracteres el analista no puede distinguir la clave real de las otras siete.`
> - **Qué está mal:** las 8 matrices `K + E` resuelven `K P ≡ C`, pero sólo 4 son invertibles módulo 26. Las otras 4 no sirven como clave de Hill, y el analista puede descartarlas calculando su determinante. Lo verifiqué por fuerza bruta:
>   - Recorrí todos los vectores de ℤ₂₆³ y cada fila de `K` admite exactamente 2 soluciones, así que hay 8 en total. Hasta ahí el texto está bien.
>   - Con la `K` del 4.2, `det(K+E) ≡ 25` cuando `E` tiene 0 o 2 filas iguales a `m`.
>   - `det(K+E) ≡ 12` (par, con mcd 2) cuando tiene 1 o 3 filas iguales a `m`.
>   - Por lo tanto la ambigüedad real es de 4 claves: la real y otras 3. La conclusión "no única" sigue valiendo.
> - **Reemplazo:** `No todas son claves válidas: como $E \equiv 0 \pmodulo{13}$, las ocho tienen el mismo determinante que $K$ módulo $13$, pero no la misma paridad. Las cuatro matrices $E$ con una cantidad impar de filas iguales a $m$ dan $\det(K + E)$ par (con la clave del punto 4.2, $\det(K + E) \equiv 12 \pmodulo{26}$), así que esas $K + E$ no son invertibles y el analista puede descartarlas. Las otras cuatro (con $0$ o $2$ filas iguales a $m$) tienen $\det(K + E) \equiv 25$ y son claves válidas: con esos nueve caracteres el analista no puede distinguir la clave real de las otras tres.`
>
> **2. `informe/secciones/1-desarrollo/modulo4.tex:131`** (es el mismo error que el 1)
> - **Tipo:** cálculo. **Gravedad:** alta.
> - **Texto original:** `y de ahí salen las $2^3 = 8$ claves posibles.`
> - **Reemplazo:** `y de ahí salen las $2^3 = 8$ soluciones de $K P \equiv C$, de las cuales cuatro son invertibles módulo $26$ y sirven como clave.`
>
> **3. `informe/secciones/1-desarrollo/modulo4.tex:348-351`**
> - **Tipo:** lógica. **Gravedad:** media.
> - **Texto original:** `Módulo $2$, \texttt{DAT} es $(1, 0, 1)$, un
> vector que no se repite entre \texttt{HLO}~$\equiv (1, 1, 0)$ y
> \texttt{GIN}~$\equiv (0, 0, 1)$: los tres bloques de la nueva ventana son linealmente
> independientes también módulo~$2$.`
> - **Qué está mal:** que tres vectores sean distintos no alcanza para que sean independientes módulo 2. Por ejemplo, (1,1,0), (0,0,1) y (1,1,1) son distintos pero dependientes. La conclusión es cierta (det P = −97 es impar, y det(P mód 2) = 1 lo verifiqué), pero la justificación no la prueba.
> - **Reemplazo:** `Módulo $2$, \texttt{DAT} es $(1, 0, 1)$, que no es \texttt{HLO}~$\equiv (1, 1, 0)$, ni \texttt{GIN}~$\equiv (0, 0, 1)$, ni su suma $(1, 1, 1)$: los tres bloques de la nueva ventana son linealmente independientes también módulo~$2$, como confirma que $\det(P) = -97$ sea impar.`
>
> **4. `informe/secciones/1-desarrollo/modulo4.tex:135-136`**
> - **Tipo:** lógica. **Gravedad:** media.
> - **Texto original:** `Para despejar $K$ hacen falta tres bloques conocidos cuya matriz tenga
> determinante coprimo con $26$, es decir, impar y no múltiplo de $13$.`
> - **Qué está mal:** presenta como condición necesaria algo que sólo es suficiente. El propio 4.2 (líneas 339-348) muestra que el bloque `DAT` solo ya elimina la ambigüedad del 4.1. Lo que hace falta es que los bloques conocidos generen ℤ₂₆³, no necesariamente una ventana de 3×3 invertible. Es correcto si se restringe a la fórmula.
> - **Reemplazo:** `Para despejar $K$ con la fórmula $K \equiv C \cdot P^{-1}$ hacen falta tres bloques conocidos cuya matriz tenga determinante coprimo con $26$, es decir, impar y no múltiplo de $13$.`
>
> **5. `informe/secciones/1-desarrollo/modulo4.tex:357-358`**
> - **Tipo:** lógica. **Gravedad:** baja.
> - **Texto original:** `Si una ventana no sirve, como la
> del punto 4.1, basta con desplazarla.`
> - **Qué está mal:** generaliza de más. Nada garantiza que otra ventana del mismo encabezado sea invertible; acá funcionó para este caso.
> - **Reemplazo:** `Si una ventana no sirve, como la del punto 4.1, se puede probar con otra: en este caso alcanzó con desplazarla un bloque.`
>
> **6. `informe/secciones/1-desarrollo/modulo4.tex:95`**
> - **Tipo:** redacción (precisión). **Gravedad:** baja.
> - **Texto original:** `Da cero porque $20$, $18$ y $14$ son pares: es el divisor de cero $2 \cdot 13 \equiv 0$.`
> - **Qué está mal:** "2·13 ≡ 0" no es un divisor de cero. Los divisores de cero son 2 y 13.
> - **Reemplazo:** `Da cero porque $20$, $18$ y $14$ son pares y $2 \cdot 13 = 26 \equiv 0$: $13$ es un divisor de cero de $\Zn{26}$.`
>
> **7. `informe/secciones/1-desarrollo/modulo2.tex:42`**
> - **Tipo:** redacción. **Gravedad:** baja.
> - **Texto original:** `en el que la \texttt{Ñ} ocupa el lugar $14$ y por lo tanto se trabaja módulo $27$; la`
> - **Qué está mal:** la Ñ es el símbolo n.º 15 y lo que vale 14 es su número, así que "lugar 14" es ambiguo. Además, el "por lo tanto" encadena el módulo 27 con la posición de la Ñ, cuando en realidad sale de que hay 27 símbolos.
> - **Reemplazo:** `en el que la \texttt{Ñ} corresponde al número $14$; como son $27$ símbolos, se trabaja módulo $27$; la`
>
> **8. `informe/secciones/1-desarrollo/modulo4.tex:108`**
> - **Tipo:** redacción. **Gravedad:** baja.
> - **Texto original:** `decir, $x \cdot P$ es múltiplo de $2$ y de $13$:`
> - **Qué está mal:** `x·P` es un vector; lo que es múltiplo son sus coordenadas.
> - **Reemplazo:** `decir, cada coordenada de $x \cdot P$ es múltiplo de $2$ y de $13$:`
>
> **9. `informe/secciones/1-desarrollo/modulo4.tex:122`**
> - **Tipo:** redacción (notación). **Gravedad:** baja.
> - **Texto original:** `de $K' - K$ es una de esas dos, así que $K' = K + E$ para alguna de las ocho matrices $E$.`
> - **Qué está mal:** la igualdad vale módulo 26, no como igualdad entera. En el resto del texto se usa ≡.
> - **Reemplazo:** `de $K' - K$ es una de esas dos, así que $K' \equiv K + E \pmodulo{26}$ para alguna de las ocho matrices $E$.`
>
> **10. `informe/secciones/1-desarrollo/modulo4.tex:339`** (sigue del hallazgo 1)
> - **Tipo:** redacción. **Gravedad:** baja.
> - **Texto original:** `En 4.1, las ocho candidatas eran $K + E$, con filas de $E$ iguales a $(0,0,0)$ o`
> - **Qué está mal:** 4 de las 8 no son candidatas válidas.
> - **Reemplazo:** `En 4.1, las ocho soluciones de $K P \equiv C$ eran $K + E$, con filas de $E$ iguales a $(0,0,0)$ o`
>
> **11. `informe/secciones/1-desarrollo/modulo4.tex:9`**
> - **Tipo:** redacción (notación). **Gravedad:** baja.
> - **Texto original:** `inglés de 26 letras ($\Zn{26}$, con $A=0, B=1, \dots, Z=25$) y el cifrado de Hill de`
> - **Qué está mal:** en el resto del informe las letras van en `\texttt` (por ejemplo, la línea 39). Acá salen en cursiva matemática, como si fueran variables.
> - **Reemplazo:** `inglés de 26 letras ($\Zn{26}$, con $\texttt{A}=0, \texttt{B}=1, \dots, \texttt{Z}=25$) y el cifrado de Hill de`
>
> ## Otras categorías
> - **Referencias:** no encontré errores. Las 4 etiquetas citadas (`teo:invertibilidad`, `teo:bezout`, `tab:inversos`, `sec:bitacora`) y las 6 tablas propias existen y apuntan a lo correcto; los pares 2↔14 en ℤ₂₇ y 7↔15 en ℤ₂₆ están en `tab:inversos`. No pude compilar porque no hay `pdflatex` instalado, así que esto lo revisé buscando en los archivos.
> - **Consigna:** no falta nada. Están todos los pedidos de 2.1, 2.2, 4.1 y 4.2, y los recuadros de consigna coinciden con el PDF. El 2.3 figura como `\pendiente` y está redactado de forma coherente. Lo que dice del primer intento con Codex coincide con `historial-ia/2026-12-17_codex_modulo2.md`: el prompt no nombra el alfabeto, y el modelo dijo que no estaba especificado, adoptó ℤ₂₇, obtuvo OJVM y concluyó que K es invertible.
> - **Ortografía y tildes:** no encontré errores; `mód` se usa siempre igual.
>
> ## Cálculos que verifiqué y dieron bien
> - **Módulo 2:**
>   - Tabla de 27 símbolos y conversión D=3, A=0, T=20, O=15.
>   - `KP₁ = (15, 9)` → OJ; `KP₂ = (130, 120) ≡ (22, 12)` → VM.
>   - `det K = 14`, Euclides, mcd(14, 27) = 1, Bézout `1 = 2·14 − 27`, `14⁻¹ ≡ 2`.
>   - `adj K` con sus signos y `K·adj K = 14·I`.
>   - `K⁻¹ ≡ [[8,23],[21,10]]`, `K·K⁻¹ = [[82,135],[108,109]] ≡ I`, `K⁻¹·K = [[109,108],[135,82]]`.
>   - Descifrado `(327, 405) ≡ (3, 0)` y `(452, 582) ≡ (20, 15)` → DATO.
> - **Módulo 4:**
>   - Bloques y matrices P, C de las dos ventanas, armadas por columnas.
>   - Ventana 1: los 6 términos de Sarrus, `det P = −330 ≡ 8`, mcd(8, 26) = 2, `det P ≡ 8` mód 13.
>   - `m·P = (260, 234, 182) ≡ 0`; P mód 2 y `x·P = (x₃, x₁+x₂, x₃)`.
>   - El núcleo izquierdo por fuerza bruta es exactamente {0, m}, lo que da 8 soluciones.
>   - Ventana 2: `det P = −97 ≡ 7`, Euclides, Bézout `1 = 3·26 − 11·7`, `7⁻¹ ≡ 15`.
>   - Los 9 cofactores con signo, el desarrollo de Laplace, la adjunta normalizada y `15·adj` con sus 9 reducciones.
>   - `P⁻¹` y `P·P⁻¹ ≡ I` con sus 9 reducciones.
>   - Las 9 entradas de `C·P⁻¹` (sumas, cocientes y restos) y `K = [[6,24,1],[13,16,10],[20,17,15]]`.
>   - K cifra AUTHLOGINDAT en FQBIRRHYJLVH, incluidas las sumas sin reducir de la tabla de verificación.
>   - `det K = 441 ≡ 25`, mcd = 1.
>   - `m·DAT = 39 ≡ 13`; el ejemplo YVH; sólo `E = 0` da LVH.
>
> Los scripts de verificación están en `<scratchpad>/` (`m2.py`, `m4.py`, `m4b.py`).

---

## Subagente 3: Revisar Módulo 3

- **Parte revisada:** `informe/secciones/2-casos-prueba/modulo3.tex`
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 16:15 a 16:27 (UTC-0300), 40 llamadas a herramientas
- **Identificador:** `ac7c9601f549a7729`

**Pedido de la sesión principal**

> Sos revisor de un Trabajo Práctico Integrador de Matemática Discreta (universidad argentina, UNLa) sobre el cifrado de Hill. El informe está en LaTeX, en el repo ``. La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leela primero, con la herramienta Read).
>
> **Tu parte: `informe/secciones/2-casos-prueba/modulo3.tex`** (Módulo 3: auditoría de una herramienta de Hill 2×2, que acá es una planilla de Google Sheets armada con Gemini, en cuatro casos):
> - Caso A: K = [[5,2],[3,4]] en mód 27 (válida, det 14, mcd(14,27)=1) y en mód 26 (det 14, mcd(14,26)=2, no invertible).
> - Caso B: S = [[6,9],[4,6]] en ℤ₂₇, bloques Pa = (0,0)ᵀ y Pb = (3,25)ᵀ, colisión.
> - Caso C: N = [[2,5],[3,4]] en ℤ₂₇, det entero −7, normalización de residuos negativos y N⁻¹ mód 27.
> - Caso D: inversión 3×3 con aritmética decimal (MINVERSA / numpy.linalg.inv) vs adjunta entera.
> Alfabeto de 27 símbolos: A=0 … N=13, Ñ=14, O=15 … Z=26 (y si el texto usa ℤ₂₆, el inglés A=0 … Z=25). Las macros están en `informe/preambulo.tex`; las figuras en `informe/figuras/` (podés mirar los PNG con Read para comprobar que lo que dice el texto coincide con lo que muestra cada captura). La planilla original está en `planillas/Hill_2x2_calculadora_y_auditoria.xlsx` y la corregida para Excel en `planillas/Hill_2x2_calculadora_y_auditoria_excel.xlsx` (si tenés openpyxl podés leerla con `python3 -I`; si no, no hace falta).
>
> Buscá dos tipos de errores:
>
> 1. **Cálculos y matemática**: recalculá TODOS los números del texto de forma independiente con Python (`python3 -I -c ...` o scripts en `<scratchpad>/`): determinantes, mcd, inversos modulares, adjuntas, productos matriz·vector, cifrados y descifrados de los textos de ejemplo letra por letra, colisiones del Caso B (y el núcleo de S mód 27 si se menciona: cuántos vectores tiene, cuáles son), N⁻¹ mód 27 y la verificación N·N⁻¹ ≡ I, la matriz 3×3 del Caso D, su inversa decimal (con numpy si está, o fracciones), su det, la adjunta entera, K⁻¹ mód 27, y cualquier error de redondeo que el texto cuantifique. Revisá también la lógica de cada justificación algebraica (por qué colisiona, por qué no hay función de descifrado, por qué el redondeo rompe la congruencia) y que las tablas comparativas sean coherentes con el texto y con las capturas.
> 2. **Redacción**: ortografía, tildes, puntuación, concordancia, oraciones mal construidas o ambiguas, palabras repetidas o faltantes, contradicciones entre párrafos o entre texto y tabla, notación inconsistente (p. ej. "mód" vs "mod"), referencias cruzadas (\ref, \label, nombres de figuras) rotas o que apuntan a otra cosa. Español rioplatense formal. NO marques preferencias de estilo ni reescrituras opcionales: sólo errores reales o frases que un docente marcaría como incorrectas o confusas.
>
> Reglas:
> - **No edites ningún archivo del repo.** Sólo leé y reportá.
> - No revises `historial-ia/` (son exportaciones literales de chats), salvo para chequear una cita puntual de lo que respondió la IA.
> - En LaTeX, el signo "¿" se escribe `\textquestiondown` a propósito; no lo marques como error.
> - Si algo que la consigna pide explícitamente para el Módulo 3 (tabla comparativa con entradas, resultados de la herramienta, capturas, justificación algebraica de cada caso) falta, reportalo como hallazgo aparte.
>
> **Formato del informe final** (es lo único que voy a ver, así que tiene que ser autosuficiente): una lista de hallazgos, del más grave al más leve. Para cada uno:
> - `archivo:línea`
> - Tipo: cálculo / lógica / redacción / referencia / consigna
> - Gravedad: alta (error matemático o dato falso) / media (confuso, impreciso) / baja (errata)
> - Texto original exacto (copiado tal cual del .tex, suficiente para ubicarlo de forma única)
> - Qué está mal y cómo lo verificaste (para cálculos, el valor correcto y el cálculo)
> - Reemplazo propuesto, exacto, en LaTeX
> Al final, una línea con los cálculos que verificaste y dieron bien (para saber qué quedó cubierto). Si no encontrás errores en alguna categoría, decilo.

**Informe final del subagente**

> No encontré errores de cálculo en `modulo3.tex`: todos los números del texto, de las tablas y de las capturas salen bien. Lo que encontré son problemas de lógica, de atribución y de redacción, y una falla en la copia para Excel que no afecta al texto. Hallazgos, del más grave al más leve:
>
> ---
>
> **1. `modulo3.tex:421-423`**
> - Tipo: consigna / lógica (atribución). Gravedad: media
> - Original:
>   ```
>   Por eso el grupo
>   ejecutó la inversión con \texttt{numpy.linalg.inv}, la otra función que nombra la consigna.
>   ```
> - Qué está mal: según `historial-ia/2026-12-17_claude_b8c845f7.md` (línea 418), quien corrió NumPy fue Claude ("corrí la inversión decimal con NumPy"), sin que se lo pidieran explícitamente. La trazabilidad es condición de aprobación y la consigna 3.4 dice "Pedirle a la IA que invierta…". Atribuírselo al grupo es inexacto y además oculta que la consigna sí se cumplió.
> - Reemplazo:
>   ```
>   Por eso la inversión con \texttt{numpy.linalg.inv}, la otra función que nombra la
>   consigna, la ejecutó Claude (conversación N.\textsuperscript{o}~3 del Anexo), y el grupo
>   verificó la salida con el cálculo exacto que sigue.
>   ```
>
> **2. `modulo3.tex:533-537`** (Conclusión)
> - Tipo: lógica (contradicción). Gravedad: media
> - Original:
>   ```
>   sin errores de fórmula y normaliza los residuos negativos, y en los cuatro casos el
>   comportamiento coincide con lo que predice la teoría. Tiene dos debilidades: cifra con
>   claves no invertibles sin advertirlo, y en $\Zn{26}$ usa un alfabeto equivocado
>   (Hallazgo~2).
>   ```
> - Qué está mal:
>   - (a) El Caso D no se cargó en la calculadora (es de 3×3; el propio texto lo dice en la línea 421).
>   - (b) En el Caso A con m = 26 el criptograma de la planilla (`YUTXCIOJLB`) no es el que da la teoría (`USSUXFPJJX`), y la oración siguiente lo admite.
>   - (c) "sin advertirlo" contradice las líneas 195-202: la planilla sí muestra "NO VÁLIDA (No invertible)" en el diagnóstico. Lo que falta es una advertencia junto al cifrado.
> - Reemplazo:
>   ```
>   sin errores de fórmula y normaliza los residuos negativos: en los Casos A, B y C (el D no
>   entra en una herramienta de $2 \times 2$) el diagnóstico de la clave coincide con lo que
>   predice la teoría. Tiene dos debilidades: con claves no invertibles sigue cifrando, sin
>   ninguna advertencia junto al cifrado, y en $\Zn{26}$ usa un alfabeto equivocado
>   (Hallazgo~2), así que su criptograma del Caso A con $m = 26$ no es el correcto.
>   ```
>
> **3. `modulo3.tex:201`**
> - Tipo: lógica. Gravedad: media
> - Original: `devuelve \texttt{YUTXCIOJLB}, un criptograma que nadie puede descifrar, sin ninguna`
> - Qué está mal: es una exageración. Lo verifiqué: el núcleo de K mód 26 es {(0,0), (0,13)}, así que cada bloque tiene exactamente 2 preimágenes (la imagen tiene 338 = 676/2 bloques). El texto se puede descifrar, pero no de forma única: hay 2⁵ = 32 candidatos y entre ellos está `SEGURIDADX`. Las líneas 247-248 ya lo dicen bien.
> - Reemplazo: `devuelve \texttt{YUTXCIOJLB}, un criptograma que no se puede descifrar de manera única (cada bloque cifrado proviene de dos bloques de texto, como se ve más abajo), sin ninguna`
>
> **4. `modulo3.tex:129-130`** (Tabla comparativa, fila B)
> - Tipo: lógica / precisión. Gravedad: media
> - Original:
>   ```
>   & El núcleo de $S$ tiene $27$ vectores: cada cifrado proviene de $27$ textos
>           distintos \\
>   ```
> - Qué está mal: son 27 **bloques**, no 27 textos. Un texto de k bloques tiene 27ᵏ preimágenes. El cuerpo (línea 320) lo dice bien. Verifiqué que el núcleo tiene 27 vectores, que la imagen tiene 27 bloques y que cada fibra tiene 27 elementos.
> - Reemplazo:
>   ```
>   & El núcleo de $S$ tiene $27$ vectores: cada bloque cifrado proviene de $27$ bloques
>           de texto distintos \\
>   ```
>
> **5. `modulo3.tex:222`**
> - Tipo: lógica. Gravedad: media
> - Original: `\item $26 = 2 \cdot 13$ y $14$ son pares, así que $\mcd(14, 26) = 2$.`
> - Qué está mal: que los dos sean pares sólo prueba que 2 divide al mcd, no que el mcd valga 2. Falta decir que no comparten otro factor (7 ∤ 26 y 13 ∤ 14). Es justo la justificación por mcd que pide la consigna 3.1.
> - Reemplazo: `\item $26 = 2 \cdot 13$ y $14 = 2 \cdot 7$ sólo comparten el factor primo $2$, así que $\mcd(14, 26) = 2$.`
>
> **6. `modulo3.tex:396` y `:399`**
> - Tipo: redacción (notación). Gravedad: baja
> - Original: `\begin{psmallmatrix}16&7\\15&8\end{psmallmatrix} = -N^{-1} \pmodulo{27}$` y `\begin{psmallmatrix}26&0\\0&26\end{psmallmatrix} = -I$`
> - Qué está mal: son congruencias, no igualdades. El resto del documento usa ≡. Los valores están bien: 4·adj(N) ≡ [[16,7],[15,8]] ≡ −N⁻¹, y N·[[16,7],[15,8]] = [[107,54],[108,53]] ≡ [[26,0],[0,26]].
> - Reemplazo: `... \equiv -N^{-1} \pmodulo{27}$` y `... \equiv -I \pmodulo{27}$`
>
> **7. `modulo3.tex:400`**
> - Tipo: cálculo (precisión). Gravedad: baja
> - Original: `valor $p$ vuelve como $27 - p$: la \texttt{S} ($19$) vuelve como \texttt{I} ($8$).`
> - Qué está mal: para p = 0 (la `A`, que aparece en `SEGURIDADX`), 27 − 0 = 27 no es una letra. La letra vuelve como −p mód 27 = 0. Descifrando con −N⁻¹ obtuve `IWUGJSXAXD`: la `A` se queda como `A`.
> - Reemplazo: `valor $p$ vuelve como $-p \bmod 27$ (o sea, $27 - p$, salvo la \texttt{A}, que no cambia): la \texttt{S} ($19$) vuelve como \texttt{I} ($8$).`
>
> **8. `modulo3.tex:390`**
> - Tipo: redacción (precisión técnica). Gravedad: baja
> - Original: `\item El operador \texttt{\%} de C, Java o JavaScript trunca hacia cero: \texttt{-7 \% 27}`
> - Qué está mal: el que trunca hacia cero es el cociente. `%` devuelve un resto con el signo del dividendo.
> - Reemplazo: `\item El operador \texttt{\%} de C, Java o JavaScript da el resto de la división truncada hacia cero, con el signo del dividendo: \texttt{-7 \% 27}`
>
> **9. `modulo3.tex:489-490`**
> - Tipo: redacción. Gravedad: baja
> - Original: `la matriz en el cifrado hay que redondearla`
> - Qué está mal: la matriz de la que se habla es la inversa, que se usa para descifrar.
> - Reemplazo: `la matriz en el descifrado hay que redondearla`
>
> **10. `modulo3.tex:69`**
> - Tipo: lógica (contradicción menor). Gravedad: baja
> - Original: `Para cada caso se cargaron los datos en la calculadora y se registró lo que muestra.`
> - Qué está mal: el Caso D no se cargó en la calculadora.
> - Reemplazo: `Para los Casos A, B y C se cargaron los datos en la calculadora y se registró lo que muestra (el Caso D es de $3 \times 3$ y se resolvió aparte).`
>
> **11. `modulo3.tex:82-83`**
> - Tipo: redacción (puntuación). Gravedad: baja
> - Original:
>   ```
>   se restauró la fórmula original de E19 y H22 y H31
>   se marcaron como matrices dinámicas
>   ```
> - Qué está mal: se lee como "la fórmula original de E19 y H22". Falta una coma.
> - Reemplazo: `se restauró la fórmula original de E19, y H22 y H31 se marcaron como matrices dinámicas`
>
> **12. `modulo3.tex:75-76`**
> - Tipo: redacción (ambigüedad). Gravedad: baja
> - Original:
>   ```
>   y el inverso del
>       determinante, $K^{-1}$, el cifrado y el descifrado dan \texttt{\#NAME?};
>   ```
> - Qué está mal: ", $K^{-1}$," se lee como una aposición de "el inverso del determinante".
> - Reemplazo: `y el inverso del determinante, la inversa $K^{-1}$, el cifrado y el descifrado dan \texttt{\#NAME?};`
>
> **13. `modulo3.tex:224`**
> - Tipo: redacción (puntuación). Gravedad: baja
> - Original: `inverso módulo $26$, y por el Teorema~\ref{teo:invertibilidad} $K$ no es invertible`
> - Qué está mal: en el PDF queda "por el Teorema 9 K no es invertible", con el número pegado a la K.
> - Reemplazo: `inverso módulo $26$, y, por el Teorema~\ref{teo:invertibilidad}, $K$ no es invertible`
>
> **14. `modulo3.tex:118-119`** (tabla, fila A con m = 26)
> - Tipo: redacción (registro). Gravedad: baja
> - Original:
>   ```
>   Igual
>           cifra:
>   ```
> - Qué está mal: "igual" con el sentido de "de todos modos" es coloquial para un informe formal.
> - Reemplazo: `Aun así, cifra:`
>
> **15. `modulo3.tex:110-145`** (Tabla comparativa)
> - Tipo: consigna. Gravedad: baja
> - Qué falta: la consigna pide que la tabla tenga las entradas, los resultados de la herramienta, **las capturas de evidencia** y la justificación. La tabla no remite a ninguna captura, y el Caso D no tiene captura (sólo la salida transcrita, que alcanza si se la nombra).
> - Reemplazo propuesto: agregar las referencias en la columna "Resultado de la herramienta":
>   - Fila A, m = 27: `... descifra \texttt{SEGURIDADX} (Figura~\ref{fig:caso-a-27})`
>   - Fila A, m = 26: `... \texttt{DADN} da \texttt{OJOJ} (Figuras~\ref{fig:caso-a-26} y~\ref{fig:caso-a-colision})`
>   - Fila B: `... \texttt{AAAA}: colisión (Figura~\ref{fig:caso-b})`
>   - Fila C: `... descifra \texttt{SEGURIDADX} (Figura~\ref{fig:caso-c})`
>   - Fila D: `... redondeadas, $M X \not\equiv I$ (salida de NumPy en el punto~3.4)`
>
> **16. Fuera del .tex, en la copia para Excel** (`planillas/Hill_2x2_calculadora_y_auditoria_excel.xlsx`, generada por `herramientas/planilla_excel.py`)
> - Tipo: lógica (herramienta). Gravedad: baja. No lo pude probar en Excel.
> - Qué pasa: las celdas G24 y G33 (bloque 6) son matrices antiguas de una sola celda (`ref="G24"`, `ref="G33"`), porque al exportar ese bloque estaba vacío. El script sólo convierte H22 y H31 (`DINAMICAS = ("H22", "H31")`).
> - Efecto esperado: G25 y G34 nunca se llenan, así que en Excel un texto de 11 o 12 letras daría `#N/A` en H22. El .tex promete "hasta 12 letras (seis bloques)" (línea 25). Ninguna captura usa el bloque 6, pero conviene corregirlo (por ejemplo, con `ref="G24:G25"` y `ref="G33:G34"`) por si el tribunal carga una palabra más larga en la defensa.
>
> ---
>
> **Sin errores en estas categorías:**
> - **Cálculo:** ningún número del texto está mal.
> - **Referencias:** compilé desde el PDF publicado en la release `borrador`. Las referencias de la Tabla 9 a la 11, de la Figura 1 a la 5 y al Teorema 9 resuelven bien, igual que "punto 1.1", "punto 2.2", "conversación N.º 4" y Hallazgos 2 y 3, que dejar fijos a mano es correcto porque las subsecciones no se numeran.
> - **"mód" y "mod":** `\bmod` sale como "mód" con babel spanish, lo confirmé en el PDF, así que no hay inconsistencia.
> - **Ortografía y tildes:** no encontré errores. "si y solo si" se escribe igual en todo el documento.
>
> **Cálculos verificados que dieron bien:**
> - **Caso A:**
>   - det(K) = 14, mcd(14,27) = 1, mcd(14,26) = 2, 2·14 − 27 = 1.
>   - K⁻¹ = [[8,23],[21,10]] y K·K⁻¹ ≡ I.
>   - Los cinco bloques de la Tabla 11, el cifrado `VSRUYFOJJX` y el descifrado `SEGURIDADX`.
>   - Con m = 26: `YUTXCIOJLB` (tabla de 27 letras) y `USSUXFPJJX` (A–Z); `DADN` da `OJOJ` y `PJPJ`; K(0,13) = (26,52); K(3,13) = (41,61) ≡ (15,9).
>   - Núcleo de K mód 26 = {(0,0),(0,13)}, y (13,0) y (13,13) dan (13,13).
> - **Caso B:**
>   - det(S) = 0, S·P_b = (243,162) = 27·(9,6), y la planilla cifra `AADY` como `AAAA`.
>   - El núcleo es {(12y, y)}, con 27 vectores, (3,25) adentro y 2⁻¹ = 14; −42 ≡ 12 y 300 ≡ 3.
>   - La imagen tiene 27 bloques y cada fibra tiene 27 elementos; adj(S)·S = 0.
> - **Caso C:**
>   - −7 ≡ 20, ⌊−7/27⌋ = −1, los pasos de Euclides y Bézout (3·27 − 4·20 = 1) y 20⁻¹ = 23.
>   - adj(N) mód 27, 23·adj = [[92,506],[552,46]] ≡ [[11,20],[12,19]], y N·N⁻¹ = [[82,135],[81,136]] ≡ I.
>   - El cifrado `ESJUVFGJRX` y el descifrado `SEGURIDADX`, y MOD(−115,27) = 20.
>   - 7⁻¹ = 4, 4·adj(N) ≡ −N⁻¹ y N·(−N⁻¹) ≡ −I; S (19) vuelve como I (8).
> - **Caso D:**
>   - det(M) = 7, adj(M), 4·adj ≡ [[16,23,4],[23,8,19],[4,19,9]], M·M⁻¹ = [[55,54,27],[135,82,108],[27,27,28]] ≡ I₃, y coincide con la hoja Informe.
>   - Corrí el programa del informe (Python 3.15.3 con NumPy 2.5.5) y la salida es idéntica carácter por carácter: det = 7.000000000000001, la inversa decimal, la X redondeada con det X = 0, M·X mód 27, la identidad "falsa", C = (15,18,10) y (7.4286, 0.1429, 9.8571).
>   - M·P = (42,45,10) con j = (1,1,0), adj·j = (3,1,−1), y M⁻¹·C = (694,679,492) ≡ (19,4,6).
>   - det(K) = 13.999999999999996 y det(S) = 1.9984·10⁻¹⁵ en NumPy.
> - **Planilla y capturas:** las fórmulas de la Tabla 9, la lista desplegable de B5, el alfabeto con Ñ = 14 y X = 24, la cita textual de la hoja Informe (sección 7) y las cinco capturas coinciden con lo que dice el texto.

---

## Subagente 4: Revisar bitácora y anexo

- **Parte revisada:** `informe/secciones/3-bitacora.tex`, `4-anexo.tex`, carátula, datos, preámbulo y referencias cruzadas de todo `informe/`
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 16:16 a 16:25 (UTC-0300), 34 llamadas a herramientas
- **Identificador:** `a6928cc111863b492`

**Pedido de la sesión principal**

> Sos revisor de un Trabajo Práctico Integrador de Matemática Discreta (universidad argentina, UNLa) sobre el cifrado de Hill. El informe está en LaTeX, en el repo ``. La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leela primero, con la herramienta Read).
>
> **Tu parte:**
> - `informe/secciones/3-bitacora.tex` (Bitácora de Auditoría Crítica de IA: hallazgos de errores de la IA, con la respuesta original del modelo y la corrección fundamentada).
> - `informe/secciones/4-anexo.tex` (Anexo de trazabilidad: tabla de conversaciones con IA y enlaces).
> - `informe/secciones/0-caratula.tex`, `informe/datos.tex`, `informe/main.tex` y `informe/preambulo.tex` (carátula, datos del grupo, estructura, macros).
> - Además, una revisión **transversal** de referencias cruzadas en todo `informe/`: que cada `\ref{...}`/`\eqref`/`\autoref` tenga su `\label`, que no haya labels duplicados, que cada figura usada (`\includegraphics`, o la macro `\captura` del preámbulo) exista en `informe/figuras/`, y que lo que la bitácora/anexo dice de otras secciones (números de punto, casos, resultados, matrices, valores) coincida con lo que realmente dicen `informe/secciones/1-desarrollo/*.tex` y `informe/secciones/2-casos-prueba/modulo3.tex`.
>
> Contexto útil: el grupo es Alejo Falcone y Sofia Castro. Las conversaciones con IA están exportadas en `historial-ia/` (Claude, Codex de OpenAI usado por Sofia, Gemini en Google Sheets usado por Sofia). El experimento 2.3 / Hallazgo 1 puede figurar como pendiente a propósito. Los hallazgos 2 y 3 salen de errores de la planilla de Gemini (`planillas/`): con m=26 la planilla sigue convirtiendo letras con la tabla de 27 símbolos; la tabla resumen tiene valores de un borrador viejo con el alfabeto A–Z más "_" sin Ñ.
>
> Buscá:
> 1. **Exactitud**: cuando la bitácora cita "la respuesta original del modelo", verificá contra el archivo de `historial-ia/` correspondiente que la cita sea fiel (no la inventes ni la parafrasees). Verificá cada cálculo o valor que aparezca en la bitácora con Python (`python3 -I -c ...` o scripts en `<scratchpad>/`): p. ej. lo que daría un cifrado con el alfabeto equivocado, conversiones de letras, determinantes, inversos. En el anexo, verificá que cada fila (fecha, herramienta, tema, nombre de archivo) coincida con un archivo que exista en `historial-ia/` y con su contenido, que los enlaces apunten a nombres de archivo reales, y que no haya archivos de `historial-ia/*.md` (salvo README) que falten en la tabla.
> 2. **Redacción**: ortografía, tildes, puntuación, concordancia, oraciones mal construidas o ambiguas, palabras repetidas o faltantes, contradicciones, notación inconsistente con el resto del informe (p. ej. "mód" vs "mod"). Español rioplatense formal. NO marques preferencias de estilo ni reescrituras opcionales: sólo errores reales o frases que un docente marcaría como incorrectas o confusas.
> 3. **Consigna**: que la bitácora tenga al menos 2 hallazgos con respuesta original + corrección fundamentada en la teoría, y que el anexo cumpla con "exportación íntegra o enlaces verificables". Si algo falta, reportalo.
>
> Reglas:
> - **No edites ningún archivo del repo.** Sólo leé y reportá.
> - Los archivos de `historial-ia/` son exportaciones literales: no reportes errores de redacción DENTRO de ellos; sólo usalos como fuente para verificar.
> - En LaTeX, el signo "¿" se escribe `\textquestiondown` a propósito; no lo marques como error.
>
> **Formato del informe final** (es lo único que voy a ver, así que tiene que ser autosuficiente): una lista de hallazgos, del más grave al más leve. Para cada uno:
> - `archivo:línea`
> - Tipo: cálculo / cita / referencia / redacción / consigna
> - Gravedad: alta (dato falso, cita inexacta, referencia rota) / media (confuso, impreciso, inconsistente) / baja (errata)
> - Texto original exacto (copiado tal cual del .tex, suficiente para ubicarlo de forma única)
> - Qué está mal y cómo lo verificaste
> - Reemplazo propuesto, exacto, en LaTeX
> Al final, una línea con lo que verificaste y dio bien (para saber qué quedó cubierto). Si no encontrás errores en alguna categoría, decilo.

**Informe final del subagente**

> Revisé las seis piezas a mi cargo y la parte transversal. Todos los cálculos de la bitácora y todas las citas textuales de Gemini salen bien. Los problemas están en el anexo (tres conversaciones que no figuran y una afirmación de "exportación íntegra" que choca con el README) y en varias frases imprecisas de la bitácora. No edité ningún archivo y no pude compilar, porque no hay TeX instalado.
>
> Cómo verifiqué:
> - **Planilla:** leí `planillas/Hill_2x2_calculadora_y_auditoria.xlsx` celda por celda (fórmulas, valores guardados y celdas combinadas).
> - **Cifrado:** reproduje en Python la calculadora con la tabla de 27 y con A–Z, y también el borrador con "_".
> - **Citas:** las comparé con `historial-ia/2026-12-17_gemini_modulo3.md`.
> - **Capturas:** miré las cinco de la bitácora.
> - **Repositorio:** comprobé con `gh` que es público y con `git` qué archivos están en `origin/main`.
>
> ## Hallazgos, del más grave al más leve
>
> ### 1. `informe/secciones/4-anexo.tex:48` (fin de la tabla)
> **Tipo:** consigna. **Gravedad:** alta.
>
> **Original:**
> ```latex
> \href{https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica/blob/main/historial-ia/2026-12-17_gemini_modulo3.md}{\texttt{2026-12-17\_gemini\_modulo3.md}} \\
>     \bottomrule
> ```
>
> **Problema:** en `historial-ia/` hay tres archivos que no figuran en la tabla.
> - `2026-12-18_claude_eb4c39c5.md`: Claude Opus 5.5, 18/12 a las 16:09. Pide el 2.1 sólo con la imagen de la consigna y da `OJVM`.
> - `2026-12-18_claude_8e2fbb1e.md`: Claude Opus 5.5, 18/12 a las 16:13. Pide el 2.1 con el texto pegado, sin tabla ni clave. El modelo elige su propia clave y da `GDEZ`; después recibe K y da `OJVM`.
> - `2026-12-18_claude_fbb74dfa.md`: tiene sólo el encabezado, sin ningún intercambio. Si sigue vacío, conviene borrarlo; si se llena, necesita su propia fila.
>
> Los tres están sin commitear (`??` en git), así que sus enlaces a `blob/main` darían 404. Además, `d35f94f2`, `b8c845f7` y `README.md` tienen cambios locales sin subir: hasta el push, los enlaces muestran la versión vieja.
>
> **Reemplazo** (insertar antes de `\bottomrule`):
> ```latex
> \href{https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica/blob/main/historial-ia/2026-12-17_gemini_modulo3.md}{\texttt{2026-12-17\_gemini\_modulo3.md}} \\
>     5 & Claude Opus 5.5 & 18/12/2026 & Módulo 2, punto 2.3: cifrado de \texttt{DATO} pedido sólo con
>       la imagen de la consigna del 2.1, sin el repositorio &
>       \href{https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica/blob/main/historial-ia/2026-12-18_claude_eb4c39c5.md}{\texttt{2026-12-18\_claude\_eb4c39c5.md}} \\
>     6 & Claude Opus 5.5 & 18/12/2026 & Módulo 2, punto 2.3: cifrado de \texttt{DATO} pedido con el
>       texto del 2.1, sin la tabla ni la clave; la clave se dio después &
>       \href{https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica/blob/main/historial-ia/2026-12-18_claude_8e2fbb1e.md}{\texttt{2026-12-18\_claude\_8e2fbb1e.md}} \\
>     \bottomrule
> ```
>
> ### 2. `informe/secciones/4-anexo.tex:10-11` (y `3-bitacora.tex:11`)
> **Tipo:** consigna / exactitud. **Gravedad:** alta.
>
> **Original:**
> ```latex
> Se incluye la exportación íntegra de todas las conversaciones mantenidas con modelos de IA
> durante la preparación del trabajo (prompts iniciales, repreguntas y correcciones).
> ```
>
> **Problema:** la frase es falsa frente a lo que dice el propio repositorio.
> - `historial-ia/README.md` (cambio local) dice que se borraron a mano los intercambios operativos y que no se incluyen las conversaciones de configuración del repositorio.
> - El diff muestra que se borraron, por ejemplo, el pedido de push del 13/12 a las 18:09 y el del logo de la UNLa a las 18:16.
> - La exportación de Gemini no tiene los pedidos con que se armó la planilla.
> - Tampoco "se incluye" nada en el PDF: hay enlaces, no `\includepdf`.
>
> La consigna exige "todas las conversaciones… incluyendo prompts iniciales". Lo más seguro es no borrar intercambios; si se mantiene el recorte, hay que declararlo.
>
> **Reemplazo:**
> ```latex
> La Tabla~\ref{tab:conversaciones-ia} enlaza todas las conversaciones mantenidas con modelos de
> IA durante la preparación del trabajo (prompts iniciales, repreguntas y correcciones). Del
> registro de Claude se quitaron sólo los intercambios operativos que no tratan la consigna
> (subir cambios a GitHub, diseño de la carátula, preparación de capturas, entre otros) y las
> sesiones previas de configuración del repositorio; el detalle está en el \texttt{README} de la
> carpeta. La exportación de Gemini no incluye los pedidos con que se armó la planilla.
> ```
>
> En `3-bitacora.tex:11`, `Las conversaciones completas se encuentran en el Anexo` pasa a ser `Las conversaciones se encuentran en el Anexo`.
>
> ### 3. `informe/secciones/4-anexo.tex:46-47`
> **Tipo:** consigna. **Gravedad:** media.
>
> **Original:**
> ```latex
> La exportación empieza con la planilla ya armada: los
>       pedidos con que se armó no están
> ```
>
> **Problema:** falta la conversación con Gemini que armó la calculadora y las hojas *Auditoría Matemática*, *Alfabeto y Referencia* e *Informe*. Los hallazgos 2 y 3 salen justamente de esa planilla. Está declarado, pero no cumple la "trazabilidad completa". Si no se puede recuperar, no hay reemplazo en LaTeX: alcanza con dejarlo declarado (ver el punto 2).
>
> ### 4. `informe/secciones/3-bitacora.tex:56-57`
> **Tipo:** cita. **Gravedad:** media.
>
> **Original:**
> ```latex
> Con $m = 26$, la celda D5 muestra
> ``Anillo activo: $\Zn{26}$ (A--Z)''.
> ```
>
> **Problema:** "Anillo activo:" está en C5. D5 tiene la fórmula `IF(B5=27, "ℤ₂₇ (A–Z + Ñ)", "ℤ₂₆ (A–Z)")`, y la captura `hallazgo-alfabeto-26.png` lo confirma.
>
> **Reemplazo:**
> ```latex
> Con $m = 26$, la celda D5, junto al rótulo ``Anillo activo:'' de C5, muestra
> ``$\Zn{26}$ (A--Z)''.
> ```
>
> ### 5. `informe/secciones/3-bitacora.tex:57-58`
> **Tipo:** cita. **Gravedad:** media.
>
> **Original:**
> ```latex
> Pero la fórmula que convierte cada letra en número
> (celdas B22:G23 y B31:G32) es la misma para los dos módulos:
> ```
>
> **Problema:** dentro de la caja "Respuesta original de la IA" aparece análisis del grupo ("Pero…"). Además, la fórmula citada es sólo un fragmento de la de B22 (le faltan `IF(LEN(B21)<2,…)` e `IFERROR`), sin aclararlo.
>
> **Reemplazo:**
> ```latex
> Fórmula que escribió para convertir cada letra en número, la misma en las celdas
> B22:G23 y B31:G32 para los dos módulos (fragmento de B22):
> ```
>
> ### 6. `informe/secciones/3-bitacora.tex:82-83`
> **Tipo:** exactitud. **Gravedad:** media.
>
> **Original:**
> ```latex
> \item \texttt{Z} vale $26 \equiv 0$, como la \texttt{A}: el texto \texttt{ZORRO} se
>     descifra como \texttt{AORROX}, y la planilla avisa ``NO COINCIDE'';
> ```
>
> **Problema:** con la clave del Caso A, que es el contexto en ese punto del texto, H31 muestra "N/A (Clave no invertible)" y H33 muestra "NO APLICABLE". `AORROX` y "NO COINCIDE" sólo aparecen con una clave invertible, como K′, que recién se presenta en la línea 91. Lo reproduje: con K′, `ZORROX` se cifra como `SWEVNT` y se descifra como `AORROX`.
>
> **Reemplazo:**
> ```latex
> \item \texttt{Z} vale $26 \equiv 0$, como la \texttt{A}: con una clave invertible en
>     $\Zn{26}$, como la $K'$ de más abajo, el texto \texttt{ZORRO} se
>     descifra como \texttt{AORROX}, y la planilla avisa ``NO COINCIDE'';
> ```
>
> ### 7. `informe/secciones/3-bitacora.tex:90-91`
> **Tipo:** redacción (contradicción). **Gravedad:** media.
>
> **Original:**
> ```latex
> Con la clave del Caso A no se nota, porque esa clave no es invertible y el descifrado queda
> bloqueado.
> ```
>
> **Problema:** contradice "Cómo lo detectamos" (líneas 105-109): el error se detectó justamente con el Caso A y m = 26. Lo que falta es un aviso de la planilla, no que el error se vea.
>
> **Reemplazo:**
> ```latex
> Con la clave del Caso A la planilla no da ningún aviso, porque esa clave no es invertible y el
> descifrado queda bloqueado: el error sólo aparece al rehacer el cifrado a mano.
> ```
>
> ### 8. `informe/secciones/3-bitacora.tex:108-109`
> **Tipo:** redacción (ambigüedad). **Gravedad:** media.
>
> **Original:**
> ```latex
> Después se rehízo \texttt{SEGURIDAD} con el
> alfabeto correcto, que da \texttt{USSUXFPJJX} en lugar de \texttt{YUTXCIOJLB}.
> ```
>
> **Problema:** no dice con qué clave. Justo antes, `SEGURIDAD` aparece con K′ y otros resultados (`QGDNAXJGDV` y `OEAIXWJGAR`). Verifiqué que `USSUXFPJJX` y `YUTXCIOJLB` corresponden a K = (5 2; 3 4) módulo 26.
>
> **Reemplazo:**
> ```latex
> Después se rehízo el cifrado de \texttt{SEGURIDAD} con la clave $K$ del Caso A y el
> alfabeto correcto, que da \texttt{USSUXFPJJX} en lugar de \texttt{YUTXCIOJLB}.
> ```
>
> ### 9. `informe/secciones/3-bitacora.tex:113-116`
> **Tipo:** exactitud / redacción. **Gravedad:** media.
>
> **Original:**
> ```latex
> Para poner la \texttt{Ñ} en el $14$, Gemini corrió de
> la \texttt{O} a la \texttt{Z} a los valores $15$ a $26$ en la única tabla de la planilla,
> que usan los dos módulos. Cuando se le pidió corregir todas las hojas relacionadas, no
> separó los alfabetos: el pedido arregló $\Zn{27}$ y rompió $\Zn{26}$.
> ```
>
> **Problema:**
> - La tabla se corrió con el prompt 1 (línea 34 del export de Gemini), no con el 2. El prompt 2 sólo arregló el `#VALUE!` de ℤ₂₇, cambiando el relleno a X. Decir que "el pedido… rompió ℤ₂₆" lo atribuye al pedido equivocado.
> - "corrió de la O a la Z a los valores" está mal construido.
>
> **Reemplazo:**
> ```latex
> Para poner la \texttt{Ñ} en el $14$, Gemini corrió las letras de
> la \texttt{O} a la \texttt{Z} a los valores $15$ a $26$ en la única tabla de la planilla,
> que usan los dos módulos. Cuando se le pidió corregir todas las hojas relacionadas, no
> separó los alfabetos: la corrección arregló $\Zn{27}$, pero $\Zn{26}$ siguió con la tabla
> corrida desde el primer prompt.
> ```
>
> ### 10. `informe/secciones/3-bitacora.tex:216-217`
> **Tipo:** redacción (imprecisión conceptual). **Gravedad:** media.
>
> **Original:**
> ```latex
> El error muestra que el alfabeto es parte de la clave:
> ```
>
> **Problema:** en Hill, la clave es K. La tabla de equivalencias es un parámetro público del sistema, no parte de la clave secreta. En la defensa se lo pueden objetar.
>
> **Reemplazo:**
> ```latex
> El error muestra que la tabla de equivalencias es parte de la definición del cifrado, igual que la clave:
> ```
>
> ### 11. `informe/secciones/3-bitacora.tex:233-234` (epígrafe)
> **Tipo:** cita. **Gravedad:** media.
>
> **Original:**
> ```latex
> y el criterio del Caso D como
>    ``Idempotencia matricial''.
> ```
>
> **Problema:** en la hoja, el "Criterio de Validación Matemática" del Caso D (D9) es "Reversibilidad P' = P (100%)". El texto "Idempotencia matricial e igualdad exacta" está en la columna "Comportamiento Esperado" (E9), como se ve en la captura.
>
> **Reemplazo:**
> ```latex
> y el comportamiento esperado del Caso D como
>    ``Idempotencia matricial e igualdad exacta''.
> ```
>
> ### 12. `informe/secciones/4-anexo.tex:30-32`
> **Tipo:** exactitud. **Gravedad:** media.
>
> **Original:**
> ```latex
> Módulo 1, punto 1.1: conceptos previos (inverso
>       modular, Bézout, determinante, matriz inversa por Gauss-Jordan, adjunta) y enunciado
>       del teorema &
> ```
>
> **Problema:** en esa conversación (13/12 a las 17:49) se escribió la demostración formal del teorema (las dos direcciones) y el vínculo entre Bézout y la adjunta. Es lo que está en `modulo1.tex:432` y `:473`. La fila no lo menciona.
>
> **Reemplazo:**
> ```latex
> Módulo 1, punto 1.1: conceptos previos (inverso
>       modular, Bézout, determinante, matriz inversa por Gauss-Jordan, adjunta), enunciado
>       y demostración del teorema (vínculo entre Bézout y $K \adj(K) \equiv \det(K)\, I$) &
> ```
>
> ### 13. `informe/secciones/3-bitacora.tex:226-228`
> **Tipo:** redacción. **Gravedad:** media.
>
> **Original:**
> ```latex
> Llama, además, ``idempotencia matricial'' a $K K^{-1} = I$. Una
> matriz es idempotente cuando $A^2 = A$, y la hoja \emph{Informe} dice haber corregido ese
> término, que sigue en la otra hoja.
> ```
>
> **Problema:**
> - Une con "y" dos ideas sin relación.
> - "la otra hoja" es ambiguo.
> - Usa `=` donde el resto del informe usa `\equiv … \pmodulo{m}`.
>
> **Reemplazo:**
> ```latex
> Llama, además, ``idempotencia matricial'' a $K K^{-1} \equiv I \pmodulo{m}$. Una
> matriz es idempotente cuando $A^2 = A$; la hoja \emph{Informe} dice haber corregido ese
> término, pero sigue en la hoja \emph{Auditoría Matemática}.
> ```
>
> ### 14. `informe/secciones/3-bitacora.tex:189`
> **Tipo:** cita. **Gravedad:** baja.
>
> **Original:**
> ```latex
> lista tres pedidos ``previos a la sesión'' y el que pidió el informe
> ```
>
> **Problema:** las celdas C10:C12 dicen "Previo a la sesión", en singular y con mayúscula. La cita no es literal.
>
> **Reemplazo:**
> ```latex
> lista tres pedidos con fecha ``Previo a la sesión'' y el que pidió el informe
> ```
>
> ### 15. `informe/secciones/3-bitacora.tex:95-96`
> **Tipo:** redacción (contradicción menor). **Gravedad:** baja.
>
> **Original:**
> ```latex
> La
> autoverificación no detecta el error porque cifra y descifra con la misma tabla
> equivocada.
> ```
>
> **Problema:** choca con el ejemplo de `ZORRO`, donde la verificación sí avisa "NO COINCIDE".
>
> **Reemplazo:**
> ```latex
> La
> autoverificación no detecta el error (salvo que el texto tenga una \texttt{Z}, como
> \texttt{ZORRO}) porque cifra y descifra con la misma tabla equivocada.
> ```
>
> ### 16. `informe/secciones/3-bitacora.tex:131-132`
> **Tipo:** redacción. **Gravedad:** baja.
>
> **Original:**
> ```latex
> \noindent y, para volver de número a letra, \texttt{MID} sobre la misma cadena en la posición
> $c + 1$.
> ```
>
> **Problema:** la oración no tiene verbo y `c` no está definida.
>
> **Reemplazo:**
> ```latex
> \noindent y, para volver de número a letra, se toma con \texttt{MID} el carácter de la misma
> cadena en la posición $c + 1$, donde $c$ es el resto.
> ```
>
> ### 17. `informe/preambulo.tex:44`
> **Tipo:** redacción (ortografía). **Gravedad:** baja.
>
> **Original:**
> ```latex
> pdftitle={TP Integrador - Criptografia Algebraica: Cifrado de Hill},
> ```
>
> **Problema:** a "Criptografia" le falta la tilde. Aparece así en las propiedades del PDF.
>
> **Reemplazo:**
> ```latex
> pdftitle={TP Integrador - Criptografía Algebraica: Cifrado de Hill},
> ```
>
> ### 18. `informe/secciones/4-anexo.tex:34`
> **Tipo:** consigna (pendiente). **Gravedad:** baja.
>
> **Original:**
> ```latex
> 2 & Codex (OpenAI) & \pendiente[fecha] &
> ```
>
> **Problema:** el encabezado de `2026-12-17_codex_modulo2.md` dice que la exportación no trae fecha y que se agregó al repositorio el 17/12/2026.
>
> **Reemplazo:**
> ```latex
> 2 & Codex (OpenAI) & s/f (agregada el 17/12/2026) &
> ```
>
> ## Cumplimiento de la consigna
> - **Bitácora:** cumple el mínimo de dos hallazgos. Los hallazgos 2 y 3 tienen respuesta original y corrección fundamentada en la teoría (biyección con ℤₘ e inyectividad; det(S) = 0 y colisiones; definición de idempotencia).
> - **Hallazgo 1:** sigue pendiente. Hay que completarlo antes de entregar, porque el 2.3 exige documentarlo en la bitácora. Además, el título ("alfabeto asumido sin la letra Ñ") da por hecho un resultado. En las dos conversaciones nuevas del 18/12, Claude usó el alfabeto con Ñ: en `8e2fbb1e` interpretó "en 7" como ℤ₂₇, y en `eb4c39c5` la imagen traía la tabla.
> - **Anexo:** los enlaces son verificables, porque el repositorio es público y los cuatro archivos enlazados están en `origin/main`. Faltan las filas y el push del punto 1, y la aclaración del punto 2.
> - **Carátula:** `\FechaMesa` sigue pendiente (`datos.tex:11`). Para que lo tengan presente, aunque no se arregla en LaTeX: la consigna pide grupos de 3 a 4 integrantes y el grupo tiene 2. El nombre del PDF del CI (`Falcone_Castro_TPFinal_Hill.pdf`) cumple con la consigna.
>
> ## Lo que verifiqué y dio bien
> - **Cálculos de la bitácora (todos exactos):**
>   - det K′ = 9 y mcd(9, 26) = 1.
>   - Con K′, `SEGURIDAD` da `QGDNAXJGDV` en la planilla y `OEAIXWJGAR` con el alfabeto correcto; `HOLA` da `ÑLHV`; `ZORRO` vuelve como `AORROX`.
>   - Con K módulo 26: `YUTXCIOJLB` en la planilla y `USSUXFPJJX` con el alfabeto correcto; SE = (19, 4).
>   - K⁻¹ mod 27 = (8 23; 21 10); `VSRUYFOJJX`; `RQQRUCPJNF` (alfabeto con "_") se descifra como `VIKXYCLUDZ`.
>   - S(3, 26) = (252, 168) ≡ (9, 6) = JG; K(3, 26) = (67, 113) ≡ (13, 5) = NF; S(3, 25) ≡ (0, 0).
> - **Citas literales (todas fieles):** los dos prompts, "Anillo activo (Herramienta Hill 2x2!D5)…", "Se actualizaron las referencias…", "Se inspeccionaron…" y "estaba anteriormente en el índice 26".
> - **Celdas de la planilla (todo confirmado):**
>   - A2, C19 de *Auditoría*, E76, G76, I76 y E78.
>   - D77 y F77 vacías, dentro de las combinaciones C77:D77 y E77:F77.
>   - "borrador anterior", las secciones 4 y 5 de *Informe*, las métricas de *Informe de Prompts* (4, 4, 0, 100 %).
>   - Ninguna fórmula usa la columna "Disponible en ℤ₂₆".
> - **Referencias:** todos los `\ref`/`\eqref` del informe tienen su `\label` y no hay labels duplicados. Las diez figuras de `\captura` y `logo-unla` existen en `informe/figuras/`.
> - **Consistencia entre secciones:** lo que la bitácora dice del 2.3, 3.1 y 3.2 (`VSRUYFOJJX`, `DY`, `YUTXCIOJLB`, `USSUXFPJJX`, S = 18) coincide con `modulo2.tex` y `modulo3.tex`. Los números de conversación (2 = Codex, 4 = Gemini) y de hallazgo coinciden con `modulo2.tex` y `modulo3.tex`.
> - **Anexo:** las filas 2 a 4 coinciden con sus archivos (fechas, herramienta, tema, nombre), salvo lo que marqué arriba.
> - **Resto:** no hay "mod" sin tilde en la bitácora ni en el anexo. La carátula, `datos.tex` y `main.tex` coinciden con la consigna (secciones, docentes, título, instancia).
