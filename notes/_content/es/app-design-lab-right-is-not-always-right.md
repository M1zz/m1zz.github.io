---
title: ¿De qué lado está ahora el borde final?
description: Una app que enseña a distribuir pantallas está llena de frases sobre la izquierda y la derecha. Traducirla al árabe obligó a decidir cuáles debían invertirse y cuáles no pueden moverse nunca.
---
En la primera lección de mi app, una tarjeta lo dice sin rodeos: “La tarea más frecuente de esta pantalla va abajo, en el extremo derecho”. En árabe, esa frase dice el extremo izquierdo. Otra lección explica que el centro del borde derecho es donde descansa tu pulgar derecho. En árabe, esa sigue diciendo derecho.

Las dos son correctas, y lo son por motivos distintos. Averiguar cuál era cuál es la parte de la traducción al árabe sobre la que quiero escribir.

[App Design Lab]({app}) es una app para iPhone que enseña diseño de interfaces usando pantallas en lugar de leyendo sobre ellas. Cada lección te da una pequeña app que tiene algo mal, te deja probarla y luego te muestra qué estaba mal y por qué. Casi todo lo que enseña trata de dónde van las cosas: arriba o abajo, cerca del pulgar o fuera de su alcance, en el borde inicial o en el borde final.

![La versión corregida de la lección 1 en inglés y en árabe]({img}/mirror.png "Capturas reales de la misma lección. En árabe, el botón de editar y el de nueva nota se han pasado al otro lado.")

## Una lección sobre lados, en un idioma que se lee desde el otro lado

El 22 de noviembre, a las 13:31, el árabe entró en la app. Ese único commit rellenó 3712 textos, con las cantidades escritas en las seis formas de plural que tiene el árabe, y dio la vuelta a toda la interfaz para que se lea de derecha a izquierda.

Darle la vuelta a la interfaz es la parte fácil. iOS hace casi todo por ti si la app está construida de la forma habitual. Sabe que el árabe se lee desde la derecha, así que pone el botón de volver a la derecha, el título a la derecha y, a la izquierda, los botones que van al final de una línea.

La parte difícil era que esta app no tiene solo una interfaz. Tiene lecciones, y las lecciones están hechas de frases como “una sola cápsula de acciones arriba a la derecha (borde final)”. En un iPhone en árabe, el borde final está a la izquierda. Una lección que dice “arriba a la derecha” mientras la pantalla de al lado muestra el botón arriba a la izquierda está enseñando algo incorrecto, de la forma más confusa posible.

Así que las frases sobre dónde está algo en la pantalla se movieron con la pantalla. “Arriba a la derecha (borde final)” pasó a ser arriba a la izquierda. “El extremo derecho de abajo” pasó a ser el extremo izquierdo de abajo. La nota de ejemplo de la tarjeta “What I wrote” (lo que escribí) se queja ahora de tener que estirar el pulgar hasta la parte superior izquierda de la pantalla.

![Las tarjetas de explicación de la lección 1, en inglés y en árabe]({img}/reason.png "La tarjeta con las decisiones que tomó esta app dice extremo derecho en inglés y extremo izquierdo en árabe.")

Y los teléfonos dibujados dentro de las lecciones también se reflejaron. Esas pantallitas se construyen a partir de una descripción que dice cosas como “este botón está a tantos puntos del borde derecho”. En árabe, la app lee ahora “derecho” como “el lado final” y lo empuja al otro lado, para que el dibujo coincida con la frase que tiene al lado.

## El pulgar no se mueve

Luego están las frases sobre las manos.

“El centro del borde derecho es donde el pulgar derecho llega con más comodidad.” Está en una lección sobre un editor de video con una barra de herramientas en mitad de su borde derecho, y todo el sentido de la lección es qué tapa tu pulgar cuando descansa ahí.

Quien lee árabe y sostiene el teléfono con la mano derecha tiene el pulgar a la derecha, como todo el mundo. Reflejar la pantalla no refleja la mano. Así que el commit estableció una regla, escrita en una línea: las frases sobre la posición en pantalla pasan al lado que de verdad se ve, y las frases sobre pulgares y manos se quedan como están.

![Un teléfono dibujado de izquierda a derecha y de derecha a izquierda]({img}/flip.gif "Un dibujo de la regla, no de la app. Los botones cambian de lado, el panel de código no, y el pulgar tampoco.")

Esa regla deja algo sin resolver, y la animación lo muestra. En árabe, el botón de nueva nota de la lección 1 acaba abajo a la izquierda, y un pulgar derecho sigue estando a la derecha. El texto de la lección dice que ahí el pulgar está más cerca. Si un lector diestro de árabe lo siente así, no lo sé, y nada en mis notas dice que lo comprobara. Una de las entradas de referencia de la propia app advierte justo de esto desde julio: el borde inicial pasa a ser el lado derecho en los idiomas que se leen de derecha a izquierda, y si una herramienta de verdad tiene que estar en la izquierda física, revisa bien tu intención.

## Lo que nunca debe invertirse

Hay cosas que están mal con solo darles la vuelta.

Una es el código. Las lecciones muestran fragmentos cortos de Swift en un panel oscuro, y el código se lee de izquierda a derecha en todos los idiomas. Así que el panel está fijado de izquierda a derecha, haga lo que haga el resto de la pantalla.

Eso no bastaba del todo. Cuando una línea de código empieza con un comentario en árabe, el teléfono mira la primera letra de verdad, ve árabe y decide que la línea entera va de derecha a izquierda. Las dos barras que abren el comentario acaban en el extremo derecho. Así que ahora cada línea del panel empieza con una marca invisible que dice “esta línea va de izquierda a derecha”. Solo se añade para mostrarla. El código que copias es exactamente el que se escribió.

La otra era la tipografía. Los paneles de código usan una fuente de ancho fijo, en la que todas las letras ocupan lo mismo. La que usa la app no tiene letras árabes, así que el texto árabe compuesto con ella se descompone. En árabe, esos lugares usan ahora la fuente normal del sistema.

Lo más delicado eran los trozos de código dentro de frases normales. Una lección dice algo como “pásalo a la barra inferior (.bottomBar)”. En una frase en árabe, el teléfono tiene que decidir a qué lado pertenecen el punto y los paréntesis. Si se le deja solo, decide mal.

![Una frase en árabe con un nombre de código, y una línea de código con un comentario en árabe, sin el arreglo y con él]({img}/bidi.png "Dibujado con la composición de texto del propio Mac. La frase es una versión abreviada del texto de la lección, y la línea del comentario está inventada para el ejemplo.")

El arreglo es cercar el nombre de código: una marca invisible antes y otra después, que le dicen al teléfono que componga lo de dentro por su cuenta y no deje que se mezcle con la frase que lo rodea. Bastante más de cien frases de las lecciones en árabe llevan ahora esas marcas.

Las flechas de la interfaz fueron en sentido contrario. Las de volver, siguiente y “abrir esto” apuntaban antes a lados fijos. Se cambiaron por el tipo de flecha que sigue el sentido de lectura, así que en árabe “siguiente” apunta a la izquierda.

## Los números y el calendario

No todas las regiones de habla árabe escriben los números igual. En un teléfono configurado para Arabia Saudí, el sistema puede escribir los números con dígitos arábigo-índicos, ١٢٣, mientras que el texto de la lección usa 123. Los dos acabarían en una misma pantalla. Las fechas de esa región pueden salir en el calendario de la hégira.

Para el árabe, la app usa ahora los dígitos del 0 al 9 y el calendario gregoriano en todas partes. Los demás idiomas conservan lo que tenga configurado el teléfono.

![Qué cambia en árabe y qué no]({img}/rules.png "Las decisiones del commit del 22 de noviembre, en un solo lugar.")

## El Mac no se enteró

App Design Lab también funciona en el Mac. A las 14:02, media hora después de que entrara el árabe, le siguió un arreglo para el Mac. Estaba dibujando las lecciones y la biblioteca desde la izquierda.

En el Mac, el ajuste de derecha a izquierda que le di a la ventana principal no llegaba a las hojas ni a las vistas a pantalla completa que se abren encima. Cada una empezaba de cero, de izquierda a derecha. El arreglo no fue ingenioso. A cada pantalla que presenta la app se le aplica ahora directamente la disposición árabe. Los demás idiomas no se tocan.

La nota de esa versión tiene tres líneas en todos los idiomas: ya puedes aprender en árabe, en árabe las pantallas empiezan por la derecha y en el Mac los ejemplos conservan la forma de un iPhone.

## Sigue siendo una lección sobre lados

Las reglas salieron de una tarde de commits, y el mensaje del commit las contiene todas. Lo que no contiene es a nadie que lea árabe diciéndome que las lecciones tienen sentido. Esa es la parte que más me gustaría oír.

[App Design Lab]({app}) tiene ya 25 idiomas, y las tres primeras lecciones son gratis en todos. Si lees árabe, empieza por la lección 1 y dime si abajo a la izquierda es adonde quiere ir tu pulgar.
