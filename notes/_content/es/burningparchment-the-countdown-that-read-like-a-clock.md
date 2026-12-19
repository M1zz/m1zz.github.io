---
title: 5:23:41 no es una hora del día
description: Durante ocho meses mi cuenta atrás hasta la hora de dormir avanzó en horas, minutos y segundos. Luego noté que se leía como un reloj, y que después de la hora de dormir empezaba a contar hacia arriba.
---
[Burning Parchment]({app}) muestra tu día como una hoja de pergamino que arde desde que te despiertas hasta la hora de dormir. Debajo del fuego hay un número: cuánto te queda. En el widget de la pantalla de inicio, de mayo a octubre, ese número se veía así: 5:23:41.

Desde el 15 de octubre, el mismo widget dice “5h 23m”. Esta es la historia de los ocho meses en que la cuenta atrás fue marcando los segundos, desde la Dynamic Island en febrero hasta octubre, la mayoría de los cuales los pasé haciendo que los segundos funcionaran, y del día en que los quité.

![El mismo widget, antes y después]({img}/same-widget.png "Dibujado para este artículo a partir de la disposición del widget. El pergamino está simplificado.")

## Segundos que se mueven solos

Un widget de iPhone no está en marcha todo el tiempo. La app le entrega de antemano al sistema una lista de entradas, cada una una imagen del widget en cierto momento, y el sistema las va cambiando cuando llega su momento. Si quieres que un número cambie cada segundo, necesitas 3600 entradas por hora.

Hay una manera de evitarlo. El sistema tiene un texto de temporizador que cuenta solo. Le das una fecha y dibuja la distancia hasta ella en horas, minutos y segundos, marcando cada segundo, sin que la app haga nada. El 10 de febrero la Dynamic Island recibió exactamente eso: una cuenta atrás hasta la hora de dormir, que avanzaba segundo a segundo, en una letra pequeña de ancho fijo.

El 14 de mayo le di lo mismo al widget de la pantalla de inicio. El motivo del commit era que la cuenta atrás siguiera viva hasta el segundo, incluso tras un cambio en los ajustes, sin esperar a que el sistema le pidiera entradas nuevas al widget. En el registro de esos meses, hacia lo que yo construía una y otra vez era una cuenta atrás que se moviera cada segundo.

## Dos relojes que no coincidían

Un widget que avanza plantea una pregunta que uno quieto no plantea: ¿hacia qué avanza? La app y el widget tenían que saber cada uno cuándo era la hora de dormir, y no siempre coincidían.

El primer desacuerdo, el 13 de mayo, fue silencioso. El widget leía la hora de dormir del almacenamiento compartido con la app, con 23 como valor de reserva por si aún no se había guardado nada. Pero la manera de leer ese valor devuelve 0 cuando no hay nada, no “nada”. Así que la reserva que venía después nunca se aplicaba, y un widget sin ajustes guardados contaba hasta la medianoche.

![El valor predeterminado que nunca se aplicó]({img}/midnight.png "Del commit del 13 de mayo. Las claves son las reales.")

Ese mismo día el widget empezó a calcular la hora de dormir a partir de los segundos que la app decía que quedaban, para que los dos partieran del mismo punto. El 25 de mayo volvió a calcularla directamente con la hora y el minuto. Un comentario de ese día dice que el otro camino tenía una carrera de tiempos que causaba desajustes. El 29 de mayo, el commit de la versión 1.0.5 mencionaba un desajuste entre el widget y la app, y el arreglo volvió a ir en sentido contrario: el widget leería la hora exacta de dormir que había guardado la app, y le daría preferencia.

Son tres respuestas distintas en dos semanas y media a la pregunta de dónde sale la hora de dormir. Todas estaban al servicio de los segundos. Un widget que muestra minutos puede desviarse unos segundos y nadie lo ve. Un widget que avanza al lado de la app, con un segundo de diferencia, parece roto.

## Un reloj torcido

El 18 de agosto la cuenta atrás del widget quedaba corrida hacia un lado.

![El temporizador reserva espacio para su versión más larga]({img}/width.png "Del commit del 18 de agosto. El recuadro está dibujado aquí para mostrar el espacio que reservaba el sistema.")

El texto de temporizador del sistema reserva ancho suficiente para el número más largo que podría tener que mostrar, para no saltar cuando cambian las cifras. Dentro de esa caja reservada, el texto empezaba a la izquierda. Así que una cuenta atrás que yo había centrado estaba centrada como caja y torcida como número. El arreglo fijó la alineación de forma explícita para cada tamaño de widget: centrada en el pequeño y en el grande, a la izquierda en el mediano y en la pantalla de bloqueo, donde se alinea con el texto de arriba y el de abajo.

Nada de esto habría ocurrido con una simple línea de texto.

## 15 de octubre

El 15 de octubre, en un commit que trata sobre todo de cuatro clases nuevas de fuego, la sección del widget empieza así: el widget mostraba números de reloj como 5:23:41 en lugar de un tiempo restante.

Tres cosas estaban mal en el texto de temporizador, y el commit nombra las tres.

La primera era cómo se leía. “5:23:41” tiene la forma de una hora del día. En una pantalla de inicio, donde el reloj de verdad está ahí mismo, un número con esa forma se lee como otro reloj.

La segunda era lo que pasaba después de la hora de dormir. El texto de temporizador cuenta hacia una fecha. Cuando la fecha pasa, sigue, en el otro sentido. Las entradas del widget van de minuto en minuto, así que, hasta que llegaba la siguiente con la pantalla de sueño, un widget con la hora de dormir a las 11 de la noche podía mostrar 0:01, 0:02, 0:03, contando hacia arriba desde esa hora como un cronómetro.

![Pasar la hora de dormir, antes y ahora]({img}/bedtime.gif "Dibujado para este artículo. Cada fotograma está a diez segundos del anterior.")

La tercera era un cierre inesperado. La Live Activity usaba un temporizador que cuenta sobre un intervalo, desde ahora hasta la hora de dormir. Si se dibujaba en el breve momento después de la hora de dormir y antes de que la app la terminara, el intervalo iba hacia atrás, desde ahora hasta el pasado, y eso podía cerrar la app.

El arreglo del widget fue dejar de pedirle al sistema que marcara los segundos. Ya hacía una entrada por minuto para las dos horas siguientes. Ahora cada entrada lleva sus propias palabras, “1h 23m” o “23m”, y entre una y otra no se mueve nada. Los minutos se redondean hacia abajo, así que cerca de la hora de dormir dice “0m” hasta que la entrada siguiente trae el corazón dormido. Es hasta un minuto menos exacto, y nunca cuenta en el sentido equivocado.

## La isla de la parte superior de la pantalla

La Dynamic Island tardó dos días más.

El 25 de octubre cambié cuándo aparece. Llevaba ahí todo el día, y el commit da el motivo que importaba: al tocar la parte superior de la pantalla se abría la app una y otra vez, porque eso es lo que hace tocar una Live Activity y una app no puede cambiarlo. Así que, de forma predeterminada, la cuenta atrás ahora aparece solo en la última hora antes de acostarte. Puedes desactivarla o elegir todo el día.

El 26 de octubre también perdió los segundos. El commit dice que el “1:23:41” del temporizador se leía como una hora del día. La cuenta atrás usa ahora el estilo relativo del sistema, que la escribe como una duración, y una vez pasada la hora de dormir dice “Sleeping” (durmiendo) en lugar de contar nada. La Live Activity también le avisa ahora al sistema de que caduca a la hora de dormir.

![Ocho meses de la cuenta atrás]({img}/months.png "Fechas tomadas de los commits.")

## Para qué servían los segundos

La pantalla principal sigue mostrando segundos, debajo del fuego, mientras la app está abierta y en marcha. Es el único sitio donde de verdad se puede ver pasar un segundo. Un widget y la isla se miran de reojo. Burning Parchment trata de la forma de un día, de cuánta página queda, y de un vistazo “5h 23m” dice eso.

Lo que sí hicieron los segundos fue crear trabajo. Dos fuentes de la hora de dormir que tenían que coincidir al segundo. Un ancho reservado que empujaba el número hacia un lado. Una cuenta que seguía más allá del cero. Un intervalo que podía ir hacia atrás. Cada una de esas cosas tuvo un arreglo razonable para un problema real, y ninguna habría existido con una línea de texto que cambiara una vez por minuto.

El 2 de noviembre desapareció otro pedazo de ese trabajo. La app seguía guardando cada segundo la hora exacta de dormir para el widget. El widget había dejado de leerla el 15 de octubre, así que la app dejó de escribirla.

## Hoy

El widget cambia ahora una vez por minuto, y la Live Activity muestra horas y minutos durante la última hora y después dice que estás durmiendo. El fuego sigue siendo la parte que se mueve.

Si quieres un día que se consuma en silencio en tu pantalla de inicio, [Burning Parchment está en el App Store]({app}). Los widgets y la cuenta atrás de la pantalla de bloqueo vienen incluidos.
