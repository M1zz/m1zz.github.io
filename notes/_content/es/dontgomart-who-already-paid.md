---
title: ¿Quién había pagado ya?
description: Mi app cambió de precio cuatro veces en tres años. Cuando volví a ponerle planes de pago, lo difícil no fue decidir qué cobrar. Fue averiguar quién me había dado ya algo.
---
Un producto de mi app ha tenido tres trabajos. En 2023 era una taza de café a la que podías invitarme. En febrero de este año, el mismo producto, con el mismo ID, fue la compra única que lo desbloqueaba todo. Hoy se vende como Pro de por vida. Quien lo haya comprado en cualquier momento tiene ahora Pro de por vida, sin hacer nada.

Esa última parte no fue suerte. Fue una de las primeras cosas que resolví la noche del 6 de noviembre, cuando DontGoMart volvió a tener planes de pago.

Hago [DontGoMart]({app}). La mayoría de los grandes supermercados de Corea cierran en días fijos de cada mes, y la app te dice si tu tienda abre hoy. Entre febrero y noviembre pasó de estar bloqueada a ser totalmente gratis, y de ahí a tres planes. Dejaré los motivos fuera, porque mis registros dicen qué cambié y no por qué. Esto trata de la pregunta que el cambio me obligó a hacerme: ¿quién ha pagado ya?

![Por qué cobraba la app, de 2023 hasta ahora]({img}/timeline.png "Según los commits de la app. Los años anteriores a 2026 están comprimidos.")

## Cuatro precios

Primero fue el café, en junio de 2023. Podías comprarlo una vez.

El 26 de febrero de este año puse candados. Un usuario gratuito podía seguir una tienda y no tenía recordatorios, y el producto del café se convirtió en la compra que lo abría todo. Eso duró cuatro meses.

El 25 de junio abrí todos los candados. Quienes habían comprado el café recibieron una insignia de apoyo en los ajustes, y la nota de ese commit dice que la insignia, una vez dada, nunca se retira. En julio borré el antiguo código de bloqueo y añadí las propinas, que podías comprar una y otra vez y que no desbloqueaban nada.

El 31 de octubre pasé las propinas a una pantalla nueva. Una línea de ese commit importa para todo lo que vino después. Dice que la marca de apoyo sigue activada, para que a quienes den propina ahora se les pueda tratar más adelante como Pro. Entonces no había planes de pago. Era una promesa hecha por adelantado.

Luego, el 6 de noviembre, llegaron tres planes: gratis, Plus y Pro, estos dos con opciones semanal, mensual, anual y de por vida.

## Trazar la línea

El plan gratuito conserva toda la razón por la que existe la app. Los días de cierre, la respuesta de hoy, el calendario, los recordatorios, el widget del próximo día de cierre y la tarjeta que puedes compartir. También puedes añadir dos tiendas propias con tu propio patrón de días, y tres restaurantes. Plus es para quien lleva la cuenta de muchos lugares, así que quita esos límites y añade la tarjeta vertical para historias y el video. Pro es para quien quiere saberlo sin abrir la app. Añade otros tres widgets para la pantalla de inicio, widgets para la pantalla de bloqueo y la posibilidad de rellenar los días de descanso de un restaurante a partir de un enlace de mapa o una captura de pantalla.

![Lo que podía hacer la versión gratuita en febrero y en noviembre]({img}/scope.png "Los recordatorios, lo que de verdad evita un viaje en vano, pasaron de tener candado a ser gratis.")

Compáralo con febrero. Entonces los recordatorios tenían candado, y un recordatorio es lo único que puede evitar que te subas al coche. En noviembre son gratis, y los candados pasaron a cosas que solo querrías cuando la app ya forma parte de tu semana.

## ¿Quién ha pagado ya?

Con los planes en marcha, quien abriera la actualización vería un plan gratuito con límites. Para algunas personas eso sería claramente injusto. Así que, antes de bloquear nada, la app tenía que reconocer a tres tipos de personas y convertir a cada una en Pro.

El primero es cualquiera que compró el café. Es el más fácil, porque Apple guarda para siempre el recibo de una compra única, en todos los dispositivos en los que inicias sesión. No creé un producto nuevo de Pro de por vida. Convertí el café en eso. Tenerlo significa tener Pro, lo compraras en 2023 o la semana pasada.

El segundo es cualquiera que tenía la app cuando todo era gratis. Apple le dice a una app qué compilación descargaste primero. La última compilación antes de los planes de pago fue la 8, y hasta entonces los números de compilación nunca habían sido más altos. Así que, si tu primera descarga fue la compilación 8 o una inferior, eres Pro. Eso incluye a quienes llegaron mientras había candados. Estaban aquí antes de los planes, y la línea que tracé fue «antes» y «después».

El tercero es cualquiera que dio propina mientras era gratis. Las propinas no dejan un recibo duradero, así que la app llevaba desde julio su propio registro en el teléfono y en iCloud. Esa es la marca que el commit de octubre prometió conservar. Si está puesta, eres Pro.

Una propina hecha después del 6 de noviembre no cuenta. Sigue sin desbloquear nada, a propósito, y la antigua marca de apoyo ya no crece más.

![La regla de la app, aplicada a cinco personas]({img}/who.gif "El orden es el de la app. Un recibo lo resuelve. Sin él, comprueba si hay una propina antigua y después la primera compilación.")

## Cuando todavía no se sabe

En todo esto hay un hueco fácil de pasar por alto. Justo después de una actualización, antes de que abras la app, nada ha comprobado aún tus recibos. Pero tus widgets se dibujan igual. Si leyeran «no hay plan registrado» como «gratis», alguien que compró Pro de por vida se actualizaría durante la noche y despertaría con un widget bloqueado en su pantalla de inicio.

Así que la app distingue dos tipos de nada. Un plan anotado como gratis significa gratis. Que no haya ningún plan anotado significa que la app todavía no ha mirado, y los widgets de Pro siguen abiertos hasta que lo haga. La nota de ese archivo lo dice con claridad: pierde esa diferencia y quienes ya pagaron se quedan fuera.

## La mañana siguiente

Dos cosas salieron mal en las primeras horas, y las dos trataban de la misma pregunta vista desde el otro lado.

A las 00:52 tuve que cambiar un ID de producto. El que había escrito en el código para Plus de por vida se había borrado en App Store Connect, y una vez que un ID se borra ahí, no se puede volver a usar. El código pasó a un ID nuevo esa noche.

A las 05:14 me ocupé del caso contrario. Los productos de pago pasan la revisión a su propio ritmo. Si la app salía antes de que se aprobaran, o si un teléfono simplemente no podía cargarlos, un usuario gratuito llegaría al límite con su tercera tienda y no vería nada que pudiera comprar. No se le dejaría pagar. Así que ahora un teléfono que no ha cargado ni una sola vez los planes de pago no tiene ningún límite. Una vez que los ha cargado, lo recuerda, de modo que quedarse un rato sin conexión más adelante no quita los límites.

Menos de un minuto después arreglé las palabras. Las páginas web de la app, en 23 idiomas, todavía decían que todas las funciones eran gratis. Ahora dicen qué es gratis y qué no, y también que una propina no desbloquea nada.

## En qué queda todo

Cuando la escribo, la regla resulta corta. Si le diste algo a la app mientras no pedía nada, dinero o simplemente tu tiempo, lo conservas todo. Si la app todavía no puede saberlo, actúa como si fueras una de esas personas.

![DontGoMart hoy: la respuesta, que sigue siendo gratis, y la elección de tiendas]({img}/app.png "La app de hoy.")

Creo que es el sentido correcto. Una app que te dice cuándo está cerrada una tienda vive de que confíen en ella, y quien la abre después de una actualización y encuentra que sus recordatorios han desaparecido, o que su widget está bloqueado, ha aprendido que no puede fiarse.

[DontGoMart se descarga gratis]({app}). Los días de cierre y los recordatorios siguen siendo gratis, y también todo lo que ya tenías.
