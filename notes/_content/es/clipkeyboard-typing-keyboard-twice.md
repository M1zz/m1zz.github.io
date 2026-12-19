---
title: Hice dos veces un teclado para escribir, y lo perdí una vez sin decidirlo
description: Mi app de teclado pudo escribir letras durante un mes y luego, en silencio, dejó de poder durante casi cinco. Nadie lo eligió. Recuperarlo me enseñó cuánto se esconde en una sola letra subrayada.
---
El 2 de junio un commit de limpieza borró 638 líneas de mi app de teclado, y su motivo era completamente cierto. Nada las usaba. Eran el teclado para escribir, la parte que te dejaba redactar palabras normales, y nada las usaba porque cuatro días antes otro commit había quitado el único botón que lo abría.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez, como tu dirección, un número de cuenta o una respuesta que no dejas de enviar. Las guardas en la app y aparecen como teclas. Los iPhone te dejan cambiar de teclado con la tecla del globo, así que durante mucho tiempo la idea era que escribieras con el teclado de serie y pasaras al mío cuando necesitaras un fragmento. Este artículo trata de las dos veces que intenté que ese cambio no hiciera falta, y del tramo intermedio en el que la app perdió la función sin que nadie hubiera decidido que así fuera.

## Un teclado dentro del teclado

El 27 de abril el teclado recibió una segunda pestaña. Una tenía tus fragmentos. La otra tenía un juego completo de letras: inglés, coreano de dos grupos (la distribución estándar de los ordenadores) y Cheonjiin, la distribución coreana de diez teclas con la que mucha gente creció en el móvil. En Cheonjiin solo hay tres teclas de vocales, un trazo vertical, un punto y un trazo horizontal, y con ellas construyes todas las vocales. Las consonantes comparten teclas, y tocar otra vez la misma tecla pasa a la siguiente. El tamaño de las teclas copiaba el del teclado de Apple, 42 puntos de alto con 6 puntos entre teclas.

Al día siguiente el teclado empezó a abrirse por defecto en la pestaña de escribir.

Después fue apareciendo lo básico que faltaba, una cosa tras otra.

![Pulsaciones de Cheonjiin pasadas por el código de antes y después del 29 de abril]({img}/cheonjiin.png "Para este artículo ejecuté las pruebas de la propia app contra las dos versiones del código.")

El 29 de abril Cheonjiin no podía escribir «wa», una de las sílabas más comunes del coreano. A la tabla de combinaciones de trazos le faltaban cuatro vocales compuestas, así que una palabra tan sencilla como «neowa», tú y, salía hecha un lío. El conjunto de pruebas que escribí ese día, que sigue en el proyecto, tenía 37 casos. Cuando lo volví a ejecutar para este artículo contra el código de justo antes del arreglo, fallaron cinco.

El 30 de abril descubrí que la capa de números no tenía tecla de borrar. Podías escribir un número de teléfono y no quitar un dígito. La capa de símbolos también estaba en el código, con todos sus paréntesis y signos de moneda, pero no había tecla para llegar a ella.

El 25 de mayo llegó una queja de que el teclado se atascaba y daba tirones al escribir deprisa. Cada pulsación, en 45 sitios distintos, creaba un objeto nuevo para hacer vibrar el teléfono, y ese coste de arranque se acumulaba al escribir rápido. Hice tres y los reutilicé.

Es un mes corriente para una función nueva. Las cosas se iban arreglando.

## Cómo desapareció

El 29 de mayo rehíce la fila de pestañas de la parte superior del teclado para que pudieras elegir un icono para cada categoría. El mensaje del commit enumera cuatro cosas: el nuevo ajuste del icono, un enlace hacia él, mantener las categorías sincronizadas con la app y quitar un consejo antiguo.

El cambio en sí quitó también la pestaña que alternaba entre fragmentos y escritura. Con ella se fue el valor por defecto, que desde el 28 de abril era la pestaña de escribir. El mensaje no lo menciona.

Cuatro días después, el 2 de junio, una limpieza recorrió el teclado en busca de código muerto. Encontró una vista de teclado para escribir que no se creaba en ningún sitio, lo cual era cierto, y la borró, 638 líneas. Conservó un trozo pequeño al que todavía hacía referencia otro código.

Ninguno de los dos commits hizo nada mal según su propia descripción. Uno rehízo una barra de pestañas. El otro quitó código al que nada llamaba. Juntos se llevaron lo que el teclado llevaba un mes mostrando al abrirse. La nota de diseño que escribí cuando volvió lo dice en una frase: no fue una decisión que nadie tomara a propósito. Durante los meses intermedios, quien quisiera escribir una frase normal tenía que cambiar a otro teclado.

![De abril a noviembre, con el tramo sin escritura marcado]({img}/timeline.png "Fechas de los commits. 142 días entre la desaparición de la pestaña y el regreso del teclado.")

Las partes que construyen sílabas coreanas no se borraron nunca. Vivían en sus propios archivos, con sus propias pruebas, así que pasaron todo el verano en el proyecto, funcionando y sin estar conectadas a ninguna tecla.

## Volver como un teclado de verdad

El 18 de octubre el teclado para escribir regresó, y esta vez para sustituir al de serie, no para sentarse a su lado.

Volvió con 23 idiomas, cada uno con la distribución del teclado de iPhone de ese país. El alemán tiene QWERTZ, el francés AZERTY, el ruso sus propias filas cirílicas, el turco su propia distribución, y el tailandés y el zhuyin ocupan cuatro filas. Debajo de las teclas hay distintas formas de convertir pulsaciones en texto: directa para la mayoría de los alfabetos, construcción de sílabas para el coreano, Telex para el vietnamita, de romaji a kana para el japonés, pinyin y zhuyin para el chino. Un teclado de iPhone no puede dibujar fuera de su propio rectángulo, así que las letras adicionales que salen al mantener pulsado, y las opciones del chino, aparecen en una franja en la parte superior. El teclado recuerda si la última vez estabas en los fragmentos o escribiendo.

Dos días después arreglé algo que nunca habría notado por mi cuenta. Las letras se veían más finas y pálidas que las de Apple.

![Las mismas letras en los dos tamaños que producía el código]({img}/letter-size.png "Medido en el simulador con capturas del teclado de serie.")

Había fijado el tamaño de letra como una proporción de la altura de la tecla, y había tomado la proporción de las teclas de Apple, que miden 42,3 puntos. Mi panel era un poco más bajo, así que mis teclas medían unos 40,5 puntos, y la misma proporción daba letras de 21 puntos en vez de 22. Para estar seguro, dibujé las mismas letras con tres grosores y tamaños de 21 a 23,5 puntos, y comparé cada una con capturas del teclado de serie, en ancho, alto y cantidad de tinta. La normal a 21 coincidía al píxel con mis teclas antiguas, lo que me dijo que el método funcionaba. Las de Apple se acercaban más a la normal a 22. El grosor era el mismo. El tamaño se desviaba en un punto. Ahora las letras son de 22 puntos siempre que la tecla mida al menos 38.

## El subrayado

El 27 de octubre Cheonjiin dejó de depender del tiempo. Antes, una tecla de consonante solo avanzaba si la volvías a tocar deprisa, así que quien escribía despacio acababa con dos letras en vez de una. Ahora lo que termina el ciclo es otra tecla, o la flecha, y no hay ningún límite de tiempo. Ese mismo día el teclado empezó a mostrar subrayada la sílaba que estás construyendo, como hace el teclado de Apple, para que veas qué puede cambiar todavía.

Una persona que lo usaba me había avisado de que yo subrayaba la palabra entera, mientras que el teclado de serie solo subraya la sílaba que aún puede cambiar. Menos de una hora después de añadir el subrayado, lo reduje a esa única sílaba. A partir de ahí, el subrayado causó fallos durante tres días.

- Dos puntos seguidos en Cheonjiin son media vocal. Yo los mostraba con un carácter coreano antiguo que el sistema trata como parte de una sílaba, así que se fundía con la letra anterior. Al borrarlo se podía llevar consigo la sílaba anterior, o devolver una letra que ya habías quitado.
- Al escribir rápido, el teclado le preguntaba al campo de texto qué había delante del cursor y recibía una respuesta de una o dos teclas antes. Decidía que habías movido el cursor y empezaba una sílaba nueva, de modo que un carácter que necesitaba varios toques se partía en dos. Ahora espera a que tu mano lleve 0,3 segundos parada antes de comprobarlo.
- Escribir «ani», la palabra para decir no, dejaba solo «ni». Para confirmar una sílaba terminada, el teclado soltaba el subrayado, y la siguiente letra subrayada llegaba antes de que terminara de soltarlo y escribía encima.

![Escribir una palabra de dos sílabas antes y después del arreglo del 28 de octubre]({img}/ani.gif "Un dibujo del orden de los hechos según el commit, no una grabación.")

El 29 de octubre hubo uno más. Si cerrabas el teclado, o enviabas un mensaje y el campo se vaciaba, el propio campo de texto confirmaba la sílaba subrayada. El teclado todavía tenía la misma sílaba y la escribía otra vez con tu siguiente tecla, así que a «annyeong» le salía un segundo «nyeong».

Nada de esto ocurre sin subrayado. Mostrar qué letra puede cambiar todavía significa que el teclado y el campo de texto creen los dos que esa letra es suya, y cada desacuerdo entre ellos se convierte en una errata. El teclado de serie lo maneja tan bien que nunca piensas en ello.

Las pruebas cambiaron por el camino. En abril eran 37 casos escritos a mano. El 28 de octubre ya escribían las 11.172 sílabas coreanas posibles en las dos distribuciones coreanas, además de palabras con consonantes finales dobles y mil rondas de escribir y borrar al azar. En noviembre otro conjunto empezó a aporrear los 23 idiomas con teclas al azar para ver qué se rompe.

## Lo que veo ahora

Al mirar el hueco, lo que llama la atención es lo corriente que fue cada paso. Rehacer una barra de pestañas es rutina. Borrar código al que nada llama es una buena práctica. La única señal de que había desaparecido algo que la gente usaba era una línea que faltaba en el mensaje de un commit, y las líneas que faltan son difíciles de ver.

El teclado que tienes hoy se abre en el panel que usaste por última vez. Escribe en los idiomas que elijas en Settings (ajustes), Keyboard (teclado), Input languages (idiomas de entrada), empezando por el tuyo y el inglés. Todavía no corrige solo ni sugiere palabras. Eso está en la lista de funciones previstas que puedes leer dentro de la app.

Si has estado cambiando a otro teclado solo para escribir la frase que rodea a tu fragmento, quizá ya no te haga falta. [ClipKeyboard está en el App Store]({app}).
