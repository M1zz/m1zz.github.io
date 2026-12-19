---
title: El fuego hacía que se redibujara todo
description: Seguí enriqueciendo el fuego de mi app y luego intenté abaratarlo. El costo real estaba en otro sitio: el reloj del fuego hacía que toda la pantalla se recalculara 30 veces por segundo.
---
[Burning Parchment]({app}) muestra tu día como una hoja de pergamino que arde desde que te despiertas hasta que te acuestas. Una línea de fuego cruza la página, la parte quemada cae en un montoncito de ceniza y, debajo, una cuenta atrás te dice cuánto tiempo te queda.

El fuego es toda la idea, así que durante casi todo este año lo traté como el lugar donde poner el esfuerzo. Esta es la historia de lo que costó eso, de cómo fui primero a por la parte equivocada del costo, y de la única línea del historial de commits que aún no puedo explicar del todo: el 27 de noviembre escribí que la app se había quedado congelada 67 segundos por hora.

## Un fuego más rico cada mes

El registro de cómo el fuego se fue haciendo pesado es fácil de leer, porque cada paso tuvo su propio commit.

![Cuándo el fuego se volvió más pesado y cuándo más ligero]({img}/timeline.png "Fechas y descripciones tomadas de los commits.")

El 10 de febrero, el corazón en llamas de la pantalla de dormir recibió 35 partículas de brasa dibujadas en un lienzo, ocho llamas en lugar de tres y un resplandor en tres capas. En octubre el fuego tuvo temas de color. El 15 de octubre tuvo cuatro tipos: una vela, que es la predeterminada, un incendio forestal, un rescoldo y chispas. Dos de ellos se ejecutan como pequeños programas en el chip gráfico, con ruido para el parpadeo y un resplandor en el borde. El 25 de octubre la vela se volvió realista. El commit enumera una llama que sube, un borde que brilla como el carbón, una franja chamuscada a lo largo, luz sobre el papel y un humo tenue.

Ninguno de esos commits venía con una medición.

## La primera señal: los ajustes iban a tirones

El 2 de noviembre la pantalla de ajustes iba a tirones al desplazarla. Es la primera señal del costo que aparece en los commits, y el arreglo fue a por el desperdicio más visible.

Los ajustes se abren como una hoja encima de la pantalla principal. El pergamino de debajo seguía ardiendo a toda velocidad mientras estabas ahí. Lo mismo pasaba detrás de la pantalla de fechas límite, de los fragmentos, de las urnas de ceniza y de la pantalla donde soplas para apagar el fuego, e incluso cuando la app no estaba en primer plano. En el nuevo selector de llamas, un carrusel de tarjetas con un fuego de verdad ardiendo en cada una, también ardían las tarjetas que habían quedado fuera, a un lado.

![Los ajustes sobre un pergamino que arde]({img}/behind.png "Dos capturas reales, puestas juntas para esta imagen. Los números son los del commit.")

El arreglo fue dejar de dibujar lo que nadie podía ver. El pergamino tapado se detiene. Las pantallas en las que no se mueve nada, como la que sale después de apagar el fuego, dejan de redibujarse. En el carrusel solo arde la tarjeta del centro, y las que están fuera de la pantalla se paran. El commit registra que, con los ajustes abiertos, en el simulador, la app pasó de un 65 % de CPU aproximadamente a entre un 12 y un 18 %.

Esa misma tarde limpié dos cosas más con el mismo espíritu. La app guardaba cada segundo unos valores para el widget que el widget nunca leía, y le pedía al widget que se recargara cada minuto. Las dos cosas se fueron. Diecinueve sitios que creaban cada uno su propio formateador de fechas empezaron a compartir uno.

## Entonces hice el fuego más barato

Siete minutos después añadí un ajuste llamado llamas ligeras.

![La mitad de los dibujos, la misma velocidad]({img}/steps.png "El reloj de la llama avanza 0,05 por fotograma en el código. El fuego ligero dibuja uno de cada dos fotogramas y da dos pasos.")

Una llama ligera se dibuja 15 veces por segundo en lugar de 30. Para que no arda más despacio, cada dibujo hace avanzar el reloj del fuego dos pasos en vez de uno. El fuego sigue recorriendo la misma distancia en un segundo, con la mitad de las imágenes. El ajuste es gratis, y su descripción en la app dice que dibuja la llama con menos frecuencia para ahorrar batería y reducir el calor.

También le escribí un pequeño vigilante. Mientras el pergamino está visible y ardiendo, lee cada diez segundos cuánto tiempo de procesador ha usado la app. Si la media de un minuto supera el 60 % de un núcleo, o si el teléfono avisa de que se está calentando en serio, la app te pregunta una vez si quieres pasar a las llamas ligeras. No vuelve a preguntar nunca. El commit dice que, con la llama ligera activada, la pantalla principal pasó en el simulador de un 28 % aproximadamente a un 22 %.

Mirando atrás, aquí es donde yo apuntaba en la dirección equivocada. Todo lo que hice ese día daba por supuesto que el costo era el fuego. El pergamino tapado era un desperdicio real, pero la llama ligera era una manera de tener menos fuego. El umbral del vigilante todavía lleva un comentario que dice que no se ha ajustado en un dispositivo real.

## Un desvío por la compilación

El 8 de noviembre trabajé en otra clase de velocidad. Cuatro funciones tardaban más de 200 milisegundos cada una solo en la comprobación de tipos al compilar la app, la más lenta, 753. Un archivo había crecido hasta 3143 líneas. Dividí las funciones y los archivos. Eso hizo que la app se compilara más rápido y dejó igual la app en marcha, aunque el mismo commit también paró dos cosas que ocurrían al dibujar: descodificar el mismo valor guardado varias veces en una pantalla y crear un formateador de fechas cada vez que hacía falta la fecha de hoy.

Fue trabajo útil. Simplemente no era el problema.

## 27 de noviembre

El arreglo que importaba tocó dos archivos. El mensaje del commit termina con las palabras “congelada 67 segundos por hora”, y el cuerpo enumera tres causas.

La primera era el reloj del fuego. La pantalla principal guardaba la fase de la llama y sus partículas como parte de su propio estado. El reloj marcaba 30 veces por segundo, y cada marca le decía a la pantalla que su estado había cambiado. Así que, 30 veces por segundo, toda la pantalla volvía a calcularse: el texto de la cuenta atrás, la barra de progreso, los datos del horario de sueño, todo lo que rodea al pergamino, junto con el fuego.

![Lo que se recalculaba en cada fotograma, antes y después]({img}/redraw.gif "Dibujado sobre la pantalla principal real. El marco naranja es lo que se recalculaba 30 veces por segundo.")

El arreglo le dio al reloj su propio objeto pequeño y puso un marco solo alrededor de los dibujos que lo leen: la llama, las brasas, la ceniza y el borde quemado. Todo lo demás en la pantalla dejó de enterarse del reloj. El fuego en sí no cambió en nada. Es la misma llama, con los mismos 30 fotogramas, haciendo el mismo trabajo. Lo que cambió fue qué parte de la app creía que tenía que empezar de cero cada vez que se movía la llama.

La segunda causa era el horario de sueño. Una vez por segundo escribía el progreso, los segundos restantes y un puñado de valores más, hubieran cambiado o no. Por la manera en que se publicaban esos valores, escribir uno avisa a todo lo que lo observa para que se actualice, aunque el valor nuevo sea igual que el antiguo. Así que, una vez por segundo, se redibujaba la app entera. Ahora escribe un valor solo cuando es distinto.

La tercera era la Live Activity, la cuenta atrás que puede quedarse en la pantalla de bloqueo. Si la habías desactivado, o el sistema la había rechazado, la app intentaba iniciarla otra vez cada segundo. Ahora lo intenta una vez por noche.

## De dónde salen los 67 segundos

Aquí quiero ir con cuidado. El número está en el mensaje del commit y en ningún otro sitio del repositorio. El commit no dice cómo se midió, en qué teléfono ni durante cuántas horas. Lo he dejado fuera de lo que afirmo sobre el arreglo, y en la tabla solo aparece como lo que decía el commit.

![Todos los números que registraron los commits]({img}/numbers.png "Tres mediciones, dos en el simulador. La congelación no se volvió a medir después del arreglo.")

Lo que sí puedo decir a partir del código es que cada una de las tres causas estaba en marcha todo el día, y que ninguna era que el fuego tuviera demasiado detalle. El 2 de noviembre, la pantalla principal con el fuego normal midió alrededor de un 28 % en el simulador. Una parte era el fuego. Cuánto era la pantalla recalculándose a su alrededor no puedo decirlo, porque no se volvió a medir nada después del 27.

## Lo que me diría en febrero

La llama ligera sigue en la app, y el vigilante sigue preguntando una vez. No están mal. Hay teléfonos más viejos que otros, y un fuego que se dibuja la mitad de veces es algo razonable que ofrecer. Pero los hice porque creía que el fuego era caro, y lo creía porque el fuego era aquello a lo que llevaba todo el año añadiendo cosas.

El fuego nunca fue lo caro. Lo caro era que todo lo que había en la pantalla tenía que enterarse de él.

Si esta noche quieres ver arder tu día, [Burning Parchment está en el App Store]({app}). La vela es la predeterminada, y puedes aligerarla en los ajustes si tu teléfono se calienta.
