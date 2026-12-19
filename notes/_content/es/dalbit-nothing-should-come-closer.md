---
title: Nada debería venir hacia ti en la oscuridad
description: Una app para dormir tardó cuatro años en reducirse a una sola luna. Después hice que la luna saliera volando hacia gente que intentaba dormirse.
---
Estás en la cama con la luz apagada. En tu teléfono suena la lluvia. En la pantalla, a lo lejos y justo de frente, aparece un puntito gris. Crece, despacio, en el centro mismo, hasta ser tan ancho como la palma de tu mano. Luego se desliza hacia un lado, y detrás hay otro punto.

Eso lo construí en agosto y me parecía relajante. Me imaginaba una deriva por el espacio.

[Dalbit]({app}) es una app para dormirse con sonido. Superpones lluvia, gotas de agua, pájaros o un piano en una mezcla, y un temporizador la va apagando cuando ya te has dormido. El nombre significa luz de luna en coreano, y casi todo lo que haces en ella lo haces tocando una luna. Esto va de cómo llegó a quedarse en esa luna, y de lo que hice mal cuando la luna era lo único con lo que me quedaba jugar.

## Antes de que hubiera una luna

No la empecé yo solo. Hice el primer commit el 22 de mayo de 2022, y al día siguiente llegaron los commits de otras personas. La versión 1.0 se dio por terminada una semana después. La app se llamaba entonces Lullaby Recipe, y la pantalla donde creabas un sonido tenía tres filas, para una base, una melodía y algo de la naturaleza. Elegías uno de cada fila y pulsabas Blend (mezclar).

En 2023 un equipo la rehízo con el nombre RelaxOn. La mayor parte de ese trabajo fue suyo y no mío. Su versión tenía un dial con cuatro anillos, uno dentro de otro, para cada cuánto se repite un sonido, lo fuerte que suena, lo agudo que es y qué variación oyes.

Luego estuvo parada más de dos años. Cuando la retomé a finales de 2025, la idea de 2022 me seguía pareciendo acertada. En el mundo hay ruido blanco de sobra, y lo que lleva tiempo es encontrar el que te va bien. Si te construyes el tuyo y lo guardas, solo tienes que buscar una vez.

Lo que no me parecía acertado era cuánto había que pulsar. En junio de 2026 la primera pantalla tenía un título, dos botones redondos, una fila de sugerencias, una bola luminosa y un pequeño reproductor abajo.

![Cuatro versiones de la pantalla principal, de tres filas de opciones a una luna]({img}/homes.png "Dibujado a partir del código de diseño de cada versión. La segunda es la pantalla para dar forma a un sonido, las demás son donde empezabas.")

El 18 de junio quité el título, las sugerencias y el reproductor, y dejé un único botón de reproducción muy grande. También tenía presentes a las personas que no pueden ver la pantalla. Un solo objetivo grande es fácil de encontrar, y siempre tiene algo que reproducir.

Tres días después el botón era una luna. La tocas y el sonido empieza o se detiene. La haces rodar hacia un lado para pasar a otro sonido. La haces rodar hacia arriba y aparece el temporizador, hacia abajo y aparecen tus mezclas guardadas.

## La bola que volvía

Hacerla rodar era más difícil de lo que parece. Empujaba la luna hacia la izquierda y se deslizaba un poco, y luego rebotaba hasta donde estaba. No parecía una bola girando. Parecía una bola que se negaba a girar.

La noche del 21 de junio decidí que no se estaba reconociendo el gesto de deslizar. Hacían falta 50 puntos de movimiento para que contara, siendo el punto la unidad en la que un teléfono mide su pantalla, así que lo bajé a 24 y lo dejé anotado como la causa.

Nueve minutos después hice el commit de la causa de verdad. Para animar algo, yo le daba al sistema una primera imagen y una última imagen y dejaba que rellenara lo de en medio. En una vuelta completa, esas dos imágenes son la misma. El símbolo de reproducción empieza en el centro y termina en el centro, así que el sistema dedujo, con razón, que no había nada que mover.

![Una vuelta completa dibujada mezclando imágenes, y mezclando el ángulo]({img}/roll.png "La misma vuelta completa en siete pasos. En la fila de arriba el principio y el final coinciden, así que no hay nada que rellenar.")

El arreglo fue que el sistema interpolara el ángulo y volviera a dibujar la superficie en cada paso. El símbolo recorre el borde, desaparece por detrás y vuelve por el otro lado.

Arreglé la causa y dejé puesto el primer arreglo. Los 24 puntos se quedaron. Toda la pantalla está atenta a ese gesto, así que desde entonces un dedo que solo la rozara cambiaba el sonido. Eso duró dos meses. El 21 de agosto subí la distancia a 130 puntos, que es más o menos un quinto de vuelta, y añadí un pequeño toque que notas cuando has llegado lo bastante lejos.

## Una sombra que nadie habría podido ver

Mientras suena un sonido, una sombra avanza lentamente por la luna. No es una barra de progreso. Quería una manera de sentir que el tiempo pasaba sin mostrar un número, porque los números te despiertan.

En agosto descubrí que había estado quieta.

El código se ejecutaba. La sombra tardaba casi diecinueve minutos en cruzar, y yo había usado la curva suave estándar, la que empieza despacio y termina despacio. Estirado a lo largo de diecinueve minutos, ese arranque lento dura más de lo que nadie mira la pantalla. En los primeros 24 segundos después de ponerse en marcha recorría menos de una milésima de su camino, y además tiene el borde difuminado.

![La sombra de la luna en seis momentos, antes y después del arreglo]({img}/shadow.png "Las dos versiones del ritmo de la sombra, calculadas en los mismos momentos. En la fila de arriba, el minuto uno y el minuto dos son casi la misma imagen.")

Así que ahora se mueve a ritmo constante y tarda ocho minutos. Había confundido lo lento y tranquilo con lo que no cambia. Fue algo útil de aprender, y después me lo aprendí demasiado bien.

## ¿Quién se mueve?

El 20 de agosto la luna pasó a ser una bola 3D de verdad, con cráteres y luz que llega de un lado. Quedaba bien, y quise que flotara.

Primero la dejé vagar un poco. Aquello parecía una luna deslizándose por una pantalla. Lo que yo buscaba era lo otro, la sensación de que quien va a la deriva eres tú. Para eso, todo tiene que desplazarse a la vez, y lo cercano más que lo lejano. Así que até las estrellas y la luna a un mismo balanceo lento.

Seguía siendo solo un balanceo. Para viajar de verdad, decidí, tienes que pasar junto a algo. Esa tarde le di a la luna una trayectoria. Saldría de la lejanía, pasaría de largo y se desvanecería, mientras una segunda partía detrás de ella, de modo que siempre hubiera una en camino.

Entonces me di cuenta de que las estrellas se movían hacia dentro, hacia el centro, que es lo que verías si fueras hacia atrás. Les di la vuelta. Ahora los cuerpos venían justo de frente, crecían y solo se apartaban en el último momento. Todo decía por fin lo mismo: estás avanzando.

Cada uno de esos pasos hacía más convincente el anterior. Nunca me paré a preguntarme de qué te estaba convenciendo.

Esa noche sí apareció una señal de aviso. El viaje seguía el reloj, así que al abrir la app la luna podía estar en cualquier parte, o casi desaparecida, y la luna es lo que se pulsa. También a eso le puse un parche. El viaje empezaría de nuevo cada vez que volvieras, y la luna esperaría un rato delante de ti antes de irse. Me había dado cuenta de que mi único botón se iba volando, y mi respuesta fue retrasar el vuelo.

## Se lee como un choque

La versión con la luna viajera salió en octubre. El 21 de noviembre desmonté el viaje.

La nota que dejé lo explica en una línea. Algo que crece mientras viene directo hacia ti se lee, por instinto, como algo que está a punto de golpearte. En un juego, de eso se trata. En una app para dormirse es casi lo peor que podrías poner en la pantalla, y yo lo había puesto en bucle, con uno nuevo cada minuto más o menos.

Ese mismo día, un poco antes, había intentado salvarlo haciendo que el viaje durara el doble. Eso te daba un choque más lento.

![Las lunas de agosto que se acercaban, junto a la única luna de hoy]({img}/approach.gif "Dos minutos comprimidos en cinco segundos, con las fórmulas de la propia app para ambas trayectorias. El dibujo de la luna es mío.")

Ahora hay una sola luna y se queda en el centro. Se desplaza unos pocos puntos a lo largo de un minuto o dos, en un bucle que no llega a repetirse del todo. Sigue acercándose y alejándose, pero el tamaño cambia menos de un dos por ciento en cada sentido, y eso no lo vas a notar.

![Lo grande que se ve cada cuerpo a lo largo de cuatro minutos]({img}/size.png "Calculado a partir de las dos versiones de la trayectoria. Las líneas rosa y naranja son las lunas que venían y se iban.")

La sensación de flotar no se fue con el viaje. Ahora la sostienen las estrellas y unas nubes tenues muy por detrás de ellas, junto con aquel balanceo lento. Antes también cruzaban el cielo una nave espacial que parpadeaba y unos planetas planos. Se fueron el mismo día, porque una luz que parpadea está pidiendo que la miren.

La sombra recibió además otra reparación. La luna 3D la había perdido, y desde ese día la produce la propia luz. Mientras suena un sonido, el sol se va moviendo despacio hacia un lado. Cuando paras, la luna vuelve a llenarse.

## Una sola cosa que pulsar

![Dalbit hoy: los sonidos guardados, la luna y el temporizador]({img}/app.png "Dalbit ahora. Las otras dos pantallas están encima y debajo de la luna, y se llega a ellas haciéndola rodar.")

Ahora hay un comentario al principio del archivo de la luna, y empieza con «no hagas que venga hacia ti». Debajo están los motivos. Uno es el choque. El otro es más sencillo que cualquier cosa sobre el instinto: esto es lo que la gente toca, así que si se va del centro de la pantalla, no saben qué pulsar.

Cuatro años de quitar cosas habían terminado en un único objeto que lo hace todo, y por eso mismo era el objeto equivocado para mandarlo de viaje.

[Dalbit se descarga gratis]({app}), y escuchar sus sonidos también lo es. Pon uno y deja el teléfono boca abajo si quieres. La luna estará donde la dejaste.
