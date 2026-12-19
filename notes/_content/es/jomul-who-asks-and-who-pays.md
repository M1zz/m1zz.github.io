---
title: Quien pide no es quien paga
description: Ponerle precio a una app de juguetes para niños pequeños significó diseñar para dos personas a la vez, un niño que toca y un adulto que decide. Así cambiaron en cuatro días el juguete cerrado, la petición y la tienda.
---
Casi todas las pantallas de pago están escritas para la persona que tiene el teléfono en la mano. En [Jomul Jomul]({app}), la persona que tiene el teléfono muchas veces es demasiado pequeña para leer, y desde luego demasiado pequeña para comprar nada. La persona que puede comprar está en otro lugar de la habitación.

Así que, cuando añadí una forma de pagar, el 8 de diciembre, la primera línea del mensaje del commit describía a dos personas: los niños juegan gratis y, cuando un niño pide algo, un padre o una madre compra una vez y lo abre todo. Todo lo que viene después de esa línea trata de mantener separados esos dos papeles, y de lo que ve el niño entre medias.

Este artículo sigue ese diseño durante cuatro días, desde un plan en un archivo de tareas hasta la versión que hay ahora en la app.

## El plan del 6 de diciembre

Antes de que hubiera nada de pago en la app, el archivo de tareas tenía una sección llamada «Vender (después del lanzamiento)». Tenía una línea que ya contenía casi todas las ideas. Gratis serían nuestra propia aldea y el juguete que viene de visita cada día. Habría un pase de temporada por suscripción y una compra única para quedarse con todo. Un lugar cerrado tendría el aspecto de una casa dormida, no de un candado. La pantalla de compra solo aparecería después de una comprobación para padres. En la lista estaban también restaurar compras y compartir en familia.

Dos de esas ideas sobrevivieron tal cual. La comprobación para padres sigue siendo la única puerta hacia el pago. El juguete que viene de visita sigue siendo gratis. Las demás se movieron, y la forma en que se movieron es la parte interesante.

![Cómo se movieron las reglas del 6 al 9 de diciembre]({img}/rules.png "Del archivo de tareas del 6 de diciembre y los commits del 8 y el 9. Los recuadros naranjas son lo que cambió el día 9.")

## Un regalo, y un dibujo sin palabras

El 8 de diciembre el plan se convirtió en código. Había un solo producto, un pase de por vida, y ninguna suscripción. Al final, un juguete cerrado no se convirtió en una casa dormida. Se convirtió en un regalo: el juguete sigue dibujado, para que el niño vea qué es, con un lazo alrededor.

Lo que pasa cuando un niño toca uno de esos regalos era la pieza principal del diseño. La app no puede explicarle precios a un niño de dos años, y no debería intentarlo. Así que lo primero que ve el niño es una tarjeta sin ningún texto. Está el regalo con el juguete dentro, y un gran botón de madera con el dibujo de un adulto que lleva a un niño de la mano. Una voz dice: «¿Lo abrimos con una persona mayor?». Si tocas en cualquier otro sitio, la tarjeta se cierra.

El botón lleva a una comprobación para padres. Es una multiplicación, dos números del seis al nueve, con seis respuestas para elegir. Una respuesta equivocada no da un segundo intento. Simplemente se cierra. No se trata de seguridad. Se trata de que un niño que toca botones al azar no acabe en una pantalla de pago.

![Lo que pasa después de que un niño toca un juguete cerrado]({img}/flow.gif "Redibujado a partir del código de la app para la tarjeta de pedir, la comprobación para padres y la tienda. Simplificado, no es una captura.")

Solo después de eso se abre la tienda. La tienda muestra el juguete que el niño acaba de pedir y, debajo, hasta otros cinco juguetes cerrados que haya pedido antes. El dispositivo lleva la cuenta de cada regalo que toca el niño. El adulto ve lo que compraría a través de aquello hacia lo que su hijo ya ha alargado la mano, no como una lista de funciones.

El 8 de diciembre había una regla más. Si el adulto cerraba la tienda sin comprar, al niño no se le volvía a preguntar ese día. Durante el resto del día los regalos solo traqueteaban al tocarlos.

## Por qué desapareció el traqueteo

Esa regla duró un día. El 9 de diciembre el commit la sustituyó, y el comentario que hay encima del código nuevo da el motivo: si solo hace un ruido y no pasa nada, un niño cree que está roto.

Así que ahora, cada vez que un niño toca un juguete cerrado, vuelve la tarjeta con el botón del adulto. No insiste más que la primera vez. Es el mismo dibujo y la misma voz. Pero el niño recibe una respuesta cada vez, y la respuesta es la misma: este se abre con una persona mayor.

Ese mismo commit puso un pequeño candado dorado en cada juguete cerrado y en cada casa cerrada, junto al lazo, sobre un círculo blanco para que destaque encima de cualquier dibujo. El plan del 6 de diciembre había dicho que nada de candados. Tres días después había uno en cada juguete cerrado, y el juguete en sí se sigue viendo.

## Formas de pagar

También el 9 de diciembre, el único producto pasó a ser tres. Están el pase de por vida, una suscripción anual y una mensual. La tienda muestra el pase de por vida como el botón grande, marcado como la mejor opción, con botones más pequeños para un año y un mes debajo. El comentario del código explica los precios: diez meses del plan mensual suman el pase de por vida, y el plan anual lo supera en el segundo año. Si los precios de las suscripciones aún no han llegado de la tienda de Apple, esos dos botones simplemente se ocultan.

Una suscripción nunca se anota en el dispositivo para siempre. La app guarda la fecha hasta la que dura, así que sigue funcionando sin internet, y cuando pasa esa fecha los juguetes se vuelven a cerrar. Una compra de por vida, una vez confirmada, se queda. Solo se retira si la tienda informa de un reembolso.

Ese mismo día añadí una forma de dejarle una propina al desarrollador. Solo existe dentro de la pantalla para padres, detrás de la misma multiplicación. El commit es explícito sobre lo que se dejó apagado: nada que salte por su cuenta, ninguna petición de reseña, ningún aviso, ninguna celebración. En una app para niños pequeños, un pago o un enlace que salga de la app no debería aparecer nunca en la pantalla de un niño.

## Lo que sigue siendo gratis

Decidir qué era gratis importaba tanto como decidir qué era de pago, porque el niño tiene que poder jugar de verdad antes de que haya algo que pedir.

![Lo que recibe una familia sin pagar]({img}/free.png "Del código de la tienda: la lista gratuita, la visita diaria y las familias fundadoras.")

Nuestra propia aldea es gratis, toda entera. Cada una de las once aldeas vecinas conserva un juguete que está siempre abierto. Cada día llega en un carro un juguete que el niño aún no conoce. Y quien ya jugaba antes de que existiera el pago lo conserva todo. La app busca dos cosas: señales de que ya se había jugado en el dispositivo la primera vez que se abre la versión con pagos y, a través de la tienda, qué versión de la app se descargó primero. Lo segundo sigue valiendo aunque se borre la app y se vuelva a instalar.

## Un lugar que no es para pedir

El cambio más reciente es del 18 de diciembre. Los tres juguetes con los que un niño ha jugado más tiempo salen ahora al patio de casa, así que están a mano en cuanto se abre la app. El niño no los elige, porque, según anota el comentario, los niños de dos y tres años en realidad no pueden «coleccionar» cosas. Se escogen por el tiempo de juego, un minuto como mínimo, y cuando un juguete tiene su sitio lo conserva hasta que llega otro con el que se haya jugado aún más.

![Tres juguetes en el patio de casa]({img}/mine.png "Los tiempos de juego son un ejemplo. La regla es la del código: solo juguetes abiertos, un minuto o más, tres sitios.")

Una línea de ese código es la razón de que exista este artículo. Un juguete cerrado nunca se pone en el patio, y el comentario dice por qué: no es un lugar para hacer que los niños pidan. El niño ya tiene una forma de pedir, el regalo y el botón del adulto, y funciona siempre. El patio es para los juguetes que el niño puede tomar en sus manos de verdad.

Cuatro días de cambios, y la forma que salió de ellos se dice en pocas palabras. El niño ve el juguete, oye que se abre con una persona mayor y nunca ve un precio. El adulto ve lo que el niño quería, hace una cuenta y decide. Puedes ver los dos lados en [Jomul Jomul]({app}).
