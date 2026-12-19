---
title: La cámara solo tiene que mirar una vez
description: Mi app cuenta los minutos que pasas a la luz del día. Primero filmaba todo el paseo. Después, un solo vistazo decidía cuánto valía el paseo entero.
---
Cuando sales por la puerta de tu casa al mediodía, sabes que estás afuera antes de que la puerta se cierre. No lo vuelves a comprobar en la esquina, y otra vez en el cruce. Lo sabes, y a partir de ahí solo cambia el tiempo.

Mi app lo comprobaba treinta veces por segundo.

Hago [Photosynthesis]({app}), que cuenta los minutos que pasas a la luz del día y los muestra como un pequeño sol con doce rayos. Cuanto más de tu objetivo diario hayas pasado afuera, más rayos se encienden. Hasta este diciembre se llamaba Sunny Sunflower, y dentro había una flor, que aparece más abajo. Esto trata de cómo decide que estás afuera, y de cuánto tardé en ver qué parte de ese trabajo le tocaba al sensor y qué parte le tocaba a un reloj.

## Tomar prestada la cámara

Tu iPhone ya mide la luz que lo rodea. Así sabe la pantalla cuándo atenuarse. A las apps no se les da ese número, de modo que la mía tuvo que buscar otra entrada.

La entrada es la cámara. Para tomar una foto bien iluminada, una cámara calcula cuánto tiempo dejar pasar la luz y con cuánta fuerza amplificarla. Con mucha luz, los dos números son pequeños. Los lees, haces un poco de aritmética y obtienes un brillo aproximado en lux, la unidad habitual para medir cuánta luz cae sobre algo. La app nunca guarda una foto. Usa la cámara en su calidad más baja y solo lee los ajustes.

Todo lo que pase de 300 lux cuenta como exterior. Es una estimación, y la app lo dice en sus ajustes.

La primera versión, de la noche del 8 de febrero, usaba esa estimación de la manera obvia. La cámara seguía encendida durante todo el paseo. Con luz, los minutos corrían, y a oscuras se detenían.

## Siete minutos de veinte

Una cámara siempre encendida gasta batería, y ese fue el motivo que anoté para cambiarla. Cuando volví a las reglas antiguas para este artículo, descubrí que tenían un segundo problema.

Aquella versión decidía que habías entrado después de seis lecturas oscuras seguidas. Tomaba una lectura de cada fotograma, unas treinta por segundo, y promediaba las diez últimas. Así que medio segundo de oscuridad bastaba para terminar tu paseo. Lo conseguía un pulgar sobre la lente, o una manga.

Los siguientes fotogramas con luz empezaban un paseo nuevo. Luego cada trozo se redondeaba hacia abajo a minutos enteros, y los trozos de menos de un minuto se descartaban.

![El mismo paseo con la primera regla y con la segunda]({img}/walk.gif "Un paseo inventado con dieciséis tapones breves de la lente, pasado por las reglas de las dos versiones. Veinte minutos afuera, siete contados.")

Inventé un paseo de veinte minutos en el que la lente se tapa dieciséis veces, entre dos y seis segundos cada vez, y lo pasé por una copia de aquellas reglas. La app registró siete minutos.

El sensor estaba trabajando más de lo necesario, y todo ese trabajo empeoraba la respuesta. Cada lectura de más era otra oportunidad de equivocarse sobre algo que no había cambiado.

## Mirar y luego contar

La primera versión duró más o menos una hora y media, a juzgar por los commits. La segunda entró a las doce y media de la noche.

En ella, la cámara tiene una sola pregunta que responder: ¿estás afuera? En cuanto ha visto suficientes lecturas con luz seguidas, la app anota la hora y apaga la cámara. Cuando pulsas detener, le resta una hora a la otra. Para que una resta funcione no hace falta que nada esté en marcha entre medias.

Eso significaba renunciar a algo. Con la cámara apagada, la app no puede verte volver a entrar, así que tienes que decírselo tú. A cambio, nada de lo que le pase a la lente mientras tanto puede terminar tu paseo. Una mano mal puesta no te manda adentro.

Dos minutos después de ese commit hice otro, para pasar de la cámara trasera a la frontal. La trasera mide mejor. Pero si la app solo necesita una mirada, debería poder echarla mientras sostienes el teléfono como siempre y miras la pantalla. Algo aceptable y en el lugar correcto le gana a algo preciso que apunta al suelo.

Así que a la una de la madrugada los minutos estaban bien. Y esa misma tarde construí encima de ellos algo que estuvo mal hasta noviembre.

## Un vistazo, toda la puntuación

Encima de los minutos puse una batería. La luz del sol la cargaba, y tú le entregabas la carga a un girasol para que no se marchitara.

La luz intensa la cargaba más rápido que la sombra. La fórmula era minutos por brillo medio, dividido entre 3,000.

Suena razonable, hasta que preguntas de dónde sale la media. Yo había apagado la cámara la noche anterior. No había ninguna media. Había unas pocas lecturas del momento en que salías, y el paseo entero se puntuaba con ellas.

Digamos que abres la app debajo de un árbol, donde marca 500 lux, y luego caminas media hora a cielo abierto. Tu batería recibe un 5%. Ábrela diez pasos más allá, a pleno sol, y la misma media hora la llena por completo.

En julio lo mejoré sin ver qué estaba mal. Después de la primera mirada, la cámara ahora seguía encendida 90 segundos, y luego volvía cada dos minutos durante 20 segundos, siempre que la app estuviera en pantalla.

![Cuánto tiempo está encendida la cámara durante media hora afuera]({img}/camera.png "Calculado a partir de los temporizadores de cada versión. En cuanto el teléfono se bloquea o cambias de app, la cámara no puede funcionar en absoluto.")

Eso es más o menos una quinta parte del tiempo, y le daba a la puntuación más de un vistazo en que apoyarse. Pero había tenido que añadir una regla para que las lecturas oscuras no contaran, porque un teléfono en un bolsillo está a oscuras. De modo que la puntuación seguía saliendo de lo que la cámara alcanzara a ver cuando alcanzaba a ver algo.

## Un segundo testigo

Luego añadí un dispositivo que no informa del brillo en absoluto, y la fórmula se quedó sin nada a que agarrarse.

Un Apple Watch lleva su propio registro del tiempo a la luz del día, y con tu permiso una app puede leerlo desde la app Salud. El 4 de noviembre lo añadí como un interruptor en los ajustes, apagado hasta que lo enciendes. Con él, los minutos afuera llegan sin mi cámara y sin que la app esté abierta.

Eso sí, dos testigos traen un nuevo tipo de error. Si caminas 18 minutos con el teléfono contando y el reloj en la muñeca, los dos lo vieron. Por eso la app pide el registro del reloj en tramos de cinco minutos y quita lo que se solape con un tramo que el teléfono ya contó.

![Una pausa para comer contada por el teléfono y el reloj, sin el solapamiento]({img}/overlap.png "Una pausa para comer inventada, pasada por la regla de la propia app. El número de cada casilla son los minutos de luz del día en ese tramo de cinco minutos.")

Esa parte quedó limpia. La batería, no. La fórmula quería un brillo y el reloj no tenía ninguno que dar, así que escribí uno a mano: 5,000 lux, al que llamé el brillo de un día despejado.

A esas alturas, la misma media hora tenía varios precios. Con la cámara, dependía del vistazo. Con el reloj, era siempre un 50%, por un número que yo había elegido. Y si habías dejado el teléfono en casa y anotabas el tiempo después, tus minutos subían y la batería no se movía ni un poco.

![Lo que valían treinta minutos afuera, antes y después]({img}/worth.png "La fórmula antigua y la de hoy, aplicadas a los mismos treinta minutos. Las cifras de brillo son ejemplos. La fórmula y el 5,000 fijo del reloj salen del código.")

Nadie que haya estado media hora de pie afuera diría que esas son tres cosas distintas.

## Quitar el brillo

El 15 de noviembre quité el brillo de la puntuación. La batería se llena con tiempo, y solo con tiempo. Llega a tu objetivo diario y está al 100%, hayan venido los minutos de la cámara, del reloj o de tu propia memoria.

Dejé un comentario encima de la nueva línea de código, que dice que el brillo solo sirve para saber si estás afuera, y que cuánta luz había no importa. Había tardado nueve meses en escribir eso. El trabajo de la cámara era una sola pregunta de sí o no desde la noche del 9 de febrero, y yo le había seguido pidiendo un número porque el número estaba ahí.

Con una única manera de llenar la batería, mucho de lo que la rodeaba dejó de tener razón de ser. Antes la carga se acumulaba primero y se le entregaba al girasol en un segundo paso. Eso se fue, y también el girasol, los consejos que flotaban a su alrededor y la pista que te decía que tocaras dos veces. Lo que tenías ahorrado se traspasó una sola vez, así que nadie perdió nada. Al día siguiente quité también el medidor de brillo de la pantalla principal.

Las miradas breves cada dos minutos siguen ahí. Rellenan el brillo que ves en las estadísticas, y no tienen ni voz ni voto en tus minutos.

![La pantalla de hoy, las estadísticas y el reloj]({img}/app.png "La app con datos de muestra. Las pantallas son de principios de diciembre, unos días después del rediseño.")

## Lo que hay ahora en la pantalla

El 1 de diciembre la pantalla principal pasó a ser un cielo con un sol, un número y un botón. El número es cuánto tiempo has estado afuera hoy. Al lado hay un signo de más grande.

Ese signo de más era antes un enlace pequeño cerca del borde inferior. Añade tiempo que la app no vio: el paseo en el que olvidaste el teléfono, la hora en el jardín. Había sido un recurso de reserva para cuando no se usaba la cámara, apartado a un lado de lo principal. Pero una vez que cada minuto cuenta igual, deja de ser un segundo plato. Alguien que dice que estuvo afuera media hora es un testigo al menos tan bueno como una cámara que levantó la vista un segundo.

Una vez llena, la batería baja un 2.5% por hora, así que una llena dura 40 horas. Lo luminoso que fue el día no interviene en ningún lado. Un martes gris llena la batería igual de bien que uno azul, siempre que hayas estado afuera.

Contar, el objetivo, los minutos de tu reloj y tu historial son gratis en [Photosynthesis]({app}). Los widgets, la vista en vivo en la pantalla de bloqueo y las estadísticas mensuales están en la versión de pago. La cámara pide permiso una vez, mira la luz y le deja el resto al reloj.
