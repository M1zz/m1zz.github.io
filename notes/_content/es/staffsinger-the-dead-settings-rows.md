---
title: El revisor no encontraba el botón, y nadie más tampoco
description: App Review rechazó mi app de lectura a primera vista porque no encontraba las compras. El primer arreglo era de verdad. La segunda causa llevaba desde el verano a la vista, en gris.
---
El 14 de noviembre escribí una respuesta breve a App Review. Explicaba, en tres pasos numerados y con tres imágenes, cómo ir desde la primera pantalla de mi app hasta la pantalla donde se puede pagar. Dos días después la reescribí desde cero, y esta vez empezaba con "Tenían razón".

Entre esas dos respuestas descubrí que la pantalla que había estado describiendo tenía filas que nadie podía tocar. Ni el revisor, ni nadie más que la hubiera abierto desde el verano.

[StaffSinger]({app}) es una app pequeña de iPhone y iPad para leer música que nunca has oído. Pones dos compases de notas y te los toca, para que puedas cantar encima. El 6 de noviembre tuvo por primera vez un plan de pago, StaffSinger Pro. Escribir notas y escuchar siguieron siendo gratis. Dictar las notas de viva voz, pegar música como texto y leer notas de una foto te daban tres intentos cada uno, y después te pedían pasar a la versión de pago. La actualización fue a revisión con todo eso dentro.

## Rechazada por algo que yo no veía

Volvió rechazada por la norma 2.1(b). En mi caso eso significaba que el revisor no encontraba las compras dentro de la app.

La primera causa fue fácil de ver en cuanto miré desde el lado del revisor. La app se abre con una partitura limpia y una fila de botones redondos arriba. Los ajustes eran uno de ellos, pero solo después de tocar el botón de herramientas de notas. La idea había sido que los ajustes solo importan cuando empiezas a editar. Pro vivía dentro de los ajustes, por debajo del tempo, el compás, la clave, la tonalidad, el título y unas cuantas secciones más. Así que el camino desde el arranque hasta la pantalla de compra eran cuatro pasos, y el primero era un botón que no parecía tener nada que ver con comprar.

![Los pasos desde la primera pantalla hasta la de compra de Pro, antes y después]({img}/taps.png "Contados en el código antes y después del arreglo del 14 de noviembre.")

El arreglo del 14 de noviembre hizo tres cosas. Los ajustes pasaron a ser un botón que está siempre en pantalla. El botón rápido del metrónomo, que había estado siempre visible, se metió en las herramientas de edición para que la fila no se alargara. Y Pro, con Restaurar compras, subió a lo más alto de los ajustes, así que es lo primero que ves cuando se abre el panel.

Escribí la respuesta esa mañana con tres imágenes: la pantalla principal, el panel de ajustes y la pantalla de compra. Al día siguiente volví a mover el botón de ajustes, al extremo derecho de la fila de arriba, donde solo se aparta mientras está abierto el teclado de piano. Reescribí el primer paso de la respuesta para que coincidiera. La actualización que esperaba en revisión era la versión 1.0.6, y yo había empezado por un momento a llamar 1.0.7 a la siguiente. Di marcha atrás y volví a poner el número 1.0.6, para que esta compilación pudiera ocupar el lugar de la que ya esperaba en revisión.

![Las capturas que acompañaban a la respuesta]({img}/reply.png "Las imágenes reales del repositorio. La primera se cambió al día siguiente, después de mover el botón.")

## La respuesta que tuve que reescribir

El 16 de noviembre el revisor volvió a contestar. Esta vez las compras que faltaban eran las propinas.

Además de Pro, la app tiene tres propinas de una sola vez, una manera de dar las gracias sin comprar nada. Están detrás de una fila de los ajustes que se llama Support the Developer (apoyar al desarrollador). En la compilación que estaban revisando, la 10 de la versión 1.0.6, esa fila estaba en gris. También las de enviar comentarios y de copia de seguridad. Tocarlas no hacía nada.

El commit que lo arregló esa noche es corto. El panel no tenía un marco de navegación alrededor, así que todas las filas que llevan a otra pantalla estaban muertas.

![Las filas de apoyo en el panel de ajustes, antes y después del arreglo]({img}/dead.gif "Un dibujo del panel, no una captura.")

En SwiftUI, una fila que abre otra pantalla necesita a su alrededor un contenedor de navegación donde abrirla. Sin él, la fila se dibuja desactivada. No se cierra la app, y nada en pantalla dice por qué. Simplemente se queda gris y ahí sigue.

La respuesta reescrita cuenta lo que pasó en una frase: la fila Support the Developer estaba en gris por un error en el panel de ajustes, de modo que no se podía llegar a las propinas. La nota que guardé para mí dice lo mismo con menos miramientos. No era un problema de configuración de los productos.

## Tres pantallas de ajustes en una tarde

El marco que faltaba se remonta a una sola tarde de junio.

Desde el primer día de la app, el 7 de junio, los ajustes se abrían como una hoja. En junio StaffSinger funcionaba solo en horizontal, y una hoja en horizontal es baja. Su título y su botón de Listo se cortaban por arriba. A las 15:16 del 18 de junio la puse a pantalla completa, y eso arregló el corte pero tapó la música por completo. Cambiabas el tempo y no podías ver para qué lo estabas cambiando.

Cincuenta y seis minutos después, a las 16:12, se convirtió en una paleta lateral: un panel de 360 puntos de ancho que entra deslizándose desde un borde y deja el pentagrama a la vista. Puedes pasarlo al lado izquierdo si eres zurdo, y lo recuerda.

![La pantalla de ajustes el 18 de junio, de tres maneras]({img}/june18.png "Dibujada a partir del código de cada commit.")

Para que la hoja antigua y la paleta nueva compartieran el mismo formulario, pasé las filas de ajustes a su propia vista. La hoja conservó su marco de navegación. La paleta recibió una cabecera dibujada por mí, con un título, el cambio de lado y un botón de cerrar. No recibió un marco de navegación, y entonces no lo necesitaba. Cada ajuste era un deslizador, un selector o un interruptor. Nada de lo que había ahí abría otra pantalla.

## Muertas desde cuándo

Eso cambió el 22 de julio, cuando entró en los ajustes una sección de apoyo. Es la sección a la que pertenecen las filas de las propinas y los comentarios.

No puedo saber por el historial exactamente cuándo se puso gris la primera de esas filas. El 17 de octubre, en cambio, hay una señal clara de que el problema ya se había visto en una forma más estrecha. Ese día añadí una fila que abre una lista de funciones planeadas, y el commit dice: el panel de ajustes está fuera de la pila de navegación, así que ábrela como una hoja desde un botón dentro de Apoyo. La fila nueva funcionaba. Las de alrededor siguieron grises un mes más.

![Adónde fueron los ajustes, de junio a diciembre]({img}/timeline.png "Del historial de commits.")

Así que el revisor echó en falta las compras dos veces por dos motivos distintos, y los dos estaban ahí antes de que Pro existiera. Un botón de ajustes escondido detrás de otro botón es fácil de pasar por alto. Una fila que parece desactivada es fácil de leer como "todavía no está disponible". Ninguna de las dos cosas se nota cuando eres quien construyó la pantalla y ya sabes dónde está todo.

## Tres semanas después, la misma noche

El 7 de diciembre la app recibió un diseño nuevo, papel blanco y notas oscuras como tinta, detrás de un interruptor que puedes activar para probarlo antes. En ese diseño, a las 17:11, los ajustes pasaron a un menú de "más" al final de la fila de arriba.

A las 20:41 de la misma noche volvieron a salir, como un botón de engranaje que está siempre en pantalla. El commit da una sola razón: Pro y Restaurar compras están dentro de los ajustes, así que hay que poder llegar con un toque.

## A un toque de los ajustes

Hoy, en los dos diseños, los ajustes están a un toque de la pantalla con la que se abre la app, y Pro es la primera fila que hay dentro. Las filas que llevan a algún sitio llevan a algún sitio.

[StaffSinger]({app}) es gratis para escribir y tocar dos compases de música. Si abres los ajustes, bajas hasta el final y tocas Support the Developer, ahora se abre.
