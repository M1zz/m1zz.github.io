---
title: Adiviné tres veces. La grabación de pantalla lo sabía.
description: Una tarde perseguí un destello en la lista de mi app leyendo código y arreglando lo que yo creía que tenía que ser. Una grabación a sesenta fotogramas encontró la causa real en dos pasos.
---
Trece fotogramas de vídeo son 0,217 segundos. En mi código había una línea que decía 0.22. Tardé casi un día entero en poner esos dos números uno al lado del otro.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez. Los fragmentos que guardas viven en una lista dentro de la app, ordenados por categorías, y en agosto pasabas de una categoría a otra deslizando hacia los lados, una página por categoría. La queja volvía una y otra vez: al deslizar, las tarjetas dan un destello.

Esta es la historia del 30 de agosto, el día en que lo arreglé. Entre las 8:42 de la mañana y las 8:50 de la noche hice un commit tras otro sobre esa única pantalla. Tres fueron suposiciones, y uno no tenía nada que ver con el problema.

## La ventana que construí esa mañana

El día no empezó con el destello. Empezó con un bloqueo.

Esa mañana medí la lista en un teléfono con 505 fragmentos guardados. Editar uno congelaba la pantalla 722,86 milisegundos. La medición mostró algo raro. Ninguna parte concreta de la pantalla se redibujaba demasiado. Simplemente había demasiadas partes. En ese momento había 2.799 efectos de cristal vivos, ese aspecto esmerilado y translúcido que iOS da a los botones y los paneles, porque la página de cada categoría se construía entera, la vieras o no.

Así que construí una ventana. La app construiría solo la página en la que estabas y las de los lados. El bloqueo bajó a 235 milisegundos, y los cristales, a 7.

![El bloqueo y el número de cristales con todas las páginas y solo con las vecinas]({img}/hang.png "Las dos cifras son de la medición de esa mañana en un teléfono real.")

A las 15:44 hice la ventana más lista. Construir una página vecina mientras tu dedo todavía se desliza hace que el movimiento se entrecorte, así que la ventana esperaba ahora 400 milisegundos después del gesto antes de moverse. En el commit escribí que no podía medir cuánto ayudaba.

Y la tarde se fue en el destello.

## Tres suposiciones

**17:17, el cristal.** Mi primera idea fue el cristal de las tarjetas. El cristal calcula su color leyendo en vivo lo que tiene detrás. Mientras se construyen y se destruyen páginas, por un momento no hay nada detrás que leer, y un cristal que no puede leer su fondo sale mal durante un fotograma o dos. Un comentario en el código ya describía que esto les pasaba a las tarjetas en otra situación, entre 0,27 y 0,67 segundos de gris. Entonces lo había suavizado en vez de quitarlo. Esta vez lo quité. Las tarjetas pasaron a ser de un solo color liso.

El destello siguió.

**18:12, todo lo demás que había en las tarjetas.** El siguiente commit empieza por el motivo. La gente seguía viendo cosas mal dibujadas en la lista, y cada tarjeta llevaba un montón de capas encima: un borde en 3D para que pareciera una tecla que podías hundir, una sombra, un borde de color según el tipo y una capa de pequeñas escenas animadas que ni siquiera estaba encendida. Lo quité todo. 232 líneas fuera, 2 dentro.

El destello siguió.

**18:25, la ventana.** Como las tarjetas ya eran lisas y seguía pasando, decidí que eran las páginas. Y con las páginas había un problema real, uno que había creado yo a las 15:44.

![La ventana de páginas quedándose atrás con un segundo gesto rápido]({img}/window.gif "La regla del código: la ventana es la página del centro y una a cada lado, y el centro se pone al día 400 ms después de deslizar.")

Desliza una vez y la página a la que llegas ya está construida. Desliza otra vez antes de 400 milisegundos y llegas a una página a la que la ventana aún no ha llegado. La ves vacía mientras arrastras, y el contenido aparece de golpe cuando sueltas. Si deslizas a ritmo constante, pasa una vez sí y otra no, y por eso parecía que pasaba siempre. Amplié la ventana a dos páginas por lado.

El destello siguió.

Los tres fueron cambios de verdad, y dos de ellos arreglaron problemas de verdad. Pero cada uno empezó conmigo leyendo código y decidiendo qué tenía que estar causándolo. Ninguno empezó por mirar el destello.

## La grabación

A las 19:58 por fin hice lo obvio. Recorrí una grabación de pantalla a 60 fotogramas por segundo, fotograma a fotograma, leyendo el color de un trozo de fondo vacío debajo del título.

![Colores medidos en la grabación, fotograma a fotograma]({img}/frames.png "La fila de arriba es el fondo bajo el título. La de abajo es una tarjeta.")

Lo primero que mostró fue que la pantalla entera cambiaba de color. Cada categoría teñía el fondo muy levemente con su propio color, y al cambiar de categoría ese tinte se fundía durante 0,38 segundos. La página en sí terminaba de moverse en unos 0,25. Así que, durante más o menos un tercio de segundo, tenías el título y las tarjetas de la categoría nueva sobre el fondo de la anterior, y luego el fondo lo barría todo. En el fotograma 77 el título era de una categoría y las tarjetas eran azules, mientras que el suelo seguía siendo verde, el de la anterior.

Eso parecería un destello. Quité el tinte. Cada categoría ya se reconoce por el color de sus tarjetas, así que el fondo no necesitaba decirlo otra vez.

Dieciséis minutos después, la misma grabación mostró lo segundo, y ese era el destello del que hablaba la gente.

## Trece fotogramas

Cuando la página ya se había detenido, las tarjetas se desvanecían y volvían. Del fotograma 105 al 117 se aclaraban, llegaban al máximo y regresaban. En esos fotogramas el fondo que tenían detrás no cambiaba nada, así que no era un cambio de color. Eran las propias tarjetas, que se volvían en parte transparentes. Calculando hacia atrás a partir de los colores, bajaban a un 78 % de opacidad y volvían.

Trece fotogramas a 60 por segundo son 0,217 segundos.

La función que se ejecuta al cambiar de categoría tenía esto:

> withAnimation(.easeInOut(duration: 0.22))

Cuando tocas una categoría en la barra de pestañas, eso es lo que quieres. La app mueve la página por ti y la anima. Cuando deslizas, tu dedo ya ha movido la página. Después el gesto le dice a la misma función que cambie la categoría, y la función volvía a animar el cambio sobre una página que ya había llegado. El sistema fundía el estado antiguo con el nuevo y, como eran la misma página, lo que veías era un parpadeo de las tarjetas.

El arreglo fue una señal: anima cuando lo pide la barra de pestañas, no animes cuando lo pide el gesto. Veinticuatro líneas añadidas, tres quitadas.

El mensaje del commit tiene una lista de todo lo que había probado ese día, con lo que resultó ser cada cosa. Termina con una frase que pondría en la pared si tuviera una. Los cambios anteriores se habían acotado leyendo código y decidiendo qué debía de ser. Este se encontró midiendo una grabación. Tendría que haber mirado primero la grabación.

## Una cosa más, y luego menos

Esa noche hubo una cosa más. Después de llegar a una página había una pequeña sacudida, como un latido. La seguí otra vez hasta la ventana. Como se movía con 400 milisegundos de retraso, construía la siguiente vecina cuando ya te habías parado, con la pantalla quieta, y ahí se nota cualquier tirón. A las 20:23 cambié la ventana para que se moviera enseguida y construyera solo la primera pantalla de las páginas que no se ven.

A las 20:44 lo deshice. El siguiente commit explica por qué: las páginas construidas a medias salían desalineadas en una página y media, más o menos.

![Todos los cambios del 30 de agosto, coloreados según lo que resultaron ser]({img}/day.png "Las horas son de los commits. Azul es la ventana, gris otro problema real, rosa algo ajeno, verde el destello.")

Entonces llegó una pregunta que tendría que haberme hecho yo. Deslizar entre páginas viene de regalo con el sistema. ¿Por qué lo estaba construyendo yo?

Resultó que no lo estaba haciendo. Nunca había construido el gesto. Del deslizamiento se encargaba la vista de páginas del sistema. Lo que había construido esa mañana era la ventana que iba al lado, la regla de qué páginas construir y cuándo. Casi todo lo que había salido mal desde la comida venía de esa regla: la página en blanco, la sacudida, las páginas desalineadas. Las tres cosas eran yo intentando decidir cuándo construir.

Y el motivo de la ventana había desaparecido. Existía porque 2.799 efectos de cristal habían congelado la pantalla 722 milisegundos. A las 20:50 ya no quedaba ningún cristal en las tarjetas. Así que quité la ventana, su regla, la tarea con retraso y sus pruebas, 181 líneas fuera y 17 dentro, y dejé que el sistema hiciera lo suyo.

Dejé una nota en el código para la próxima vez que se ponga pesado. No vuelvas a traer la ventana. Usa una vista con desplazamiento que por diseño solo construya lo que hay en pantalla, para que nadie tenga que decidir cuándo.

## Lo que se quedó

Las tarjetas siguieron lisas. El commit de los adornos era el que no tenía nada que ver con el destello, y en su momento escribí que se podía deshacer sin más si las tarjetas quedaban demasiado desnudas. No lo he hecho.

También se quedó la costumbre. Once días después limpié un grupo de pequeños saltos al abrir la app y al deslizar, y el commit empieza diciendo que los fui cazando uno a uno en grabaciones del simulador. Tres días más tarde llegó un aviso de que el espacio entre el título y la primera tarjeta temblaba, con una grabación de pantalla adjunta. Medí el espacio en todos los fotogramas. Pasaba por 10, 6, 5, 6, 8 y 15 píxeles mientras la app tenía que estar quieta. Después del arreglo, el mismo método de grabación mostró 5, y se quedó en 5.

El deslizamiento lateral en sí ya no existe. En noviembre la gente me dijo que se perdía pasando páginas de categorías, y la lista volvió a cambiar de forma. Ese es otro día.

[ClipKeyboard está en el App Store]({app}). Si ves moverse algo que no debería, una grabación de pantalla es lo más útil que puedes enviarme.
