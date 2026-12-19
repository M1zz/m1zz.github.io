---
title: Cien errores, de uno en uno
description: En mi lista para desarrolladores júnior, marcar una casilla significa que has cometido ese error. Tardé nueve meses en escribirlo en el botón, y cometí unos cuantos errores propios por el camino.
---
"You haven't started yet. Experience your first mistake!" (Todavía no has empezado. ¡Vive tu primer error!)

Eso dice la pantalla de progreso cuando la abres el primer día. Llega hasta el final y dice: "Congratulations! You've experienced every mistake!" (¡Felicidades! ¡Has vivido todos los errores!). No se me ocurre otra lista que te felicite por subir contraseñas al código (el número 25), desplegar un viernes por la tarde (el 71) y no probar nunca una copia de seguridad (el 80).

[Road to Senior Dev]({app}) es una lista de cien errores que cometen los desarrolladores júnior, en diez categorías de diez. Cada uno se explica en tres partes: qué pasa, qué hacer en su lugar y qué se aprende. Después hay cuatro preguntas para hacerte a ti mismo, y tus respuestas se van juntando en un diario. Los treinta primeros son gratis.

Los cien estaban en el primer commit, el 25 de febrero. Lo que yo seguía haciendo mal era más pequeño. La app nunca dejaba claro qué significaba una marca, y te hacía trabajar para pasar de un error al siguiente.

![Diez categorías, una lista con los errores marcados tachados y el diario de respuestas]({img}/app.png "Pantallas del 28 de octubre, con respuestas de ejemplo.")

## ¿Qué hace este círculo?

En casi todas las listas una marca significa terminado. Aquí significa "este lo he cometido". Es la idea rara sobre la que descansa toda la app, así que uno esperaría verla explicada cerca de lo que se toca.

No lo estaba. Abrías un error y había dos iconos pequeños en la esquina de arriba. Uno era un marcador. El otro era un círculo vacío, sin palabras. Lo tocabas, se ponía verde y en el encabezado aparecía una insignia que decía "Experienced" (vivido). Así que la app sí te contaba para qué servía el círculo, cuando ya lo habías usado.

En la lista, un error marcado se ponía gris y con una línea encima, que es como cualquier app de tareas dice hecho. Si leías el número 14, asentías y lo marcabas porque lo habías leído, nada en la pantalla te habría dicho que acababas de confesar algo.

El círculo se quedó en esa esquina hasta el 17 de noviembre. Entonces salió de ahí y abajo, donde llega el pulgar, entró un botón ancho. Dice "I've made this mistake." (He cometido este error).

![Una marca pequeña y sin etiqueta en la esquina en octubre, y un botón ancho que dice I've made this mistake en noviembre]({img}/tick.png "A la izquierda, una pantalla real de octubre con mi recuadro. A la derecha, un dibujo de la nueva disposición.")

Es una frase a la que se puede responder. Sí, lo he cometido, o no, y en los dos casos puedes seguir adelante.

## El número 14

Sobre lo de seguir adelante. El 26 de febrero, al día siguiente del primer commit, añadí los planes de pago. Siete de las diez categorías recibieron un candado, y llegaron una pantalla de compra, una pestaña de ajustes, el código que habla con la tienda y un icono para la app. Todo entró en un solo commit que tocó quince archivos y sumó 825 líneas.

El número 14 de la app es "Changing a lot of working code all at once." (Cambiar de golpe mucho código que funcionaba). Su ejemplo, que para entonces llevaba un día en la app, es alguien que cambia diez archivos y quinientas líneas de una vez y luego no sabe qué cambio rompió las cosas.

Lo que se rompió fue el primer toque. Abrías una categoría, tocabas un error y no pasaba nada. Volvías atrás, entrabas otra vez y se abría. Para añadir los candados había cambiado la forma en que se abre una categoría, y eso dejó dos maneras distintas de decir "ve a esta pantalla" dentro de una misma pila de pantallas. No se llevaban bien.

Lo arreglé el 1 de julio, poco después de las diez y media de la noche. El arreglo fueron unas pocas líneas: ahora todos los destinos se declaran en un solo lugar y de una sola manera. El commit que lo arregló tocó dos archivos. El número 14 también recomienda eso.

## Cien cuadrados

Diecinueve minutos después de ese arreglo cambió la pantalla de progreso.

Mostraba diez barras, una por categoría, cada una con un nombre y una puntuación como 7/10. Cuando una categoría se completaba, su barra se ponía verde. Como forma de mostrar el progreso no tenía nada de malo. Pero una barra llena en siete décimas no puede decirte cuáles son los tres que faltan, y hace que diez errores distintos parezcan una sola cantidad.

Así que las barras dieron paso a una cuadrícula de diez cuadrados por diez. Cada cuadrado es un error y cada fila es una categoría con su propio color. Marca el número 14 y se rellena el cuarto cuadrado de la segunda fila.

![Diez barras de progreso junto a las mismas 23 marcas como cuadrados en una cuadrícula de diez por diez]({img}/grid.png "Las mismas 23 marcas, dibujadas de las dos formas con los colores de la app. Qué cuadrados están rellenos es inventado.")

Los nombres desaparecieron, y las puntuaciones también. Las dos cosas siguen a la vista en la primera pantalla, donde la tarjeta de cada categoría tiene su propia barrita. Lo que tiene la cuadrícula es un sitio para cada error, y los cien caben en un teléfono sin deslizar hacia los lados ni encogerse hasta ser puntos.

La cifra tardó más en asentarse. En octubre la pantalla decía 23 tres veces: en el anillo grande, en una tarjeta debajo y otra vez encima de la cuadrícula. A finales de noviembre se fueron la segunda y la tercera.

## Veinte toques para diez errores

Lo otro que cambió el 17 de noviembre fue el recorrido.

Hasta entonces, si querías leer los diez primeros errores en orden, abrías la categoría, abrías el número 1, lo leías, volvías a la lista, abrías el número 2, lo leías y volvías. Son veinte toques para diez errores, y nueve de ellos son "atrás". Haz los cien así y son 218.

![Puntos que cuentan toques, veinte para leer diez errores por la ruta antigua y diez por la nueva]({img}/taps.gif "Contado según el orden de las pantallas de la app, empezando en la primera.")

Ahora hay un botón "Next" (siguiente) junto al grande, y la página cambia al error siguiente sin moverse de su sitio y vuelve arriba. La primera pantalla tiene una tarjeta llamada "Continue" (continuar), que abre el primer error que no has marcado. Con todo desbloqueado y empezando de cero, son cien toques para cien errores. No espero que nadie lo haga de una sentada. Está ahí para que leer uno más cueste un toque.

Ese mismo día llegó un buscador, porque a veces sabes exactamente qué error estás cometiendo en ese momento.

## Preguntar antes de olvidar

Había una cosa más en el commit de ese día, y podría pasar por el número 101.

El diario es la parte que escribes tú. Junto a cada respuesta había una papelera pequeña y pálida. La tocabas y la respuesta desaparecía, sin ninguna pregunta. Y si estabas a mitad de escribir una y deslizabas la página hacia abajo, eso también se perdía. Una app que te pide pensar con cuidado en lo que salió mal podía tirar lo pensado con un dedo descuidado.

Ahora pregunta primero en los dos sitios. Si no has escrito nada, la página se sigue cerrando sin más. La papelera también es más grande, igual que el círculo de la lista: puedes acertarle en cualquier punto de un cuadrado de 44 puntos, cuando antes un toque algo desviado abría la página si solo querías marcar la fila.

Ninguno de estos cambios tocó los errores en sí. Los cien son los cien de febrero, y las preguntas también, con más idiomas alrededor. Lo que ha cambiado es que puedes llegar al siguiente, y que el botón te dice qué estás admitiendo.

Si quieres ver cuántos son tuyos, [Road to Senior Dev]({app}) está en el App Store. A mí apúntame el número 14.
