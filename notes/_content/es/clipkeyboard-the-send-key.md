---
title: La tecla de enviar que añadí, borré y devolví en nueve días
description: Mi teclado solo puede escribir un salto de línea. Que eso envíe un mensaje depende de la app en la que estés. Una tecla pequeña construida sobre ese hecho se ha movido doce veces.
---
«El botón de enviar ha vuelto a desaparecer».

Ese aviso me llegó el 17 de septiembre. Era correcto. Yo había borrado la tecla la noche anterior, a las 10:59, y la versión hecha a partir de ese mismo commit era la 5.1.3. La tecla solo existía desde el 8 de septiembre. Alguien la había pedido, yo la había hecho, había pasado una noche volviéndola más honesta, y luego la había quitado en un solo commit del que estaba bastante satisfecho.

La app es [ClipKeyboard]({app}), un teclado cuyas teclas son tus propias frases. Tocas «Away» (ausente) o «Tax ID» (número fiscal) y el texto guardado entra en lo que estés escribiendo. Convive con el teclado normal, y cambias de uno a otro con la tecla del globo.

Esta es la historia de una tecla de su fila superior, y de por qué ya ha estado en doce disposiciones distintas.

![El extremo derecho de la fila superior, doce veces]({img}/row.gif "Doce disposiciones entre el 8 de septiembre y el 22 de octubre.")

## Lo que puede hacer mi tecla

La primera petición era corta. Alguien escribió que había metido la frase enseguida y que luego no encontraba el botón de enviar.

Claro que no lo encontraba. Mi teclado tenía frases y no tenía tecla de retorno. Después de insertar una respuesta había que pulsar el globo, esperar al teclado del sistema y pulsar Enviar allí. El tiempo que había ahorrado la frase se gastaba en salir.

Así que el 8 de septiembre añadí la tecla. Y aquí viene lo que yo no sabía antes de hacer teclados: un teclado no puede enviar nada. No tiene manera de decirle a la app «el usuario ha pulsado retorno». Lo único que puedo hacer es insertar un salto de línea, el mismo carácter que tendrías en una nota. La mayoría de las apps de chat ven llegar ese carácter y lo tratan como Enviar. Algunas no, y en esas solo consigues una línea nueva.

La app sí le dice una cosa al teclado, que es cómo le gustaría que se llamara la tecla: Enviar, Buscar, Ir, OK, Siguiente, o nada en particular.

![Un salto de línea, cuatro nombres]({img}/names.png "El nombre de la tecla viene de la app. Lo que inserta mi teclado es siempre el mismo carácter.")

Así que el primer día puse una regla, y sigue en el código como comentario. Nosotros no le ponemos nombre a la tecla. Si la app dice Enviar, la tecla dice Enviar. Si la app no dice nada, la tecla es una flecha sin más. Si escribiera yo «Enviar» en ella, la palabra sería mentira en todas las apps donde el salto de línea no envía.

## Una noche para hacerla honesta

La noche del 16 de septiembre volví a ella, porque el teclado de la vista previa de mis ajustes y el de las demás apps se veían distintos. En otras apps, las teclas de enviar, borrar y vaciar solo aparecían cuando ya habías escrito algo. En la vista previa estaban siempre. Una condición en el código las separaba.

A las 10:10 hice que estuvieran siempre. Si una tecla aparece de golpe cuando hay texto, la fila salta, y no puedes saber de antemano que se puede enviar.

Eso creó enseguida un problema nuevo. En un campo de búsqueda vacío de Safari había ahora una tecla llamativa que decía Buscar y que no hacía nada al pulsarla. Una tecla con nombre parece que hará lo que dice el nombre. Así que a las 10:38 la puse en gris para los campos vacíos. La regla de cuándo no tuve que inventarla. Las apps le dicen al teclado si la tecla de retorno debe estar desactivada mientras el campo está vacío, y el teclado del sistema pone en gris la suya con la misma señal.

Entonces alguien preguntó por qué la tecla era una flecha dentro de mi app y «Buscar» fuera. Dentro de la app hay un campo de práctica donde pruebas el teclado. El teclado real dibuja lo que le dice la app que lo recibe, y mi campo de práctica no le decía nada. A las 10:50 hice que declarara Enviar. También hice que ahí la tecla enviara de verdad, porque una tecla con la etiqueta Enviar que solo salta de línea rompería mi propia regla en mi propia pantalla.

Son tres commits en cuarenta minutos, cada uno más cuidadoso que el anterior.

## El borrado limpio

A las 10:59 borré la tecla.

La nota de ese commit empieza con dos frases cortas: una petición y «se llame como se llame, no hace falta». Después defiende bien el caso. La tecla había sido difícil de describir desde el principio. Podía enviar, buscar o solo saltar de línea, según la app. Por eso yo le había pedido un nombre a la app, había coloreado la tecla cuando lo tenía, la había bloqueado en los campos vacíos y había añadido una nota en los ajustes avisando de que funciona en unas apps y en otras no. Todo eso existía porque una tecla no podía hacer su trabajo con certeza.

«Quítala y todo eso se va a la vez», escribí, y enumeré seis cosas.

![Seis cosas quitadas y devueltas un día después]({img}/six.png "La lista del commit que borró la tecla. El commit del día siguiente recuperó todas sus líneas.")

Añadí que ahora la fila tenía más sentido, solo con teclas para insertar y corregir, y que Enviar está de todos modos en el teclado del sistema.

Esa última frase es la queja del primer usuario, palabra por palabra, presentada como motivo. Había dado la vuelta completa en ocho días y no me había dado cuenta, porque el código quedaba muchísimo más sencillo.

El aviso llegó al día siguiente. A las 11:55 de la noche del 17 de septiembre deshice el commit entero y escribí la frase con la que debería haber empezado: era una tecla que algunas personas no necesitan y de la que otras no pueden prescindir. Volvió con un interruptor en los ajustes, encendido por defecto. Salió en la versión 5.1.4.

## Y entonces, dónde ponerla

Devolverla no resolvió nada. Solo cambió la pregunta, de si ponerla a dónde ponerla.

La fila superior tiene pestañas de categorías a la izquierda y teclas de control a la derecha, y el lado derecho se había ido llenando. El 22 de septiembre plegué las teclas de control detrás de una sola X, de modo que el primer toque las abría y nada se borraba por accidente. Dos días después cambié la X por tres puntos, porque una X se lee como «cerrar» y esta hacía aparecer más teclas.

Ahora Enviar quedaba a un toque más. El 27 de septiembre la saqué para que estuviera sola en el extremo derecho, siempre visible. Noventa y un minutos después la volví a meter. Una tecla que asomaba junto a una fila plegada parecía un error.

En octubre pasó lo mismo con la tecla de borrar. Alguien pidió que estuviera siempre visible, la saqué el día 16 y el 20 la volví a meter, porque la fila tenía entonces la misma tecla en dos sitios. Dejé en el código un comentario que registra las dos visitas, para que la próxima petición se sopese con la anterior.

![Las doce disposiciones en una tabla]({img}/twelve.png "Cada fila es un commit. El Send (enviar) con contorno de la última es opcional.")

Entonces, el 22 de octubre, llegó un mensaje en chino: no pongas el botón de enviar en un menú de segundo nivel. Para quien inserta una frase y la envía enseguida, los tres puntos son un toque de más todas y cada una de las veces.

Tenía razón, y también la tenía mi yo que pensó que una tecla suelta quedaba mal. Esta vez no elegí. Por defecto sigue plegada. Ahora hay un segundo interruptor, «Always show Send key» (mostrar siempre la tecla de enviar), que deja la tecla fuera del cajón para quien la quiera ahí.

![La fila superior tal como es ahora]({img}/drawer.png "La configuración por defecto de hoy. Enviar está detrás de los tres puntos, salvo que elijas que se quede fuera.")

## Dos interruptores

Así que una tecla tiene dos interruptores. Normalmente lo cuento como un fracaso. Un ajuste es muchas veces una decisión que no tomé y que le paso al usuario.

No creo que lo sea aquí, y el motivo es aquel primer límite. Si mi tecla pudiera enviar, su sitio estaría en la fila de todo el mundo y yo lo defendería. No puede. Que merezca el espacio depende de en qué apps escribes y de si envías en cuanto insertas. Yo no sé esas cosas, y la persona que tiene el teléfono en la mano sí.

De lo que sí me retractaría es de la seguridad con que la borré. El argumento de ese commit era bueno, y trataba de mi código. Las seis cosas de la lista eran todas cosas que me tocaba mantener a mí. La persona que no encontraba el botón de enviar no estaba en la lista.

Si quieres ver dónde te queda bien a ti, [ClipKeyboard se puede probar gratis]({app}). Los interruptores están en Keyboard layout (diseño del teclado), dentro de los ajustes.
