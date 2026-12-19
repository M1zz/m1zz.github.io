---
title: Un bote de propinas que la revisión no podía oír
description: Añadí a mi app gratuita una propina en forma de café y la pedía solo el día en que te había ahorrado un viaje. App Review la devolvió dos veces, porque la pantalla se quedaba callada.
---
Imagina que estás revisando la app de alguien antes de que salga a la venta. En los ajustes hay una sección que pide una pequeña propina. La tocas. La sección dice que está cargando, y sigue diciéndolo. Desde donde tú estás, el botón no hace absolutamente nada.

Mi primer rechazo de App Review decía que el botón de apoyo no respondía, y cuando después leí mi código, esa era una de las maneras en que podía haber pasado. El segundo rechazo llegó después de haberlo arreglado, y trataba del caso contrario. La compra funcionó, y aun así no pasó nada.

Hago [DontGoMart]({app}). En la mayor parte de Corea, los grandes supermercados cierran en días fijos de cada mes, y la app te dice si tu tienda abre hoy. En junio hice gratis todas sus partes. En julio añadí una forma de dar las gracias con dinero, y pasé tres días aprendiendo que un botón de pago tiene que hablar.

![Lo que decía la pantalla después de tocar, en tres versiones del 12 al 14 de julio]({img}/says.png "Sacado del código de cada versión. El rosa significa que la pantalla no te dio nada útil.")

## Cobrar por la gratitud

La idea está en la primera línea del commit del 12 de julio: cobrar por la gratitud, no por las funciones. Nada llevaría candado. En su lugar, el único día en que la app de verdad había hecho su trabajo, lo pediría.

Ese día es fácil de detectar. Si una tienda que sigues cierra hoy y abriste la app, acaba de ahorrarte un viaje en coche hasta un estacionamiento a oscuras. Así que esos días, y solo esos días, aparecía bajo la respuesta una pequeña tarjeta que te ofrecía invitarme a un café. Al final hubo tres tamaños, café, pastel y comida, a 0.99, 3.99 y 7.99 dólares. Se podían comprar una y otra vez. Una sección de los ajustes ofrecía los mismos tres cualquier día, para quien fuera a buscarlos.

La tarjeta no les salía a todos en cada día de cierre. Tenías que haber abierto la app cinco veces y haber hecho en ella tres cosas de verdad, como compartir un día de cierre con alguien. Era el mismo listón que la app ya usaba antes de pedir una reseña. Si decías «más tarde», te dejaba en paz 30 días.

![Las reglas de cuándo aparece la tarjeta de propina, en julio y ahora]({img}/gate.png "Las reglas de julio, según la nota de planificación, y las de hoy, según el código.")

## Dos silencios antes de la revisión

No vi venir ninguno de los dos rechazos, en parte porque ese mismo día el silencio ya me había engañado dos veces.

La primera fue en mis propias pruebas. La tarjeta nunca aparecía. Comprobé las reglas, los días, las cuentas. Las reglas estaban bien. Mi entorno de pruebas habitual no tenía ninguna lista de productos adjunta, así que la app encontraba cero opciones de propina y escondía la tarjeta en silencio. Esconderla era a propósito. No se debe mostrar una tarjeta de propina sin nada que comprar. También significaba que «roto» y «funcionando como se diseñó» se veían igual.

La segunda fue que, cuando adjunté la lista de productos, la sección de los ajustes se quedó en «Cargando opciones de propina» en mis versiones de depuración y no pasó de ahí. La causa era una ruta de archivo en los ajustes del proyecto que subía dos carpetas cuando tenía que subir tres. Faltaba un `../`.

Así que, al anochecer del 12 de julio, había encontrado dos maneras en que la propina podía fallar sin decir palabra, y había arreglado las dos causas. No cambié el hecho de que fallara sin decir palabra.

## El primer rechazo

La versión fue a revisión y volvió. La persona que revisaba había pulsado el botón de apoyo y no había obtenido respuesta.

Cuando leí el código con eso en mente, era evidente. Si las opciones de propina no se cargaban en el entorno de la revisión, la sección de los ajustes decía «cargando» para siempre. No existía un estado para «esto no funcionó». Y si se cargaban y luego fallaba la compra, la app escribía una línea en un registro de depuración que nadie más que yo leería jamás. Una solicitud de aprobación de los padres tampoco recibía ni una palabra.

Por mis notas no puedo saber con cuál de ellas se encontró la revisión. El arreglo del 13 de julio las cubrió todas. Ahora la carga tiene un indicador giratorio. Si falla, el indicador se convierte en un botón que dice que no se pudieron cargar las opciones y te deja intentarlo de nuevo. Una compra fallida muestra un mensaje que te lo dice. Si un padre o una madre tiene que aprobarla, la app dice que está esperando. Y si la tienda devolvía un producto con el nombre vacío, o con su ID interno donde debería ir el nombre, la app muestra en su lugar un nombre propio, como «Una taza de café».

## El segundo rechazo

Esa versión también volvió, por otro motivo. Las propinas eran del tipo de compra que puedes hacer una y otra vez. Para quien revisaba, parecía que pagabas y luego nada en la app hacía uso de lo que habías comprado.

Ese era justo. En la versión del 12 de julio, una propina con éxito sustituía la tarjeta por una pequeña tarjeta de agradecimiento, y los ajustes mostraban una insignia. Pagas 0.99 dólares y la pantalla cambia un poco. No daba la sensación de que hubiera pasado algo, porque apenas había pasado nada.

Así que la compra recibió un momento propio. Cuando una propina se completa, caen 60 trozos de confeti por toda la pantalla, la cuarta parte de ellos tazas de café, pasteles y corazones. En el centro salta una tarjeta que da las gracias, con el número de propinas que has enviado hasta ahora. El teléfono da una breve vibración de éxito y VoiceOver lee el agradecimiento en voz alta. Toca en cualquier parte para cerrarla, o se cierra sola a los 4.5 segundos. Si le has pedido a tu teléfono que reduzca el movimiento, no hay confeti, solo la tarjeta.

![El momento de agradecimiento desde el 14 de julio]({img}/thanks.gif "Redibujado a partir del propio código de confeti de la app, con las mismas cantidades, tiempos y velocidades de caída.")

La tarjeta muestra la cuenta de la insignia de los ajustes, que ya decía «×3» si habías dado tres propinas. Esa cuenta se guarda en iCloud además de en el teléfono, porque la tienda no conserva un registro duradero de las propinas que se pueden volver a comprar, y de otro modo una reinstalación la borraría.

## Volver para dar las gracias

Esa misma noche añadí una cosa más que la revisión no había pedido.

Si habías dado propina, entonces, en un día de cierre, unas tres veces al año, la app volvía a mostrar el confeti con una tarjeta distinta. Dice, más o menos, que no te ha olvidado y que hoy también te ahorró un viaje en vano. Hay un botón para enviar otro café y otro para cerrarla. Nunca aparece con menos de 120 días de separación, y solo en un día en que la app acaba de ser útil. La nota del código explica el límite: las gracias repetidas demasiado a menudo se vuelven ruido.

Ese recordatorio sigue en la app. Es la única parte del trabajo de julio que sigue siendo solo de esta app.

## Cómo es ahora

En octubre la propina pasó a una pantalla de propinas que comparto entre mis apps. El agradecimiento después de una compra vive ahora ahí, así que la tarjeta de confeti de julio se retiró y solo el recordatorio conservó el confeti. Todas las propinas y compras de café antiguas se trasladaron a la nueva cuenta.

Las reglas para pedir se volvieron más estrictas. La app sigue pidiendo solo en un día en que una tienda que sigues está cerrada, y solo después de cinco aperturas y tres acciones de verdad. Además de eso, ahora espera 60 días después de pedir, 180 días después de que des una propina, y tras tres «más tarde» deja de pedir.

Debajo de ese momento cambió una cosa sobre la que debo ser honesto. En noviembre la app volvió a tener planes de pago. En un día de cierre, si estás en el plan gratuito, la tarjeta que aparece es una oferta de Plus, y solo quienes ya tienen Pro ven la petición de propina. La propina en sí sigue sin desbloquear nada. El día que elegí para pedir no se ha movido.

![DontGoMart en un día de apertura, y la vista del mes]({img}/app.png "En un día de apertura no hay nada que pedir, así que no aparece nada.")

Todos los arreglos de julio trataban de una sola costumbre. Cada vez que fallaba un paso, mi código elegía no decir nada, ya fuera escondiendo una tarjeta, esperando para siempre o escribiendo en un registro. En mi propio teléfono eso se veía ordenado. A alguien que intentaba pagarme le parecía roto.

[DontGoMart se descarga gratis]({app}). La mayoría de los días te dirá que la tienda está abierta, y no te pedirá nada.
