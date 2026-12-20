---
title: Un enfriamiento que se puede romper
description: Le puse el temporizador de enfriamiento de un videojuego a la comida a domicilio y a las compras. Un juego puede bloquear el botón. Mi app no puede, así que lleva la cuenta, y esa cuenta tiene un punto ciego.
---
En un juego, lanzas la bola de fuego y su icono se oscurece. Una sombra lo recorre como la aguja de un reloj. Hasta que la sombra termina de dar la vuelta puedes aporrear el botón todo lo que quieras, que no sale nada.

Ahora prueba eso con el pollo frito. Lo pediste el viernes y hoy es domingo. La app de reparto está ahí mismo y estaría encantada de ayudarte. No hay ningún icono oscurecido.

[CoolTime]({app}) es mi intento de pintar esa sombra sobre cosas reales. Añades algo en lo que gastas dinero, dices cuánto hay que esperar entre una vez y la siguiente, y pulsas Use (usar) cuando lo hayas consumido. El círculo se oscurece y se va llenando poco a poco. La primera versión, del 2 de diciembre de 2025, venía con una serie de sugerencias: comida a domicilio cada tres días, una cafetería cada dos, ropa cada dos semanas, electrónica cada seis meses. Su pantalla de bienvenida lo decía tal cual: como los enfriamientos de las habilidades en un juego.

![Un dial con una pizza se oscurece al usarlo, se llena a lo largo de tres días y se rompe el segundo día]({img}/sweep.gif "Un dibujo de la regla de la app con la comida a domicilio fijada en tres días. Romperlo el segundo día hace que los tres días empiecen de nuevo.")

## El botón que no está gris

Hay un punto en el que no pude copiar al juego. La bola de fuego es del juego. Tu cena no es mía. Si mi app se negara a dejarte pulsar Use un domingo, el pollo llegaría igual, y la app simplemente no se enteraría.

Por eso, en un elemento que se está enfriando, el botón no está desactivado. Es naranja, tiene un rayo y dice Break (romper). Lo pulsas y sube una hoja con el tiempo que queda y una sola advertencia: usarlo ahora bajará tu tasa de cumplimiento. Hay un campo que pregunta por qué, que puedes dejar vacío, y un lugar para lo que costó de verdad. Entonces pulsas Break cooldown (romper el enfriamiento) y la app lo apunta.

![La pantalla de inicio con botones Break de color naranja y la hoja que se abre al pulsar uno]({img}/break.png "Capturas de la versión actual, con datos de ejemplo. Los precios están en wones.")

En ese momento pasan dos cosas. El uso queda marcado como roto, para siempre. Y la espera empieza otra vez desde cero. Si llevabas dos días de tres, ya no te queda uno, te quedan tres.

Esa hoja apenas ha cambiado en un año. En la primera versión la advertencia tenía además un titular, «On cooldown!» (en enfriamiento), situado justo debajo del tiempo restante. El 29 de noviembre repasé la app quitando lo que se decía dos veces, y el titular desapareció. Cuando dividí la app en gratuita y de pago en noviembre, la advertencia se quedó en el lado gratuito, junto con la nota y el coste.

Hay una forma de esquivarlo, debo decirlo. Mantén pulsado un elemento que se está enfriando y el menú ofrece Reset cooldown (reiniciar el enfriamiento). El elemento vuelve a estar listo al instante, sin hoja, sin pregunta y sin marca. Viene bien cuando pulsaste Use sin querer. También es una puerta trasera, y está ahí desde la primera versión.

## Lo que la puntuación alcanza a ver

Como la app no puede detenerte, la tasa de cumplimiento tiene que hacer el trabajo que en un juego hace el botón gris. La cuenta es corta. Toma el número de usos, resta los rotos y divide entre el número de usos.

Aquí hay tres personas con la misma regla, comida a domicilio cada tres días, a lo largo de un mes de 30 días.

![Tres filas de pedidos a lo largo de treinta días, con tasas de cumplimiento del 100, el 50 y el 91 por ciento]({img}/rate.png "Calculado con la fórmula de la propia app. Las tres personas son inventadas.")

La primera pide cada tres días, con puntualidad exacta. Diez pedidos, 250 000 wones y un 100% perfecto.

La segunda pide el primer día, cede dos días después y luego no vuelve a pedir en lo que queda de mes. Dos pedidos, 50 000 wones. Su tasa es del 50%, y se queda en el 50% durante casi cuatro semanas sin pedir nada.

La tercera cede el mismo día que la segunda y después sigue pidiendo cada tres días. Once pedidos, más que nadie. Termina con un 91%.

La tasa solo mira los usos, así que solo se mueve cuando usas algo. No pedir no deja ningún rastro en ella. Si has fallado una vez y quieres que el número vuelva a subir, la única manera es comprar eso otra vez, a su tiempo. En un juego tendría sentido, porque se supone que debes lanzar la bola de fuego. El enfriamiento está para marcarte el ritmo. Aquí, para buena parte de la lista, no pulsar nunca el botón sería el mejor resultado posible.

## Contar lo que no pasó

A su lado hay un segundo número, el ahorro estimado del mes, y ese sí intenta contar los pedidos que no hiciste. También está desde la primera versión, y su fórmula no ha cambiado, salvo por una protección contra importes absurdamente grandes.

Calcula cuántas veces permitiría la regla en 30 días. Para la comida a domicilio, son diez. Resta las veces que lo has usado este mes, resta una más y multiplica lo que queda por el precio.

Pruébalo el día uno del mes. Todavía no has hecho nada. Diez menos cero menos uno son nueve, por 25 000 wones. La app dice que has ahorrado 225 000 wones.

![El ahorro estimado empieza en 225 000 wones el día uno y cae hasta cero para quien sigue la regla]({img}/savings.png "La misma fórmula para dos de las personas de arriba. Debajo, lo que muestra cada elemento sugerido antes de que lo hayas usado una sola vez este mes.")

A partir de ahí, cada pedido quita 25 000 hasta que no queda nada, incluidos los que respetaron la regla. La persona del 100% perfecto termina el mes en cero. Las pantallas de bienvenida prometen que, cada vez que respetes un enfriamiento, la app te muestra cuánto has ahorrado. Lo que hace el número cada vez que usas algo a su tiempo es bajar.

Tampoco ve las cosas lentas. Un elemento que te permites una vez al mes da uno menos cero menos uno, así que siempre es cero. La electrónica cada seis meses, a 500 000 wones, es lo más caro de la lista de compras si cedes, y jamás sumará un solo won. El café, a 6000, abre cada mes en 84 000.

El problema es con qué te compara. Te mide frente al máximo que permite tu propia regla. Para saber cuánto has ahorrado tendría que saber cada cuánto pedías antes de tener una regla, y la app nunca lo pregunta.

Está etiquetado como una estimación, y a la segunda persona aquí sí se le reconoce algo, 175 000 wones. Pero los dos números no se ponen de acuerdo sobre quién tuvo un buen mes. El cumplimiento elige a la primera persona. El ahorro elige a la segunda.

Y yo seguí dándoles más espacio. En la misma limpieza del 29 de noviembre quité de la parte superior de la pantalla de inicio los recuentos de elementos listos y en enfriamiento, porque las listas de abajo ya los muestran. Lo que queda ahí arriba es el cumplimiento y el ahorro. Un día después añadí un enlace bajo la cifra de ahorro que se la pasa a otra app mía, Toesagak, para mostrar cuánto antes podrías dejar tu trabajo.

## Antes de sacar el teléfono

Hay un lugar donde ninguno de los dos números opina. Es el momento antes de pulsar nada, cuando quieres saber si todavía estás esperando.

Lo incómodo de preguntarle a un teléfono es que la tienda también está en el teléfono. Lo escribí en noviembre en lo alto de la app para el Apple Watch: saca el teléfono, y la app de compras queda al alcance de la mano una vez más. El reloj sirve para ver la respuesta en la muñeca y dar el asunto por terminado.

![La app del reloj con una lista de enfriamientos y un anillo al que le quedan 1 día y 20 horas para la comida a domicilio]({img}/watch.png "La app del reloj. Muestra qué se está enfriando y qué está listo.")

Muestra la lista, el anillo y el tiempo restante. Si pulsas Log a Use (registrar un uso) demasiado pronto, pregunta una vez: todavía se está enfriando, ¿lo registras igualmente? Un botón dice Log It (registrar). El otro dice I'll Wait (esperaré). Siri responde a la misma pregunta en voz alta, y te devuelve esa misma pregunta si le dices que has usado algo antes de tiempo.

I'll Wait no hace nada. Cierra la pregunta y el anillo sigue su curso. No se cuenta en ninguna parte, así que ninguno de mis dos números sabrá jamás que lo pulsaste.

Esa es la pulsación para la que existe toda la app, y de momento queda sin registrar.

En [CoolTime]({app}) puedes poner enfriamientos a cinco cosas gratis, y la advertencia y la app del reloj vienen incluidas. El círculo acierta con el tiempo que te queda. Tómate con calma la cifra de ahorro, sobre todo el día uno del mes.
