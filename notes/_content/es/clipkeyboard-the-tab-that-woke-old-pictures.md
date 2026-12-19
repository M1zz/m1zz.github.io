---
title: Una pestaña nueva despertó imágenes que nadie podía ver
description: Añadí una pestaña de recientes a mi teclado y a algunas personas dejó de abrírseles. La causa eran imágenes guardadas meses antes, invisibles en la lista, dentro de un archivo que el teclado ahora leía cada vez.
---
Tres días después de añadir una pestaña nueva a mi teclado, tenía delante un mensaje que decía, completo: «El teclado no se abre». Ni la app, ni el modelo de teléfono, ni la versión. Solo eso.

Hago [ClipKeyboard]({app}). Guardas lo que escribes una y otra vez, como una dirección, un saludo o un dato bancario, y se convierte en teclas de un teclado que puedes usar en cualquier app. En un iPhone, un teclado como el mío no forma parte de la app. Es un programa pequeño y aparte que iOS arranca cada vez que tocas un campo de texto, y recibe mucha menos memoria que una app. En mis notas lo tengo apuntado como decenas de megabytes. Si un teclado se pasa, iOS lo termina. No hay error ni aviso. El teclado simplemente no aparece, o empieza a subir y desaparece.

Ese límite está debajo de todo lo que cuento aquí. Ya me había topado con él una vez en septiembre, y lo había dejado escrito antes.

![Seis semanas, según el registro de commits]({img}/days.png)

## La foto que funcionaba en la app

El 27 de agosto, en las notas de la versión 5.0.4, me dejé una línea en «queda para la próxima versión». El teclado cargaba la foto completa de cada tecla con foto cada vez que la tecla aparecía, sin una copia más pequeña y sin caché. «Con muchos fragmentos con foto, es arriesgado», escribí. Y seguí adelante.

En septiembre alguien me escribió que un fragmento con una foto se copiaba bien desde la app, pero que al pulsarlo en el teclado no pasaba nada. El mismo fragmento, la misma foto.

Una foto de la cámara de un iPhone mide unos 3000 por 4000 píxeles. Guardada ocupa unos pocos megabytes. Para dibujarla o pasarla al portapapeles como imagen, el teléfono la abre en píxeles sin comprimir, cuatro bytes cada uno.

![Una foto, abierta en memoria]({img}/photo.png "Antes del 8 de septiembre, pulsar una tecla con foto abría la foto completa y además hacía otra copia para el portapapeles.")

Son 48 megabytes por una sola imagen, antes de contar cualquier otra cosa que tenga el teclado. La app tiene sitio para eso. El teclado no lo tenía, así que terminaba en silencio justo en el momento en que se pulsaba la tecla. Desde fuera, eso parece una tecla que no hace nada.

El arreglo del 8 de septiembre consistió en dejar de abrir la foto dentro del teclado. La imagen de la tecla se hace ahora a 400 píxeles mientras se lee, de modo que la versión completa no llega a existir en memoria, y esas imágenes pequeñas comparten una caché con un tope de 6 megabytes. Para el portapapeles, el teclado entrega los bytes del archivo tal cual. El portapapeles necesita el archivo, no los píxeles.

Al arreglarlo apareció otra cosa. En la app, un fragmento con texto y foto ponía la foto en el portapapeles y después el texto. Cada vez que pones algo en el portapapeles, sustituye lo que había, así que para cuando pegabas la foto ya no estaba. Ahora entran los dos como un solo elemento con dos formas, y la app donde pegas toma la que puede usar.

La nota que había dejado el 27 de agosto tenía razón. Alguien lo encontró antes que yo.

## Un teclado que no podía levantarse

A finales de septiembre alguien me contó que en la versión 5.1.5 el teclado se cerraba cada vez que cambiaba a él. No pudo usarlo ni una vez hasta que borró la app y la volvió a instalar.

La propia app ya tenía una protección para esto, una manera de notar que el último arranque no había terminado y de empezar con más cuidado la vez siguiente. El teclado no tenía nada. El 27 de septiembre la recibió. Al arrancar, el teclado deja una marca. Si aguanta unos segundos abierto, o lo cierras tú, la marca se borra. Si dos arranques seguidos dejan su marca, el tercero se salta los fragmentos y la disposición de siempre y muestra una pantalla sencilla con dos botones.

![Lo que hace la protección, dibujado]({img}/safe.gif "Un dibujo, no una grabación. Dos arranques que no terminan y luego el teclado mínimo.")

No es un arreglo. Es una forma de asegurarse de que un teclado roto sea al menos un teclado del que puedes salir, con un botón que abre la app para que la app haga lo que haga falta. Además, la app cuenta cuántas veces ha pasado, así que me entero de fallos que nunca vería en mi propio teléfono.

Dos días después encontré un fallo en el arranque del teclado. Mientras se preparaba para aparecer, el teclado le preguntaba a iOS si tenía que mostrar la tecla del globo para cambiar de teclado. La respuesta depende de información de la app en la que estás escribiendo y, justo antes de aparecer, a veces esa información todavía no ha llegado. Cuando no ha llegado, iOS lanza un error que Swift no puede capturar, y el teclado muere. Ahora la pregunta espera a que el teclado esté del todo en pantalla, y el primer dibujo usa la respuesta de la vez anterior.

No sé si ese era el fallo del mensaje de finales de septiembre. La protección se hizo para que, la próxima vez, no me hiciera falta saberlo.

## La pestaña

El 4 de octubre, la versión 5.1.8 puso una pestaña nueva al principio del teclado, llamada Recent (recientes). Alguien había pedido conservar lo que copiaba durante una semana o un mes y elegirlo directamente en la primera página del teclado. Así que el teclado mostraba el historial de copias de la app, la misma lista que la app guardaba desde hacía mucho, y subí de 7 días a 30 el tiempo que conserva las cosas.

Para mostrar esa pestaña, el teclado leía el archivo entero del historial cada vez que aparecía. Tres días después llegó el mensaje.

## Lo que había en el archivo

No pude reproducir el caso del mensaje, porque no sabía nada del teléfono de esa persona. Así que repasé lo que estaba leyendo el teclado.

El historial de copias era más antiguo que la pestaña. Hasta el 31 de agosto, si abrías la pantalla de un fragmento nuevo con una imagen en el portapapeles, la app te ofrecía traerla. Si decías que sí, guardaba además esa imagen en el historial, reducida a 1024 píxeles y convertida en texto, para que cupiera dentro de una línea del archivo. Y marcaba esa línea para conservarla, no para que caducara.

El 31 de agosto quité todo ese ofrecimiento, por otros motivos. La app dejó de mirar el portapapeles en esa pantalla. No tocó las imágenes que ya había guardado.

![Lo que pesaba una línea del historial de copias]({img}/row.png "La línea de la dirección es un ejemplo inventado. Las imágenes son la media del archivo de prueba: 50 imágenes en 20 megabytes.")

Las líneas viejas solo se limpian cuando se añade una nueva, y las que están marcadas para conservar no se limpian nunca. Así que quien hubiera traído imágenes de esa manera todavía las tenía, quizá meses después. Y ninguna pantalla las mostraba. La lista solo enseñaba la etiqueta, «Image (1024x768)» (imagen). No había botón para pegar la imagen. Eran peso sin uso.

Durante meses no importó, porque el teclado no abría nunca ese archivo. Luego le di una pestaña que leía el archivo cada vez que aparecía.

## No pedirlo

Hice un archivo de historial con 50 imágenes viejas, 20 megabytes, y medí en el simulador la memoria del teclado mientras lo leía. Leyéndolo como lo hacía la pestaña, crecía 40 megabytes. En un teclado que dispone de decenas de megabytes, eso es todo el presupuesto.

El arreglo del 7 de octubre, a las 9:30 de la mañana, consistió sobre todo en no pedir. Al leer el historial, la parte que lo convierte de nuevo en objetos ya no pide el campo de la imagen, así que esas cadenas no llegan a construirse en memoria. El archivo se mapea, lo que permite al teléfono traer solo las partes que se usan, y las líneas que eran imágenes se descartan. El mismo archivo ya no añade nada. Una sola vez, al arrancar la app y fuera del hilo principal, un historial que todavía guarda imágenes viejas se reescribe sin ellas. En la prueba queda en menos de una centésima parte del tamaño, y la segunda vez no hay nada que hacer. Y el código que metía imágenes en el historial ha desaparecido, así que nadie puede volver a activarlo por accidente.

En cosa de una hora entraron tres commits más en la misma línea. El teclado lee ahora el historial solo cuando estás de verdad en la pestaña Recent. Antes, cada vez que insertabas un fragmento, la app volvía a leer todos tus fragmentos, rehacía las comparaciones y unos segundos después enviaba una copia de seguridad completa. Ahora insertar un fragmento guarda el nuevo recuento y se salta lo demás, y la copia se omite cuando solo han cambiado los recuentos. Y una foto que adjuntas a un fragmento ya no se guarda como el original. Una foto de 12 megapíxeles guardada como PNG ocupaba entre 15 y 25 megabytes y tardaba hasta un segundo en guardarse, en el hilo principal. Ahora se guarda con 2048 píxeles en su lado más largo. Las fotos ya guardadas se dejan como están.

## Con qué me quedo

El problema de octubre no era la pestaña nueva, ni tampoco las imágenes. Era un archivo que se había convertido sin ruido en un lugar donde guardar cosas grandes, en una época en que nada pequeño lo leía. La pestaña fue el primer lector pequeño.

Lo que dejé escrito para la próxima vez es una regla sobre dónde van las cosas, no sobre cómo leerlas. Si algún día una imagen tiene que volver al historial, irá en su propio archivo y la línea guardará solo el nombre, como ya funcionan las fotos de los fragmentos. Nada grande va en un archivo que el teclado lee al arrancar.

Y sigo sin saber con certeza que esto fuera lo que pasó en el teléfono de esa persona. El mensaje no traía ni versión ni dispositivo. Arreglé lo que pude encontrar en el código. Ahora la protección del teclado cuenta los arranques que no terminan y dice en qué paso se detuvieron, y así sabré si todavía queda algo más.

[ClipKeyboard está en el App Store]({app}). Si alguna vez tu teclado se abre en su versión sencilla, la de los dos botones, te está diciendo que algo salió mal. La próxima vez que abras la app, yo también me enteraré.
