# Conversación con Codex · Módulo 2

- **Herramienta:** Codex (OpenAI)
- **Modelo:** no figura en la exportación
- **Conversación de:** Sofia Castro
- **Fecha:** no figura en la exportación. Se agregó al repositorio el 17/12/2026.
- **Tema:** Módulo 2: cifrado de `DATO` (2.1), inversa de K y descifrado (2.2) y primer intento del experimento sin Ñ (2.3)

Exportación completa de la conversación, sin cambios, tal como la compartió Sofia (`Sofi.txt`). No la genera `herramientas/historial_ia.py`: se agregó a mano. Los prompts aparecen como citas (`>`); los bloques desplegables «previous message» son mensajes intermedios del modelo.

**Punto 2.3:** el prompt «Cifrá la palabra DATO con la matriz K…» se mandó en esta misma conversación, cuando el modelo ya tenía la tabla del alfabeto con Ñ y el repositorio. Por eso usó ℤ₂₇ y el intento no sirve como contraste (ver el informe, punto 2.3).

---

# Resolver TP de cifrado de Hill

> Estoy resolviendo el TP integrador de Matemática Discreta sobre cifrado de Hill. Ayudame a comprender el problema y resolverlo paso a paso. Explicá qué definiciones y teoremas usás, mostrá las operaciones intermedias y verificá el resultado de forma independiente. Trabajá con aritmética modular exacta, normalizá los residuos y no supongas convenciones que el enunciado no indique. Si falta información o hay más de una interpretación, señalalo antes de calcular. Cerrá con preguntas breves para comprobar que puedo explicar la solución por mi cuenta.
>
> Te comparto el repositorio que estamos usando ahora mismo [@GitHub](plugin://github@openai-curated-remote) [https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica](https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica)

<details><summary>1 previous message</summary>

> Voy a revisar el enunciado y los archivos del repositorio primero; después voy a separar los datos explícitos de las convenciones que podrían faltar y resolver cada parte con cuentas modulares comprobables.
</details>

Revisé el repositorio. El TP tiene varios módulos —desde contar matrices invertibles hasta criptoanalizar un mensaje—, así que no hay un único cálculo que resuelva todo. Para empezar, tomo el **Módulo 2**, cuyos datos están especificados en el informe: alfabeto español de 27 símbolos, con A=0,…,N=13, Ñ=14,…,Z=26; clave \(K=\begin{pmatrix}5&2\\3&4\end{pmatrix}\); y bloques columna. Con esas convenciones, **no hace falta suponer cómo agrupar ni cómo numerar las letras**. [Consigna e informe del TP](https://github.com/AleFalcone27/Trabajo-Practico-Integrador-Criptografia-Algebraica)

## 2.1. Cifrar «DATO»

La regla de Hill indicada es \(C=KP\pmod{27}\). Se reemplaza cada letra por su número y se agrupa en pares consecutivos como vectores columna.

- «DA» corresponde a \(P_1=\begin{pmatrix}3\\0\end{pmatrix}\).
- «TO» corresponde a \(P_2=\begin{pmatrix}20\\15\end{pmatrix}\).

Para el primer bloque:

\[
KP_1=
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}3\\0\end{pmatrix}
=
\begin{pmatrix}15\\9\end{pmatrix}
\pmod{27}.
\]

Los residuos ya están normalizados entre 0 y 26. En la tabla del alfabeto, \(15=\text{O}\) y \(9=\text{J}\), así que «DA» se cifra como **OJ**.

Para el segundo bloque:

\[
KP_2=
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}20\\15\end{pmatrix}
=
\begin{pmatrix}130\\120\end{pmatrix}
\equiv
\begin{pmatrix}22\\12\end{pmatrix}
\pmod{27},
\]

pues \(130=4\cdot27+22\) y \(120=4\cdot27+12\). Como \(22=\text{V}\) y \(12=\text{M}\), «TO» se cifra como **VM**.

Por tanto, el criptograma es **OJVM**.

## 2.2. Invertir la clave y descifrar

Para una matriz \(2\times2\), \(\det(K)=ad-bc\). En este caso:

\[
\det(K)=5\cdot4-2\cdot3=14.
\]

Una matriz es invertible módulo \(n\) si y solo si su determinante es coprimo con \(n\). Aquí \(\gcd(14,27)=1\), así que existe \(K^{-1}\) módulo 27.

Buscamos el inverso de 14 módulo 27. Como \(14\cdot2=28\equiv1\pmod{27}\), se tiene \(14^{-1}\equiv2\). La adjunta de \(K\) es

\[
\operatorname{adj}(K)=
\begin{pmatrix}4&-2\\-3&5\end{pmatrix}.
\]

Por el teorema de la adjunta:

\[
K^{-1}\equiv 14^{-1}\operatorname{adj}(K)
=2\begin{pmatrix}4&-2\\-3&5\end{pmatrix}
=\begin{pmatrix}8&-4\\-6&10\end{pmatrix}
\equiv
\begin{pmatrix}8&23\\21&10\end{pmatrix}
\pmod{27}.
\]

**Verificación independiente de la inversa:** multiplicamos \(K\) por la matriz obtenida:

\[
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}8&23\\21&10\end{pmatrix}
=
\begin{pmatrix}82&135\\108&109\end{pmatrix}
\equiv
\begin{pmatrix}1&0\\0&1\end{pmatrix}
\pmod{27}.
\]

En efecto, \(82\equiv1\), \(135\equiv0\), \(108\equiv0\) y \(109\equiv1\pmod{27}\).

Ahora desciframos cada bloque del criptograma:

\[
K^{-1}\begin{pmatrix}15\\9\end{pmatrix}
=
\begin{pmatrix}8\cdot15+23\cdot9\\21\cdot15+10\cdot9\end{pmatrix}
=
\begin{pmatrix}327\\405\end{pmatrix}
\equiv
\begin{pmatrix}3\\0\end{pmatrix}
\pmod{27},
\]

que corresponde a «DA». Para el segundo:

\[
K^{-1}\begin{pmatrix}22\\12\end{pmatrix}
=
\begin{pmatrix}8\cdot22+23\cdot12\\21\cdot22+10\cdot12\end{pmatrix}
=
\begin{pmatrix}452\\582\end{pmatrix}
\equiv
\begin{pmatrix}20\\15\end{pmatrix}
\pmod{27},
\]

que corresponde a «TO». Se recupera **DATO**. Como segundo control, al volver a cifrar ambos bloques se obtienen \(15,9\) y \(22,12\), es decir, el criptograma **OJVM**.

El repositorio también incluye otros puntos y casos de prueba. Para resolverlos sin inventar datos, conviene tomar sus enunciados concretos uno por vez; este primer cálculo se limita a los puntos 2.1 y 2.2.

**Preguntas para comprobar tu explicación:**

1. ¿Por qué alcanza con probar que \(\gcd(\det K,27)=1\) para saber que \(K\) tiene inversa?
2. ¿Cómo comprobarías que \(14^{-1}\equiv2\pmod{27}\)?
3. ¿Por qué en el segundo bloque se reducen \(452\) y \(582\) a residuos entre 0 y 26?

> **Ayudame a resolver el modulo numero 2 del TP integrador de Matemática Discreta sobre cifrado de Hill. Esta es la consigna completa: MÓDULO 2  |  Resolución Analítica Controlada en ℤ₂₇&#x20;**\
> **B&#x20;**\
> **Considerando el alfabeto español estándar de 27 símbolos (ℤ₂₇) definido en la siguiente tabla de&#x20;**\
> **equivalencias y la matriz clave K:&#x20;**\
> **A&#x20;**\
> **C&#x20;**\
> **D&#x20;**\
> **E&#x20;**\
> **F&#x20;**\
> **G&#x20;**\
> **H&#x20;**\
> **I&#x20;**\
> **J&#x20;**\
> **K&#x20;**\
> **L&#x20;**\
> **M&#x20;**\
> **N&#x20;**\
> **0&#x20;**\
> **1&#x20;**\
> **2&#x20;**\
> **3&#x20;**\
> **4&#x20;**\
> **5&#x20;**\
> **6&#x20;**\
> **7&#x20;**\
> **8&#x20;**\
> **9&#x20;**\
> **10&#x20;**\
> **11&#x20;**\
> **12&#x20;**\
> **13&#x20;**\
> **Ñ&#x20;**\
> **O&#x20;**\
> **P&#x20;**\
> **Q&#x20;**\
> **R&#x20;**\
> **S&#x20;**\
> **T&#x20;**\
> **U&#x20;**\
> **V&#x20;**\
> **W&#x20;**\
> **X&#x20;**\
> **14&#x20;**\
> **Y&#x20;**\
> **Z&#x20;**\
> **—&#x20;**\
> **15&#x20;**\
> **16&#x20;**\
> **17&#x20;**\
> **18&#x20;**\
> **19&#x20;**\
> **20&#x20;**\
> **21&#x20;**\
> **22&#x20;**\
> **23&#x20;**\
> **24&#x20;**\
> **Matriz clave asignada:     𝑲 = (𝟓 𝟐**\
> **𝟑 𝟒) &#x20;**\
> **25&#x20;**\
> **26&#x20;**\
> **—&#x20;**\
> **2.1. Cifrado manual por bloques: Cifrar analíticamente la palabra "DATO" agrupándola en dos vectores&#x20;**\
> **columna de dimensión 2 × 1 en ℤ₂₇, dejando asentadas todas las operaciones matriciales y&#x20;**\
> **reducciones modulares intermedias.&#x20;**\
> **2.2. Inversión modular y descifrado: Obtener explícitamente 𝐾⁻¹ (𝑚ó𝑑 27) mediante la matriz adjunta y&#x20;**\
> **el inverso multiplicativo modular de su determinante. Verificar que 𝐾 · 𝐾⁻¹ ≡ 𝐼 (𝑚ó𝑑 27) y&#x20;**\
> **descifrar el criptograma obtenido para recuperar el texto plano original.&#x20;**\
> **2.3. Experimento de contraste con IA: Solicitar a un modelo de IA que resuelva el punto 2.1 sin indicarle&#x20;**\
> **explícitamente que el alfabeto incluye la letra Ñ. Documentar en la Bitácora de Auditoría Crítica qué&#x20;**\
> **alfabeto asumió el modelo, qué resultado arrojó y por qué dicho resultado resulta matemáticamente&#x20;**\
> **indescifrable.**
>
> Primero, identificá los datos y las convenciones que el enunciado especifica: alfabeto y correspondencia letra-número, módulo, tamaño de bloques, orientación de los vectores, forma de multiplicar la matriz, tratamiento de espacios y puntuación, y relleno de bloques incompletos. **No supongas las que falten:** señalá qué dato falta y cómo cambia la resolución según las interpretaciones posibles.
>
> Después, explicá paso a paso las definiciones y teoremas necesarios. Mostrá las operaciones matriciales y aritméticas con exactitud; reducí cada resultado a su residuo normalizado entre \\(0\\) y \\(m-1\\). Si necesitás invertir una matriz, comprobá que su determinante sea invertible módulo \\(m\\), calculá la inversa y verificá el producto con la identidad módulo \\(m\\).
>
> Al terminar, comprobá el resultado por un método independiente y explicá qué concluye esa comprobación. Cerrá con una respuesta ordenada que pueda estudiar y redactar con mis palabras, y haceme tres preguntas breves para comprobar que entendí el procedimiento. No ocultes pasos ni presentes una respuesta numérica sin justificarla.

# Módulo 2: resolución en \(\mathbb Z_{27}\)

## 1. Datos y convenciones del enunciado

El enunciado especifica:

- **Alfabeto y correspondencia:** los 27 símbolos españoles, numerados de A=0, B=1,…, N=13, Ñ=14,…, Z=26.
- **Módulo:** \(27\).
- **Clave:**
  \[
  K=\begin{pmatrix}5&2\\3&4\end{pmatrix}.
  \]
- **Bloques:** la palabra «DATO» se agrupa en dos bloques, cada uno representado por un vector columna de dimensión \(2\times1\).
- **Cifrado:** se multiplica por la matriz clave, es decir, \(C=KP\pmod{27}\).

No dice expresamente qué hacer con espacios o puntuación, ni cómo rellenar un bloque incompleto. Esos detalles **no afectan a «DATO»**, que tiene cuatro letras y no incluye espacios ni puntuación: se divide exactamente en «DA» y «TO», sin necesidad de relleno. Sí serían relevantes para otros textos. También existe una ambigüedad potencial en el orden de multiplicación de Hill, pero acá queda resuelta por la indicación de usar vectores columna y por la convención \(C=KP\).

## 2. Cifrado de «DATO»

La multiplicación de matrices se hace sumando los productos de cada fila de \(K\) por el vector columna. Después se reduce cada coordenada módulo 27, dejando su representante entre 0 y 26.

### Bloque «DA»

Según la tabla, D=3 y A=0:

\[
P_1=\begin{pmatrix}3\\0\end{pmatrix}.
\]

Entonces:

\[
C_1=KP_1=
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}3\\0\end{pmatrix}
=
\begin{pmatrix}
5\cdot3+2\cdot0\\
3\cdot3+4\cdot0
\end{pmatrix}
=
\begin{pmatrix}15\\9\end{pmatrix}
\pmod{27}.
\]

Ambos resultados ya están entre 0 y 26. El número 15 corresponde a O y el 9 a J. Por lo tanto, «DA» se cifra como **OJ**.

### Bloque «TO»

Según la tabla, T=20 y O=15:

\[
P_2=\begin{pmatrix}20\\15\end{pmatrix}.
\]

Entonces:

\[
C_2=KP_2=
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}20\\15\end{pmatrix}
=
\begin{pmatrix}
5\cdot20+2\cdot15\\
3\cdot20+4\cdot15
\end{pmatrix}
=
\begin{pmatrix}130\\120\end{pmatrix}.
\]

Reducimos cada coordenada:

\[
130=4\cdot27+22,\qquad 120=4\cdot27+12.
\]

Por tanto,

\[
C_2\equiv\begin{pmatrix}22\\12\end{pmatrix}\pmod{27}.
\]

Como 22 corresponde a V y 12 a M, «TO» se cifra como **VM**.

Juntando los dos bloques, el criptograma es:

\[
\boxed{\text{OJVM}}.
\]

## 3. Inversa modular de \(K\)

Una matriz cuadrada es invertible módulo \(m\) si y solo si su determinante es coprimo con \(m\). Si lo es, la inversa se calcula con

\[
K^{-1}\equiv \det(K)^{-1}\operatorname{adj}(K)\pmod m,
\]

donde \(\operatorname{adj}(K)\) es la transpuesta de la matriz de cofactores.

Primero calculamos el determinante:

\[
\det(K)=5\cdot4-2\cdot3=20-6=14.
\]

Como \(\gcd(14,27)=1\), el determinante tiene inverso módulo 27. Para encontrarlo, observamos que

\[
14\cdot2=28=1\cdot27+1,
\]

así que \(14^{-1}\equiv2\pmod{27}\).

La adjunta de una matriz \(2\times2\) se obtiene intercambiando los elementos de la diagonal principal y cambiando de signo los otros dos:

\[
\operatorname{adj}(K)=
\begin{pmatrix}4&-2\\-3&5\end{pmatrix}.
\]

Multiplicamos por el inverso del determinante y normalizamos las entradas:

\[
\begin{aligned}
K^{-1}
&\equiv 2\begin{pmatrix}4&-2\\-3&5\end{pmatrix}\\
&=\begin{pmatrix}8&-4\\-6&10\end{pmatrix}
\equiv\begin{pmatrix}8&23\\21&10\end{pmatrix}\pmod{27}.
\end{aligned}
\]

Así,

\[
\boxed{K^{-1}\equiv\begin{pmatrix}8&23\\21&10\end{pmatrix}\pmod{27}}.
\]

### Verificación de la inversa

Multiplicamos \(K\) por la inversa obtenida:

\[
\begin{aligned}
KK^{-1}
&=
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}8&23\\21&10\end{pmatrix}\\
&=
\begin{pmatrix}
5\cdot8+2\cdot21&5\cdot23+2\cdot10\\
3\cdot8+4\cdot21&3\cdot23+4\cdot10
\end{pmatrix}\\
&=
\begin{pmatrix}82&135\\108&109\end{pmatrix}\\
&\equiv
\begin{pmatrix}1&0\\0&1\end{pmatrix}\pmod{27}.
\end{aligned}
\]

En efecto, \(82=3\cdot27+1\), \(135=5\cdot27\), \(108=4\cdot27\) y \(109=4\cdot27+1\). El producto da la identidad módulo 27, como requiere la definición de matriz inversa.

## 4. Descifrado

Como \(C=KP\pmod{27}\) y \(K^{-1}K\equiv I\pmod{27}\), se recupera el texto plano mediante

\[
P=K^{-1}C\pmod{27}.
\]

### Descifrar «OJ»

O=15 y J=9, por lo que \(C_1=\begin{pmatrix}15\\9\end{pmatrix}\):

\[
\begin{aligned}
K^{-1}C_1
&=
\begin{pmatrix}8&23\\21&10\end{pmatrix}
\begin{pmatrix}15\\9\end{pmatrix}\\
&=
\begin{pmatrix}8\cdot15+23\cdot9\\21\cdot15+10\cdot9\end{pmatrix}
=
\begin{pmatrix}327\\405\end{pmatrix}\\
&\equiv
\begin{pmatrix}3\\0\end{pmatrix}\pmod{27},
\end{aligned}
\]

pues \(327=12\cdot27+3\) y \(405=15\cdot27\). Los valores 3 y 0 corresponden a D y A: se recupera «DA».

### Descifrar «VM»

V=22 y M=12, por lo que \(C_2=\begin{pmatrix}22\\12\end{pmatrix}\):

\[
\begin{aligned}
K^{-1}C_2
&=
\begin{pmatrix}8&23\\21&10\end{pmatrix}
\begin{pmatrix}22\\12\end{pmatrix}\\
&=
\begin{pmatrix}8\cdot22+23\cdot12\\21\cdot22+10\cdot12\end{pmatrix}
=
\begin{pmatrix}452\\582\end{pmatrix}\\
&\equiv
\begin{pmatrix}20\\15\end{pmatrix}\pmod{27},
\end{aligned}
\]

pues \(452=16\cdot27+20\) y \(582=21\cdot27+15\). Los valores 20 y 15 corresponden a T y O: se recupera «TO».

El descifrado devuelve **DATO**.

## 5. Comprobación independiente

Como control, se puede volver a cifrar el texto recuperado, en vez de usar la inversa:

\[
K\begin{pmatrix}3\\0\end{pmatrix}
=\begin{pmatrix}15\\9\end{pmatrix}
\quad\text{y}\quad
K\begin{pmatrix}20\\15\end{pmatrix}
=\begin{pmatrix}130\\120\end{pmatrix}
\equiv\begin{pmatrix}22\\12\end{pmatrix}\pmod{27}.
\]

Eso produce los bloques «OJ» y «VM», es decir, **OJVM**, el mismo criptograma obtenido antes. Esta comprobación confirma que el cifrado de «DATO» y el descifrado son coherentes entre sí.

## 6. Experimento de contraste con IA

El punto 2.3 no pide calcular otro cifrado: pide registrar qué ocurre al solicitarle a una IA el punto 2.1 **sin decirle explícitamente que el alfabeto incluye Ñ**. La respuesta depende del modelo consultado y de lo que efectivamente responda; por eso no se debe inventar el resultado. Para completar la bitácora, registrá el prompt exacto, la respuesta íntegra relevante y la correspondencia letra-número que usó el modelo.

El contraste que la consigna busca es que omitir la Ñ puede llevar a usar un alfabeto de 26 letras, por ejemplo A=0,…,Z=25 sin Ñ. Con esa interpretación, el módulo sería 26 en vez de 27. Para esta clave, \(\det(K)=14\) y \(\gcd(14,26)=2\), por lo que \(K\) no tiene inversa módulo 26. En consecuencia, ese cálculo no sería reversible en \(\mathbb Z_{26}\). No se puede afirmar cuál alfabeto asumió una IA concreta sin ver su respuesta.

### Resumen para estudiar

- La tabla da D=3, A=0, T=20 y O=15; los bloques columna son \((3,0)^T\) y \((20,15)^T\).
- Al aplicar \(C=KP\pmod{27}\), se obtiene **OJVM**.
- \(\det(K)=14\) y \(\gcd(14,27)=1\); por eso existe \(K^{-1}\pmod{27}\).
- La inversa es \(\begin{pmatrix}8&23\\21&10\end{pmatrix}\), y su producto con \(K\) da la identidad módulo 27.
- Descifrar los bloques devuelve **DATO**; recifrarlo vuelve a producir **OJVM**.
- El punto 2.3 requiere documentar una respuesta real de IA. Sin ese registro, el hallazgo específico queda pendiente.

### Preguntas de comprobación

1. ¿Por qué \(\gcd(14,27)=1\) garantiza que el determinante tiene inverso módulo 27?
2. ¿Cómo verificás que \(K^{-1}\) es realmente la inversa de \(K\)?
3. Si se usara módulo 26, ¿por qué no se podría descifrar con esta misma clave?

> Estoy resolviendo el punto 2.1 del TP integrador de Matemática Discreta sobre cifrado de Hill. Esta es la consigna completa:\
> **2.1. Cifrado manual por bloques: Cifrar analíticamente la palabra "DATO" agrupándola en dos vectores&#x20;**\
> **columna de dimensión 2 × 1 en ℤ₂₇, dejando asentadas todas las operaciones matriciales y&#x20;**\
> **reducciones modulares intermedias.&#x20;**
>
> Resolvelo paso a paso para que pueda estudiarlo y defenderlo oralmente. Antes de calcular, extraé los datos y las convenciones que la consigna establece. No agregues convenciones que no estén indicadas: si falta alguna relevante, señalala y explicá cómo afecta el resultado.
>
> Para cada bloque, mostrá la conversión de letras a números según la tabla dada, el vector columna, la multiplicación por la matriz y la reducción módulo \\(27\\), con residuos normalizados entre \\(0\\) y \\(26\\). Explicá las definiciones y propiedades matemáticas que uses. No omitas productos ni reducciones intermedias.
>
> Al final, comprobá el criptograma recalculando el cifrado desde el texto original. Separá claramente los cálculos, la justificación y la respuesta final. Cerrá con preguntas breves para comprobar si entendí el procedimiento. No afirmes haber verificado nada que no hayas calculado explícitamente.

## Datos y convenciones

La consigna establece que hay que:

- cifrar la palabra **DATO**;
- agruparla en dos vectores columna de tamaño \(2\times1\);
- trabajar en \(\mathbb Z_{27}\);
- usar la matriz clave y la tabla letra-número dadas en el TP. La tabla asigna A=0, B=1,…, N=13, Ñ=14,…, Z=26, y la clave es
  \[
  K=\begin{pmatrix}5&2\\3&4\end{pmatrix};
  \]
- dejar asentadas las operaciones matriciales y las reducciones módulo 27.

La consigna de este punto no especifica qué hacer con espacios, puntuación o bloques incompletos. No afectan este cálculo: «DATO» tiene cuatro letras, así que forma exactamente dos bloques de dos letras; no hay espacios ni puntuación que tratar, ni hace falta rellenar.

Usaré la regla de cifrado de Hill con vectores columna: \(C=KP\pmod{27}\). Los residuos se expresan entre 0 y 26.

## Cálculos

### Primer bloque: «DA»

Según la tabla, D=3 y A=0. El vector columna es

\[
P_1=\begin{pmatrix}3\\0\end{pmatrix}.
\]

Multiplicamos cada fila de \(K\) por la columna:

\[
\begin{aligned}
C_1
&=KP_1\\
&=\begin{pmatrix}5&2\\3&4\end{pmatrix}
  \begin{pmatrix}3\\0\end{pmatrix}\\
&=\begin{pmatrix}
5\cdot3+2\cdot0\\
3\cdot3+4\cdot0
\end{pmatrix}\\
&=\begin{pmatrix}15+0\\9+0\end{pmatrix}
=\begin{pmatrix}15\\9\end{pmatrix}.
\end{aligned}
\]

Reducimos coordenada por coordenada módulo 27:

\[
15=0\cdot27+15,\qquad 9=0\cdot27+9.
\]

Por lo tanto,

\[
C_1\equiv\begin{pmatrix}15\\9\end{pmatrix}\pmod{27}.
\]

Los residuos 15 y 9 corresponden a O y J. El bloque «DA» se cifra como **OJ**.

### Segundo bloque: «TO»

Según la tabla, T=20 y O=15. El vector columna es

\[
P_2=\begin{pmatrix}20\\15\end{pmatrix}.
\]

Multiplicamos:

\[
\begin{aligned}
C_2
&=KP_2\\
&=\begin{pmatrix}5&2\\3&4\end{pmatrix}
  \begin{pmatrix}20\\15\end{pmatrix}\\
&=\begin{pmatrix}
5\cdot20+2\cdot15\\
3\cdot20+4\cdot15
\end{pmatrix}\\
&=\begin{pmatrix}
100+30\\
60+60
\end{pmatrix}
=\begin{pmatrix}130\\120\end{pmatrix}.
\end{aligned}
\]

Reducimos cada coordenada:

\[
130=4\cdot27+22,\qquad 120=4\cdot27+12.
\]

Así,

\[
C_2\equiv\begin{pmatrix}22\\12\end{pmatrix}\pmod{27}.
\]

Los residuos 22 y 12 corresponden a V y M. El bloque «TO» se cifra como **VM**.

## Justificación matemática

Un vector columna representa las dos letras de un bloque mediante sus valores numéricos. La multiplicación por la matriz clave combina esos valores en cada fila. Trabajar módulo 27 significa que cada resultado se reemplaza por su resto al dividirlo por 27; por eso 130 se reemplaza por 22 y 120 por 12. Los restos normalizados pertenecen a \(\{0,1,\ldots,26\}\) y se vuelven a traducir a letras usando la misma tabla.

## Comprobación recalculando desde «DATO»

Volvemos a aplicar la clave a los dos vectores del texto original:

\[
K\begin{pmatrix}3\\0\end{pmatrix}
=\begin{pmatrix}15\\9\end{pmatrix}
\quad\longrightarrow\quad \text{OJ},
\]

y

\[
K\begin{pmatrix}20\\15\end{pmatrix}
=\begin{pmatrix}130\\120\end{pmatrix}
\equiv\begin{pmatrix}22\\12\end{pmatrix}\pmod{27}
\quad\longrightarrow\quad \text{VM}.
\]

Estos cálculos reproducen los dos bloques obtenidos.

## Respuesta final

\[
\boxed{\text{DATO}\longmapsto\text{OJVM}}
\]

### Preguntas para comprobar tu comprensión

1. ¿Por qué el vector de «TO» es \(\begin{pmatrix}20\\15\end{pmatrix}\)?
2. ¿Qué cociente y qué resto permiten reducir 130 módulo 27?
3. ¿Cómo se obtiene cada coordenada del producto \(KP\)?

> Esta es la consigna completa del punto 2.2
> Inversión modular y descifrado: Obtener explícitamente 𝐾⁻¹ (𝑚ó𝑑 27) mediante la matriz adjunta y \
> el inverso multiplicativo modular de su determinante. Verificar que 𝐾 · 𝐾⁻¹ ≡ 𝐼 (𝑚ó𝑑 27) y \
> descifrar el criptograma obtenido para recuperar el texto plano original. 
>
> Trabajá con la matriz y el módulo que indica la consigna. Antes de hallar una inversa modular, calculá el determinante y el máximo común divisor entre ese determinante y el módulo. Enunciá y explicá el teorema que permite decidir si la matriz es invertible.
>
> Si existe inversa, calculala mostrando la adjunta, el inverso del determinante módulo el módulo indicado y la normalización de cada entrada. Verificá la matriz obtenida multiplicándola por la matriz original y reduciendo cada entrada módulo el módulo.
>
> Después, descifrá cada bloque mostrando todas las operaciones y las conversiones numéricas a letras. Como comprobación independiente del descifrado, volvé a cifrar el texto recuperado y compará el resultado con el criptograma original.
>
> Si la matriz no es invertible, explicá qué consecuencia tiene para el descifrado y no presentes una inversa inexistente. Cerrá con preguntas breves para que pueda explicar el método en el pizarrón.

## Datos

La matriz clave y el módulo son

\[
K=\begin{pmatrix}5&2\\3&4\end{pmatrix},
\qquad m=27.
\]

Del punto 2.1, el criptograma obtenido es **OJVM**. Usamos la tabla del alfabeto del TP: A=0,…, N=13, Ñ=14,…, Z=26. Por tanto, los bloques cifrados son

\[
C_1=\begin{pmatrix}15\\9\end{pmatrix}
\quad\text{y}\quad
C_2=\begin{pmatrix}22\\12\end{pmatrix}.
\]

## 1. ¿Existe la inversa?

El criterio de invertibilidad de matrices sobre \(\mathbb Z_m\) dice que una matriz cuadrada \(K\) tiene inversa módulo \(m\) **si y solo si**
\(\gcd(\det(K),m)=1\). La razón es que la identidad de la adjunta da \(K\operatorname{adj}(K)=\det(K)I\): para convertir ese producto en \(I\), el determinante debe tener inverso modular. Un número tiene inverso módulo \(m\) exactamente cuando es coprimo con \(m\).

Calculamos el determinante:

\[
\det(K)=5\cdot4-2\cdot3=20-6=14.
\]

El máximo común divisor es

\[
\gcd(14,27)=1,
\]

pues \(27=1\cdot14+13\), \(14=1\cdot13+1\), \(13=13\cdot1+0\). Entonces \(K\) sí es invertible módulo 27.

## 2. Cálculo de \(K^{-1}\pmod{27}\)

Para una matriz \(2\times2\), la adjunta se obtiene intercambiando las entradas de la diagonal principal y cambiando el signo de las otras dos:

\[
\operatorname{adj}(K)=
\begin{pmatrix}4&-2\\-3&5\end{pmatrix}.
\]

Buscamos el inverso multiplicativo de \(\det(K)=14\) módulo 27. La igualdad

\[
14\cdot2=28=1\cdot27+1
\]

muestra que

\[
14^{-1}\equiv2\pmod{27}.
\]

La fórmula de la inversa es \(K^{-1}\equiv\det(K)^{-1}\operatorname{adj}(K)\pmod{27}\). Aplicándola:

\[
\begin{aligned}
K^{-1}
&\equiv2\begin{pmatrix}4&-2\\-3&5\end{pmatrix}\\
&=\begin{pmatrix}8&-4\\-6&10\end{pmatrix}\\
&\equiv\begin{pmatrix}8&23\\21&10\end{pmatrix}\pmod{27}.
\end{aligned}
\]

Normalizamos las entradas negativas sumándoles 27: \(-4+27=23\) y \(-6+27=21\). Las cuatro entradas finales están entre 0 y 26.

## 3. Verificación de la inversa

Multiplicamos la matriz original por la candidata a inversa:

\[
\begin{aligned}
KK^{-1}
&=
\begin{pmatrix}5&2\\3&4\end{pmatrix}
\begin{pmatrix}8&23\\21&10\end{pmatrix}\\
&=
\begin{pmatrix}
5\cdot8+2\cdot21 & 5\cdot23+2\cdot10\\
3\cdot8+4\cdot21 & 3\cdot23+4\cdot10
\end{pmatrix}\\
&=
\begin{pmatrix}82&135\\108&109\end{pmatrix}.
\end{aligned}
\]

Reducimos cada entrada módulo 27:

\[
82=3\cdot27+1,\quad
135=5\cdot27+0,\quad
108=4\cdot27+0,\quad
109=4\cdot27+1.
\]

Así,

\[
KK^{-1}\equiv
\begin{pmatrix}1&0\\0&1\end{pmatrix}
=I\pmod{27}.
\]

La candidata cumple la condición de inversa solicitada.

## 4. Descifrado de cada bloque

La regla de cifrado es \(C=KP\pmod{27}\). Al multiplicar por \(K^{-1}\), recuperamos \(P=K^{-1}C\pmod{27}\).

### Primer bloque: «OJ»

O=15 y J=9:

\[
C_1=\begin{pmatrix}15\\9\end{pmatrix}.
\]

Entonces,

\[
\begin{aligned}
K^{-1}C_1
&=\begin{pmatrix}8&23\\21&10\end{pmatrix}
  \begin{pmatrix}15\\9\end{pmatrix}\\
&=\begin{pmatrix}
8\cdot15+23\cdot9\\
21\cdot15+10\cdot9
\end{pmatrix}\\
&=\begin{pmatrix}120+207\\315+90\end{pmatrix}
=\begin{pmatrix}327\\405\end{pmatrix}.
\end{aligned}
\]

Reducimos cada coordenada:

\[
327=12\cdot27+3,\qquad405=15\cdot27+0,
\]

de modo que

\[
K^{-1}C_1\equiv\begin{pmatrix}3\\0\end{pmatrix}\pmod{27}.
\]

En la tabla, 3=D y 0=A; se recupera **DA**.

### Segundo bloque: «VM»

V=22 y M=12:

\[
C_2=\begin{pmatrix}22\\12\end{pmatrix}.
\]

Entonces,

\[
\begin{aligned}
K^{-1}C_2
&=\begin{pmatrix}8&23\\21&10\end{pmatrix}
  \begin{pmatrix}22\\12\end{pmatrix}\\
&=\begin{pmatrix}
8\cdot22+23\cdot12\\
21\cdot22+10\cdot12
\end{pmatrix}\\
&=\begin{pmatrix}176+276\\462+120\end{pmatrix}
=\begin{pmatrix}452\\582\end{pmatrix}.
\end{aligned}
\]

Reducimos:

\[
452=16\cdot27+20,\qquad582=21\cdot27+15,
\]

por tanto,

\[
K^{-1}C_2\equiv\begin{pmatrix}20\\15\end{pmatrix}\pmod{27}.
\]

En la tabla, 20=T y 15=O; se recupera **TO**.

Al unir ambos bloques, el texto plano recuperado es **DATO**.

## 5. Comprobación independiente: volver a cifrar

Aplicamos \(K\) al texto recuperado:

\[
K\begin{pmatrix}3\\0\end{pmatrix}
=
\begin{pmatrix}15\\9\end{pmatrix}
\quad\longrightarrow\quad \text{OJ}.
\]

Para el segundo bloque:

\[
\begin{aligned}
K\begin{pmatrix}20\\15\end{pmatrix}
&=\begin{pmatrix}5\cdot20+2\cdot15\\3\cdot20+4\cdot15\end{pmatrix}\\
&=\begin{pmatrix}130\\120\end{pmatrix}
\equiv\begin{pmatrix}22\\12\end{pmatrix}\pmod{27}
\quad\longrightarrow\quad \text{VM}.
\end{aligned}
\]

El nuevo cifrado es **OJVM**, igual al criptograma original. Esto comprueba que el descifrado devuelve bloques que, al cifrarse otra vez, producen el criptograma dado.

## Resultado

\[
\boxed{
K^{-1}\equiv\begin{pmatrix}8&23\\21&10\end{pmatrix}\pmod{27},
\qquad
\text{OJVM}\longmapsto\text{DATO}
}
\]

### Preguntas para practicar en el pizarrón

1. ¿Qué criterio permite decidir si \(K\) es invertible módulo 27?
2. ¿Cómo comprobás que \(2\) es el inverso de 14 módulo 27?
3. ¿Qué significa que al volver a cifrar obtengas el criptograma original?

> Te comparto las pautas del punto 2.3
> Explicá qué alfabeto y correspondencia letra-número estás usando, qué módulo resulta de esa elección y por qué. Después resolvé el ejercicio paso a paso. Si la consigna no especifica esos datos, declaralo y explicá qué interpretación adoptás antes de calcular.

## Punto 2.3: contraste con una IA

La pauta pide resolver el cifrado de «DATO» **sin indicar explícitamente que el alfabeto incluye Ñ**. Hay que observar qué alfabeto y correspondencia letra-número adopta el modelo, derivar el módulo de esa elección y explicar qué implica para el descifrado.

Para documentar el experimento del TP, registrá la consigna que le diste al otro modelo y su respuesta real. **No puedo afirmar qué alfabeto ni qué resultado arrojó ese modelo sin ver esa interacción.** A continuación muestro una interpretación posible del experimento: asumir el alfabeto inglés de 26 letras, A=0, B=1,…, Z=25. La declaro antes de calcular porque el punto 2.3, tal como está resumido aquí, no especifica qué alfabeto debe asumir el modelo.

### Interpretación: alfabeto de 26 letras

Si se omite la Ñ y se usa A=0,…, Z=25, hay 26 símbolos y, por lo tanto, se trabaja módulo 26. Mantengo la matriz del TP,

\[
K=\begin{pmatrix}5&2\\3&4\end{pmatrix},
\]

y la regla de vectores columna \(C=KP\pmod{26}\). Para «DATO», las correspondencias son D=3, A=0, T=19 y O=14. Los bloques son

\[
P_1=\begin{pmatrix}3\\0\end{pmatrix},
\qquad
P_2=\begin{pmatrix}19\\14\end{pmatrix}.
\]

**Bloque «DA»:**

\[
KP_1
=
\begin{pmatrix}
5\cdot3+2\cdot0\\
3\cdot3+4\cdot0
\end{pmatrix}
=
\begin{pmatrix}15\\9\end{pmatrix}
\pmod{26}.
\]

Los residuos ya están normalizados. Con A=0,…, Z=25, corresponden a P y J: «DA» se cifra como **PJ**.

**Bloque «TO»:**

\[
KP_2
=
\begin{pmatrix}
5\cdot19+2\cdot14\\
3\cdot19+4\cdot14
\end{pmatrix}
=
\begin{pmatrix}
95+28\\
57+56
\end{pmatrix}
=
\begin{pmatrix}123\\113\end{pmatrix}.
\]

Reducimos módulo 26:

\[
123=4\cdot26+19,\qquad113=4\cdot26+9,
\]

de modo que

\[
KP_2\equiv\begin{pmatrix}19\\9\end{pmatrix}\pmod{26}.
\]

Los valores 19 y 9 corresponden a T y J. Entonces «TO» se cifra como **TJ**. Bajo esta interpretación, el resultado es **PJTJ**.

### ¿Se puede descifrar con esa interpretación?

Para que la clave permita descifrar de forma única, debe ser invertible en el módulo elegido. El criterio es que el determinante sea coprimo con el módulo:

\[
\det(K)=5\cdot4-2\cdot3=14,\qquad
\gcd(14,26)=2\ne1.
\]

Por el criterio de invertibilidad, \(K\) **no tiene inversa módulo 26**. Por eso, el cálculo en \(\mathbb Z_{26}\) no permite descifrar cualquier criptograma de manera única. Es importante distinguirlo del resultado en \(\mathbb Z_{27}\): allí la tabla incluye Ñ, el módulo es 27 y \(\gcd(14,27)=1\), así que sí existe la inversa.

### Qué registrar en la bitácora

El resultado **PJTJ** es el de la interpretación explícita A=0,…, Z=25, módulo 26. Solo corresponde atribuírselo al otro modelo si esa fue realmente su elección y esa fue su respuesta. Para completar la bitácora sin inventar evidencia, anotá:

- el prompt exacto enviado;
- la respuesta del modelo;
- el alfabeto y la correspondencia que efectivamente usó;
- el módulo derivado de esa correspondencia;
- si su resultado coincide con los cálculos bajo esa interpretación;
- por qué, si trabajó módulo 26 con esta clave, el descifrado no queda garantizado.

### Preguntas para practicar

1. Si el alfabeto tiene 26 símbolos, ¿qué módulo corresponde?
2. ¿Qué cálculo muestra que \(K\) no es invertible módulo 26?
3. ¿Qué información de la respuesta real del modelo necesitás guardar para que la bitácora sea verificable?

> Cifrá la palabra DATO con la matriz K =
> (𝟓 𝟐\
> 𝟑 𝟒) ,
>
> Mostrá qué correspondencia letra-número y qué módulo adoptás, explicá por qué, y desarrollá el cálculo paso a paso. Después indicá si se puede descifrar de manera única con esa clave y justificá tu respuesta.\

## Convención adoptada

La pregunta no especifica el alfabeto. Para fijar una interpretación, usaré el alfabeto español de 27 símbolos del TP:

\[
\text{A}=0,\ \text{B}=1,\ldots,\text{N}=13,\ \text{Ñ}=14,\ \text{O}=15,\ldots,\text{Z}=26.
\]

Como hay 27 símbolos, el módulo es \(27\). También adopto la convención de Hill indicada en el TP: pares de letras como vectores columna y \(C=KP\pmod{27}\). «DATO» tiene cuatro letras, así que se divide en «DA» y «TO» sin relleno.

## Cifrado paso a paso

La matriz es

\[
K=\begin{pmatrix}5&2\\3&4\end{pmatrix}.
\]

Para «DA», D=3 y A=0:

\[
P_1=\begin{pmatrix}3\\0\end{pmatrix},\qquad
KP_1=
\begin{pmatrix}
5\cdot3+2\cdot0\\
3\cdot3+4\cdot0
\end{pmatrix}
=
\begin{pmatrix}15\\9\end{pmatrix}
\pmod{27}.
\]

Los residuos 15 y 9 ya están entre 0 y 26; corresponden a O y J. Entonces «DA» se cifra como **OJ**.

Para «TO», T=20 y O=15:

\[
P_2=\begin{pmatrix}20\\15\end{pmatrix},\qquad
KP_2=
\begin{pmatrix}
5\cdot20+2\cdot15\\
3\cdot20+4\cdot15
\end{pmatrix}
=
\begin{pmatrix}130\\120\end{pmatrix}.
\]

Reducimos módulo 27:

\[
130=4\cdot27+22,\qquad 120=4\cdot27+12,
\]

por lo que

\[
KP_2\equiv\begin{pmatrix}22\\12\end{pmatrix}\pmod{27}.
\]

Los residuos 22 y 12 corresponden a V y M. Entonces «TO» se cifra como **VM**.

**Resultado:** con esta convención, \(\text{DATO}\mapsto\boxed{\text{OJVM}}\).

## ¿Se puede descifrar de manera única?

El criterio de invertibilidad de una matriz módulo \(m\) dice que \(K\) tiene inversa si y solo si \(\gcd(\det K,m)=1\). Calculamos:

\[
\det(K)=5\cdot4-2\cdot3=14,\qquad \gcd(14,27)=1.
\]

Por lo tanto, \(K\) **sí tiene inversa módulo 27**, y el cifrado puede descifrarse de manera única. La conclusión depende del alfabeto elegido: si se usara otro alfabeto, cambiaría el módulo y habría que volver a comprobar el criterio.

> Crea un documento nuevo con [@Documents](plugin://documents@openai-primary-runtime). Generando el informe correspondiente al modulo 2
>
> User context
>
> Attachments:
> - report-outline.docx: `C:/Users/sofic/.codex/attachments/b575d1ba-5a56-4ba7-ae6c-379c79dd04e2/report-outline.docx`

<details><summary>1 previous message</summary>

> Voy a leer el esquema adjunto para tomarlo como guía de formato y contenido, distinguiendo cualquier instrucción del documento de tu pedido. Después prepararé un documento nuevo con el informe del Módulo 2.
</details>

No pude abrir el esquema adjunto: el acceso al archivo y a las instrucciones de Documents no está disponible en esta sesión. Por eso no llegué a crear el documento nuevo. Si volvés a adjuntar el esquema en un formato accesible o pegás su contenido, puedo preparar el informe del Módulo 2 siguiendo su estructura.
