---
title: El rojo vivo es un color oscuro
description: Hice un temporizador que toma el color de tus diapositivas y pinta los números con el color opuesto. Luego probé 3,960 fondos y vi que en casi la mitad desaparecía.
---
Pon un rojo puro junto a un verde azulado apagado, el color de un estanque a la sombra. Un selector de color te dirá que el rojo es el doble de brillante. Medidos como el ojo recibe de verdad la luz, son casi exactamente iguales. Pinta números rojos sobre ese verde azulado y desaparecen.

Lo descubrí porque mi temporizador hacía justo eso, la misma tarde en que construí la función que debía hacerlo encajar en cualquier diapositiva.

[StickyPresenter]({app}) es una app de Mac para gente que da charlas. Hace flotar notas y una cuenta atrás sobre tus diapositivas, para que veas cuánto tiempo te queda sin salir de Keynote. La cuenta atrás está en una pequeña ventana cuadrada, normalmente en una esquina de la pantalla proyectada, donde el público también la ve. Esto va de qué color debería tener ese cuadrado.

## Tomar prestado el color de la diapositiva

El 19 de agosto añadí un cuarto tema, después de sistema, claro y oscuro. Lo llamé camaleón.

La idea era sencilla. El temporizador lee el color de lo que tiene detrás, lo toma como su propio fondo y se funde con él. Los números y el anillo que muestra el paso del tiempo reciben el color opuesto, el del otro lado del círculo cromático, para que destaquen. Diapositiva azul marino, números ámbar. Diapositiva roja, números verde azulado.

Obtener el color es la parte fácil. Cada 0.9 segundos la app toma una imagen diminuta del trozo de pantalla que hay bajo el temporizador, de 24 por 24 píxeles, y la promedia en un solo color. Es frecuencia suficiente para seguir una charla, que cambia de diapositiva cada pocos segundos como mucho, y cuesta tan poco que la batería no lo nota. El temporizador tiene que dejarse a sí mismo fuera de esa imagen. Si no lo hiciera, leería su propio fondo, se pintaría de eso y lo volvería a leer.

Sabía que con el color opuesto no bastaba. Dos colores pueden ser opuestos en tono e igual de claros, y entonces no puedes leer uno sobre el otro. Así que la primera versión también empujaba el brillo de los números hasta el extremo. En una diapositiva oscura, los números subían al brillo máximo. En una clara, bajaban. En una gris o blanca, donde no hay color al que oponerse, usaba negro o blanco.

Entró en la app poco antes de las cuatro de la tarde.

## Dos horas después

Antes de publicarlo lo comprobé con una gama amplia de colores de fondo, en lugar de las pocas diapositivas que tenía a mano. Para cada fondo calculé el color que pintaría el temporizador y medí el contraste entre los dos.

El contraste es una proporción. Uno a uno significa que los dos colores son igual de claros y el texto es invisible. Veintiuno a uno es negro sobre blanco. La regla habitual para que un texto se lea es 4.5 a 1.

Mi nota de esa noche dice que comprobé 3,960 combinaciones, y que el 45.8% no llegaba a 4.5 a 1. La peor era 1.00. En algunas diapositivas, los números eran exactamente igual de claros que el fondo.

![Las mismas seis diapositivas con tres reglas]({img}/slides.gif "La primera columna es la idea tal cual, que nunca se publicó. La del medio es la versión de la tarde. El contraste por debajo de 3:1 está en naranja.")

Para este artículo copié la versión de la tarde del código antiguo y la ejecuté con una cuadrícula del mismo tamaño: 36 tonos alrededor del círculo, 11 niveles de saturación y 10 de brillo. Me salió un 42.6% por debajo de 4.5 a 1, y una cuarta parte de todos los fondos por debajo de 3 a 1. La nota no dice cómo estaba espaciada su cuadrícula, así que mis números no coinciden hasta el decimal. El peor caso sale igual, 1.00.

![Con qué frecuencia se queda corta cada regla]({img}/rates.png "Ejecutado de nuevo para este artículo con 3,960 colores de fondo. El opuesto sin más es peor que inútil en casi todas las diapositivas.")

## Por qué desapareció el rojo

Los peores casos tenían algo en común. Toma una diapositiva de un verde azulado oscuro. La primera versión la miraba, decidía que era oscura y subía los números al brillo máximo. El color opuesto al verde azulado es el rojo, así que el temporizador pintaba un rojo vivo.

El problema es que el "brillo" de un selector de color no es lo que ve el ojo. Ese control te dice cuánto del color está encendido. El rojo puro a brillo máximo sigue siendo bastante oscuro para nosotros, porque nuestros ojos son mucho más sensibles al verde que al rojo o al azul. La diapositiva verde azulada tenía mucho verde. Medidos como es debido, el rojo vivo y el verde azulado apagado emiten la misma cantidad de luz.

Así que "empujar los números al extremo brillante" sonaba a una regla sobre la luz, y en realidad era una regla sobre un control deslizante. En muchas parejas de colores las dos cosas coinciden más o menos. Donde no coincidían, el temporizador se esfumaba. Podría haber empezado a añadir excepciones. Me pareció mejor dejar de predecir.

## Probar todos los rojos

Esa noche, unas dos horas después de la primera versión, sustituí la suposición por una búsqueda.

La app sigue usando el tono opuesto. Pero en vez de calcular un solo brillo y confiar, prueba 180 versiones de ese tono, 9 niveles de saturación por 20 de brillo, y mide el contraste real de cada una con la diapositiva. Luego elige por orden. Primera opción: una versión claramente de color con un contraste de al menos 4.5. Si no hay ninguna, una claramente de color con al menos 3. Si tampoco la hay, cualquiera con al menos 3, que suele ser un matiz profundo y oscuro del color. Solo si no pasa nada recurre al negro o al blanco.

![Todos los candidatos para una diapositiva verde azulada oscura]({img}/candidates.png "La búsqueda que hace la versión de la noche, dibujada. La versión de la tarde saltaba al extremo derecho y caía en un color sin ningún contraste.")

El mínimo es 3 a 1, no 4.5. No es un atajo. Los números del temporizador son enormes y gruesos, y el anillo es una línea ancha, y para textos y formas grandes como esos el mínimo habitual es 3 a 1. Quería 4.5 donde pudiera conseguirlo, pero no estaba dispuesto a cambiar un temporizador de color por uno negro solo para llegar ahí.

Con los mismos 3,960 fondos, la nueva regla nunca baja de 3. El peor caso es 3.00.

![180 fondos con una misma saturación, antes y después]({img}/map.png "Una rebanada de la cuadrícula. Cada cuadrado es un fondo con el número que pintaría encima cada versión.")

El coste se ve en la fila inferior de esa imagen. En diapositivas oscuras y apagadas, los números ya no son el opuesto brillante y luminoso que había imaginado. Son versiones más oscuras o más pálidas, porque eso es lo que el ojo puede leer de verdad.

## Colores que significan algo

A la mañana siguiente encontré tres colores que se escapaban de todo esto.

El temporizador tiene un modo Pomodoro, en el que se turnan la concentración y el descanso. La concentración es rojo tomate y el descanso, verde menta, para que sepas de un vistazo en cuál estás. Cuando se acaba el tiempo, el anillo se pone de otro rojo. Los tres eran colores fijos. El tema camaleón les daba un fondo garantizado y nunca los comprobaba contra él, así que en una diapositiva roja el anillo de concentración simplemente se hundía.

![Los colores de concentración y descanso en seis diapositivas]({img}/pomodoro.png "El contraste, debajo de cada punto. Arriba, los colores fijos. Abajo, los mismos colores tras el cambio del 20 de agosto.")

Aquí no podía usar el color opuesto. Un anillo de concentración que se vuelve verde en una diapositiva roja ya no significa concentración. Así que estos colores conservan su tono y solo se mueven la saturación y el brillo, con la misma búsqueda de 180 pasos. El tomate sigue siendo algún tipo de rojo, y la menta, algún tipo de verde. Con 3,600 fondos y cada uno de los tres colores, ninguno bajó de 3 a 1.

El puntito que parpadea cuando ha pasado una cuarta parte del tiempo tenía el mismo problema con otra forma. Había probado el ámbar. En diapositivas claras, la búsqueda oscurecía el ámbar para que se pudiera leer, y un ámbar oscuro es marrón. Un color también puede perder su significado porque lo muevan. El punto es ahora gris, el gris más cercano al centro que todavía llega a 3 a 1, así que nunca se convierte en una mancha negra o blanca que parezca parte del anillo.

Más tarde esa mañana, cuando añadí un aviso que pone los números en rojo cerca del final, pasó por ese mismo ajuste desde el primer día.

## Pedir permiso para mirar la pantalla

Había una cosa más de la que dependía el color, y no eran las cuentas.

Para leer el color que hay detrás del temporizador, la app necesita el permiso de grabación de pantalla de macOS. La primera versión lo pedía en cuanto elegías camaleón, con el aviso del propio sistema y sin explicación. Que una app de temporizador pida grabar tu pantalla es una petición extraña. Si decías que no, macOS no volvía a preguntar, y el tema pasaba sin ruido al normal, sin ninguna señal de por qué.

El 2 de octubre puse una explicación corta antes de la pregunta del sistema. Dice qué lee la app, el color que está justo detrás del temporizador, más o menos una vez por segundo, y que la imagen solo se usa para calcular un color y nunca se guarda ni se envía a ningún sitio. Si ya habías dicho que no, hay un botón que abre la página correspondiente de Ajustes del Sistema.

## Qué hace ahora

Elige el tema camaleón y el temporizador toma el color de tu diapositiva alrededor de un segundo después de cada cambio. Los números salen del lado opuesto del círculo, con la intensidad que los mantenga legibles en esa diapositiva. La concentración sigue siendo roja y el descanso sigue siendo verde, un poco más oscuros o más claros de lo normal según lo que tengan detrás.

El color opuesto me sigue gustando. Es lo que hace que el temporizador parezca pertenecer a la diapositiva. Solo dejé de confiar en que se leyera por sí solo.

[StickyPresenter está en la App Store]({app}). Dos temporizadores y cinco notas son gratis, y el tema camaleón viene con el plan Plus. Si lo pruebas, empieza por tu diapositiva más oscura y apagada. Ahí es donde antes desaparecía.
