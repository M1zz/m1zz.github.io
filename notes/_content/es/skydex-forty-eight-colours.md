---
title: Un día no tiene cuarenta y ocho colores
description: Hice un tablero para reunir los colores del cielo de un día. Luego medí el día y descubrí que no para de repetirse.
---
Fotografía el cielo a las diez de la mañana. Fotografíalo otra vez a las cuatro de la tarde. En un día despejado de agosto en Seúl, según los números con los que trabaja mi app, esos dos son el mismo azul.

Yo no lo sabía cuando empecé. Ya había dibujado un tablero con cuarenta y ocho círculos vacíos, uno por cada color por el que pasa el cielo en un día, y le estaba pidiendo a la gente que lo llenara.

Hago [SkyDex]({app}), una app para coleccionar colores del cielo. Tomas una foto, la app calcula de qué color era ese cielo y se rellena una bolita del tablero. Esta es la historia de cómo el tablero pasó de ser un reloj a ser el calendario de un día y luego algo que no es un día en absoluto, y de lo que tuve que medir antes de entender por qué.

![Una foto rellena ocho bolitas en el tablero antiguo y una en el nuevo]({img}/one-photo.gif "La misma foto en el tablero antiguo y en el nuevo. Los dos tableros están dibujados con el propio código de color de la app.")

## La versión que te juzgaba

El primer commit es del 9 de agosto. En esa versión, una foto al día iba formando un muestrario, y la app decidía si cada cielo era nuevo. Comparaba tu foto con los colores que ya tenías y, si se parecía demasiado a alguno, no contaba.

Intenté suavizarlo. De un cielo nunca se decía que estuviera mal, solo que era "already known" (ya conocido). Seguía siendo una máquina diciéndote que aquello que te habías parado a mirar era un duplicado.

Dos días después borré el juicio. Todo, incluido el archivo que medía la distancia entre dos colores. La nueva regla era que si disparas, entra. Si la app no encuentra un trozo de cielo despejado en tu imagen, va bajando por una lista de alternativas y se queda con el mejor color que consiga, porque una app así nunca debería decir que no.

Eso fue el 11 de agosto, y fue también el día en que llegó el tablero.

## Cuarenta y ocho círculos

El tablero tiene ocho filas de seis. Empieza a medianoche en la esquina superior izquierda, pasa por el amanecer y los azules, luego por el atardecer, y termina otra vez de noche.

Le quité todas las palabras. Había etiquetas para las partes del día, franjas horarias y un recuento de lo que llevabas reunido. Pero el tablero ya se aclara a medida que bajas y luego vuelve a oscurecerse, y nadie necesita la palabra "amanecer" para leer eso. Las palabras competían con lo único que valía la pena mirar.

Los huecos llevaron más tiempo. Primero los dibujé como círculos rellenos y tenues, y era imposible distinguirlos de los de verdad. Una foto de un mediodía nublado y la versión tenue del azul del mediodía son casi el mismo color, así que ninguna transparencia los separaba. Probé también con gris liso. Sobre un fondo oscuro, los círculos grises destacaban más que los cielos nocturnos que la gente había reunido de verdad, y lo que no tienes no debería ser la estrella del tablero. Al final un hueco pasó a ser un anillo con un agujero. Ahora es la forma la que te lo dice, y el color solo ayuda.

Ese día hubo una idea más. Cuando llenaras los cuarenta y ocho, el tablero se dividiría en noventa y seis, y después en ciento noventa y dos. No se perdería nada, el mismo día volvería en pasos más finos.

Duró un día.

## Coleccionar lo que no era

El 12 de agosto escribí una línea al principio de un commit: lo que se colecciona es el color, no la hora.

El tablero había estado usando el reloj para decidir adónde iba una foto. Cuarenta y ocho círculos eran cuarenta y ocho porciones del día, y una imagen tomada a las 2:40 caía en la porción de las 2:40. El color del cielo, en una app sobre el color del cielo, no decidía nada.

Así que le di la vuelta. Los cuarenta y ocho círculos pasaron a ser los colores por los que pasaría el cielo de hoy, calculados a partir de dónde está el sol en tu ubicación. Un círculo se rellenaba si algo de toda tu colección se le acercaba lo suficiente. La misma colección llenaría mañana un tablero distinto.

Para eso hacía falta el archivo que había borrado el día anterior. Lo recuperé tal como estaba. Había sido la herramienta correcta desde el principio, y yo la había estado usando para rechazar a la gente. Ahora estaba ahí para buscarle un sitio a lo que traían.

"Lo bastante cerca" se convirtió en un solo número, 3.5, en una escala hecha para reflejar lo distintos que le parecen dos colores a una persona. Yo había medido que los círculos vecinos del tablero quedaban a unos 3.2 de distancia, así que una foto solía cubrir su propio círculo y unos cuantos de alrededor. Lo noté, y lo apunté como una virtud: si tienes un azul, de verdad has cubierto un tramo de la tarde.

Hasta me dejé una nota diciendo que aquello no era un fallo que hubiera que esconder. Tardé una semana en descubrir que sí lo era.

## Ponerle nombre a un azul

Entretanto, también me equivoqué con los nombres.

Cada color capturado tenía un nombre de una paleta tradicional, con su fuente. Los nombres eran exactos, e inútiles. Uno de ellos era Light Steel Blue (azul acero claro). Intenta ver un cielo en eso.

Así que escribí una segunda lista, y no tiene ni un solo nombre de color de verdad. Tiene cosas: jeans mojados, hielo fino, azulejo de piscina, el rojo de la salsa del tteokbokki (los pastelitos de arroz coreanos en salsa picante). La prueba para cada uno era si alguien que no había visto la foto podía imaginarse el color a partir de las palabras, y si alguien que había visto las dos cosas asentiría. Si una comparación necesitaba explicación, ya estaba fuera.

![Ocho de los colores con sus nombres]({img}/names.png "Ocho de los noventa y cinco. Todos salen de la cocina, la ropa lavada, la papelería, el tiempo y la comida.")

Luego comparé la lista con cielos. Pasé por ella sesenta y seis colores de muestra, despejados, nublados y lluviosos, y miré a qué distancia quedaba cada uno de su nombre más cercano. Con ochenta nombres, doce de los cielos no tenían nada cerca. Faltaba una región entera, la de los marrones turbios de un atardecer nublado. Nadie pone esos en un póster. Añadí quince más, entre ellos cartón mojado, té con leche frío y ladrillo manchado de ceniza, y entonces no quedó ninguno fuera.

Creía que estaba arreglando los nombres. También estaba construyendo lo que arreglaría el tablero.

## La misma frase, dos veces

El 19 de agosto miré el tablero y vi el mismo color, con la misma nota que yo había escrito, en dos sitios.

Funcionaba tal como estaba diseñado. Una foto quedaba lo bastante cerca de varios círculos, así que los rellenaba todos. En un tablero de cuarenta y ocho, con quince fotos de muestra, había treinta y seis círculos llenos. Parecía generoso. En realidad eran las mismas pocas imágenes impresas una y otra vez.

El anochecer lo empeoraba. El cielo pasa por una serie de colores al subir y por muchos de los mismos al bajar, así que un martes gris podía aparecer en los dos extremos del día.

El primer arreglo era fácil de enunciar. Un cielo rellena un círculo y con eso se gasta. También cambié quién elige. Si cada círculo escoge su foto favorita, todos escogen la misma. Si miras a la vez todas las parejas de círculo y foto y resuelves primero la más cercana, el círculo que acaba de perder su favorita todavía puede quedarse con su segunda opción.

Las quince fotos rellenaban ahora quince círculos. El número del tablero había caído a menos de la mitad y, por primera vez, era verdad.

Pero me dejó con un tablero muy difícil de llenar, y quise saber por qué.

## Medir un día

Si una foto encaja en varios círculos, es que los círculos están demasiado juntos. Entonces, ¿por qué no separarlos y hacer que los cuarenta y ocho sean distintos desde el principio?

Intenté calcular cuánto sitio había. Tomé la línea que un día despejado traza a través del color, de medianoche a medianoche, y sumé todo lo que recorre. Dio 226.7. Para que cuarenta y ocho círculos quedaran lo bastante separados como para que ninguna foto pudiera encajar jamás en dos, necesitaba 329.

![La distancia que recorre un día comparada con la distancia necesaria]({img}/length.png "La misma escala de antes. 3.5 es más o menos el alcance de una foto, así que entre dos círculos hacen falta 7.")

No hay suficiente día. Podría haber pasado un mes moviendo los círculos y no habría funcionado, porque los colores que quería no están ahí.

Y la línea ni siquiera va todo el rato hacia un lugar nuevo. Vuelve sobre sus pasos.

![Los colores de un día en orden, con las 10:00 y las 16:00 marcadas como el mismo azul]({img}/strips.png "Arriba, el camino del cielo a lo largo de un día. Abajo, de qué está hecho hoy el tablero.")

Las diez de la mañana y las cuatro de la tarde están a 0.15. Nadie puede ver 0.15. Si comparas cada círculo con todos los demás, 164 de las 1128 parejas están lo bastante cerca como para compartir una foto, y en un gráfico forman una X. Un brazo son los vecinos, como era de esperar. El otro brazo es la mañana encontrándose con la tarde.

![Gráfico de todas las parejas de bolitas que podrían compartir una foto, antes y después]({img}/pairs.png "El rosa marca dos bolitas que una misma foto podría rellenar. A la izquierda, el tablero antiguo. A la derecha, el nuevo.")

Yo había pensado en el día como una lista de cuarenta y ocho colores. Se parece más a una carretera por la que sales y por la que vuelves.

## Yema de huevo a medianoche

Si un día no contiene cuarenta y ocho colores, el tablero no puede ser un día. Tiene que hacerse con todos los cielos que existen.

De esos ya tenía una lista. Los noventa y cinco nombres eran colores en los que caen cielos reales, comprobados con días despejados, nublados y lluviosos. Así que empecé por el más oscuro y fui añadiendo el que quedara más lejos de todos los elegidos hasta entonces, hasta tener cuarenta y ocho. Los dos más cercanos están a 7.0, justo el doble del alcance de una foto. Ninguna imagen puede volver a encajar en dos círculos.

Después tuve que decidir dónde va cada color, y eso primero lo hice mal.

Todavía quería que el tablero dijera algo sobre el día de hoy. Así que coloqué los cuarenta y ocho colores a lo largo de la línea de hoy, empezando por el más parecido. En un día despejado iba bien. En un día nublado toda la línea es gris, cada color sigue teniendo que ir a algún sitio, y lo que sobra cae en lo que sobra. En el tablero nublado, la medianoche salió yema de huevo. Con lluvia era una camisa blanca recién planchada.

Un tablero con yema de huevo a medianoche es peor que un tablero que se repite.

Así que ahora el orden es fijo. Los colores se ordenan una sola vez a lo largo del camino que sigue un día, desde pantalla apagada y negro de piedra de tinta, pasando por jeans mojados, hielo fino y yema de huevo, hasta piel de uva y fósforo consumido, y ahí se quedan. Es menos suave que el tablero antiguo. Así se ve cuando los colores son distintos de verdad.

Costó algo, y lo apunté en su momento: el tablero dejó de hablar de hoy. Toca un círculo vacío y te dice dos cosas por separado, el color que buscas y cómo se ve un cielo sin nubes a esa hora. Yo había estado haciendo que una sola imagen respondiera a las dos preguntas, y una de las respuestas siempre era un poco falsa.

![El tablero, un cielo con su nota y un hueco]({img}/app.png "SkyDex hoy. La línea del globo azul es lo único de esa pantalla que la app no calculó por sí sola.")

## El pronóstico que nadie vio

Hay una pieza más de la que yo estaba seguro.

Desde el segundo día, SkyDex le preguntaba al servicio meteorológico de Apple cómo sería el cielo de mañana, para poder avisarte de cuándo habría algo por lo que valiera la pena levantar la vista. Solo hablaba los días buenos. Una semana gris sería una semana en silencio.

La revisión de la app volvió preguntando dónde estaba la atribución de los datos del tiempo. Yo la había puesto, pero como una línea de texto al pie de una pantalla. Lo rehíce para que la atribución se cargue primero y, si no hay atribución, no haya pronóstico.

Entonces la revisión volvió otra vez. Seguían sin verla. Esta vez descubrí por qué: el pronóstico nunca había llegado. Durante once días la petición había estado fallando y, como la atribución iba atada al pronóstico, tampoco había habido nunca atribución. Me había pasado días puliendo algo que no había aparecido en el teléfono de nadie.

Lo quité todo el 23 de agosto. Solo cambiaron dos lugares de la pantalla, y ningún usuario había visto jamás ninguno de los dos.

## Lo que hace ahora

Apuntas al cielo, disparas, y entra. Una foto que tomas hoy va a su propia media hora, sea cual sea el color que haya salido, porque quien estaba allí eras tú y no la tabla. Después encuentra su sitio por el color. Puedes escribir una línea sobre ella, y la línea vuelve tecleándose sobre la foto cuando pulsas ese círculo.

También puedes prestarle el color de un cielo a otra foto. Es solo para la imagen que compartes. El original se queda como lo vio la cámara, porque si la colección guardara colores que nunca estuvieron sobre tu cabeza, cada pantalla de la app empezaría a mentir un poco.

El tablero es gratis, los cuarenta y ocho. Sigue siendo difícil de llenar. Ahora sé por qué, y he dejado de intentar arreglarlo.

[SkyDex está en el App Store]({app}). Si quieres llevar ventaja, sáltate las cuatro de la tarde. Esa ya la tienes desde esta mañana.
