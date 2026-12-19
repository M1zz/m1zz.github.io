---
title: Mi número de cuenta de práctica parecía una estafa
description: Durante doce días, lo primero que mi app de teclado le pedía a alguien nuevo era copiar un número de cuenta bancaria y enviarlo. Una persona me contó qué impresión daba.
---
Durante doce días de este otoño, lo primero que mi app pedía a quien llegaba nuevo era copiar un número de cuenta bancaria y enviárselo a alguien.

Era una práctica. El número era inventado, el chat era falso y nada salía del teléfono. Nada de eso estaba en la pantalla. Lo que había en la pantalla era un botón grande que decía Account Number (número de cuenta) y, encima, una línea: «Hemos guardado un número de cuenta que quizá uses a menudo».

Hago [ClipKeyboard]({app}). Guardas lo que estás cansado de escribir, como una dirección, un saludo o un número de cuenta, y se convierte en teclas de un teclado que funciona dentro de cualquier otra app. Este artículo trata de los ejemplos que la app te enseña y de las etiquetas que pone a lo que copias, y de cómo dos de ellos acabaron pareciendo el comienzo de una estafa.

![El primer paso de copiar de la práctica, en tres versiones]({img}/practice.gif "Dibujado con los textos de la propia app. El número de cuenta estuvo ahí del 25 de octubre a la noche del 6 de noviembre.")

## Un número que no es de nadie

Un número de cuenta ha sido siempre el ejemplo del que echo mano. Es lo que la gente envía más a menudo y escribe con menos ganas, y un dígito mal manda el dinero a un desconocido. Si un teclado de fragmentos guardados sirve para algo, sirve para eso.

Así que ya había pensado mucho una vez en los números de cuenta falsos. Una de las plantillas iniciales de la app es para gente que cobra desde el extranjero: paga esta cantidad a esta persona, IBAN, código SWIFT, referencia. En agosto empecé a rellenar algunos huecos de las plantillas iniciales, para que funcionaran nada más verlas. Esta recibe cantidades como USD 500 y una referencia como INV-001.

No rellena el IBAN, ni el código SWIFT, ni el nombre de quien cobra. La nota que dejé en el código el 22 de agosto da el motivo. Si la app pone ahí un IBAN de muestra, podrías tomarlo por el tuyo y pegarlo en una factura. Entonces el dinero va a otra persona. Así que esos huecos se quedan vacíos, y puedes escribir en ellos directamente desde el teclado.

![La plantilla de transferencia de muestra, con huecos rellenos y vacíos]({img}/seeds.png "Las cantidades y las referencias son iguales para todos. Los datos bancarios siempre son de alguien.")

Esa regla protegía de un error: que pensaras que un número falso era tuyo. Dos meses después cometí el contrario.

## Doce días de práctica

El 25 de octubre rehíce lo que pasa la primera vez que abres la app. En lugar de una visita guiada, veías una pantalla blanca con un solo botón. Lo tocas y se copia. Lo pegas en un campo de mensaje. Pulsas enviar y aparece una burbuja. Luego pulsas el botón otra vez, y ahora entra directo en el campo sin pasar por el portapapeles. La diferencia entre esos dos momentos es toda la app.

El botón era un número de cuenta. En inglés decía Chase 110-123-456789. La animación anterior mostraba una nota que decía «Paga a esta cuenta» y un mensaje de chat que decía «¿Me mandas tu número de cuenta?». Y al terminar, el ejemplo se quedaba en tu lista, para que tuvieras un fragmento con el que empezar.

Entonces alguien me escribió. Leídas en orden, las pantallas decían: hemos guardado un número de cuenta que quizá uses a menudo, ahora pégalo, ahora envíalo. A esa persona le pareció que la app había encontrado su número de cuenta y quería que lo enviara a algún sitio. Eso es phishing.

Tenía razón, y yo no lo había visto porque sabía que el número era inventado. Lo había escrito yo.

## Arreglar las palabras y luego arreglar el ejemplo

Mi primer arreglo llegó la mañana del 6 de noviembre, a las 8:30. Cambié las palabras. El paso de copiar pasó a decir «Un número de cuenta inventado, solo para practicar». El paso de enviar, que antes te decía qué flecha pulsar, pasó a decir «Es solo una práctica. No se envía nada a ningún sitio».

Esa noche, a las 9:53, cambié el ejemplo entero.

El commit dice que el problema era la escena misma. Alguien pide un número de cuenta y tú respondes con un número de cuenta. Tal como lo leo ahora, esa es la forma del mensaje del que avisan a la gente, y una línea pequeña y gris que explique que es falso no cambia la forma. El botón grande en negrita seguía diciendo Account Number.

Así que busqué algo que la gente envíe de verdad cuando se lo piden y que a nadie le moleste que le pidan. Una dirección de entrega para un regalo. El mensaje pasó a ser «Where should I send it?» (¿adónde lo mando?). El fragmento pasó a ser Delivery address (dirección de entrega), 12 Gift Street. Cada idioma recibió una calle inventada al estilo de su país. En alemán es Geschenkstraße 12. En francés es 12 rue du Cadeau. En japonés es un barrio llamado Regalo.

Al día siguiente cambié el orden. Ahora el chat de práctica empieza con la llegada del mensaje de la otra persona: «¡Quiero mandarte un regalo! ¿Cuál es tu dirección?». Tu parte es contestar. Antes enviabas un número a un chat vacío, que es una cosa rara de hacer. Ahora le respondes a un amigo, que es lo más corriente que se hace con un teléfono.

Visto ahora, la regla de agosto y el arreglo de noviembre tratan de la misma pregunta: ¿de quién es este número? En agosto me preocupaba que creyeras que el número de la app era tuyo. En octubre no me di cuenta de que podías creer que la app había encontrado el tuyo. Los dos errores vienen de ponerte delante un número que no es de nadie como si fuera de alguien.

## La tarjeta que decía «My»

La segunda vez ocurrió en otra parte de la app, e hizo falta una reseña de una estrella.

Cuando copias algo y abres ClipKeyboard, aparece una tarjeta en el primer hueco de tu lista. Muestra lo que has copiado y te ofrece guardarlo con un toque. Desde el 2 de junio también adivina un título según el tipo de cosa que sea. Una dirección de correo se convierte en My Email (mi correo). Un número de teléfono, en My Phone Number (mi número de teléfono). No tienes que ponerle nombre.

En noviembre alguien abrió la app después de copiar un número. iOS preguntó si permitía pegar. Entonces apareció la tarjeta con un icono de billete, el número entero en letra grande y el título My Account Number (mi número de cuenta). La reseña lo llamó estafa.

La suposición que había detrás de ese título era débil, y el código lo sabía. Cualquier cosa de entre 10 y 14 dígitos cuenta como número de cuenta, con una confianza de 0,6 sobre 1.

Esa regla tiene historia. En mayo la app llamaba teléfonos a números de cuenta de verdad, porque la comprobación de teléfonos iba primero y se quedaba con cualquier serie de 10 a 15 dígitos. El 7 de mayo partí en dos la comprobación de teléfonos. Primero van los números que está claro que son teléfonos, con un signo más o un prefijo de móvil coreano. Después, la comprobación de cuentas. Y cualquier número largo que quede es un teléfono. Eso arregló los números de cuenta. También significó que toda serie larga de dígitos sin signo más era ahora un número de cuenta. Un teléfono de Estados Unidos escrito sin +1, un número de pedido, un código de seguimiento. La tarjeta decía que todos eran tuyos.

![Las mismas seis cosas, pasadas por las reglas de antes y de después]({img}/rules.png "Pasadas por una copia de las reglas de la propia app. Todos los números son inventados.")

## Ocho letras

Ese mismo mes, un poco antes, había fallado otra etiqueta. La palabra «pokermon» aparecía en la lista de recientes como cuatro puntos y sus cuatro últimas letras, que es como la app muestra los números de tarjeta.

La app había decidido que era un código SWIFT, el código de ocho u once caracteres que identifica a un banco. La comprobación solo miraba la forma. Pasar el texto a mayúsculas y ver si son ocho letras y dígitos en los lugares correctos. Casi cualquier palabra de ocho letras la supera. «Password» la supera. «Homework» la supera.

El arreglo del 12 de noviembre mira dos cosas más. Un código SWIFT de verdad se escribe en mayúsculas, y las palabras que teclea la gente normalmente no. Y sus letras quinta y sexta son el país donde está el banco, así que tienen que ser un código de país real. Ahora «pokermon» es solo una palabra.

## Lo que dice ahora la tarjeta

El 25 de noviembre cambié lo que la tarjeta tiene permitido afirmar. La regla que adivina qué tipo de cosa has copiado es la misma de antes. La tarjeta simplemente usa sus suposiciones con más cuidado.

Si la suposición tiene que ver con dinero o identidad, como una cuenta, una tarjeta, un IBAN o un número de pasaporte, y la confianza es inferior a 0,7, la tarjeta no la usa. Llama a la cosa Text (texto) y la muestra como texto. Si la app está segura, la tarjeta usa el nombre pero quita el «My», porque un número de cuenta que acabas de copiar es muchas veces de otra persona. Vas a pagarle. Y solo muestra los cuatro últimos dígitos, igual que ya hacían el teclado y la lista de recientes.

![La tarjeta antes y después del arreglo]({img}/card.png)

Tiene un coste. Un número de cuenta coreano real que copies aparece ahora como Text, porque la regla no puede distinguirlo con seguridad de un número de pedido. Aun así puedes guardarlo y ponerle nombre tú. Prefiero que la app diga menos a que afirme algo sobre tu dinero que no puede respaldar.

![Siete fechas en las que un número de cuenta apareció en las decisiones de la app]({img}/timeline.png "De mayo a noviembre, la mayoría de los cambios trataban de a quién pertenece un número.")

## La práctica de hoy

Si instalas la app ahora, te llega un mensaje de un amigo que quiere mandarte un regalo. Tocas el botón, pegas, envías, y tu respuesta con 12 Gift Street aparece debajo de su mensaje. Luego tocas otra vez y entra sin pasar para nada por el portapapeles.

Cuando terminas, Delivery address es el único fragmento de tu lista. No es la dirección de nadie. Puedes borrarlo o cambiarlo por la tuya, que para eso está. [ClipKeyboard está en el App Store]({app}) si te apetece probar la práctica sin el dinero de nadie de por medio.
