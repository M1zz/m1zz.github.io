---
title: Cuatro estilos se convirtieron en un interruptor
description: Mi cámara de stickers te dejaba elegir uno de cuatro estilos antes de cada foto. Durante tres días de junio, el estilo que elegías y el que obtenías no paraban de separarse.
---
Tocas el botón que dice sticker animado. Apuntas la cámara al gato, pulsas, y lo que llega a tu libro es un sello con el borde dentado, y no se mueve.

Eso pasaba en mi app en junio, y de más de una manera. El 14 de junio escribí un archivo de pruebas para detenerlo, y las primeras líneas de ese archivo dicen lo que protege: el estilo que eliges es el estilo que obtienes. Un sticker nunca debe salir como sello. Uno animado nunca debe salir congelado.

Hago [Punching]({app}), una cámara que recorta stickers de lo que ve. Esta es la historia de cómo llegó a ofrecer cuatro tipos de sticker, por qué los cuatro se convertían unos en otros una y otra vez, y cómo acabó con un solo interruptor.

## Cuatro estilos

La app empezó como una perforadora de sellos. Todo lo que tomabas salía como un pequeño sello con los bordes perforados. El 12 de junio añadí la posibilidad de recortar el sujeto de su fondo y la de conservar un breve clip en movimiento junto con la imagen fija. Eso daba cuatro combinaciones, y las llamé estilos: un sello, un sello animado, un sticker y un sticker animado.

Un botón en la esquina superior izquierda de la cámara te dejaba elegir cuál ibas a tomar. El predeterminado era el sello animado.

Tuve cuidado con una cosa. Eligieras el estilo que eligieras, la app conservaba también el material en bruto: la foto sin recortar y el juego completo de fotogramas. Así podías cambiar de idea después. Un sello fijo podía volverse un sticker animado una semana más tarde, y no se perdería nada.

Ese era el plan. Los tres días siguientes se fueron en los lugares donde no se sostenía.

## Tres días de confusiones

Aquí están todos los casos de mis notas en los que un estilo salió como otro, y cuándo lo arreglé.

![Los cuatro estilos en una cuadrícula de dos por dos, con lo que falló en cada uno]({img}/looks.png "Seis confusiones en cuatro estilos. Cada fecha es el día del arreglo.")

Algunos eran silenciosos. Antes de que existieran los cuatro estilos había un modo tijeras para recortar cosas. Al activarlo se apagaba el movimiento sin decirlo, mientras el icono de movimiento seguía encendido en amarillo. Luego, con los cuatro estilos ya dentro, había en un menú de ajustes un interruptor aparte llamado "sellos en vivo". Si estaba apagado, un sello animado salía fijo, hubieras elegido lo que hubieras elegido.

Uno era destructivo. Los sellos hechos antes de que existieran los fotogramas guardados tenían su movimiento en un solo lugar, el propio clip. Si pasabas uno de esos a fijo, la app hacía lo que hace siempre al pasar a fijo, que es borrar el clip. Entonces ya no quedaba nada con lo que hacer el movimiento, y volver atrás no hacía nada.

![Un sello antiguo pasado a fijo y de vuelta, antes y después del arreglo]({img}/rescue.gif "El arreglo fue un paso al principio de todo: copiar el clip a fotogramas guardados antes de que nada pueda borrarlo.")

El arreglo es la primera línea del código que cambia un estilo, y el comentario de encima dice "primero, rescatar". Antes de que pase cualquier otra cosa, si un sello tiene un clip y no tiene fotogramas guardados, el clip se copia a fotogramas guardados. Después de eso, borrar el clip es inofensivo. Mis notas de ese día terminan con una frase más, eso sí. A un sello cuyo clip ya se había borrado no se le podía ayudar, porque el material ya no existía.

Luego estaban las confusiones sin más. Un sticker animado salía congelado, porque recortar el sujeto fotograma a fotograma producía piezas de distintos tamaños y a veces perdía fotogramas. Un sticker salía como sello. Y el 14 de junio, una sola foto empezó a poner dos sellos en el libro. El clip animado se guardaba como un archivo junto al fijo, y su nombre también terminaba en ".png". El código que cargaba tus sellos lo leía como un segundo sello, fijo.

## Por qué seguía pasando

Al mirar atrás esos tres días, los errores tienen algo en común. Los cuatro estilos eran en realidad dos preguntas. ¿Tiene el borde dentado o está recortado? ¿Se mueve o no? Y la app hacía esas preguntas en demasiados lugares.

Las hacía el botón de la cámara. El modo tijeras hacía una de ellas. El interruptor de los ajustes hacía la otra. El código que creaba la imagen justo después de pulsar las respondía de una forma, y el código que cambiaba un estilo más tarde las respondía de otra. Importar una foto de tu fototeca era una tercera forma.

Cada lugar era una oportunidad para que las dos respuestas no coincidieran, así que el 14 de junio los pasé todos a un solo camino. Hay una función que hace la imagen fija de un estilo y otra que hace los fotogramas en movimiento, y todo pasa por ellas. Las pruebas están colocadas justo encima de esas dos funciones.

## Vallas

Las pruebas eran una valla. Ese mismo día levanté dos más, y las dos te pedían a ti que hicieras el trabajo.

La primera era una alerta. Justo después de disparar, la app comprobaba si había hecho lo que pediste. Si habías pedido un sticker y no encontraba nada que recortar, o habías pedido movimiento y dos segundos después no había un clip que de verdad se reprodujera, te detenía. Decía qué había salido mal y ofrecía dos botones: repetir la foto o quedártela.

La segunda era una opción de menú llamada "revisión de stickers". Recorría todo tu libro y listaba cada sticker que debía moverse y no lo hacía. Para cada uno podías restaurar el movimiento o dejarlo fijo. La pantalla prometía en su propio texto que no se borraría nada.

![Una cronología de lo que añadí para que los estilos no mintieran]({img}/guards.png "Lo naranja te pedía arreglar algo. Lo verde lo hace la app sola.")

Las dos cumplían su función, y las dos ponían mi error en tu pantalla. Una alerta tras cada recorte fallido significa que quien sostiene el teléfono tiene que decidir qué hacer con mi código. Un menú de revisión significa que tiene que saber que existe, y que sus stickers podrían necesitar una revisión.

## Desmontarlo

El primer cambio llegó el 1 de septiembre, y tenía que ver con la cámara, no con los estilos. La etiqueta del libro en lo alto de la pantalla chocaba con los botones de al lado. Para hacer sitio, pasé el botón de estilos de la cámara a los ajustes. El commit admite el costo. Es más difícil cambiar el estilo justo antes de una foto. Pero como los fotogramas guardados se conservaban siempre, una foto tomada con el estilo equivocado nunca quedaba arruinada, solo a un toque de arreglarse.

El 21 de octubre escribí para qué sirve la app, y los cuatro estilos estaban en la lista de cosas por cambiar. Se dividieron otra vez en las dos preguntas que siempre habían sido. En la página de un sticker había ahora dos filas, una para la forma y otra para el movimiento. El predeterminado pasó a ser un sticker recortado que se mueve.

![La página de un sticker el 21 de octubre, con una fila de forma y otra de movimiento]({img}/two-rows.png "Las dos preguntas, hechas por separado. En esta, la mitad del movimiento está en gris.")

Las vallas cambiaron el mismo día. La revisión de stickers salió del menú y empezó a ejecutarse sola cada vez que se abre la app. Si un sticker debería moverse y el material existe, se reconstruye. Si el material no existe, el sticker pasa a ser fijo con la misma forma. Nunca borra nada, así que no había nada que preguntar. Y cuando no había nada que recortar, la app ya no te detenía con una alerta. En su lugar hacía un sello y lo decía en una línea al pie de la pantalla.

## Un interruptor

En noviembre la pregunta de la forma desapareció por completo. La noche del 20 de noviembre quité de la cámara el marco de la perforadora, y con él se fue la alerta de repetir. Unas horas después, pasada la medianoche, cada sticker nuevo pasó a ser un recorte, y se eliminó el ajuste de la forma predeterminada.

Quedaba una pregunta. El 21 de noviembre las dos filas se convirtieron en un solo interruptor.

![El interruptor de movimiento, encendido y no disponible]({img}/switch.png "Un dibujo del interruptor de hoy. Las palabras son las de la propia app.")

Dice "Moving sticker" (sticker animado). Puedes cambiarlo cuando quieras, hoy o el mes que viene, porque los fotogramas se conservan de todas formas. Si un sticker se tomó sin movimiento, el interruptor está en gris y la línea de abajo te dice por qué, así que nunca finge. Los stickers que hiciste como sellos antes de todo esto conservan su borde dentado, y el interruptor solo cambia si se mueven.

Desde esa misma semana, un sticker nuevo empieza fijo y tú activas el movimiento si lo quieres. Sobre esa parte ya escribí antes, así que lo dejo ahí.

## Lo que cuesta un solo interruptor

Algo sí se perdió. El borde dentado de sello es donde empezó esta app, y ya no puedes elegirlo para un sticker nuevo. La nota de octubre dice que se queda como una forma entre otras, y un mes después resultó no ser cierto.

Lo que obtuve a cambio es una pregunta con dos respuestas, hecha en un solo lugar. Todos los errores de aquella cuadrícula de dos por dos vivían en el hueco entre donde tú elegías y donde la app fabricaba algo. Con un solo interruptor, ya no queda mucho hueco.

Las pruebas del 14 de junio siguen ahí. Siguen comprobando que un sticker nunca salga como sello y que uno animado nunca salga congelado. Solo que ahora hay una única cosa que elegir.

Si quieres probar el interruptor, hacer y enviar stickers es gratis en [Punching]({app}).
