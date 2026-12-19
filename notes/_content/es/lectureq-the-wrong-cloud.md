---
title: El cuaderno que casi se sincronizó con la nube equivocada
description: Le di a mi app de apuntes un permiso de iCloud para que enviara recuentos de uso anónimos. La base de datos de la app lo tomó como una invitación, y la siguiente vez que se abrió se cerró de golpe.
---
El 16 de octubre reescribí la política de privacidad de mi app. La anterior decía que no recopilaba nada, no enviaba nada y nunca hablaba con un servidor. La nueva decía que ahora enviaría unos pocos recuentos de uso anónimos, y enumeraba lo que quedaba fuera: nombres, datos de contacto, ubicación y todo lo que escribes. Las clases, las preguntas, las respuestas y los apuntes se quedarían donde estaban.

Esa frase era cierta respecto al código que yo quería escribir. Unas nueve horas y media después descubrí que no era del todo cierta respecto al código que había escrito. Nada había salido del Mac de nadie. Pero el siguiente commit dice que, si una sola cosa hubiera sido distinta, el cuaderno entero se habría subido al contenedor destinado a esos recuentos.

[LectureQ]({app}) es un cuaderno para las preguntas que te surgen durante una clase. Escribes la pregunta cuando aparece, la app recuerda el momento y más tarde escribes la respuesta al lado. Empezó en julio como app para Mac y funciona en iPhone y iPad desde noviembre. Todo lo que hay dentro lo has escrito tú, y por eso importa dónde se guarda.

## Una línea en una lista de permisos

Las apps de las plataformas de Apple piden sus capacidades mediante una lista de permisos que va con la app. Para enviar recuentos de uso por iCloud, LectureQ necesitaba una entrada nueva: permiso para usar un contenedor de iCloud, un espacio de almacenamiento con nombre. El contenedor que recibió era el que reúne las estadísticas anónimas. Lo añadí, junto con el permiso para usar la red, a las 17:14 del 16 de octubre.

Parecía un cambio en un rincón de la app. El código de estadísticas usaría el contenedor, y nada más sabría que estaba ahí.

Algo más sí lo sabía. El cuaderno en sí vive en una base de datos hecha con SwiftData, el framework de Apple para guardar los datos de una app. Cuando configuras un almacén de SwiftData puedes decir si debe sincronizarse por iCloud. Si no dices nada, el valor predeterminado es «automatic» (automático). Automático significa: si la app tiene un contenedor de iCloud en su lista de permisos, usa el primero y empieza a sincronizar.

Hasta esa tarde la lista estaba vacía, así que automático no significaba nada. Después de las 17:14, la lista tenía exactamente una entrada, y era el contenedor de estadísticas.

![Cómo un permiso envió el cuaderno hacia el contenedor equivocado, y los dos arreglos posteriores]({img}/path.gif "Tres estados del mismo ajuste. Redibujado a partir de los commits del 16 de octubre, el 17 de octubre y el 14 de noviembre.")

## Por qué se cerró en lugar de eso

Lo que salvó los apuntes es que la base de datos no pudo abrirse en absoluto.

Sincronizar por iCloud tiene reglas sobre la forma de los datos. Cada valor guardado necesita un valor predeterminado, para que un registro que llega a medio rellenar desde otro dispositivo siga teniendo sentido. El cuaderno de LectureQ no seguía esas reglas, porque nunca se había pensado para sincronizarse. Así que, cuando el almacén intentó empezar a sincronizar, se negó a abrirse. El código de error era 134060.

Lo que pasó después era más antiguo que todo esto. En julio, en la primerísima versión, había decidido qué debía hacer la app si su base de datos no se abría. Mis notas de entonces dicen: no borrar el archivo, detener la app, evitar la pérdida de datos. El código era una línea que termina el programa a propósito, con un mensaje en el registro para desarrolladores. La idea era que un cierre es mejor que una app que empieza de nuevo en silencio con un cuaderno vacío y escribe encima del que tenías.

Así que la app se cerraba en el momento de abrirse. El arreglo entró a las 02:39 de la madrugada siguiente, y su mensaje contiene esta frase: aunque se hubiera abierto, el cuaderno habría subido al contenedor de estadísticas.

## Nueve horas y media

![Una cronología de las 17:14 del 16 de octubre a las 02:39 del 17 de octubre]({img}/hours.png "Horas de los commits según el repositorio. La siguiente compilación después de esto se hizo el 23 de octubre.")

La ventana fue corta. Entre los dos commits no se hizo ninguna compilación. La siguiente se hizo el 23 de octubre, la versión 1.0.1, casi una semana después del arreglo, así que la versión rota nunca llegó a la tienda.

Eso es suerte tanto como cualquier otra cosa. Si el cuaderno hubiera cumplido por casualidad las reglas de sincronización, el almacén se habría abierto, no habría habido ningún cierre, y la primera señal de un problema habrían sido los apuntes de clase de alguien dentro de un contenedor que uso para contar aperturas. El cierre fue el buen resultado.

## Decir que no en voz alta

El arreglo en sí fue una palabra. El ajuste del almacén dice ahora, con todas las letras, que no se sincroniza: none (ninguno) en lugar de automatic. Lo mismo fue al ajuste del cuaderno de ejemplo que uso para las capturas de pantalla. El commit dice que los datos se quedan en este Mac, igual que la política de privacidad.

Dieciocho segundos después, un segundo commit añadió las primeras pruebas unitarias de la app. Eran trece, la mayoría sobre otras cosas, como leer apuntes importados y calcular horas. Una trataba de esto. Construye el ajuste real del almacén, el que usa la app, y comprueba dos cosas: que no nombra ningún contenedor de iCloud y que se puede guardar una clase en él sin error. Se ejecuta dentro de la app, con los mismos permisos que tiene la app, así que ve la misma lista que ve la base de datos. Si alguien añadiera un contenedor y olvidara el ajuste, fallaría antes de que saliera una compilación.

## Luego quise que se sincronizara

Un mes después, la regla tuvo que darse la vuelta. El 14 de noviembre LectureQ pasó a ser una sola app para Mac, iPhone y iPad, y lo importante era que una pregunta escrita en tu Mac durante una clase estuviera en tu teléfono de camino a casa. Eso es sincronización por iCloud, justo lo que acababa de apagar y de cubrir con una prueba.

Esta vez se hizo a propósito. Cada valor del cuaderno recibió un valor predeterminado, y los vínculos entre registros pasaron a ser opcionales, que son las reglas por las que el almacén se había negado a abrirse en octubre. La app recibió su propio contenedor, con el nombre de la app, y la lista de permisos tiene ahora dos entradas. La del cuaderno va primero.

Así que automático probablemente elegiría ahora el correcto. No me fío de eso. El ajuste nombra directamente el contenedor del propio cuaderno, y un comentario encima dice por qué: el otro contenedor es para estadísticas anónimas y comentarios, y los apuntes no deben ir ahí.

![La misma prueba antes y después del 14 de noviembre]({img}/tests.png "La prueba conservó su cuerpo y cambió lo que espera.")

La prueba cambió esa misma noche. Antes comprobaba que el almacén no tuviera contenedor. Ahora comprueba que el contenedor sea exactamente el de la propia app, y que no sea el de estadísticas. Esa segunda comprobación está ahí por lo de octubre. Si cambia el orden de la lista, o alguien quita el nombre del ajuste, la prueba lo dirá.

## Qué pasa cuando no se abre

Quedaba el propio cierre. En octubre fue lo correcto en el lugar equivocado. Protegía un archivo que nadie había roto, cerrando la app delante de la persona que la usaba, con un mensaje que solo yo leería.

El 2 de noviembre eso también cambió.

![Lo que hace la app cuando su cuaderno no se abre, antes y después del 2 de noviembre]({img}/fail.png "El primer mensaje está traducido del coreano. El aviso está redibujado a partir del texto de la app, no es una captura.")

Ahora, si el cuaderno no se puede abrir, la app sigue sin tocar el archivo. Abre un cuaderno vacío en memoria solo para esa sesión, y te lo dice. El aviso explica que tus registros guardados no se han borrado, que lo que añadas ahora no se guardará y que debes cerrar la app y volver a abrirla. Está en todos los idiomas que habla la app.

Es menos dramático que un cierre, y más honesto. El archivo está tan seguro como antes. La diferencia es que sabes qué está pasando y no te quedas con una app que desaparece al abrirla.

## Escribir los valores predeterminados

El permiso se añadió para mi código de estadísticas, y cambió lo que hacía otra parte del código sin que nadie la tocara. En la base de datos no había ninguna línea mía que llamara a iCloud. Leyó la lista de permisos y actuó en consecuencia.

Así que ahora los ajustes que importan están escritos por completo, incluso donde el valor predeterminado es el que quiero. El cuaderno nombra su contenedor. El cuaderno de ejemplo dice que no se sincroniza. Y una prueba comprueba la respuesta, de modo que la próxima vez que añada una línea a esa lista no dependeré de acordarme de esto.

[LectureQ está en el App Store]({app}) para Mac, iPhone y iPad. Las primeras diez clases son gratis, y también lo es sincronizarlas entre tus dispositivos, a través de tu propio iCloud y del contenedor propio de la app.
