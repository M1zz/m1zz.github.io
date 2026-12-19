---
title: La copia de seguridad que podía borrar la copia de seguridad
description: Cada red de seguridad de mi diario de restaurantes tenía un camino por el que destruía lo que debía proteger. En noviembre me puse a buscarlos.
---
Hasta el 2 de noviembre, si mi app no conseguía abrir su propia base de datos al arrancar, la borraba. Todos los archivos. Luego creaba una nueva y vacía y seguía como si no hubiera pasado nada. El único rastro era una línea en el registro de la app, con un signo de advertencia delante. Decía que aquello no se podía deshacer.

Ese código llevaba ahí casi un año. El comentario de encima daba el motivo. Si una actualización cambiaba la forma de los datos guardados y los archivos viejos no se cargaban, la app prefería empezar de cero a no arrancar. Desde dentro parece un arreglo. Desde fuera, abres tu diario de restaurantes y está vacío.

Hago [Insaeng Matjip]({app}), un mapa y diario de los restaurantes a los que vas. Cada visita, valoración, foto y nota vive en tu teléfono, y con el plan de pago puedes hacer una copia de todo en iCloud. Esto trata de noviembre, cuando recorrí el código buscando todas las formas en que podía perder tus registros, y descubrí que casi todas pasaban por algo construido para protegerlos.

![Ocho formas en que se podían perder registros, y cuándo se cerró cada una]({img}/paths.png "Cada fila sale de un mensaje de commit o de un comentario del código escrito al cerrar el agujero.")

## No borres lo que no puedes leer

El primer arreglo fue el más sencillo. El 2 de noviembre la app dejó de borrar una base de datos que no podía abrir y empezó a apartarla. Los archivos van a una carpeta separada que lleva la hora por nombre, y la app crea un almacén nuevo al lado.

![Lo que hacía la app con una base de datos que no podía abrir, antes y después del 2 de noviembre]({img}/quarantine.png "Del código de arranque a uno y otro lado del commit del 2 de noviembre.")

Si ni siquiera se puede crear el almacén nuevo, la app funciona durante esa sesión con uno temporal, guardado en memoria, y eso también ocurría en silencio. Así que ahora lo dice, una vez, al abrirse. «Tus registros guardados no se han borrado. Lo que añadas ahora no se guardará, así que cierra la app y vuelve a abrirla».

Poco después de medianoche encontré el mismo error en un sitio más pequeño. Puedes añadir tus propios tipos de comida, y la app guarda esa lista aparte. Si no podía leer la lista, empezaba con una vacía, y la próxima vez que guardaba, la lista vacía reemplazaba a la que no había podido leer. Habría bastado una sola actualización que cambiara la forma de guardar la lista. Ahora la copia ilegible se aparta con un nombre propio, para que el siguiente guardado no pueda borrarla.

Esos dos commits no dicen qué los provocó. La siguiente tanda, tres semanas después, sí.

## Leer en busca de las formas en que desaparecen las cosas

La mañana del 25 de noviembre lo hice en serio, por toda la app. El commit que salió de ahí lo dice en su primera línea: no podía leer los informes de fallos reales, así que esto se encontró leyendo código. Enumera los sitios donde la app podía cerrarse, y luego hay una lista aparte con el título «sitios donde desaparecen los registros».

El peor estaba en la restauración desde una copia. Restaurar hacía tres cosas, y guardaba después de cada una. Primero borraba todo lo que había en el teléfono y guardaba. Luego añadía los registros de la copia y guardaba. Después adjuntaba las fotos y guardaba. Si el segundo paso fallaba, porque el archivo de la copia estaba dañado o el teléfono se quedaba sin espacio, el primero ya estaba guardado. Habías tocado «Restaurar» y acababas sin nada en absoluto.

El arreglo fue convertir el borrado y la incorporación en un solo cambio, guardado una vez. Si algo sale mal, se deshace todo y el teléfono queda exactamente como estaba antes de que tocaras.

Había más en la misma lista. Al pasar las fotos del almacenamiento antiguo de la app a los registros, primero se borraban los archivos viejos y se guardaba una sola vez, al final del todo. Ahora guarda después de cada visita y solo entonces borra el archivo viejo. Y si la restauración no podía descargar una foto porque se cortaba la conexión, se saltaba esa foto y seguía. Ahora se detiene antes de tocar nada en el teléfono.

## El arreglo tenía un agujero

Una hora y cuarto después, una segunda lectura del arreglo de esa mañana encontró lo que se había escapado.

Borrar y añadir eran ya un solo guardado. Adjuntar las fotos seguía siendo otro aparte. Imagina entonces un teléfono con poco espacio, que es justo cuando las fotos grandes son lo primero que falla. Los registros vuelven de la copia, las fotos no, y la restauración se detiene ahí.

Eso es malo, pero empeora con la siguiente copia. Para tener iCloud en orden, la copia elimina las fotos a las que ya no se refiere ninguna visita. Después de una restauración a medias, ninguna visita se refiere a ninguna. Así que la siguiente copia, hecha desde el mismo teléfono, borraría también las fotos de iCloud. En un teléfono nuevo, esas bien podían ser las últimas copias.

![Una restauración que se queda sin espacio al adjuntar las fotos, a la manera antigua y a la nueva]({img}/restore.gif "Un ejemplo inventado: 40 sitios y 120 fotos en la copia, 32 sitios y 96 fotos en el teléfono.")

A las 12:28 las fotos entraron en ese mismo guardado único. O llega la restauración entera, registros y fotos juntos, o no llega nada.

## Esa tarde

A las 15:55 llegó una tercera tanda, y esta era sobre la copia de seguridad.

Recuerda el almacén temporal, ese al que recurre la app cuando no puede abrir el de verdad. En ese estado, el teléfono parece vacío. Si tocabas «Hacer copia» desde ahí, la app subía tan tranquila ese vacío encima de tu copia real de iCloud, y limpiaba todas las fotos que ya no pertenecían a nada. La restauración estaba rota al revés. Decía que había terminado, y luego todo había desaparecido la próxima vez que abrías la app, porque nada de lo que hay en un almacén temporal sobrevive. Ahora los dos botones se niegan a funcionar en ese estado y te dicen que reinicies primero la app.

Lo mismo podía pasar en un teléfono recién estrenado. Instalas la app, vas a Ajustes y tocas «Hacer copia» antes que «Restaurar desde iCloud». El teléfono no tiene nada, así que la copia pasa a ser nada. Ahora la app comprueba primero. Si el teléfono no tiene restaurantes, o tiene menos de la mitad de los que tiene la copia, se detiene y pregunta.

![La pregunta que hace la app antes de reducir una copia, y cuándo la hace]({img}/ask.png "El texto del aviso es el inglés de la propia app. La tabla es la regla copiada del código de la copia.")

Había un camino más. Antes de sobrescribir la copia, la app lee la anterior, para comparar y para saltarse las fotos que ya están subidas. Si esa lectura fallaba porque no tenías conexión, la app lo tomaba como «todavía no hay copia» y seguía adelante. Ahora una lectura fallida detiene la copia, y solo se puede reemplazar un archivo de copia que esté roto de verdad. Las fotos viejas se borran únicamente después de que la copia nueva se haya guardado entera.

## Capturas en un Mac conectado

Una semana después, el 1 de diciembre, estaba haciendo las capturas del App Store para la versión de Mac. El modo de capturas vacía los datos de la app y los llena con restaurantes de muestra, para que todos los idiomas tengan las mismas imágenes. Pero en una compilación de prueba para el Mac, la app está conectada a mi propia cuenta de iCloud. Vaciarla ahí no vaciaría solo el Mac. Vaciaría todos los dispositivos con la sesión iniciada en esa cuenta.

Así que las escenas de muestra se abren ahora en un almacén temporal que nunca se conecta a iCloud. Hacer capturas ya no toca los registros reales de nadie.

## Qué hace ahora

Si la base de datos no se abre, se aparta, no se borra, y se te avisa. Si no se puede leer una lista, se conserva la copia ilegible. Una restauración es un solo cambio que o se completa o deja tu teléfono como estaba. Una copia de seguridad no funciona desde un almacén temporal, no encoge tu copia sin preguntar y no confunde una conexión cortada con una cuenta vacía.

Nada de esa lista es una función que alguien vaya a ver trabajar. Si todo sale bien, nunca sabrás que estaba ahí. La advertencia de aquel primer borrado era exacta, por cierto. De verdad no se podía deshacer. Por eso ya no está.

[Insaeng Matjip es gratis]({app}) para tus primeros 30 restaurantes. La copia en iCloud forma parte de Pro. Antes de confiarle un teléfono nuevo, toca primero Restore (restaurar).
