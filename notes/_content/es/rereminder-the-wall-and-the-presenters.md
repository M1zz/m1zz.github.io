---
title: Puse el muro de pago delante de las únicas personas que pagarían
description: Durante seis meses mi temporizador cobró por campana. Cambié el número cuatro veces antes de ver que las campanas no eran lo que había que contar.
---
Mañana das una charla de treinta minutos. Te gustaría que el teléfono te diera un toque cuando falten diez minutos, otro a los cinco y uno más cuando falte uno. En marzo, en mi app de temporizador, la primera de esas campanas no costaba nada. Cuando tocabas para añadir la segunda, aparecía una pantalla que pedía dinero.

Otra persona tenía la misma app abierta ese día, con 25 minutos de trabajo y una sola campana cerca del final. Nunca se encontró con esa pantalla, ni ese día ni ningún otro.

La app es [Rereminder]({app}), un temporizador que suena antes del final además de al final. Esto va de cómo cobré por ella. Probé cinco reglas en seis meses, y las cuatro primeras eran el mismo error con un número distinto dentro.

![Los mismos dos temporizadores configurados con cinco versiones de las reglas]({img}/wall.gif "Un pomodoro y una charla, con cada regla que ha tenido la app. Los resultados salen de ejecutar las reglas, que copié de cada versión del código.")

## Cobrar por campana

Las compras llegaron el 21 de febrero. La versión gratuita permitía dos campanas antes del final, y Pro, todas las que quisieras. Pro tenía además mensajes de alerta personalizados y colores para las etiquetas, que es el tipo de cosa que una app bloquea cuando todavía no sabe qué está vendiendo.

Nueve días después decidí que la versión gratuita era demasiado generosa. La nota de ese cambio dice que la gente no compraba porque lo gratuito ya le bastaba, y que la app debía bloquear las cosas que cambian la manera de usarla. Así que el modo de presentación y la medición del tiempo excedido pasaron a Pro, los mensajes y los colores pasaron a ser gratis, y el límite de campanas bajó de dos a una.

La lógica de esa última parte es fácil de seguir. La app consiste en recibir más de un aviso, así que un aviso es gratis y el resto es el producto.

![El límite de campanas gratuitas de febrero a agosto]({img}/limits.png "Las fechas son del registro de commits.")

## Cinco intentos más

En mayo lo suavicé dándoles una prueba a las campanas extra. Podías iniciar cinco temporizadores con más campanas que el límite. Después aparecía un muro de pago con un segundo botón, "Try 5 more times" (prueba 5 veces más). Pasadas diez, solo quedaba el precio.

Seguía siendo un recuento. Había puesto un segundo recuento encima del primero.

## Un número que me habría engañado

El 22 de agosto me senté a decidir el límite como es debido, y descubrí que no tenía nada con qué decidirlo.

La app cuenta, sin saber quién eres, cuántas campanas pone la gente. Lo obvio era mirar eso en los usuarios gratuitos y ver qué querían. Entonces me di cuenta de lo que diría la cifra. Los usuarios gratuitos tenían un tope de una campana, así que una gráfica de usuarios gratuitos mostraría a casi todo el mundo con una campana. Yo lo habría leído como prueba de que con una sobra. Habría sido una gráfica de mi propia regla.

Los únicos cuyo número de campanas no estaba aplastado por el límite eran los que ya habían pagado. Así que separé la cifra por plan y dejé escrita al lado la prueba: si quienes pagan suelen poner muchas más campanas que el límite, el límite puede subir y todavía queda algo que vender.

Once minutos después volví a subir el límite a dos. El razonamiento de ese commit es lo más cerca que había estado hasta entonces del problema de verdad. Con una campana, la frase "te avisa varias veces" no es cierta. Un aviso antes del final es algo que la app de reloj ya hace. La gente se topaba con el muro antes de haber tenido aquello para lo que sirve la app.

Ese día añadí otra cosa para suavizarlo. Si llegabas al límite, la app te dejaba pasar una vez al día y te decía que la próxima vez sería Pro. Anoté que la única forma de juzgar la idea era ver si quienes recibían ese pase pagaban después.

Estuvo en el código ocho días.

## Quién estaba ante el muro

El 30 de agosto dejé de ajustar el número y miré a quién paraba.

![Cuándo ve por primera vez el muro de pago cada tipo de usuario, con cinco versiones de las reglas]({img}/who.png "En vertical, campanas por temporizador. En horizontal, versiones de las reglas.")

Lee la fila de abajo. Alguien que necesita tres campanas está dividiendo el tiempo en partes. Es una persona que da una charla, una clase o un taller, y con todas las reglas de febrero a mayo llegaba al muro de pago el primer día o el sexto. Ahora lee la fila de arriba. Alguien que necesita una campana no llegaba nunca.

Con las reglas de dos campanas, quien usa pomodoros y quien cronometra una reunión pasaban los dos sin tocar nada. En primavera, con la regla de una campana, se paraba a todo el que quería un segundo aviso, es decir, a todo el que había instalado la app para lo que de verdad es.

Lo tenía al revés. Las personas con más probabilidades de pagar por un temporizador para charlas son las que dan charlas, y eran las que yo echaba antes de que la app hubiera hecho nada por ellas. Las personas que nunca necesitarían pagar eran las únicas que recibían la experiencia completa. Y lo que recibían, con una campana, se parecía mucho al temporizador que ya tenían en el teléfono.

Nadie paga por una app que ha dejado de abrir. El muro estaba justo donde estaba la razón para seguir abriéndola.

## Vender otra cosa

Así que las campanas pasaron a ser gratis, todas. El límite, su prueba y el pase de una vez al día se borraron esa misma tarde.

Eso dejaba la pregunta de qué era Pro. Cuarenta y cinco minutos después tenía una frase para ello, y se puso en el muro de pago como titular.

![Lo que el muro de pago decía y vendía en marzo y a finales de agosto]({img}/sold.png)

La idea era que el verdadero trabajo de quien presenta está en la preparación. Decides tus tramos y tus campanas una vez, y quieres tenerlos de vuelta la semana que viene. Así que guardar y cargar plantillas pasó a ser la parte de pago, junto con recuperar tu última configuración en el dial al volver a abrir la app. En la misma compra entraba el modo de sesión, donde cada tramo tiene un nombre y tus notas. Le cambié el nombre, que era modo de presentación, porque una profesora de pilates no lee "presentación" y piensa que va con ella.

Dos cosas las dejé gratis a propósito. Las apps de reloj y de Mac siguieron siendo gratis, ya que un temporizador que vibra en la muñeca de un profesor en mitad de una clase es la única publicidad que tiene esta app. Y la app siguió guardando sin hacer ruido la última configuración de los usuarios gratuitos, aunque no se la mostrara, para que estuviera ahí en el momento en que pagaran.

## Lo que el cambio le quitó a la gente

Había movido el muro, y no había pensado en la gente que ya estaba dentro del anterior.

Antes del 30 de agosto, los usuarios gratuitos podían guardar tres plantillas y su dial volvía como lo habían dejado. Después, las dos cosas eran Pro. Ganaron campanas ilimitadas y perdieron dos cosas que estaban usando, y la app no les dijo nada. A quienes habían comprado Pro antes les salió una pantalla que explicaba qué cambiaba para ellos. Los usuarios gratuitos fueron el único grupo que no la recibió.

El 17 de septiembre escribí esa pantalla. Enumera lo que ganaste, lo que pasó a Pro, lo que se quedó y por qué, en ese orden. Mis notas de ese día dicen que explicar sin devolver nada se lee como "has perdido esto, paga, por favor". Así que las plantillas creadas antes del cambio vuelven a cargarse gratis. El mismo día le puse a la app un presupuesto para mencionar Pro: tres veces por instalación, una por lugar y nunca dos veces en un plazo de tres días.

## Preguntar más tarde

El último movimiento, el 1 de noviembre, fue sobre cuándo preguntar.

Ahora una instalación lo recibe todo, sin muros y sin mención de Pro, hasta que llega a un umbral. Escribí el umbral con cuidado, porque ya había pasado por aquí. Si contara temporizadores, alguien que hace cuatro pomodoros al día llegaría en unos días, y un profesor con tres clases por semana llegaría el último. Es otra vez el error de agosto. Así que cuenta los días distintos en los que terminaste un temporizador, catorce, o cinco sesiones terminadas, lo que ocurra antes.

![Cuándo llegan un usuario de pomodoros y un profesor a la primera mención de pagar]({img}/days.png "Calculado a partir de los dos umbrales del código. La mitad de arriba es la versión que no construí.")

Después del umbral, la app gratuita es más amplia que en septiembre. Tu última configuración vuelve. Las plantillas guardadas se cargan. El tiempo excedido es gratis. Puedes guardar tres plantillas nuevas, y ves los últimos treinta días de historial junto con todo lo anterior al umbral. Los planes de pago son para lo que se acumula, es decir, plantillas ilimitadas e historial completo, y para el modo de sesión, que puedes usar antes cinco veces, y cinco más si lo pides.

Así que "la app recuerda tus configuraciones" duró unos dos meses como aquello que había detrás del muro. No me importa. Fue la primera frase que describía por qué pagaría alguien que presenta, y pasar la mitad a lo gratuito fue un paso mucho más pequeño que encontrarla.

![Poner tres campanas, el modo de sesión y una sesión en marcha]({img}/app.png "Rereminder hoy. La pantalla de la izquierda es la que antes se detenía en una campana.")

## Lo que no puedo decirte

Si funcionó. No voy a publicar cifras de ventas, y sin ellas lo único que podría decir es "mejor" o "peor". Antes que eso, prefiero no decir nada.

Puedo decirte qué comprobaría primero la próxima vez, antes de tocar ningún número. Tomaría a dos personas reales, una que usa la app para lo que es y otra que la usa como el temporizador que ya tiene. Luego las llevaría a las dos a mano por las reglas y vería a cuál se detiene. Yo cambié el número cuatro veces antes de hacer eso.

[Rereminder]({app}) se descarga gratis, y también es gratis cada campana que le añadas. Donde estaba el límite en el código hay ahora un comentario que le dice a quien lo lea que no lo traiga de vuelta.
