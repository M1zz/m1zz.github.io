---
title: Envié los productos casi once horas antes que la pantalla que los vende
description: Un rechazo de App Review por compras integradas que no aparecían, rastreado por las horas de los commits hasta un jueves de noviembre, y las dos pequeñas reglas que dejó en mi app.
---
El 10 de noviembre, App Review me devolvió la app. A la persona que la revisaba le habían dado nueve cosas que comprar dentro: Plus semanal, Plus mensual, Plus anual y seis más. No pudo encontrar ninguna.

No había nada que encontrar. La compilación que tenía se hizo a las 11:55 de la mañana del 6 de noviembre. La pantalla que vende esas nueve cosas entró en el código a las 10:38 de esa noche.

Hago [CoolTime]({app}), una app que le pone al gasto un enfriamiento al estilo de los videojuegos. Dices cuánto hay que esperar entre dos pedidos a domicilio, o entre dos pares de zapatillas nuevas, y un dial se oscurece cuando lo usas y se vuelve a llenar poco a poco. Esto trata de la semana en que la app tuvo una pantalla de pago, y de cómo descubrí que esa pantalla no estaba en la compilación que fue a revisión junto con los productos.

![Del 6 al 7 de noviembre, según las horas de los commits]({img}/day.gif "Horas de los commits del historial. La compilación para la revisión se hizo antes de que existieran los planes.")

## Un jueves

El orden de ese día está todo en el historial.

A las 11:55 hice la compilación 4, versión 1.0.4. A las 8:54 de la tarde escribí sus notas de versión. Hablan de Siri, que ahora puede decirte si algo ya está listo para usarse, de encontrar elementos desde la búsqueda del iPhone, de las copias de seguridad diarias y de VoiceOver. Nada sobre precios, porque esa compilación no tenía ninguno.

A las 10:38 de la noche llegaron los planes en un solo commit grande. Un plan gratuito con hasta cinco enfriamientos, más la advertencia antes de romper uno, las notas, los costos, la notificación cuando termina un enfriamiento, las estadísticas generales y una exportación en CSV. Plus, que quita el límite de cinco y manda unos ánimos a mitad de camino. Pro, que añade widgets para la pantalla de inicio y la de bloqueo y un desglose de cómo cumples cada enfriamiento. Cada uno se podía comprar por semana, por mes o por año, Plus también de una vez para siempre, y había dos más para pasar a Pro de por vida. Nueve productos en total.

El mismo commit añadió un número al código: la última compilación anterior a la pantalla de pago. Quien descargó la app por primera vez con esa compilación o una anterior conserva el widget y las estadísticas que ya tenía, como Pro. El número es 4.

Así que la compilación que el propio código describe como «anterior a la pantalla de pago» es la que fue a revisión con nueve compras integradas adjuntas.

![Los nueve productos, y lo que decía de sí misma la compilación 4]({img}/together.png "El comentario está citado del propio código de la compilación 4.")

Hay una línea en la compilación 4 que hoy casi tiene gracia. Un archivo que describe cómo está montada la app tiene un comentario sobre los pagos. Dice que no hay, y que no existe código de StoreKit ni de pantalla de pago en ninguna parte de la app. Era verdad. También era la compilación a la que se adjuntaron los productos.

## La regla escrita a las cinco de la mañana

Antes de que volviera nada de aquello, había otra cosa que me preocupaba, y entró a las 5:13 de la mañana siguiente.

Una pantalla de pago depende de cosas que están fuera de la app. Los productos tienen que existir en App Store Connect, tienen que estar aprobados y el teléfono tiene que poder cargarlos. Si una compilación llega a la gente antes de que los productos estén disponibles, la app sabe que hay un límite de cinco, pero no hay nada que comprar. Te bloquearía una compra que no puedes hacer.

Así que la regla es esta: si este teléfono nunca ha conseguido cargar los productos Plus y Pro, no se limita nada. Ni el número de enfriamientos, ni las estadísticas, ni el widget. La primera vez que los productos sí se cargan, la app lo anota en un sitio que el widget también puede leer. A partir de ahí los límites se aplican, aunque el teléfono se quede un rato sin conexión.

El widget tiene su propia versión de la misma cautela. Si la app todavía no ha anotado en qué plan estás, el widget se queda abierto. El comentario explica por qué: un valor vacío significa que la app aún no ha leído tu recibo, no que estés en el plan gratuito, y alguien que pagó no debería ver un widget bloqueado solo porque actualizó y todavía no ha abierto la app.

![Cinco situaciones pasadas por la regla]({img}/guard.png "Las condiciones de la app copiadas a una tabla pequeña. La tercera columna es el widget, que solo lee lo que la app ha escrito.")

Dos minutos después, a las 5:15, cambié el sitio web. Decía «Todas las funciones son gratis» desde antes de todo esto. Ahora dice que es gratis hasta cinco elementos, y enumera lo que añaden Plus y Pro.

Nada de esto habría ayudado a quien hacía la revisión. La regla es para personas que no pueden comprar. Quien revisaba sí habría podido, si la pantalla hubiera estado ahí.

## Once días

El rechazo llegó el 10 de noviembre. La norma era la 2.1(b), y en resumen decía que no había podido encontrar las compras integradas.

Mi siguiente commit sobre el asunto es del 21 de noviembre.

![Los dieciséis días entre la compilación 4 y la 5]({img}/weeks.png "De qué trataban los commits de en medio, por fecha.")

En medio, el historial está ocupado con otras cosas. Los registros de la app empezaron a sincronizarse a través de tu propio iCloud. Llegó una versión para Vision Pro, y una app para Apple Watch. Hubo varias rondas de cambios de palabras clave en el App Store. Nada en los commits dice por qué esperó la respuesta, y no voy a adivinar.

Cuando volví al asunto, escribí un documento corto antes de tocar nada más. Su primera sección es la causa, con las dos horas de commit de este artículo. La segunda es una advertencia en negrita: no respondas antes de adjuntar una compilación nueva. La compilación 4 recibiría otra vez el mismo rechazo, porque ninguna respuesta puede añadir una pantalla a una compilación que no la tiene.

Después, los pasos. Cambiar el nombre de la versión rechazada de 1.0.4 a 1.0.5, porque las notas de versión ya dicen 1.0.5. Asegurarse de que el número de la nueva compilación sea mayor que 4, para que quede después de la línea de «anterior a la pantalla de pago». Recorrer una vez los pasos de compra en un dispositivo de prueba. Comprobar que los nueve productos siguen adjuntos al envío. Y entonces responder.

La respuesta de ese documento es corta. Pide disculpas, dice que la compilación revisada se subió antes de que se añadiera la pantalla de compra, y luego da el camino: pantalla de inicio, el icono de engranaje arriba a la izquierda, Ajustes, la primera fila. Indica qué tarjeta muestra qué producto. Dos de los nueve solo aparecen en ciertas situaciones, una mejora para quienes ya tienen Plus de por vida y una oferta de por vida para quienes tienen una suscripción activa, así que la respuesta explica cómo hacer que aparezca cada uno.

## Hacer que la nota viaje con la compilación

La última parte es en la que más pienso.

Ese camino por la app, de la pantalla de inicio al engranaje, a Ajustes y a la primera fila, se escribió para una sola respuesta. La próxima vez que haya un producto nuevo, o que la pantalla de ajustes cambie de sitio, quien la revise tendrá la misma duda, y yo tendría que acordarme de contestarla otra vez.

Así que el 22 de noviembre, a las 10:01 de la noche, lo moví. El camino vive ahora en el archivo que guarda los textos de la app para la tienda, bajo un título de notas para la revisión, junto a la descripción y las palabras clave. Cada vez que se envía la app, esa sección va al campo de notas para quien revisa. Ya no es algo que yo escriba a mano. Es parte del papeleo de la app, y está guardado en el mismo lugar que el código que describe.

Seis minutos después, a las 10:07 de la noche, hice la compilación 5.

El documento termina con dos frases para la próxima vez. Cuando envíes compras integradas, adjunta una compilación que contenga la pantalla que las vende, y comprueba que el commit del que salió la compilación sea posterior al de la pantalla de pago. Y para los productos que solo aparecen en ciertas condiciones, escribe en las notas de revisión cómo hacer que aparezcan.

La primera de ellas es toda la historia en una línea. Tenía los productos correctos y la pantalla correcta. Solo que salieron en el orden equivocado, por diez horas y cuarenta y tres minutos.

## Cómo están las cosas ahora

En [CoolTime]({app}) puedes llevar enfriamientos de cinco cosas gratis, con la advertencia antes de romper uno, la notificación cuando termina un enfriamiento, tus estadísticas generales y una exportación en CSV. Plus quita el límite. Pro añade los widgets y el desglose por elemento. Si descargaste la app por primera vez hasta la compilación 4, el widget y las estadísticas siguen abiertos para ti. Y si alguna vez la abres en un teléfono que no puede llegar a los productos del App Store, no bloqueará nada en absoluto.
