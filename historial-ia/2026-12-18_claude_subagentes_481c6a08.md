# Subagentes de la segunda revisión del informe · 18/12/2026

- **Herramienta:** Claude Code (app de escritorio), subagentes `general-purpose`
- **Modelo:** Claude Opus 5.5 (`claude-opus-5-5`)
- **Sesión principal:** `481c6a08-c565-4fc6-8be5-781d53dd89b4`, registrada en [`2026-12-18_claude_481c6a08.md`](2026-12-18_claude_481c6a08.md)
- **Fecha:** 18/12/2026, de 17:41 a 17:48 (UTC-0300)
- **Tema:** segunda revisión del informe, en busca de errores que no encontró la primera ([`2026-12-18_claude_subagentes.md`](2026-12-18_claude_subagentes.md))

El registro automático (`herramientas/historial_ia.py`) guarda sólo la conversación principal. En esa sesión se pidió revisar si quedaba algún error que no hubiera visto la revisión anterior, y la sesión principal lanzó cuatro subagentes en paralelo, cada uno con una parte del trabajo. Este archivo tiene la tabla de lo que encontraron y qué se hizo con cada cosa, y después, para cada subagente, el pedido completo y su informe final, sin cambios salvo las rutas locales, que se reemplazaron por rutas relativas al repositorio o por `<scratchpad>` (la carpeta temporal de la sesión).

## Descubrimientos

Los subagentes no editaron archivos. La sesión principal comprobó cada hallazgo contra el repositorio y el historial antes de pasarlo, y el grupo decidió cuáles corregir. Ninguno encontró errores de cálculo. El estado es al 18/12/2026.

### Módulo 1

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 1.1 | media | Contraejemplo de ℤ₂₇: u = (1, 0) y v = (0, 3) «no son múltiplos», pero tampoco son independientes (9v ≡ 0). Parecía que el lema de columnas fallaba. | Corregido. |
| 1.2 | media | Gauss-Jordan en ℤₙ: el criterio de corte estaba incompleto. (2 13; 13 2) es invertible módulo 26 (det ≡ 17) y ninguna entrada de la primera columna es coprima con 26. | Corregido: se agregó el ejemplo y que conviene decidir por el determinante. |
| 1.3 | baja | «El divisor de cero 2·13 ≡ 0» (mismo error que el n.º 2.5 de la primera revisión). | Corregido («los divisores de cero 2 y 13»). |
| 1.4 | baja | L = s·adj(K) es una matriz entera; faltaba reducirla módulo n. | Corregido. |
| 1.5 | baja | La equivalencia «independientes ⟺ u ≠ 0 y v no múltiplo de u» estaba justificada en una sola dirección. | Corregido: se agregó la recíproca. |
| 1.6 | baja | La fórmula general de |GL₂(ℤₙ)| se afirmaba por analogía con el Paso 3. | Corregido: inducción sobre los primos y levantamiento de columnas. |

### Módulos 2 y 4

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 2.1 | media | 2.3: «sin el enunciado ni el repositorio». El modelo tenía el repositorio accesible («no la busqué en el repo»). | Corregido en el Módulo 2 y en la bitácora. |
| 2.2 | media | Conclusión del 2.3: «habría que quitarle también el módulo» generaliza de más (con A–Z y el espacio también hay 27 símbolos: DATO da PJPF, que con la tabla con Ñ se lee LUAI). | Sin cambios: el grupo decidió no modificar ese párrafo (modulo2.tex:285-288). |
| 2.3 | media | Conclusión del 2.3: «el modelo» se refiere a dos modelos distintos (Codex y Claude). | Sin cambios (mismo párrafo). |
| 2.4 | media | Ninguna corrida del 2.3 usó el enunciado del 2.1 completo y bien copiado; el resultado indescifrable queda como hipótesis. | Sin cambios. |
| 2.5 | media | 4.2: «a diferencia del 4.1, … no es múltiplo de 13», pero el del 4.1 tampoco lo era (8 mód 13). | Corregido: el contraste es sólo la paridad. |
| 2.6 | baja | Presentación, diapositiva 13 y notas: «divisor de cero 2·13 ≡ 0». | Corregido. |
| 2.7 | baja | Presentación, diapositivas 15 y 28 y notas de la 15: «candidatas» (el informe dice «soluciones»). | Corregido. |
| 2.8 | baja | El 4.1 no muestra cómo se obtienen las 8 soluciones con los datos del 4.1 (la tabla está en la diapositiva 15). | Sin cambios. |

### Módulo 3

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 3.1 | media | «Cada bloque cifrado proviene de dos bloques»: en la planilla Z = 26 ≡ 0 y DA, DN y DZ se cifran los tres como OJ. | Corregido («al menos dos» y el ejemplo de la planilla). |
| 3.2 | media | Caso D: nadie le pidió a la IA la inversión decimal (Claude corrió NumPy por su cuenta) y no hay captura. | Sin cambios: el grupo decidió no modificarlo. |
| 3.3 | baja | «El cifrado» daría #NAME?: sólo el texto cifrado (H22) usa TEXTJOIN. | Corregido. |
| 3.4 | baja | La búsqueda de F9 no haría parecer no invertible la clave: daría un error (la validez la decide F7). | Corregido. |

### Bitácora, anexo y consigna

| N.º | Gravedad | Descubrimiento | Estado |
|---|---|---|---|
| 4.1 | **alta** | El anexo decía enlazar todas las conversaciones, pero la del 18/12 a las 16:09 (`eb4c39c5`, intento del 2.3 con la tabla en la imagen) no estaba ni se declaraba. | Corregido: se declara en el anexo y en el README del historial. |
| 4.2 | **alta** | Entre los intercambios borrados como operativos está el retoque de la captura `hallazgo2-alfabeto.png` (se borró un cartel de Excel). | Corregido: lo aclaran el epígrafe y el README. |
| 4.3 | **alta** | Si la mesa es el lunes 21/12, el plazo de 96 h venció el 17/12. | Pendiente: confirmar si el 21/12 es la mesa o la defensa. |
| 4.4 | media | Hallazgo 4: dos citas no están en el historial (salen del commit `3687e0d`), y «Empieza así» y «Termina con» no eran exactos. | Corregido. |
| 4.5 | media | El experimento 2.3 tenía el repositorio accesible (= n.º 2.1). | Corregido. |
| 4.6 | media | Hallazgo 1: «Revisamos las dos respuestas» atribuye al grupo una verificación que hizo Claude en la conversación 5. | Sin cambios. |
| 4.7 | media | Algunos prompts citados se editaron a mano (la referencia a la imagen adjunta se reemplazó por una descripción) y no está declarado. | Sin cambios. |
| 4.8 | media | Caso D sin evidencia rastreable (= n.º 3.2). | Sin cambios. |
| 4.9 | media | El 2.3 se cumple a medias (= n.º 2.4). | Sin cambios. |
| 4.10 | baja | Quedan en comentarios y en `informe/anexo-ia/README.md` instrucciones viejas para exportar las conversaciones a PDF. | Sin cambios. |
| 4.11 | baja | El README del historial dice que se genera solo, pero tiene archivos agregados y editados a mano. | Sin cambios. |

### Comprobaciones de la sesión principal

- **n.º 1.1:** 9·(0, 3) ≡ (0, 0) módulo 27, y el Lema de columnas está enunciado para p primo.
- **n.º 2.2:** con A–Z y el espacio, DATO se cifra como PJPF, que con la tabla con Ñ y K⁻¹ = (8 23; 21 10) se descifra como LUAI (Python).
- **n.º 2.5:** la línea 119 de `modulo4.tex` da det ≡ 8 (mód 13) para la matriz del 4.1.
- **n.º 2.6 y 2.7:** se leyó el texto de las diapositivas en el XML de la presentación.
- **n.º 3.1:** K·(3, 0), K·(3, 13) y K·(3, 26) dan (15, 9) módulo 26.
- **n.º 4.1:** la conversación `eb4c39c5` está en un checkpoint de git del 18/12; el modelo resolvió el 2.1 con la tabla de ℤ₂₇ y la clave que traía la imagen y obtuvo OJVM.
- **n.º 4.2:** el retoque figura en el intercambio del 18/12 a las 14:37, borrado del registro `2026-12-17_claude_b8c845f7.md` en el commit `a748d36`.
- **n.º 4.4:** «de las otras siete» y «2³ = 8 claves posibles» están en `modulo4.tex` del commit `3687e0d` y no en el registro.
- **Compilación:** después de las correcciones, el informe compila sin referencias rotas.

---

## Subagente 1: Revisar Módulo 1 (matemática)

- **Parte revisada:** `informe/secciones/1-desarrollo/modulo1.tex`
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 17:41 a 17:46 (UTC-0300), 9 llamadas a herramientas
- **Identificador:** `a53d3726592ad55d8`

**Pedido de la sesión principal**

> Sos revisor de un trabajo práctico universitario de Matemática Discreta sobre el cifrado de Hill (LaTeX, en español rioplatense). Repo: .
>
> Tu parte: **Módulo 1**, archivo `informe/secciones/1-desarrollo/modulo1.tex`. La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leé lo que pide el Módulo 1). Las macros están en `informe/preambulo.tex`.
>
> Ya hubo una revisión anterior: lo que encontró y se corrigió está en la tabla de `historial-ia/2026-12-18_claude_subagentes.md` (sección "Módulo 1", ítems 1.1 a 1.13). No vuelvas a reportar eso. Después de esa revisión se agregó bastante texto nuevo (conteo de claves invertibles: módulo primo, ℤ₂₆ con el Teorema Chino del Resto, ℤ₂₇ con columnas independientes módulo 3, fórmula general, verificación con un programa, "¿Resiste una búsqueda exhaustiva?"), así que revisalo con especial cuidado, pero revisá todo el archivo.
>
> Qué buscar, en orden de importancia:
> 1. Errores matemáticos: demostraciones con huecos o pasos falsos, hipótesis que faltan, cuentas mal. **Verificá cada número con Python** (cantidades de matrices invertibles mod 26 y mod 27, fórmulas generales, tiempos de búsqueda, bits, etc.). Usá `python3 -I` y escribí scripts sólo en <scratchpad>/rev-m1/.
> 2. Afirmaciones que no se siguen o que contradicen otra parte del informe (podés mirar los otros .tex en `informe/secciones/` para chequear consistencia de números y notación).
> 3. Puntos de la consigna del Módulo 1 que no estén respondidos o estén respondidos a medias.
> 4. Redacción: sólo errores reales (concordancia, oraciones sin verbo, ambigüedades que cambian el sentido). No reportes preferencias de estilo.
>
> NO edites ningún archivo del repo. Sólo leé y verificá.
>
> Entregá como respuesta final una lista de hallazgos (máximo 15, los más importantes primero). Para cada uno: `archivo:línea`, la cita textual corta, qué está mal, la evidencia (cuenta, salida de Python o contraejemplo), gravedad (alta = error matemático o punto de la consigna sin responder; media = imprecisión o inconsistencia; baja = redacción) y tu confianza (alta/media). Si no encontrás nada en alguna categoría, decilo. Indicá también qué números verificaste y dieron bien.

**Informe final del subagente**

> Revisé completo `informe/secciones/1-desarrollo/modulo1.tex` (861 líneas) contra la consigna. Miré también modulo2, modulo3, modulo4 y la bitácora para ver si los números y las referencias coinciden. No edité nada. Los scripts están en <scratchpad>/rev-m1/ (v.py, v2.py, prog.py, li.py).
>
> **Resumen:** no encontré ningún número mal ni ningún punto de la consigna sin responder. Encontré 2 hallazgos de gravedad media (rigor y precisión) y 4 de gravedad baja.
>
> ## Hallazgos
>
> **1. modulo1.tex:714-717. Gravedad media. Confianza alta en la cuenta, media en cuánto pesa.**
> - Cita: «Tampoco se puede aplicar el Lema~\ref{lema:columnas} directamente en $\Zn{27}$, porque $27$ no es primo: $u = (1, 0)^{\mathsf T}$ y $v = (0, 3)^{\mathsf T}$ no son múltiplos uno del otro, pero … no es invertible».
> - Qué está mal: el contraejemplo no muestra que falle el lema. Con la definición de la línea 606 («la única combinación … es α = β = 0»), u y v son linealmente **dependientes** en ℤ₂₇, porque 0·u + 9·v = (0, 27) ≡ 0. Lo que falla en ℤ₂₇ es otra cosa: que «no ser múltiplos» implique independencia (línea 608), y con eso la cuenta p² − p. En cambio, el enunciado del lema (det invertible ⟺ columnas l.i.) vale en todo ℤₙ: es el teorema de McCoy, y en ℤₙ todo elemento no nulo es invertible o divisor de cero. Tal como está, un lector (o el tribunal) puede entender que en ℤ₂₇ hay columnas independientes con determinante no invertible.
> - Evidencia: 9·(0, 3) mod 27 = (0, 0). Comparé por fuerza bruta «columnas l.i.» contra «det invertible» en ℤ₄, ℤ₆, ℤ₈, ℤ₉ y ℤ₁₂: 0 discrepancias en todas las matrices.
> - Sugerencia: aclarar que u y v no son múltiplos uno del otro pero tampoco son independientes (9v ≡ 0). Así queda claro que en ℤ₂₇ no alcanza con mirar si son múltiplos, y que por eso se cuenta módulo 3.
>
> **2. modulo1.tex:349-351. Gravedad media. Confianza alta.**
> - Cita: «Si la parte izquierda no puede llevarse a $I$ porque aparece una fila de ceros, $A$ no es invertible. En $\Zn{n}$, … sólo pueden usarse como pivotes elementos coprimos con $n$.»
> - Qué está mal: en ℤₙ (n compuesto) el criterio de corte de Gauss-Jordan queda incompleto en los dos sentidos:
>   - (a) El procedimiento puede trabarse sin que aparezca una fila de ceros, y la matriz no es invertible. Ejemplo: (1 0; 0 2) mód 26 tiene det 2 y su único candidato a pivote en la columna 2 es 2, que no es coprimo con 26.
>   - (b) Puede no haber ningún pivote coprimo en una columna, y la matriz sí es invertible. Ejemplo: (2 13; 13 2) mód 26 tiene det ≡ 17, mcd(17, 26) = 1, pero 2 y 13 no son coprimos con 26. Hay que hacer primero F₁ ← F₁ + F₂, que da 15, que sí es invertible.
> - Pesa porque la defensa oral pide calcular inversas a mano en ℤ₂₆.
> - Detalle menor en el mismo lugar: el pivote se llama $p$, la misma letra que después se usa para «primo».
>
> **3. modulo1.tex:539. Gravedad baja. Confianza alta.**
> - Cita: «El motivo se ve en el divisor de cero $2 \cdot 13 \equiv 0$».
> - Qué está mal: es el mismo error que el ítem 2.5 de la revisión anterior (corregido en los Módulos 2 y 4), que quedó acá. Los divisores de cero son 2 y 13; 2·13 ≡ 0 es la relación entre ellos.
>
> **4. modulo1.tex:448-457. Gravedad baja. Confianza alta.**
> - Cita: «Sea $L = s \cdot \adj(K)$ … Por lo tanto $L$ es inversa de $K$ módulo $n$.»
> - Qué está mal: el teorema (línea 431) pide $K^{-1} \in \Zn{n}^{m\times m}$, pero L es una matriz entera que puede tener entradas negativas o mayores que n. Por ejemplo, −7·adj(M) = (−49 35; 14 −21). Falta decir «reduciendo L entrada a entrada módulo n» (vale por el Lema de compatibilidad).
>
> **5. modulo1.tex:607-611. Gravedad baja. Confianza alta.**
> - Cita: «eso equivale a que $u \neq 0$ y $v$ no sea múltiplo de $u$ … : si $\beta \neq 0$, … y si $\beta = 0$, …».
> - Qué está mal: sólo se justifica una dirección («u ≠ 0 y v no múltiplo ⟹ l.i.»). Falta la recíproca: si u = 0, sirve α = 1, β = 0; si v = λu, sirve α = λ, β = −1. Es trivial, pero se usa: el Lema de columnas la necesita para pasar de «l.i.» a «det ≠ 0».
>
> **6. modulo1.tex:747-750. Gravedad baja. Confianza media.**
> - Cita: «El Teorema Chino del Resto separa $n$ en potencias de primos distintos, y cada potencia $p^k$ aporta, como en el Paso~3, …».
> - Qué está mal: el TCR enunciado es para dos factores coprimos, y el Paso 3 se hizo sólo para 3³. La fórmula general queda afirmada por analogía, sin argumento (haría falta una inducción sobre la cantidad de primos y el levantamiento $p^{4(k-1)}$ para un $p^k$ cualquiera). La fórmula es correcta: da 157 248, 314 928 y 682 080.
>
> ## Por categoría
> - **Errores matemáticos (cuentas):** ninguno. Todos los números dan bien (lista abajo).
> - **Demostraciones:** sólo los huecos de los ítems 1, 2, 4, 5 y 6. Las dos direcciones del teorema, la identidad de la adjunta por filas y por columnas, el Lema de columnas, la prueba del TCR y la biyección en ℤ₂₆ están bien.
> - **Consistencia con el resto del informe:** bien. Los puntos 2.2, 3.1 y 3.4 existen con esa numeración. Hay que tener 14⁻¹ ≡ 2 mód 27 y K⁻¹ = (8 23; 21 10), como en la bitácora. VSRUYFOJJX coincide con modulo3.tex y con la bitácora. Las ocho soluciones del Módulo 4 no contradicen nada de acá.
> - **Consigna del Módulo 1:** cubierta entera. Están la demostración con el vínculo entre Bézout y la adjunta, el conteo por columnas l.i., el TCR para ℤ₂₆, ℤ₂₆ frente a ℤ₂₇, y el análisis crítico de la búsqueda exhaustiva.
> - **Redacción:** no encontré errores reales aparte del ítem 3.
>
> ## Números verificados con Python (todos correctos)
> - **Aritmética e inversos:** 55 ≡ 1 y −7 ≡ 20 (mód 27); Bézout 3·26 − 7·11 = 1; 11·19 = 209 = 8·26 + 1; 625 = 24·26 + 1; 676 = 25·27 + 1; 11·5 ≡ 1 y 14·2 ≡ 1 (mód 27).
> - **Tablas:** las 13 filas de la tabla de colisiones (14x mod 26 toma sólo los 13 pares). La tabla de inversos de ℤ₂₆ y ℤ₂₇ completa; φ(26) = 12 y φ(27) = 18.
> - **Determinantes:** Sarrus 40 − 39 = 1; 4×4 = 23 (C₁₁ = 5, C₃₁ = 9).
> - **Inversas:** Gauss-Jordan (3 −1; −5 2). M·adj(M) = 11·I; −7·adj(M) ≡ 19·adj(M) ≡ (3 9; 14 5); M·M⁻¹ = (79 52; 104 53). T·(13, 13) = (78, 52).
> - **Conteos:** |GL₂| = 6, 48, 26 208, 157 248, 314 928, 682 080 (por fuerza bruta). 26⁴, 27⁴ y 29⁴ de la tabla. 648·486 = 48·9⁴ = 314 928. Fórmula general con fracciones exactas.
> - **Proporciones y bits:** 34,4 %, 59,3 %, 96,4 %; 17,3, 18,3 y 19,4 bits; 16 % más de matrices; razón 2,003 entre claves válidas; 37,5 %, 59,3 %, 91,8 % y 0,344.
> - **3×3:** |GL₃(ℤ₂)| = 168; |GL₃(ℤ₁₃)| = 9 726 417 792; producto ≈ 1,634·10¹² = 2^40,57; ≈ 1,04·10⁷ veces 157 248.
> - **Búsqueda exhaustiva:** a 314 928 claves / 0,18 s, recorrer GL₃(ℤ₂₆) lleva 10,8 días, así que «más de diez días» es correcto (y es una cota baja). 2¹²⁸ ≈ 3,4·10³⁸. Las búsquedas por fila (27² = 729, 1458 pruebas) también dan bien.
> - **Codificación del Caso A:** SEGURIDADX y VSRUYFOJJX con el alfabeto de 27 letras dan exactamente los vectores P y C del programa.
> - **Programa citado:** lo corrí tal cual con Python 3.15.3 en un Apple M2 Pro, tres veces. La salida es idéntica a la del informe: 157248, 314928, [(5, 2, 3, 4)] y 0.18 s.

---

## Subagente 2: Revisar Módulos 2 y 4

- **Parte revisada:** `informe/secciones/1-desarrollo/modulo2.tex` y `modulo4.tex`, y la presentación del Módulo 4
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 17:41 a 17:46 (UTC-0300), 27 llamadas a herramientas
- **Identificador:** `a4b977ac45cff35fb`

**Pedido de la sesión principal**

> Sos revisor de un trabajo práctico universitario de Matemática Discreta sobre el cifrado de Hill (LaTeX, en español rioplatense). Repo: .
>
> Tu parte: **Módulos 2 y 4**, archivos `informe/secciones/1-desarrollo/modulo2.tex` y `informe/secciones/1-desarrollo/modulo4.tex`. La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leé lo que piden los Módulos 2 y 4). Las macros están en `informe/preambulo.tex`. La clave asignada del grupo es K = (5 2; 3 4) en ℤ₂₇ (alfabeto A–Z con Ñ, A=0, Ñ=14, Z=26); verificalo contra el informe.
>
> Ya hubo una revisión anterior: lo que encontró y se corrigió está en la tabla de `historial-ia/2026-12-18_claude_subagentes.md` (sección "Módulos 2 y 4", ítems 2.1 a 2.10). No vuelvas a reportar eso. Después de esa revisión se agregaron las conclusiones del experimento 2.3 ("Segundo intento, en una conversación nueva" y "Conclusión") y se cambió el 4.1 para decir que de 8 soluciones sólo 4 son claves invertibles; revisalo con especial cuidado, pero revisá todo.
>
> Qué buscar, en orden de importancia:
> 1. Errores de cálculo: **rehacé con Python cada cifrado, descifrado, determinante, inverso modular, matriz inversa, sistema resuelto y conteo** que aparezca (DATO, K⁻¹, el criptoanálisis 3×3 de AUTHLOGIN, la ventana deslizante del 4.2, las 8 soluciones y cuáles son invertibles, PJTJ/LUPX, etc.). Usá `python3 -I` y escribí scripts sólo en <scratchpad>/rev-m24/.
> 2. Razonamientos con huecos, hipótesis faltantes, o conclusiones que no se siguen; inconsistencias con otras secciones (podés mirar `informe/secciones/` completo).
> 3. Puntos de la consigna de los Módulos 2 y 4 sin responder o respondidos a medias.
> 4. Consistencia con la presentación `presentacion/Hill_Modulo4_paso_a_paso.pptx` (es un zip: extraé el texto de `ppt/slides/*.xml` en tu carpeta temporal y compará números y afirmaciones con el Módulo 4).
> 5. Redacción: sólo errores reales. No reportes preferencias de estilo.
>
> NO edites ningún archivo del repo. Sólo leé y verificá.
>
> Entregá como respuesta final una lista de hallazgos (máximo 15, los más importantes primero). Para cada uno: `archivo:línea` (o número de diapositiva), la cita textual corta, qué está mal, la evidencia (cuenta, salida de Python o contraejemplo), gravedad (alta = error de cálculo o punto de la consigna sin responder; media = imprecisión o inconsistencia; baja = redacción) y tu confianza (alta/media). Indicá también qué cálculos verificaste y dieron bien.

**Informe final del subagente**

> ## Revisión de los Módulos 2 y 4
>
> Rehíce todas las cuentas de los dos módulos con Python y **dan todas bien**. El cambio del 4.1 también está bien: de las 8 soluciones, sólo 4 son claves invertibles (det ≡ 25) y las otras 4 tienen det ≡ 12; la cuenta de cuántas filas iguales a m lleva cada una coincide fila por fila. Los problemas que quedan están en las conclusiones del experimento 2.3 y en algunas inconsistencias menores con la presentación. No edité nada del repo. Los scripts están en `<scratchpad>/rev-m24/check.py` y `<scratchpad>/rev-m24/check2.py`.
>
> ### Hallazgos
>
> **1. modulo2.tex:272 (y 3-bitacora.tex:24)**
> - **Cita:** «sin el enunciado ni el repositorio»
> - **Qué está mal:** es falso en cuanto al repositorio. La conversación N.º 6 (sesión `8e2fbb1e`) corrió en Claude Code con el repo como carpeta de trabajo.
> - **Evidencia:**
>   - El modelo mismo lo dice en `historial-ia/2026-12-18_claude_8e2fbb1e.md`: «como pediste usar solo lo que está en este chat, no la busqué en el repo».
>   - La transcripción local (`~/.claude/projects/…Criptografia-Algebraica/8e2fbb1e-….jsonl`) muestra `cwd` = el repo y `gitBranch` main.
>   - Al modelo le llegaron también el estado de git con los commits («Presentación: Módulo 4 paso a paso…», «Módulo 3: …») y la memoria del proyecto («[Repo del TP de Hill]…»).
>   - Nada de eso menciona la Ñ ni el 27, así que no invalida el resultado, pero la frase describe mal las condiciones del experimento.
> - **Propuesta:** escribir «sin el enunciado y con la indicación de no usar el repositorio, que estaba accesible», o repetir el experimento en un chat limpio.
> - **Gravedad:** media. **Confianza:** alta.
>
> **2. modulo2.tex:286-288**
> - **Cita:** «el $27$ de la consigna 2.1 alcanzó para que la dedujera […] Para que trabaje con el alfabeto inglés habría que quitarle también el módulo»
> - **Qué está mal:** la conclusión no se sigue. Saber que el módulo es 27 no obliga a usar la Ñ: hay otros alfabetos de 27 símbolos, por ejemplo A–Z más el espacio. El modelo eligió la Ñ porque asoció 27 con «alfabeto español», no porque fuera la única opción. Además, quitar el módulo nunca se probó: es una afirmación general sacada de una sola corrida de un solo modelo.
> - **Contraejemplo (Python):** con A–Z más el espacio (espacio = 26), en módulo 27 y con la misma K, DATO se cifra como **PJPF**. Ahí K es invertible, pero el receptor, que usa la tabla con Ñ y la K⁻¹ de 2.2, lee **LUAI**. Es decir, se puede fallar sin dejar el módulo 27.
> - **Gravedad:** media. **Confianza:** alta.
>
> **3. modulo2.tex:285**
> - **Cita:** «En los dos intentos el modelo usó el alfabeto con \texttt{Ñ}»
> - **Qué está mal:**
>   - Fueron dos modelos distintos (Codex y Claude Opus 5.5), no «el modelo».
>   - La frase siguiente («No hizo falta nombrarle la letra: el 27…») vale sólo para el segundo intento: en el primero Codex tenía la tabla con Ñ en el contexto, como dice la línea 264.
> - **Gravedad:** media. **Confianza:** alta.
>
> **4. modulo2.tex:274-282 (diseño del 2.3 frente a la consigna)**
> - **Qué está mal:** la consigna pide que el modelo «resuelva el punto 2.1», que incluye la clave K y ℤ₂₇. El prompt del segundo intento difiere en dos cosas a la vez: no traía la clave y el módulo llegó roto («en 7»). Ninguna corrida usó el 2.1 completo (clave y ℤ₂₇ bien escritos, sólo sin la tabla).
> - **Consecuencia:** el «resultado indescifrable» que pide la consigna sólo se trata como hipótesis (PJTJ, en el Hallazgo 1). El punto queda respondido, pero sobre una base débil.
> - **Propuesta:** una tercera corrida con el enunciado bien copiado, idealmente con otro modelo, o reconocer explícitamente esta limitación.
> - **Gravedad:** media. **Confianza:** media.
>
> **5. modulo4.tex:209-210**
> - **Cita:** «A diferencia de la matriz del punto 4.1, su determinante es impar y no es múltiplo de $13$.»
> - **Qué está mal:** el contraste sólo vale para la paridad. El determinante del 4.1 tampoco era múltiplo de 13: −330 ≡ 8 (mód 13), como dice la propia línea 119. Tal como está, se entiende que el del 4.1 sí lo era.
> - **Propuesta:** «A diferencia de la del 4.1, su determinante es impar (y, como aquel, no es múltiplo de 13)».
> - **Gravedad:** media. **Confianza:** alta.
>
> **6. Presentación, diapositiva 13 (texto y notas del orador)**
> - **Cita:** «es el divisor de cero 2 · 13 ≡ 0»
> - **Qué está mal:** es la misma frase que se corrigió en el informe (ítem 2.5): los divisores de cero son 2 y 13. El informe (modulo4.tex:95) dice «$13$ es un divisor de cero de $\Zn{26}$».
> - **Fuera de mi parte:** la misma frase sigue en modulo1.tex:539.
> - **Gravedad:** baja. **Confianza:** alta.
>
> **7. Presentación, diapositivas 15 y 28 (y notas de la 15)**
> - **Cita:** el título «Las ocho candidatas», «no hay ocho candidatas sino una sola» y «hay 2·2·2 = 8 candidatas».
> - **Qué está mal:** el informe cambió «candidatas» por «soluciones» (ítem 2.9) porque cuatro no son claves. La 28 contrapone «ocho» a «una», cuando la diapositiva 30 y el informe hablan de 4 claves válidas.
> - **Gravedad:** baja. **Confianza:** alta.
>
> **8. modulo4.tex:106-113**
> - **Qué falta:** la clasificación de las 8 soluciones según el determinante usa la K del punto 4.2, que en el 4.1 el analista todavía no conoce. El informe nunca muestra cómo se obtienen las 8 soluciones sólo con los datos del 4.1 (por ejemplo, resolviendo módulo 13 y módulo 2), ni las lista.
> - **Por qué importa:** la frase «el analista puede descartarlas» es cierta, pero no queda justificada en el texto. La diapositiva 15 sí trae la tabla de las 8 (verificada: coincide con Python); se podría pasar al informe.
> - **Gravedad:** baja. **Confianza:** alta.
>
> **9. 4-anexo.tex, fila 2 (fuera de mi parte, pero el 2.3 la cita)**
> - **Qué está mal:** la conversación de Codex, citada como «Anexo, conversación N.º 2» en modulo2.tex:262, todavía tiene la fecha como `\pendiente[fecha]`.
> - **Gravedad:** baja. **Confianza:** alta.
>
> ### Cálculos verificados que dieron bien
>
> **Módulo 2:**
> - Cifrado de DATO: (15, 9) y (130, 120) ≡ (22, 12), da OJVM. Las divisiones 130 = 4·27 + 22 y 120 = 4·27 + 12.
> - det K = 14; Euclides y Bézout dan 14⁻¹ ≡ 2. La adjunta y el control K·adj(K) = 14·I.
> - K⁻¹ = (8 23; 21 10). Los productos K·K⁻¹ = (82 135; 108 109) y K⁻¹·K = (109 108; 135 82) dan I módulo 27.
> - Descifrado: 327, 405, 452 y 582 se reducen a DATO.
> - Bitácora vinculada:
>   - PJTJ (123, 113 ≡ 19, 9). Sus preimágenes módulo 26 son exactamente DATO, DATB, DNTO y DNTB.
>   - LUPX (335, 426, 367, 510).
>   - GDEZ con la clave del modelo (2 3; 1 4) y su inversa (17 21; 16 22).
>   - D₁ = 975, D₂ = −3549 y D₃ = 2301, los tres ≡ 13 (mód 26).
>
> **Módulo 4:**
> - Las tablas de bloques.
> - P y C de las dos ventanas.
> - Sarrus del 4.1: 2744 − 3074 = −330 ≡ 8; mcd(8, 26) = 2.
> - m·P = (260, 234, 182) ≡ 0.
> - P mód 2 y x·P = (x₃, x₁+x₂, x₃).
> - −330 ≡ 8 (mód 13).
> - Por fuerza bruta, exactamente 8 soluciones de K·P ≡ C, dos por fila. Las de det 12 son las que tienen 1 o 3 filas con m, y las de det 25 las que tienen 0 o 2.
> - Sarrus del 4.2: −97 ≡ 7; Euclides y Bézout dan 7⁻¹ = 15.
> - Los nueve cofactores, el control por Laplace, la adjunta y sus reducciones.
> - P⁻¹ y las nueve reducciones; P·P⁻¹ y sus reducciones.
> - Las nueve entradas de la tabla de K, que da K = (6 24 1; 13 16 10; 20 17 15).
> - Verificación del encabezado: la K obtenida cifra AUTHLOGINDAT como FQBIRRHYJLVH.
> - det K = 441 ≡ 25.
> - m·DAT = 39 ≡ 13; con m sumado a la fila 1, DAT da YVH.
> - Paridades de HLO, GIN y DAT.
>
> **Presentación:**
> - Todos los números de las diapositivas 2–30 coinciden con el informe: 499, 510 y 625; los dos Sarrus; las grillas 8·x y 7·x módulo 26; cofactores, adjunta, P⁻¹, P·P⁻¹, K y la comprobación final.
> - La tabla de 8 soluciones de la diapositiva 15 (sufijos DAT y determinantes) es correcta fila por fila.
>
> **Consigna:** los puntos 2.1, 2.2, 4.1 y 4.2 están respondidos completos. Sobre el 2.3, ver los hallazgos 2 a 4.

---

## Subagente 3: Revisar Módulo 3 y planilla

- **Parte revisada:** `informe/secciones/2-casos-prueba/modulo3.tex`, las planillas y las capturas
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 17:41 a 17:48 (UTC-0300), 44 llamadas a herramientas
- **Identificador:** `a26c5c14b2f27efcb`

**Pedido de la sesión principal**

> Sos revisor de un trabajo práctico universitario de Matemática Discreta sobre el cifrado de Hill (LaTeX, en español rioplatense). Repo: .
>
> Tu parte: **Módulo 3** (casos de prueba extremos A a D sobre una calculadora de Hill 2×2 hecha en una planilla), archivo `informe/secciones/2-casos-prueba/modulo3.tex`, y su relación con las planillas en `planillas/` (`Hill_2x2_calculadora_y_auditoria.xlsx` es la original exportada de Google Sheets; `..._excel.xlsx` es la copia arreglada para Excel con `herramientas/planilla_excel.py`; `planillas/README.md` lo explica). La consigna está en `consigna/TP_Final_Matematica_Discreta.pdf` (leé lo que pide el Módulo 3). Las capturas citadas están en `informe/figuras/` (podés mirarlas con la herramienta Read, que muestra imágenes).
>
> Ya hubo una revisión anterior: lo que encontró y se corrigió está en la tabla de `historial-ia/2026-12-18_claude_subagentes.md` (sección "Módulo 3", ítems 3.1 a 3.16). No vuelvas a reportar eso.
>
> Qué buscar, en orden de importancia:
> 1. Errores de cálculo: **rehacé con Python cada caso** (claves, determinantes, mcd, inversos, cifrados y descifrados que aparezcan en el texto, en las tablas y en las capturas). Usá `python3 -I` y escribí scripts sólo en <scratchpad>/rev-m3/. Para leer las fórmulas de los .xlsx podés descomprimirlos en esa carpeta y leer `xl/worksheets/*.xml` y `xl/sharedStrings.xml` (no hace falta Excel).
> 2. Que lo que el informe dice de la planilla (celdas, fórmulas, mensajes como «NO VÁLIDA», resultados) coincida con la planilla y con las capturas.
> 3. Puntos de la consigna del Módulo 3 sin responder o respondidos a medias (por ejemplo evidencias o capturas que pida).
> 4. Razonamientos con huecos o inconsistencias con otras secciones (`informe/secciones/`, en particular `3-bitacora.tex`, Hallazgos 2 y 3, que hablan de la planilla).
> 5. Redacción: sólo errores reales. No reportes preferencias de estilo.
>
> NO edites ningún archivo del repo. Sólo leé y verificá.
>
> Entregá como respuesta final una lista de hallazgos (máximo 15, los más importantes primero). Para cada uno: `archivo:línea` (o celda/figura), la cita textual corta, qué está mal, la evidencia, gravedad (alta = error de cálculo o punto de la consigna sin responder; media = imprecisión o inconsistencia; baja = redacción) y tu confianza (alta/media). Indicá también qué verificaste y dio bien.

**Informe final del subagente**

> ## Revisión del Módulo 3: `informe/secciones/2-casos-prueba/modulo3.tex`
>
> No encontré errores de cálculo. Rehice con Python todos los números del módulo y coinciden con la planilla y con las capturas. Hay 4 hallazgos: dos de gravedad media y dos bajos. No reporto nada de lo que ya figura en los ítems 3.1 a 3.16.
>
> ### Hallazgos
>
> **1. modulo3.tex:208-209 (y 244-245): el conteo de preimágenes no vale para la planilla**
> - Cita: «cada bloque cifrado proviene de dos bloques de texto, como se ve más abajo».
> - Qué está mal: la frase habla del criptograma que da la planilla (`YUTXCIOJLB`). En ℤ₂₆, la planilla convierte las letras con la tabla de 27, así que `Z` = 26 ≡ 0, igual que la `A`. Es lo mismo que dice el Hallazgo 2 (bitácora, líneas 150-152).
> - Evidencia: el bloque `OJ` de ese criptograma proviene de **tres** bloques: `DA`, `DN` y `DZ` (K·(3,26) = (67,113) ≡ (15,9)).
>   - Recorrí con Python los 26×26 dígrafos posibles en la planilla (A–Z sin Ñ, valores de la tabla de 27, mód 26). La cantidad de preimágenes por bloque cifrado va de 1 a 6: 24 bloques con 1, 265 con 2, 24 con 3, 11 con 4 y 1 con 6.
>   - También falla «todo bloque colisiona con el que tiene la segunda letra corrida en 13 lugares» (línea 244). Por ejemplo, `BB` = (1,1) tiene una sola preimagen, porque su pareja (1,14) es la `Ñ`, y la planilla la elimina en modo ℤ₂₆.
> - Qué sí vale: el argumento de las líneas 252-257 («exactamente dos») es correcto para ℤ₂₆² con el alfabeto A=0, …, Z=25.
> - Sugerencia: escribir «de al menos dos bloques» y aclarar que «exactamente dos» vale con el alfabeto correcto. Se podría agregar que, con la tabla de la planilla, `DADNDZ` da `OJOJOJ`.
> - Gravedad: media. Confianza: alta.
>
> **2. modulo3.tex:424-436 y tabla, fila D (líneas 146-151): el Caso D responde a medias la consigna 3.4**
> - Cita: «la inversión con numpy.linalg.inv […] la ejecutó Claude durante la auditoría de la planilla».
> - Qué falta: la consigna dice «Pedirle a la IA que invierta una matriz 3×3 utilizando funciones decimales estándar (como MINVERSA…)». Según el historial, nadie se lo pidió:
>   - Gemini sólo dio teoría (celda B71 de la hoja *Informe*: «extensión teórica»).
>   - Claude corrió NumPy por iniciativa propia (`historial-ia/2026-12-17_claude_b8c845f7.md:398`: «la IA sólo dio la explicación teórica, así que corrí la inversión decimal con NumPy»).
>   - Tampoco se probó `MINVERSE` en la planilla, que es la herramienta auditada y la función que nombra la consigna.
>   - El Caso D es el único sin captura de evidencia, y la sección 4 de la consigna pide capturas.
> - Sugerencia: pedirle a Gemini, en la misma planilla, `MOD(MINVERSE(M), 27)` sobre un rango de 3×3 y capturar el resultado. Si no, al menos declarar explícitamente que el pedido lo cubrió Claude y no la herramienta auditada.
> - Gravedad: media (punto de la consigna cumplido a medias). Confianza: media.
>
> **3. modulo3.tex:75-77: no todo «el cifrado» daría `#NAME?`**
> - Cita: «el inverso del determinante, la inversa K⁻¹, el cifrado y el descifrado dan #NAME?».
> - Qué está mal: los vectores cifrados (B24:G25) usan sólo `MOD` y `MMULT`. Sus entradas salen de E19, que en la exportación queda fija en `SEGURIDADX` por el `IFERROR`, así que se calculan bien. Sólo la cadena cifrada H22 (`TEXTJOIN`) daría `#NAME?`.
> - Sugerencia: escribir «el texto cifrado».
> - Gravedad: baja. Confianza: media (razonado a partir de las fórmulas, sin abrir el archivo en Excel).
>
> **4. modulo3.tex:401-403: no es así como reaccionaría la planilla**
> - Cita: «una búsqueda del inverso como la de la celda F9 no lo encontraría, y la clave parecería no invertible».
> - Qué está mal: en la planilla, la validez la decide F7 (`GCD`), no F9. Si F9 no encuentra el inverso, `MATCH` da `#N/A` y F8 seguiría diciendo «VÁLIDA». Además, `GCD` de un número negativo da `#NUM!` en Excel y en Sheets.
> - Sugerencia: «la búsqueda fallaría con un error».
> - Gravedad: baja. Confianza: media.
>
> ### Lo que verifiqué y dio bien
>
> **Caso A**
> - det(K) = 14; mcd(14,27) = 1; mcd(14,26) = 2; 14⁻¹ ≡ 2 (mód 27); 2·adj(K) ≡ (8 23; 21 10).
> - Los cinco bloques de la tabla de bloques (KP y C) están bien: `VSRUYFOJJX`, que se descifra como `SEGURIDADX`.
> - Con m = 26 y la tabla de 27 letras: `YUTXCIOJLB` y `OJOJ`. Con A–Z: `USSUXFPJJX` y `PJPJ`.
> - K(3,13) = (41,61); el núcleo mód 26 es {0, (0,13)}; (13,0) y (13,13) dan (13,13).
>
> **Caso B**
> - S·P_b = (243,162) ≡ 0; `AADY` se cifra como `AAAA`.
> - El núcleo es {(12y, y)}, con 27 vectores; y = 25 da x = 3; la imagen tiene 27 bloques.
>
> **Caso C**
> - −7 ≡ 20; Euclides y Bézout (3·27 − 4·20 = 1); 20⁻¹ = 23 (460 = 17·27 + 1).
> - N⁻¹ = (11 20; 12 19); N·N⁻¹ = (82 135; 81 136).
> - `ESJUVFGJRX` se descifra como `SEGURIDADX`; MOD(−115, 27) = 20.
> - Con 4·adj(N) = (16 7; 15 8) ≡ −N⁻¹ y N·(16 7; 15 8) ≡ −I, la S vuelve como I.
>
> **Caso D** (con fracciones exactas; NumPy no está instalado acá, pero el revisor anterior ya había comprobado esa salida)
> - adj(M), 4·adj(M) ≡ (16 23 4; 23 8 19; 4 19 9) y M·M⁻¹ = (55 54 27; …) ≡ I₃.
> - Las entradas decimales de la inversa, X redondeada = diag(1,0,1) con det X = 0, y M·X mód 27.
> - MP = (42,45,10), C = (15,18,10), (7,4286; 0,1429; 9,8571), j = (1,1,0), adj·j = (3,1,−1), y (694, 679, 492) ≡ `SEG`.
>
> **Planilla** (descomprimí los dos .xlsx y leí el XML)
> - Todas las fórmulas de la Tabla de fórmulas (F5, F6, F7, F9, B13:C14, D13:E14, F13:G14, B22:G23, B24:G25, B33:G34) coinciden con la hoja.
> - Coinciden también los mensajes que cita el texto: «VÁLIDA (Invertible)», «NO VÁLIDA (No invertible)», «N/A», «NO INVERTIBLE», «IDENTIDAD CORRECTA», «BLOQUEADO: K no es invertible en ℤ26» y «COINCIDE (100%)».
> - B5 tiene una lista desplegable «26,27»; la hoja de alfabeto tiene Ñ = 14, O = 15 y Z = 26, en las filas 2 a 28.
> - La fórmula de E19 está dentro de `DUMMYFUNCTION`; G24 y G33 tienen `ref` de una sola celda.
> - La copia para Excel agrega `_xlfn.` y `cm="1"` en H22 y H31, y extiende G24:G25 y G33:G34.
> - Regeneré la copia con `planilla_excel.py` y es idéntica byte a byte a la del repo. El caso de 12 letras, `CRIPTOGRAFIA`, da `SXRHVMMJKTNX`.
>
> **Capturas**
> - Las seis capturas (`caso-a-mod27.png`, `caso-a-mod26.png`, `caso-a-mod26-colision.png`, `caso-b.png`, `caso-c.png` y `hallazgo-alfabeto-26.png`) coinciden en todos los valores con el texto y con el recálculo.
>
> **Hoja *Informe* y bitácora**
> - La cita de B70 es literal, B71 dice «extensión teórica» y el M⁻¹ de la IA (G68) coincide.
> - Hallazgos 2 y 3: verifiqué `QGDNAXJGDV`, `OEAIXWJGAR`, `ÑLHV`, `ZORRO` → `AORROX`, `RQQRUCPJNF` con el alfabeto que tiene «_», `VIKXYCLUDZ` y `DZ` → (252,168) ≡ `JG`. También que D77 y F77 están vacías y que E76, G76 y E78 tienen los valores viejos.
> - Las referencias cruzadas son coherentes: la inversa del punto 2.2, el argumento de paridad del 1.1, `teo:invertibilidad` y las conversaciones 3 y 4 del anexo.
>
> Los scripts que usé están en `<scratchpad>/rev-m3/`. No edité ningún archivo del repo.

---

## Subagente 4: Revisar bitácora, anexo, consigna

- **Parte revisada:** `informe/secciones/3-bitacora.tex`, `4-anexo.tex`, `historial-ia/` y el cumplimiento de la consigna en todo `informe/`
- **Modelo:** `claude-opus-5-5`
- **Inicio y fin:** 17:41 a 17:48 (UTC-0300), 45 llamadas a herramientas
- **Identificador:** `a64926525e436c1bc`

**Pedido de la sesión principal**

> Sos revisor de un trabajo práctico universitario de Matemática Discreta sobre el cifrado de Hill (LaTeX, en español rioplatense). Repo: .
>
> Tu parte tiene dos ejes:
>
> **A. Bitácora de auditoría y anexo de trazabilidad**: `informe/secciones/3-bitacora.tex` y `informe/secciones/4-anexo.tex`, contra las conversaciones guardadas en `historial-ia/` (lee también `historial-ia/README.md`). Verificá:
> - Que cada cita textual de la IA o de un prompt en la bitácora aparezca así en el archivo del historial correspondiente, con la fecha y hora que se le atribuye, y con el modelo correcto.
> - Que cada hallazgo tenga lo que pide la consigna para la bitácora (leé la consigna) y que el "error detectado" sea de verdad un error (si hay cuentas, rehacelas con `python3 -I`; scripts sólo en <scratchpad>/rev-bit/).
> - Que el anexo liste todas las conversaciones de `historial-ia/` que corresponden (con nombres de archivo, fechas, herramientas y temas correctos) y que lo que dice sobre lo que se quitó coincida con `historial-ia/README.md`.
>
> **B. Cumplimiento de la consigna en todo el informe**: leé `consigna/TP_Final_Matematica_Discreta.pdf` completo y hacé una lista de cada requisito (puntos de cada módulo, formato, carátula, orden de las secciones, evidencias, cantidad de errores en la bitácora, entrega, integrantes, etc.). Para cada uno, buscá dónde se cumple en `informe/` (`main.tex`, `secciones/`, `datos.tex`, `secciones/0-caratula.tex`). Reportá sólo lo que falte o se cumpla a medias. Buscá también marcadores `\pendiente`, TODO o texto provisorio que haya quedado.
>
> Ya hubo una revisión anterior: lo que encontró y se corrigió está en la tabla de `historial-ia/2026-12-18_claude_subagentes.md` (sección "Bitácora, anexo y transversal", ítems 4.1 a 4.19, y S.1). No vuelvas a reportar eso. Después de esa revisión se agregaron el Hallazgo 1 (experimento 2.3) y el Hallazgo 4 (ocho "claves" en el 4.1) a la bitácora y se cambió el anexo; revisalos con especial cuidado.
>
> Ya se sabe que el grupo es de 2 integrantes cuando la consigna pide 3 o 4, y que falta la fecha de la conversación con Codex: no los reportes.
>
> NO edites ningún archivo del repo. Sólo leé y verificá.
>
> Entregá como respuesta final una lista de hallazgos (máximo 15, los más importantes primero). Para cada uno: `archivo:línea`, la cita textual corta, qué está mal, la evidencia (por ejemplo la línea del historial que dice otra cosa, o el texto de la consigna), gravedad (alta = requisito de la consigna sin cumplir o cita falsa; media = imprecisión o inconsistencia; baja = redacción) y tu confianza (alta/media). Agregá la lista de requisitos de la consigna con dónde se cumple cada uno.

**Informe final del subagente**

> ## Revisión de la bitácora, el anexo y el cumplimiento de la consigna
>
> No edité nada del repo. Rehíce todas las cuentas de la bitácora con `python3 -I`, con el script `<scratchpad>/rev-bit/check.py`, y **todas dan bien**:
> - **Hallazgo 1:** GDEZ, OJVM, la inversa (17 21; 16 22), PJTJ y sus cuatro preimágenes, y LUPX con (335, 426) y (367, 510).
> - **Hallazgo 2:** QGDNAXJGDV / OEAIXWJGAR, ÑLHV, YUTXCIOJLB / USSUXFPJJX.
> - **Hallazgo 3:** RQQRUCPJNF, VIKXYCLUDZ, (252, 168) ≡ JG.
> - **Hallazgo 4:** det K = 441 ≡ 25; D₁ = 975, D₂ = −3549, D₃ = 2301, los tres ≡ 13. Recorrí las 8 soluciones de KP ≡ C: 4 tienen det ≡ 25 y 4 tienen det ≡ 12.
>
> Las citas de los Hallazgos 1 y 4 que vienen de la conversación coinciden textualmente con el historial, con la fecha, la hora y el modelo que se les atribuyen. También coinciden las de los Hallazgos 2 y 3, y las cadenas de la planilla. Lo que sigue son sólo los problemas.
>
> ### Hallazgos (del más importante al menos)
>
> **1. `informe/secciones/4-anexo.tex:10-12, 17-20` y `historial-ia/README.md:9`.** Se quitó una conversación entera sobre el TP sin declararlo.
> - **Gravedad:** alta. **Confianza:** alta.
> - **Qué dice el informe:** «enlaza todas las conversaciones mantenidas con modelos de IA sobre los temas del trabajo», y «se quitaron sólo los intercambios operativos».
> - **Qué está mal:** se borró la conversación `eb4c39c5` (Claude Opus 5.5, 18/12 16:09).
>   - Es un intento del 2.1/2.3: el prompt es «Podes ayudarme a resolver este punto solo con la información que tenes en esta ventana de chat?», con la imagen de la consigna, y el modelo da OJVM.
>   - Está en el checkpoint de git `3dd4657`.
>   - El README sólo declara que se excluyeron las conversaciones de configuración del repositorio y los intercambios operativos. No dice nada de esta.
> - **El propio historial la delata:**
>   - `2026-12-18_claude_subagentes.md:768` y `:1092`;
>   - `2026-12-18_claude_6a1ff3fd.md:33`, `:83` y `:175-176`;
>   - `6a1ff3fd.md:193`, con el prompt «Agrega solo el chat que no pedi que se borre».
> - **No es el ítem 4.1:** aquel era «falta en el anexo». Lo nuevo es que el anexo y el README afirman algo falso sobre lo que se quitó.
>
> **2. `historial-ia/README.md:9` y `3-bitacora.tex:138-142`.** Entre los intercambios borrados como «operativos» hay trabajo sobre el informe y sobre la evidencia.
> - **Gravedad:** alta. **Confianza:** alta.
> - **Qué dice el README:** que se borraron pedidos que «no tratan los temas del TP ni la redacción del informe».
> - **Evidencia** (diff del commit `a748d36`, `b8c845f7`):
>   - **18/12 14:37:** Claude agrega 4 figuras a los Hallazgos 2 y 3 y verifica que ninguna fórmula usa la columna «Disponible en ℤ₂₆».
>   - **En esa misma respuesta, retoca la captura de evidencia** `hallazgo2-alfabeto.png`: «había un cartel de Excel ("Nam…") tapando el borde de la tabla. Lo borré».
>   - **14:43 y 14:48:** arregla H22 y H31 de la copia para Excel con la que se sacaron las capturas.
>   - **15:31:** reescribe el párrafo «Método» del Módulo 3 y crea la copia y el script.
> - **Qué falta:** el epígrafe de la figura no menciona el retoque.
>
> **3. `informe/datos.tex:11`.** Con esa fecha de mesa, el plazo de entrega ya venció.
> - **Gravedad:** alta. **Confianza:** media, porque depende de si el 21/12 es la mesa o la fecha de entrega.
> - **Qué dice:** «Lunes 21 de diciembre de 2026».
> - **Qué está mal:** la consigna (sección 4) pide entregar «con al menos 96 horas de antelación». 96 horas antes del lunes 21/12 es el jueves 17/12, y hoy es 18/12.
> - **Antecedentes:** ya lo advirtió `6a1ff3fd.md:125`, pero no figura en la tabla 4.x. El checklist de `README.md:132` lo marca [x] sin observarlo.
> - **Además:** el usuario dijo «La fecha de la presentación es el Lunes que viene» (`6a1ff3fd.md:104`), que puede referirse a la defensa y no a la mesa.
>
> **4. `3-bitacora.tex:333-336`.** Dos citas del Hallazgo 4 no están en el historial.
> - **Gravedad:** media. **Confianza:** alta.
> - **Qué cita:** «Texto que escribió en el informe (17/12, 16:24)»: «…de las otras siete» y «de ahí salen las 2³ = 8 claves posibles».
> - **Qué está mal:** esas frases no aparecen en la respuesta de las 16:24 (`b8c845f7.md:166-186`). Sólo están en el commit `3687e0d` (17/12 16:27), en `modulo4.tex:102-104` y `:131`. Son literales, pero no se pueden rastrear desde el anexo. Habría que citar el commit o aclarar de dónde salen.
> - **Menor:** «Empieza así» y «Termina con» no son exactos.
>   - La respuesta abre con «La idea en una frase: para sacar K hay que "dividir"…» (`:89`).
>   - Cierra con «¿Lo paso al informe…?» (`:151`).
>
> **5. `3-bitacora.tex:23-24` y `modulo2.tex:271-272`.** El experimento sí tenía acceso al repositorio.
> - **Gravedad:** media. **Confianza:** alta en lo del repositorio, media en lo de la memoria.
> - **Qué dice el informe:** «abierta para el experimento, sin el enunciado ni el repositorio».
> - **Evidencia:**
>   - `8e2fbb1e` es una sesión de Claude Code (T3 Code) abierta sobre el repo, y su registro lo generó el hook del repo.
>   - El propio modelo dice «no la busqué en el repo» (`8e2fbb1e.md:30`).
>   - El README del historial dice que la consigna está en el repo justamente «para que los modelos… tengan acceso».
>   - La memoria automática del proyecto resume el TP.
> - **Cómo corregirlo:** fue «con la indicación de usar sólo el chat», no una conversación sin el repositorio.
>
> **6. `3-bitacora.tex:59-62` (Hallazgo 1) y `4-anexo.tex:53-56, 61-63`.** La verificación del Hallazgo 1 se le atribuye al grupo, pero la hizo Claude.
> - **Gravedad:** media. **Confianza:** media.
> - **Qué dice la bitácora:** «Revisamos las dos respuestas paso a paso… Todas las cuentas son correctas».
> - **Evidencia:** la verificación y el recuadro de corrección (PJTJ, LUPX) los escribió Claude en la conversación 5: «Verifiqué todas las cuentas con Python» (`6a1ff3fd.md:210-212, 237-241`). Es el mismo patrón que el ítem 3.1 (NumPy).
> - **El anexo tampoco lo refleja:**
>   - La fila 5 no menciona que en esa conversación se redactaron el Hallazgo 1 y la conclusión del 2.3, ni las correcciones de la presentación y de la planilla para Excel.
>   - La fila 6 sugiere que el Hallazgo 1 sale de la conversación 6.
>
> **7. `historial-ia/2026-12-18_claude_8e2fbb1e.md:139` (y `b8c845f7.md:27, 366`).** Los prompts citados se editaron a mano y eso no está declarado.
> - **Gravedad:** media. **Confianza:** alta.
> - **Qué dice el registro:** «(Adjunto: image.png, captura de la matriz clave asignada K = (5 2; 3 4))».
> - **Qué está mal:** según el diff de `a748d36`, el original era `[Image: image.png; ref=…]` más una ruta local. La descripción la agregó alguien después, dentro de un prompt citado. También se reemplazaron los enlaces de imágenes por «(Imagen: captura…)».
> - **Contradicción:** el README y el anexo dicen «registro generado automáticamente» y que sólo se quitaron intercambios.
> - **Por qué importa para el 2.3:** la imagen no está en el anexo, así que no se puede comprobar que mostraba sólo K y no la tabla con la Ñ.
>
> **8. `modulo3.tex:424-437, 455-496` (Caso D).** La evidencia del Caso D no es rastreable.
> - **Gravedad:** media. **Confianza:** alta.
> - **Qué pide la consigna:**
>   - 3.4: «Pedirle a la IA que invierta una matriz 3×3».
>   - Sección 4: «capturas de evidencia».
> - **Qué está mal:**
>   - El Caso D no tiene captura.
>   - El programa y la salida de NumPy no aparecen en el historial: la conversación 3 sólo dice «corrí la inversión decimal con NumPy» (`b8c845f7.md:398`).
>   - Ningún prompt le pidió a la IA esa inversión.
>
> **9. `3-bitacora.tex:53-57` y `modulo2.tex:285-295`.** El punto 2.3 se cumple a medias.
> - **Gravedad:** media. **Confianza:** media.
> - **Qué pide la consigna:** documentar «qué resultado arrojó y por qué dicho resultado resulta matemáticamente indescifrable».
> - **Qué hay en el informe:** el error no se produjo («Error detectado. Ninguno»), y la imposibilidad de descifrar se muestra con un resultado hipotético (PJTJ).
> - **Qué no se probó:** otro modelo (ChatGPT, Gemini) ni otro prompt. Está bien documentado, pero el tribunal puede considerarlo incompleto.
>
> **10. `4-anexo.tex:1-7, 69-70`, `informe/anexo-ia/README.md` y `README.md:117`.** Queda una plantilla vieja que contradice lo que se hizo.
> - **Gravedad:** baja. **Confianza:** alta.
> - **Qué dicen:** «Exportar cada conversación a PDF… `\includepdf`», con el ejemplo `01_2026-12-13_chatgpt_modulo2.pdf`.
> - **Qué está mal:** no hay ningún PDF y el anexo usa enlaces a Markdown editado por el grupo.
> - **Además:** para Codex y Gemini no hay un enlace compartido desde la propia plataforma, que es lo que la consigna acepta como verificable.
>
> **11. `historial-ia/README.md:3`.** El README del historial se contradice.
> - **Gravedad:** baja. **Confianza:** alta.
> - **Qué dice:** «Registro de las conversaciones con Claude… Se genera solo desde la transcripción».
> - **Qué está mal:** la carpeta incluye Codex, Gemini y el archivo de subagentes, que se agregaron a mano. Además, los registros de Claude se editaron a mano (ítems 2 y 7).
>
> ### Requisitos de la consigna y dónde se cumplen
>
> | Requisito | Dónde | Estado |
> |---|---|---|
> | Trazabilidad completa en el Anexo: enlace o exportación íntegra de todas las conversaciones | `4-anexo.tex` | **A medias** (ítems 1, 2, 7 y 10; fecha de Codex ya conocida) |
> | Bitácora con al menos 2 hallazgos (errores, omisiones o fallos, cómo se detectaron y corrigieron) | `3-bitacora.tex`, Hallazgos 2, 3 y 4 | Cumple |
> | Bitácora con la respuesta original del modelo y la corrección del grupo | Cajas `respuestaIA` y `correccion` | Cumple; la atribución del Hallazgo 1 es dudosa (ítem 6) |
> | Dominio conceptual / defensa | No aplica al PDF | — |
> | 1.1 Teorema con Bézout y K·adj(K) | `modulo1.tex:8` | Cumple |
> | 1.2 \|GL₂\| en ℤ₂₆ y ℤ₂₇ (columnas independientes y TCR) y fuerza bruta | `modulo1.tex:580-`, `:659`, `:711` | Cumple |
> | 2.1 Cifrado de DATO | `modulo2.tex:32` | Cumple |
> | 2.2 K⁻¹ por adjunta, inverso del determinante, K·K⁻¹ ≡ I y descifrado | `modulo2.tex:112`, `:173` | Cumple |
> | 2.3 Experimento documentado en la bitácora | `modulo2.tex:248`, Hallazgo 1 | **A medias** (ítems 5 y 9) |
> | Módulo 3: herramienta obtenida de la IA o planilla | `modulo3.tex:18` | Cumple |
> | 3.1 Caso A | `modulo3.tex:157` | Cumple, con capturas |
> | 3.2 Caso B | `modulo3.tex:274` | Cumple, con captura |
> | 3.3 Caso C | `modulo3.tex:333` | Cumple, con captura |
> | 3.4 Caso D | `modulo3.tex:415` | **A medias** (ítem 8) |
> | Tabla comparativa con entradas, resultados, capturas y justificación | `modulo3.tex:97` | Cumple |
> | 4.1 Diagnóstico de singularidad | `modulo4.tex:16` | Cumple |
> | 4.2 Ventana deslizante, P⁻¹ y K ≡ C·P⁻¹ | `modulo4.tex:152` | Cumple |
> | Un único PDF `Apellido1_Apellido2_TPFinal_Hill.pdf` | CI: `Falcone_Castro_TPFinal_Hill.pdf` | Cumple |
> | Entrega 96 h antes de la mesa | `datos.tex:11` | **Vencida** si la mesa es el 21/12 (ítem 3) |
> | Cuatro secciones en el orden de la consigna (1 con la carátula, 2, 3, 4) | `main.tex:17-41` | Cumple |
> | Carátula institucional | `0-caratula.tex` (universidad, carrera, materia, título, integrantes, docentes, instancia, mesa) | Cumple |
> | Grupo de 3 a 4 integrantes | — | Ya conocido, no se reporta |
> | Sin `\pendiente` ni TODO | Sólo `4-anexo.tex:38`, la fecha de Codex (ya conocida) | No hay otros. Todas las figuras de `\captura` existen y no hay TODO ni texto provisorio en lo que se compila; las únicas plantillas viejas están en comentarios (ítem 10) |
