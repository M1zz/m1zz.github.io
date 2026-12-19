---
title: La pregunta más difícil de mi app era «¿quién ha pagado ya?»
description: Cuando mi app de teclado pasó de pago a gratuita, prometí a los primeros compradores que lo conservarían todo. Averiguar quiénes eran me llevó seis meses, tres rechazos y cuatro fragmentos de ejemplo.
---
Apple le da a cada app un recibo que dice cuándo la descargó la persona por primera vez. En los dispositivos de prueba que usa App Review, esa fecha es el 1 de agosto de 2013. Hasta el 19 de octubre, mi app leía la fecha, veía que era muy anterior al día en que la app pasó a ser gratuita y trataba al revisor como a uno de sus clientes de pago más antiguos.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez: tu dirección, tu número de cuenta, una respuesta que envías a todas horas. Hasta febrero de 2026 era una app de pago. Después pasó a ser gratuita, con una mejora de pago. En ese momento hice una promesa. Quienes ya estaban aquí lo conservarían todo. Este artículo trata de cuántas veces se equivocó la app en la mitad que sonaba fácil, que era averiguar quiénes eran esas personas.

## La promesa

La versión gratuita se publicó a las 00:14 del 21 de febrero, hora de Corea. El 22 de abril, antes de empezar a limitar lo que podía hacer la versión gratuita, escribí lo que el commit llama la red de seguridad.

La app tenía dos maneras de reconocer a alguien de antes. Si Pro había estado activo alguna vez, escribía una marca que decía «pagó antes», y esa marca se quedaba para siempre. Si había al menos un fragmento guardado la primera vez que arrancaba la versión nueva, escribía otra marca que decía «usuario existente». Las dos vivían en el teléfono, y cualquiera de ellas quitaba todos los límites.

Las dos reglas suenan razonables. Todos los problemas del resto de este artículo vienen de una de ellas.

## Pagar dos veces

La primera grieta apareció en mayo. Quien había comprado la app de pago y luego la reinstalaba, o cambiaba de teléfono, empezaba con una app vacía. No había fragmentos ni marcas, así que la app veía a una persona nueva y le pedía que comprara Pro.

El 29 de mayo añadí una comprobación que no dependía del teléfono. El recibo está vinculado al Apple ID y registra la fecha de la primera descarga, así que cualquiera con una fecha anterior al cambio había comprado la app de pago. También hay un campo con la versión que se descargó primero, que habría sido más limpio. En iOS contiene un número de compilación, no la versión que ve la gente, así que no podía fiarme de él.

Puse la línea en la medianoche del 22 de febrero, un día después del cambio, y el comentario del código dice por qué. Dejar fuera a un comprador de verdad era peor que dejar entrar a unas cuantas personas que la descargaron el primer día gratuito.

El día anterior, App Review había rechazado una compilación por un motivo relacionado. El botón para restaurar una compra anterior solo existía en la pantalla de compra, así que quien ya había pagado tenía que meterse en un discurso de venta para recuperar lo que era suyo. Puse el botón también en los ajustes.

## Dos cambios con cuatro días de diferencia

En agosto reorganicé todo lo que hace la app al arrancar. Eso es una historia aparte. Aquí importa un detalle. Ahora los pasos se ejecutan en un orden fijo, primero los datos y después la comprobación de lo que has pagado.

Con eso, el 16 de agosto, «plantar los fragmentos de ejemplo» quedó antes que «contar tus fragmentos».

Durante un par de semanas de agosto, las instalaciones nuevas no recibían ningún ejemplo. Los había quitado para que la primera pantalla pudiera ser una lista vacía con una guía. El 20 de agosto los devolví, cuatro, para que el tutorial tuviera cosas reales que señalar en vez de pedirle a la gente que creara antes las suyas.

Ninguno de los dos cambios se acercó al código de pagos. Juntos hicieron esto.

![El primer arranque de una instalación nueva, antes y después del 20 de agosto]({img}/launch-order.gif "Los mismos dos pasos en distinto orden. La comprobación solo pregunta si hay fragmentos. No sabe quién los hizo.")

Una instalación recién hecha arrancaba, plantaba cuatro ejemplos y luego preguntaba si esta persona tenía fragmentos. Encontraba cuatro, así que la marcaba como usuario existente y lo abría todo para siempre, en un teléfono que llevaba menos de un segundo con la app.

## La comprobación

Lo encontré el 17 de septiembre, mientras repasaba todos los caminos por los que la app decide que alguien ha pagado. Había tres respuestas equivocadas.

- Las instalaciones nuevas llevaban desde agosto marcadas como usuarios existentes, por culpa de los ejemplos.
- Los reembolsos no quitaban nada. La marca «pagó antes» se escribía siempre que Pro estaba activo, así que quien compraba Pro y luego recuperaba su dinero se lo quedaba.
- Una oferta a mitad de precio iba en la dirección contraria. Vendía un producto aparte, y la app solo buscaba el de precio completo, así que quien pagaba la mitad podía no recibir Pro.

La segunda y la tercera tenían arreglos sencillos. Ahora cuentan todos los productos que deben desbloquear Pro. La marca «pagó antes» solo se escribe a quien tiene un recibo que dice que descargó la app antes del cambio, y las marcas que ya están en los teléfonos se cotejan una vez con el recibo.

La primera pedía más cuidado. La gente con la marca equivocada no había hecho nada. Había instalado una app y se la había encontrado abierta del todo. Si yo simplemente quitaba la marca, el siguiente arranque ocultaría del teclado algunos de sus fragmentos, y eso se ve exactamente igual que si la app los borrara. Así que a todos los que tenían un recibo con una descarga posterior al cambio se les quitó la marca y recibieron en su lugar una prueba de siete días, salvo que ya hubieran tenido una. Recibieron dos avisos, uno enseguida y otro el último día de la prueba, diciendo que el plan gratuito empieza mañana. Nada de lo que habían guardado se borró.

## Una marca que solo vivía en un teléfono

Nueve días después alguien escribió. Había reinstalado la app, Pro había desaparecido y el botón de restaurar no hacía nada.

El commit que escribí al día siguiente explica quién era. No había comprado nada. Era una de las personas que los ejemplos habían dejado entrar. Su Pro había sido una marca en el teléfono, la reinstalación la borró y la nueva regla de recuento no volvió a escribirla. Restaurar le preguntó a Apple, que no tenía ninguna compra que devolver. Desde su lado, algo que tenía había desaparecido y el botón para recuperarlo estaba roto.

Eso me enseñó lo que estaba mal en todo el diseño. Cualquier cosa que la app dedujera en el teléfono podía desaparecer, y restaurar nunca podría devolverla, porque restaurar solo sabe lo que sabe Apple. Una promesa de conservar algo de por vida no puede apoyarse en algo que borra una reinstalación.

Así que desde el 27 de septiembre el Pro de por vida sale de un solo sitio, la fecha del recibo de Apple. La app dejó de escribir por completo la marca «usuario existente». También dejé de contar una señal que había quedado de la antigua versión de pago. La fecha ya cubre a todos los que tuvieron esa versión. Y ahora restaurar dice una de tres cosas: restaurado, nada que restaurar o no se ha podido conectar con el App Store. Antes podía no decir nada.

En octubre alguien que había comprado la app antes del cambio escribió que, al restaurar, le decía que no había nada que restaurar. Justo después de reinstalar, puede que el teléfono todavía no tenga un recibo, así que la app no tenía nada que leer y lo comunicaba como «sin compras». Desde el 15 de octubre, restaurar le pide al App Store un recibo nuevo. Si aun así no puede leerlo, dice que ha fallado, en lugar de decirle a alguien que pagó que nunca lo hizo.

## El revisor que siempre había pagado

Los dos últimos problemas vinieron de App Review, y los dos llegaron con la misma versión.

El 16 de octubre la pantalla de compra empezó a vender dos planes, Plus y Pro, uno al lado del otro. Al día siguiente rechazaron la compilación 33. El revisor había abierto los ajustes, había encontrado una línea que decía que Pro ya estaba activo y no podía llegar a la pantalla donde te suscribes.

La causa era una línea de abril. Para que quienes probaban la beta pudieran probarlo todo, la app abría todas las funciones a cualquier copia instalada desde el entorno de pruebas de Apple. App Review instala desde el mismo entorno. Según esa regla, todos los dispositivos de revisión desde abril habían visto la app completamente desbloqueada. Limité el desbloqueo automático a las compilaciones que instalo desde mi propio Mac. Las compilaciones 34 y 35 salieron ese mismo día.

La 35 también fue rechazada, por la misma pantalla, y esta vez el motivo era el recibo. Los recibos de prueba llevan como fecha de primera descarga el 1 de agosto de 2013. Mi nueva y cuidadosa regla decía que cualquiera que hubiera descargado la app antes del 22 de febrero de 2026 había comprado la versión de pago, y el revisor la cumplía por doce años y medio.

![Una línea de tiempo de 2013 a 2027 con la fecha límite y tres recibos]({img}/receipts.png "El recibo de prueba cae en el lado correcto de la regla por el motivo equivocado.")

El 19 de octubre la regla recibió una condición más. El recibo tiene que venir del App Store de verdad. Un recibo de prueba todavía puede comprar cosas, como haría alguien que prueba la app, pero no puede heredar nada. Los teléfonos que ya se habían marcado con la regla antigua se comprueban de nuevo. Si no lo hubiera hecho, a un dispositivo al que una vez se le dijo que sí no se le volvería a preguntar nunca.

## Cinco personas, seis reglas

Mientras escribía esto tomé la regla de cada una de esas fechas, la escribí en un pequeño script y la ejecuté con las mismas cinco personas.

![Cinco tipos de usuario con las reglas de acceso de seis fechas]({img}/five-people.png "El verde significa que se quitaron todos los límites. La prueba del 17 de septiembre fue solo para instalaciones abiertas por error.")

La columna que no dejo de mirar es la del 20 de agosto. Todos están en verde: la persona que pagó en 2025, la que recibió un reembolso, la que instaló ayer y la que tiene como trabajo comprobar que la app se puede comprar. Una app que dice que sí a todo el mundo no parece rota desde dentro. Nadie escribe porque esté abierto algo que no pagó.

![Rechazos, mensajes y cambios de mayo a octubre]({img}/timeline.png "Fechas de los commits. Los dos mensajes llegaron después de que un arreglo quitara algo.")

Cuando la gente sí escribió, fue después de que un arreglo le hubiera quitado algo, y las dos veces tenía parte de razón. A una de ellas mi propia app le había dicho que tenía Pro. La otra había pagado.

## Cómo está ahora

La regla cabe ahora en una frase. Tienes Pro de por vida si el propio recibo del App Store dice que descargaste ClipKeyboard por primera vez antes del 22 de febrero de 2026. Todo lo demás viene de una compra que Apple conoce, así que restaurar da la misma respuesta en cualquier teléfono, todas las veces.

Hay una excepción, y está escrita en el código. Un teléfono que todavía lleve la antigua marca «usuario existente» y que no haya conseguido leer nunca un recibo, por ejemplo porque el primer arranque después de actualizar fue sin conexión, conserva la marca hasta que llegue uno. Es para que una persona que de verdad estaba desde el principio no se quede fuera por una mala cobertura. Nada escribe ya esa marca, así que solo puede ser cada vez más rara.

Si compraste ClipKeyboard cuando costaba dinero, no tienes que hacer nada. Si eres nuevo, los ejemplos siguen ahí el primer día, y hoy en día son solo ejemplos. [ClipKeyboard está en el App Store]({app}).
