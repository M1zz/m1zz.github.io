---
title: Mi diario de comidas volvía a guardar todos los almuerzos de su vida, cada vez
description: La app se cerraba mientras fotografiabas un plato terminado. La cámara parecía la culpable. El peso real era un archivo de 370 MB que se reescribía entero cada vez que guardabas una comida.
---
El commit que hice justo después de la medianoche del 11 de septiembre empieza con tres números de un iPhone 16. Un archivo de 370,8 MB. Otro archivo de 313,8 MB. Y 1,89 GB de memoria, que es lo que llegó a usar mi app en su peor momento.

La app es [Sekki]({app}), un diario de comidas hecho de fotos. Tomas una foto antes de comer y, si quieres, otra después, de modo que las dos juntas muestran cuánto comiste en realidad. El problema que yo perseguía tenía que ver con esa segunda foto. La app se cerraba mientras fotografiabas un plato vacío.

Eso apunta a la cámara, y la cámara tenía problemas. Pero los tres números de arriba hablan de otra cosa. Describen un diario que volvía a guardar todas las fotos que había tomado en su vida, desde el principio, cada vez que añadías una más.

## Un diario en un solo cajón

El iPhone le da a cada app un sitio pequeño y cómodo donde guardar ajustes. Le entregas un valor y un nombre, y él lo guarda en un archivo por ti. Está pensado para cosas como "modo oscuro: activado".

Sekki tenía ahí el diario entero. Todos los registros de comidas iban a una sola lista, la lista se convertía en texto y el texto se guardaba con un solo nombre. Un registro de comida incluía sus fotos. No un enlace a las fotos: las fotos mismas, escritas como texto dentro del registro. Escribir una imagen como texto la hace aproximadamente un tercio más grande.

Eso funciona el primer día. El primer día la lista tiene tres registros.

Cada vez que guardabas una comida, la app volvía a convertir en texto la lista entera, fotos incluidas, y el teléfono reescribía el archivo completo. Si guardas el almuerzo en el cuarto mes, reescribes los desayunos del primero.

![Tres números de un teléfono]({img}/numbers.png "Del commit que lo arregló. La copia antigua se explica más abajo.")

Los 370,8 MB eran ese archivo. Los 313,8 MB eran una copia de una versión más antigua. En algún momento yo había trasladado el diario a un lugar compartido, para que el widget de la pantalla de inicio pudiera leerlo. El código del traslado copió los datos antiguos al otro lado y nunca borró el original. Nada leía esa copia, y ahí seguía en el teléfono, ocupando casi tanto como el diario de verdad.

Los 1,89 GB eran el precio de guardar. Para escribir 370 MB de texto, la app necesita los registros, las fotos que llevan dentro y el texto que está construyendo, todo en memoria a la vez.

## Las fotos que ya había reducido

Lo raro es que yo ya había trabajado en el tamaño de las fotos. El 14 de julio hice que la app las redujera antes de subirlas para los amigos: 1024 píxeles en el lado largo y más compresión. La nota de ese commit dice que lo enviado se redujo entre diez y veinte veces.

Esa era la copia que viajaba por la red. La copia que la app guardaba para sí seguía siendo la foto completa, y la cámara estaba puesta en el tamaño más grande que podía tomar el teléfono. En un teléfono con cámara de 48 megapíxeles, dice el comentario que escribí en el código durante el arreglo, una sola imagen podía acercarse a los 10 MB.

Así que había aligerado el equipaje del viaje y había dejado igual el de casa.

## El momento en que se cae

El cierre tiene sentido en cuanto lo pones al lado del archivo. Fotografías tu plato terminado. La app guarda la comida. Guardar significa reescribir cientos de megabytes, con la memoria subiendo hacia los dos gigabytes. En algún punto iOS decide que la app está usando demasiado y la detiene.

En el teléfono también había pruebas de eso. Junto al archivo del diario había varios archivos temporales a medio escribir. El teléfono escribe primero la versión nueva en otro sitio y la cambia por la anterior al final. Aquellos restos eran guardados que habían empezado y nunca terminaron, porque la app ya no estaba cuando tocaba el cambio.

El mismo commit arregló también errores reales de la cámara: tomar una foto de una salida de cámara que no estaba conectada, un segundo toque en el disparador mientras aún se atendía el primero y ajustes que se cambiaban desde más de un sitio a la vez. El registro no dice cuál de ellos causó qué cierre. El almacenamiento era la parte que empeoraba cada día que usabas la app, y es la parte sobre la que escribo.

## Sacar las fotos

El arreglo fue dejar de tratar las fotos como parte del registro. Ahora cada foto es su propio archivo, con un nombre hecho con el día, la comida y si era antes o después, como 2026-09-10_lunch_before.jpg. El registro conserva solo ese nombre.

![Cuánto escribe un guardado, antes y ahora]({img}/per-save.png "Tamaños según el propio formato de registro de la app. Antes de septiembre la cámara disparaba a tamaño completo, así que las fotos reales solían ser mucho más grandes que esta muestra.")

El costo antiguo crece con cada foto que has tomado en tu vida. El nuevo es una foto y una lista de nombres, y la lista se mantiene pequeña. El primer arranque después de la actualización sacó cada foto existente a su propio archivo sin volver a comprimirla, y borró la copia olvidada.

Las fotos nuevas se guardan a 2048 píxeles por lado, y la cámara dispara ahora en el tamaño más pequeño que permite obtener eso, no a 48 megapíxeles.

## Tres pasos, en ese orden

Pasar las fotos a archivos crea un problema nuevo. Antes, guardar era una sola cosa: ocurría o no ocurría. Ahora hay archivos de fotos y una lista que los señala, y la app podría detenerse entre una cosa y la otra.

Por eso guardar sigue un orden fijo. Primero se escriben los archivos de las fotos nuevas. Luego se cambia la lista por la nueva. Solo después de eso la app borra los archivos que ya nada señala.

![Los tres pasos de un guardado y lo que queda si la app muere en cada uno]({img}/steps.gif "El orden que sigue ahora un guardado, según el código que escribe el diario.")

Si detienes la app durante el primer paso, la lista antigua está intacta y sigue señalando las fotos antiguas. La foto nueva es un archivo suelto al que nadie se refiere, y se limpia la próxima vez. Si la detienes durante el segundo, te queda la lista antigua o la nueva, completa, porque el cambio es una única sustitución. Todas las fotos que menciona cualquiera de las dos listas siguen en el disco, porque todavía no se ha borrado nada. Si la detienes durante el tercero, tienes el diario nuevo y algunas sobras.

No hay ningún momento en que la lista nombre una foto que no está. Si un archivo de foto no se puede escribir de ninguna manera, la foto se queda dentro del registro, como antes, y el fallo va al registro de errores. Una comida nunca se queda señalando a la nada.

## Lo que el arreglo grande no arregló

Me gustaría decir que ahí terminó todo. Fue el principio de tres meses de trabajo más pequeño, casi todo sobre el mismo peso apareciendo en otros sitios.

El primero era casi tan peligroso como el error original. El 3 de noviembre descubrí que, si la app no conseguía leer el diario guardado, empezaba con uno vacío. El siguiente guardado escribía entonces ese diario vacío encima del verdadero. El commit señala exactamente cuándo pasaría eso: después de una actualización que cambia la forma de guardar el diario. Yo acababa de hacer una de esas en septiembre. Ahora un diario que no se puede leer se conserva junto al archivo nuevo, con otro nombre, en lugar de sobrescribirse.

![Los arreglos que siguieron, de septiembre a noviembre]({img}/after.png "La mayoría saca trabajo pesado de la parte de la app que dibuja la pantalla.")

Los demás tenían que ver con quedarse congelada, no con perder cosas. Una app tiene una única línea de trabajo que dibuja la pantalla y responde a tu dedo. Cualquier cosa lenta que pongas en esa línea detiene la app entera. Sekki tenía muchas cosas lentas ahí. El 6 de noviembre salieron de ella el bloqueo de la app, el guardado en la fototeca y el análisis de la comida, y las miniaturas dejaron de sacarse de la foto completa cada vez que se redibujaba una celda de la cuadrícula. El 7 de noviembre el guardado del diario pasó a su propia cola, y ahora la app termina cualquier guardado pendiente antes de irse a segundo plano. El 20 de noviembre encontré guardados y pasos de sincronización que fallaban sin decir nada, e hice que cada uno dejara constancia. Un registro de hábitos que no se podía leer había podido empezar vacío y luego sincronizar ese vacío con iCloud.

El 28 de noviembre trasladé el último trabajo grande, el de las fotos que pones en marcha tú. Imprimir el sello de fecha en una foto recién tomada de 2048 píxeles, reducir una imagen de 48 megapíxeles elegida de tu álbum y comprimir la imagen final se ejecutaban en esa misma línea, una vez por cada comida que registrabas.

El 6 de diciembre repasé los informes de cierres que habían llegado de una versión anterior. Todos estaban en código que para entonces ya había cambiado: el guardado en la fototeca, el bloqueo de la app y el análisis de la comida.

## Lo que cuesta ahora una comida

Guardar una comida escribe ahora una foto y una lista corta de nombres, lejos de la pantalla, en un orden que se puede detener en cualquier punto. Las fotos son archivos que podrías contar. El diario es una lista que podrías leer.

La copia olvidada ya no está. Los archivos temporales que se acumulaban junto al diario eran la manera que tenía el teléfono de decirme que un guardado se había cortado, y el orden nuevo no deja ninguno que importe. Si abres [Sekki]({app}) después de un año de almuerzos, guardar el de hoy cuesta más o menos lo mismo que costó guardar el primero.
