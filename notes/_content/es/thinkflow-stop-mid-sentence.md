---
title: La app de notas que no te dejaba salir
description: Cerré con candado la salida de mi app hasta que escribieras una frase sin terminar. El candado solo funcionó una vez, y lo que lo sustituyó parece el feed de una red social.
---
De junio a noviembre, si escribías algo en mi app y luego intentabas cerrar la página, no había botón de cerrar. Había un pequeño candado naranja y una línea de texto: deja una frase puente antes de cerrar. El botón Done (listo) seguía en gris hasta que lo hacías.

Lo hice con buena intención. Hago [ThinkFlow]({app}), una app de notas para ideas que llevan varios días. Su única idea está tomada de Hemingway, de quien se cuenta que dejaba de escribir cuando todavía sabía lo que venía después, para poder retomarlo sin esfuerzo al día siguiente. En la app, eso se convierte en una sola frase sin terminar. La dejas al irte, y es lo primero que ves al volver.

La frase es todo el truco, así que la hice obligatoria. Esto va de lo que pasó con esa regla.

## Dos preguntas en la puerta

La primera versión es del 21 de febrero, y era más educada. Cuando terminabas de escribir, te pedía dos cosas. Una casilla decía «I got this far» (he llegado hasta aquí). La otra decía «what to think about next» (en qué pensar a continuación).

Debajo había un pequeño enlace gris: later (más tarde).

Las dos casillas suenan útiles. Pero la primera te pide que resumas lo que acabas de escribir, justo en el momento en que querías parar. Y la app eso ya lo tiene. Es lo último que hay en la página.

![Las dos casillas de febrero, y cuál de ellas podía responder la app por su cuenta]({img}/questions.png "Las casillas de febrero, redibujadas. Las etiquetas están traducidas del original en coreano.")

Así que la tarde del 2 de junio borré la primera casilla. Donde antes estaba el resumen, la app mostraba ahora tu última idea, palabra por palabra. La segunda casilla se quedó, porque nadie más que tú puede rellenarla. También recibió un nombre mejor. Dejó de pedir un tema y pasó a pedir una frase que hubieras cortado a la mitad.

Esa misma noche, algo más tarde, la tarjeta ganó una línea más. Si habías marcado alguna de tus notas como punto clave, la tarjeta también la mostraba. Así que al volver había tres cosas en un orden fijo: la frase que cortaste, el punto principal hasta ahora y lo último que escribiste. Tres es más o menos lo máximo que yo querría leer antes de empezar de nuevo.

## El candado

En ese mismo cambio quité el enlace gris. Si habías escrito cualquier cosa, el botón de cerrar desaparecía. Podías pasar al siguiente paso, y allí te esperaba el candado.

Mis notas de junio son tajantes al respecto. Para cerrar la página tienes que cortar una frase, dicen, y lo llaman el ritual central. No paras porque estés atascado. Paras cuando todavía queda algo por escribir, y eso es lo que te hace volver.

![La app tal como era antes del 15 de noviembre: la tarjeta a la que volvías y la salida con candado]({img}/before.png "Pantallas reales de la última versión antes del rediseño, con notas de ejemplo.")

Sigo creyendo en la idea. El problema del candado es algo que se puede leer en el código, y lo había escrito yo mismo esa misma tarde.

Cuando llegabas a la página con candado, la casilla no estaba vacía. La app había puesto en ella tu frase anterior, para que pudieras verla y editarla. Y el candado solo comprobaba una cosa: si la casilla tenía algo de texto.

La primera vez que usabas un hilo, el candado aguantaba. A partir de la segunda, la casilla ya estaba llena, así que Done se podía pulsar en cuanto aparecía la página.

![Las mismas tres visitas con la regla de junio y con la de hoy]({img}/lock.gif "Las dos reglas copiadas en un pequeño script y sometidas a las mismas tres visitas.")

Fíjate en lo que queda después de la segunda visita. Volviste, leíste tu frase, llevaste la idea más lejos y pulsaste Done. Entonces la app te ofrecía la misma frase otra vez la siguiente ocasión, como si no te hubieras movido. Lo que debía tirar de ti hacia adelante señalaba un lugar por el que ya habías pasado.

Una regla que obliga a la gente a hacer algo no puede saber si lo hizo. Esta solo podía saber que una casilla tenía letras, y era yo quien ponía las letras ahí.

## Una frase en la que sigues escribiendo

El 15 de noviembre el candado desapareció. Las tarjetas que había estado vigilando se fueron con él.

El pequeño cambio que hay debajo es el que conservaría si tuviera que tirar todo lo demás. Hasta entonces, tu frase cortada estaba en la tarjeta como un cartel, y debajo había una casilla vacía para escribir lo nuevo. Leías una, y luego empezabas de cero en la otra.

Ahora la frase está en la casilla. Abres la página, y el cursor está en el mismo campo que lo que escribiste ayer, bajo una etiqueta que dice que lo dejaste aquí. No respondes a la frase. La terminas.

Eso resolvió también el otro problema. En cuanto has seguido a partir de ella, la frase se ha vuelto parte de una idea, y entra en el hilo con el resto. Así que la casilla para la siguiente empieza vacía, y puedes dejarla vacía. Si solo miraste y no escribiste nada, la app no da la frase por escrita, y mañana sigue ahí.

## Por qué parece un feed

Para entonces la tarjeta tenía cuatro partes apiladas: tu primera idea, el punto clave, la última idea y la frase al final. En el diseño antiguo cada una tenía su propia caja de color, con un título y un pequeño icono. El botón de debajo llamaba tanto la atención como ellas.

Cuatro textos cortos de una sola persona, en el orden en que llegaron, con el último cortado. Ya existe una forma de dibujar eso, y todo el mundo sabe leerla. Es un hilo en una red social.

Así que lo dibujé así. Una carita redonda a la izquierda, una línea que baja hasta la siguiente publicación y el nombre «Me» (yo) en todas. El campo vacío de arriba dice «What's the thought?» (¿cuál es la idea?). Puedes responder a una sola publicación, y la respuesta queda sangrada debajo. Lo que pegas desde otro sitio lleva el nombre de donde salió, así que se lee como la respuesta de otra persona en una conversación en la que, por lo demás, solo estás tú.

![Las pantallas predeterminadas de ThinkFlow hoy]({img}/now.png "Las pantallas predeterminadas de ahora, con notas de ejemplo. A la derecha, el cursor ya está en la frase de ayer.")

Las notas de la versión lo llamaban un feed que solo ves tú. No hay nadie a quien seguir, y sigue funcionando sin cuenta. Las notas se quedan en tu dispositivo a menos que las envíes a algún sitio.

## Mirar no es escribir

Un feed plantea una pregunta que las tarjetas me habían dejado pasar por alto. ¿Qué va arriba?

Hasta noviembre el orden salía de tu última visita. Parece natural hasta que lo usas para consultar algo. Abres una idea de la semana pasada, la lees, vuelves atrás, y ahora esa idea está en la tarjeta grande que dice que continúes desde aquí. Aquello en lo que estabas metido ha quedado más abajo, desplazado por algo a lo que solo echaste un vistazo.

![Los mismos tres hilos ordenados por última visita y por última escritura]({img}/order.png "La regla de orden antigua y la nueva sobre los mismos hilos inventados.")

Ahora solo escribir hace subir un hilo. Es la misma lección que la del candado, creo. La app seguía tomando un rastro tuyo, una página abierta o una casilla llena, como prueba de que habías pensado algo.

## A lo que renuncié

Sin el candado, puedes irte sin dejar nada, y entonces no hay ninguna línea naranja esperándote. La app muestra tu última idea, y empiezas desde ahí. El hábito en torno al cual se construyó la app depende ahora de ti.

Y puede que el feed no sea la última palabra. En diciembre dibujé otra pantalla de inicio, con una sola tarjeta grande arriba y un único botón, porque un feed te lo enseña todo y tú volviste por una sola cosa. Está en los ajustes como vista previa, desactivada. En ella, el gris representa el ayer y el naranja el hoy, y el naranja es solo para la frase y el botón principal.

Puedes tener hasta cinco hilos [gratis en ThinkFlow]({app}), con la frase y el feed incluidos. La página donde dejas la frase sigue dando el mismo consejo que en junio, el de parar mientras te queda algo por decir. Solo que ya no sujeta la puerta.
