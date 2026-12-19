---
title: Un iPhone dentro de una ventana del Mac
description: Mi app enseña a diseñar pantallas de iPhone dejándote usar pantallas de iPhone estropeadas. En el Mac, esas pantallas se estiraban hasta llenar la ventana, y todas las lecciones sobre pulgares dejaron de tener sentido.
---
La lección 2 de mi app trata de un botón de borrar. Está en la barra inferior de una app de notas, justo donde descansa tu pulgar, y ese es el problema que la lección quiere que notes: lo más fácil de tocar es lo que no se puede deshacer.

El 14 de noviembre tomé capturas de esa misma lección en un Mac. La app de notas se estiraba a lo largo de una ventana de 2880 píxeles de ancho, y el botón de borrar flotaba en medio de una franja vacía en la parte inferior. No había pulgar, ni el borde inferior de un teléfono donde pudiera descansar. La lección seguía ahí, palabra por palabra, y ya no tenía nada que señalar.

[App Design Lab]({app}) enseña diseño de interfaces dándote pequeñas apps que rompen una regla a propósito. Primero usas la pantalla, notas qué se siente mal y solo entonces lees por qué. Eso solo funciona si la pantalla se siente como aquello que finge ser, y casi todas fingen ser un iPhone.

![La lección 2 en el Mac, antes y después del cambio]({img}/stretch.png "Capturas reales de la app de Mac. La de arriba es del 14 de noviembre y la de abajo, del 22 de noviembre.")

## Solo iPhone, a propósito

No era la primera vez que la forma de la app chocaba con un dispositivo.

El 3 de septiembre intentaba subir una compilación y la comprobación previa fallaba una y otra vez. El commit de ese día explica qué pasaba. La app había declarado que era compatible con iPad. Una app de iPad tiene que admitir las cuatro orientaciones, por la pantalla dividida y las otras formas en que un iPad comparte su pantalla. Todos los laboratorios de la app recrean un iPhone sostenido en vertical.

Así que no abrí las orientaciones. Quité el iPad. Desde el 3 de septiembre la app fue solo para iPhone, y el commit dice por qué en una línea: todos los ejercicios de este cuaderno recrean la interfaz de un iPhone en vertical.

![Qué dispositivos declaraba la app, de agosto a diciembre]({img}/devices.png "De los ajustes de compilación de cada commit.")

## De vuelta, los dos a la vez

El 14 de noviembre volvieron los dos, con cinco horas de diferencia.

El iPad llegó primero, a las 05:24. Esta vez aceptó las cuatro orientaciones, y en un iPad ancho la app muestra dos paneles, uno junto al otro: la lección o la biblioteca a un lado, tus notas al otro. Las lecciones, los laboratorios y los cuestionarios se abren a pantalla completa.

El Mac lo siguió a las 10:21, con un commit titulado “aprender delante del Mac, con Figma y Xcode abiertos”. Es la misma app, compilada para Mac con el mismo identificador de paquete, así que una sola compra cubre las dos. En una ventana ancha de Mac usa los mismos dos paneles que el iPad.

En lo que no pensé en ese commit fue en el tamaño de una ventana de Mac. La pantalla de un iPad es grande, pero de tamaño fijo. Una ventana de Mac puede ser cualquier cosa. Puedes arrastrarla hasta llenar una pantalla de 27 pulgadas o apretarla en una esquina. Y fuera del tamaño que fuera, las pantallas de práctica la llenaban.

Una lección sobre el alcance, sobre a qué llega tu pulgar mientras sostienes el teléfono con una mano, no significa nada en una pantalla tan ancha como un escritorio.

## La subida, y luego la revisión

La versión de Mac en realidad todavía no había llegado a la App Store. El 20 de noviembre, justo después de medianoche, hice la compilación 14 para que fuera su primera subida. A las 00:47 ya estaba haciendo el commit de un arreglo, porque la subida había sido rechazada. La Mac App Store necesita que cada app diga a qué categoría pertenece, y la mía no lo hacía. Añadí “Education” (educación) y volví a intentarlo.

Después App Review respondió pidiendo más información. Quería una grabación de pantalla en un Mac real, una descripción de para qué sirve la app y cómo llegar al contenido de pago. A las 19:50 de esa tarde dejé la respuesta escrita en el repositorio, junto con los pasos para grabar el video.

Veintiocho minutos después llegó el cambio del que trata este artículo.

## Un iPhone, de pie en la ventana

El commit de las 20:18 lo dice claro: las ventanas de Mac pueden crecer todo lo que quieras, y las pantallas de ejemplo, de laboratorio y de prueba perdían la forma de un iPhone. Ahora, en el Mac, esas pantallas están de pie en su propia ventana del tamaño de un iPhone, con un marco dibujado alrededor.

![Cambiar el tamaño de la ventana del Mac, antes y después]({img}/resize.gif "Un dibujo. El tamaño del teléfono de la derecha sigue la regla de la propia app para cada tamaño de ventana.")

El tamaño está fijado en 393 por 852 puntos, la pantalla de un iPhone de 6.1 a 6.3 pulgadas. Si la ventana del Mac es demasiado pequeña, el teléfono entero se encoge por igual. Nunca se hace solo más ancho o solo más alto, y nunca pasa de su tamaño real.

Lo de “tamaño real” necesitó su propia pequeña corrección. Un Mac que ejecuta una app de estilo iPad lo dibuja todo al 77% de su tamaño, para que la disposición del iPad encaje en una pantalla de escritorio. Si no se tocara, el teléfono saldría más pequeño que un iPhone de verdad. Así que se le permite crecer en la proporción contraria, hasta volver al tamaño del dispositivo al que representa.

Un comentario en el código se cuida de decir que no basta con dibujar un borde con forma de teléfono. El mensaje del commit enumera lo que tiene que coincidir con un iPhone real: qué ancho dice tener la pantalla, dónde están los bordes seguros, la isla de arriba y la barra de inicio de abajo.

![Las medidas del teléfono que dibuja el Mac]({img}/frame.png "Del código de la app. Las franjas pálidas son las zonas que un iPhone real deja libres para la isla y la barra de inicio.")

Eso importa más que el marco. Una app decide su disposición en parte preguntando “¿estoy en una pantalla estrecha o en una ancha?”. Una ventana de Mac de 393 puntos de ancho sigue respondiendo “ancha”, así que las barras de pestañas y las hojas se disponen como lo harían en un escritorio. Ahora, en el Mac, a la pantalla que hay dentro del teléfono se le dice que es estrecha, como a la de un iPhone, y se dispone como tal.

La zona segura funciona igual. Un iPhone real deja libres sus 59 puntos superiores para la Dynamic Island y los 34 inferiores para la barra de inicio, y las apps evitan poner botones ahí. Si el teléfono del Mac no deja libres también esas zonas, una lección sobre qué cabe en la parte inferior de la pantalla estaría midiendo lo que no es.

El marco está en los ejemplos, en las tres etapas de los laboratorios, en las apps de muestra, en las pantallas ampliadas del cuestionario y en los pasos de probar y comparar de cada lección. En un iPhone o un iPad no cambia nada. El código lo dice así: en esos, el dispositivo es la pantalla.

## Para qué sirve

El título de aquel commit del 14 de noviembre dice para qué es la versión de Mac. Leído sin más, significa tener las lecciones abiertas junto a las herramientas con las que diseñas y construyes, y contrastar una decisión con una lección sin levantar el teléfono.

Eso solo funciona si el teléfono de la ventana se comporta como el de tu bolsillo. Dos días después del marco, la versión en árabe obligó al Mac a hacer una cosa más. En el Mac, las hojas y las vistas a pantalla completa no heredaban de la ventana principal el sentido de derecha a izquierda, así que hubo que decírselo directamente. Está en la captura de abajo, al principio de este artículo: una lección en árabe, con el teléfono de pie en medio de una ventana ancha, como debe ser.

## La ventana sigue siendo tuya

Todavía puedes darle a la ventana del Mac el tamaño que quieras. La biblioteca, las notas y las partes de lectura usan el espacio. Las partes que se supone que sostienes en la mano siguen teniendo el tamaño de una mano.

[App Design Lab]({app}) funciona en iPhone, iPad y Mac, y las tres primeras lecciones son gratis. En un Mac, arrastra la ventana hasta donde dé de ancho y abre la lección 2. El teléfono se queda del mismo tamaño.
