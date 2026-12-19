---
title: Lo que significó «gratis», siete veces en ocho meses
description: No dejaba de subir y bajar el límite gratuito de mi app de teclado. Hasta finales de septiembre no vi que llevaba todo el tiempo contando lo que no era.
---
Durante dos días de abril, la versión gratuita de mi app de teclado no incluía el teclado. Podías guardar cinco cosas para escribirlas después. Para pulsarlas desde un teclado, que es la única razón para guardarlas, tenías que pagar. El teclado aparecía como un candado y un botón que llevaba a la pantalla de compra.

Hago [ClipKeyboard]({app}). Guardas lo que estás cansado de escribir, como una dirección, un saludo o un número de cuenta, y se convierte en teclas de un teclado que funciona dentro de cualquier otra app. A esas cosas guardadas las llamo fragmentos.

![El teclado de ClipKeyboard y la lista de fragmentos]({img}/app.png "Cada tecla de la izquierda es una de las tarjetas de la derecha.")

El 21 de febrero añadí una compra única, Pro, y desde ese día necesité una frase que empezara por «sin pagar, puedes». Reescribí esa frase siete veces antes de mediados de octubre.

![Las siete versiones de la regla gratuita, por fecha]({img}/seven.png "Siete filas, ocho meses.")

## Diez, luego cinco, luego sin teclado

La primera versión era una lista de topes. Quien no hubiera pagado podía tener diez fragmentos, dos combos (un combo son varios fragmentos pulsados seguidos) y las últimas veinte cosas que hubiera copiado.

La mañana del 22 de abril bajé el diez a cinco y el dos a uno. Cinco minutos después, en el siguiente commit, puse el propio teclado en el lado de pago. A quienes ya habían pagado y a quienes ya tenían fragmentos guardados los dejé pasar. Toda la gente nueva vería el candado.

Entiendo cómo llegué ahí. Una tabla que compara gratis y de pago necesita filas, y «teclado» es una fila potente. Pero la app es un teclado. Todo lo demás que hay en ella existe para poner teclas en ese teclado. Una versión gratuita sin él es un formulario que rellenas y no puedes enviar.

El 24 de abril quité el candado. Un usuario gratuito tenía los cinco primeros fragmentos en el teclado, y un aviso si había más esperando. El commit enumera lo que cambió y no dice por qué, así que no voy a inventar aquí un motivo. Duró dos días, y eso dice bastante.

## Diez otra vez, menos cuatro

El 1 de mayo los números volvieron a subir: diez fragmentos, tres combos, cincuenta elementos del portapapeles. Los temas pasaron a ser gratis, igual que los cinco primeros fragmentos con imagen, y apareció una prueba de siete días con todo. La nota que dejé en el código da el motivo: darle a la gente tiempo para averiguar si la app le valía para algo.

Luego, el 31 de mayo, hice más amable el primer arranque. Una instalación nueva empezaría con cuatro fragmentos de ejemplo ya colocados, para que la primera pantalla pudiera mostrar lo que hace la app antes de que escribieras nada.

Tardé tres meses en relacionar esas dos decisiones.

El límite contaba fragmentos. Los ejemplos eran fragmentos. Así que una persona que no había hecho nada empezaba en cuatro de diez. Lo gratuito de verdad eran seis, y cuatro de los cinco huecos de más que yo había añadido en mayo «para darle tiempo a la gente» los ocupaban mis propios ejemplos antes de que llegara nadie.

![Los diez huecos de un usuario nuevo antes y después del 28 de agosto]({img}/slots.gif "La comprobación al guardar, antes y después, ejecutada un guardado cada vez.")

En el teclado era peor. El teclado cortaba la lista empezando por el principio, y los ejemplos estaban al principio. Los que salían empujados por el final eran tus propios fragmentos.

Lo arreglé el 28 de agosto. Los ejemplos se distinguen por su identidad, no por su texto, así que convertir uno en algo tuyo no te cuesta un hueco, y borrar uno tampoco te regala otro. Cinco sitios distintos de la app contaban para el límite: la comprobación al guardar, el número en los ajustes, un recordatorio en la lista, el aviso del teclado y una oferta de descuento. Hice que los cinco contaran igual, porque una sola app no debería dar dos respuestas.

El comentario que escribí encima del nuevo código de recuento es lo más claro que tengo sobre el tema. Si los ejemplos cuentan, la app está pagando su propia publicidad del bolsillo del usuario.

## Vender el muro en trozos más pequeños

Mientras ese error seguía ahí, pasé agosto haciendo más fácil saltarse el muro pagando.

El 14 de agosto preparé una oferta a mitad de precio con dos ocasiones para verla: una en la semana posterior a la instalación y otra cuando estabas a un hueco del límite. Escribí los dos mensajes de forma distinta. Para alguien que todavía no ha usado nada, «te bloquearás después de diez» es una amenaza, no información.

Un par de horas después, pasada la medianoche, añadí una compra pequeña que daba cinco huecos más y nada más. Repasando el código antes de añadirla encontré algo que me estaba esperando. La parte de la app que gestiona las compras daba por hecho, salvo que se le dijera lo contrario, que todo lo que vendo es una prueba de que tienes Pro. En cuanto el producto pequeño entrara en la lista, pagar unos dólares por cinco huecos habría desbloqueado Pro de por vida, y no hay manera de quitárselo a alguien que ya lo tiene. Fijé a mano la regla a los productos de por vida y añadí el pequeño dieciséis minutos después.

Un mes más tarde, la compra pequeña tenía su propio problema. Solo se podía comprar una vez. El camino que yo me había descrito como «añade un poco cada vez» terminaba en quince huecos, y a una persona que acababa de pagar por cinco el precio de por vida le resultaba ahora más difícil de aceptar. Así que el 16 de septiembre la rehíce como un paquete que podías comprar tres veces, con un precio de por vida más bajo para quien hubiera comprado paquetes. Ese día también quité el descuento de la semana de instalación. Un descuento antes de que alguien haya visto lo que hace la app le dice sobre todo que el precio completo no era el precio real.

Para entonces había una escalera: diez gratis, tres paquetes, una mejora rebajada, un descuento al borde. Todos sus peldaños se medían en la misma unidad, el número de cosas que has guardado.

## Contar la otra cosa

El 30 de septiembre tiré esa unidad.

El problema de «diez son gratis» es dónde pone el muro. Se planta delante de alguien que ha guardado diez cosas. No sé si esa persona las usa. Puede que escribiera diez cosas la primera tarde y no activara nunca el teclado. Mientras tanto, alguien que guardó su dirección, su correo y un saludo, y los pulsa cada día, no se acerca nunca a él.

Así que la nueva regla cuenta pulsaciones. Hasta que hayas insertado algo cien veces, todo lo que hay en la app está abierto, sin límite en nada. La cuenta sube cada vez que un fragmento entra en un campo de texto, por el camino que sea. Nunca baja, así que borrar y volver a crear no la reinicia. Y cuando llegó la actualización, todos los que ya tenían la app empezaron desde cero.

![Tres tipos de usuario con tres versiones de la regla]({img}/people.png "Las reglas antiguas frenaban al coleccionista. La nueva le pregunta a quien la usa todos los días.")

La segunda mitad de la regla me importa más. Al llegar a cien, si no pagas, no se te quita nada de lo que hiciste. Todos los fragmentos siguen en el teclado. Los límites antiguos solo vuelven cuando intentas crear uno nuevo.

Escribí el motivo ese día en la nota de diseño. Este teclado se usa dentro de las apps de otros, en mitad de un mensaje a alguien. Si una tecla que ayer funcionaba hoy no funciona, nadie lo lee como un aviso de pago. Piensa que la app se ha roto.

![Dónde llega la pregunta, antes y después del 30 de septiembre]({img}/wall.png "La app muestra una tarjeta a las 50 y a las 80, y pregunta a las 100.")

Por el camino hay tres momentos y ninguno más: una tarjeta a las cincuenta que muestra lo que has usado, otra a las ochenta que dice qué seguirá igual después y, a las cien, un recibo de tu propio uso con los precios debajo. Un aviso que está siempre en pantalla se convierte en papel pintado, y entonces la app empieza a parecer un anuncio.

## La escalera se retira

El 16 de octubre la pantalla de compra cambió una vez más. Ahora muestra dos planes de pago, uno al lado del otro. Plus quita los límites de cuántas cosas puedes crear. Pro añade la copia en iCloud, un bloqueo biométrico para los fragmentos que prefieras ocultar y la sincronización entre dispositivos, que sigue marcada como beta.

Los paquetes de huecos salieron de esa pantalla el mismo día, un mes después de haberlos rehecho. Quien los compró conserva lo que compró, y el código lo sigue respetando. A nadie nuevo se le ofrece una escalera, porque ya no hay un muro en el que apoyarla.

Esta es la frase tal como está hoy. Sin pagar, puedes usarlo todo hasta que hayas insertado cien veces. Después conservas todos los fragmentos que tienes, y puedes crear otros nuevos hasta llegar a diez fragmentos, tres plantillas, tres combos (ahora la app los llama pilas) y cinco con imagen, y la app recuerda las últimas cincuenta cosas que has copiado.

El número de esa frase es la parte en la que menos confío. La nota de diseño llama al cien «un punto de partida, no una respuesta», y lo construí de modo que puedo moverlo sin publicar una actualización. Así que la cuenta de reescrituras quizá no se quede en siete. Si quieres ver dónde te cae a ti el cien, [ClipKeyboard está en el App Store]({app}).
