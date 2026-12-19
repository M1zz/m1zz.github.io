---
title: El muro de pago que construí, plegué y volví a construir
description: En octubre construí un nivel de pago para una app que la gente ya había pagado. Seis días después lo apagué con una línea. Cuando volvió en noviembre, casi todo el trabajo fue proteger a quienes la habían comprado.
---
Imagina que pagaste por una app en octubre. Una semana después llega una actualización, abres una calculadora que ya habías usado y te muestra un candado y un precio.

Eso estuvo a punto de pasar con mi app. El código estaba escrito, fusionado y puesto en la rama principal durante unas veintidós horas. Luego lo apagué con una sola línea, y el motivo que da el commit es breve: ahora mismo esta es una app de pago, así que abre todas las funciones Pro.

Hago [Toesagak]({app}), una app para calcular cuándo puedes permitirte dejar de trabajar. El nombre es coreano, algo así como «parece que ya es hora de renunciar». Anotas lo que tienes y lo que debes, y te da una fecha. Esta es la historia de su muro de pago, que construí, plegué esa misma semana y volví a construir un mes después. La segunda vez, la mayor parte del código no trataba de vender nada. Trataba de reconocer quién había pagado ya.

## Tres funciones en una tarde

El 13 de octubre, en una rama aparte, dividí la app en gratis y de pago. El commit fija un principio al comienzo de un archivo nuevo: todo lo que necesitas para responder a la única pregunta de la app, cuándo puedo dejarlo, sigue siendo gratis. Registrar tus activos, el panel, la pestaña Journey, la calculadora del ciclo de vida, las copias de seguridad y el bloqueo de la app nunca llevan candado. No hay límite en cuántos activos puedes añadir, porque si no puedes introducirlos todos, la respuesta es falsa.

La parte de pago se llamaba Toesagak Pro, una compra única. Cubría cuatro calculadoras, cálculos guardados sin límite, un libro de operaciones y añadir inversiones a partir de una captura de pantalla. En los cincuenta minutos siguientes, otros dos commits le sumaron cuatro cosas más: una vista previa del día en que renuncias, un informe cada tres meses, un widget para la pantalla de inicio y la sincronización con iCloud.

Había una regla para quienes ya tenían la app. Cualquiera cuya primera descarga fuera la compilación 5 o una anterior lo conservaría todo, porque había usado esas funciones antes de que existiera ningún candado. La app lo comprueba leyendo el recibo del App Store, que registra la compilación que descargaste primero.

## Mientras tanto, en la rama principal

Mientras esa rama esperaba, la rama principal seguía publicando. El 16 de octubre recibió una nueva primera pantalla, un recordatorio mensual y un widget propio, para la versión 1.2.0. Ese widget no estaba detrás de nada. Venía con la app.

![Dos ramas, cada una con su propio widget, fusionadas el 19 de octubre]({img}/branches.png "Horas de los commits según el historial. La rama naranja es la que tiene el muro de pago.")

El 19 de octubre a la 1:06 de la madrugada fusioné las dos. El commit de la fusión empieza con «las dos ramas arreglaron los mismos lugares por separado» y luego enumera lo que conservó de cada una. Ahora había dos widgets, uno gratis y otro vendido como parte de Pro. El gratuito ya había salido con la 1.2.0. Así que la fusión conservó el widget de la rama principal, descartó el otro y, por ese motivo, quitó «widget de la pantalla de inicio» de la lista de funciones Pro.

También movió la línea de quién lo conserva todo. Según el commit de la fusión, las compilaciones 6 y 7 habían salido con el widget, la importación desde capturas y las calculadoras incluidas. Así que cualquiera que hubiera descargado primero la compilación 7 o una anterior los conservaría. El límite pasó de 5 a 7.

Ahí es donde se hace visible el error, si aplicas la regla a personas concretas.

![Cinco personas pasadas por tres versiones de la regla]({img}/who.png "Cada columna es la comprobación que había en el código en esa fecha, aplicada a las mismas cinco personas inventadas.")

Mira la segunda fila. Alguien que compró la app en la compilación 8 pagó el precio del App Store, como todos los anteriores. Con la regla fusionada queda más allá del límite, así que las calculadoras por las que pagó mostrarían un candado. Lo mismo vale para cualquiera que comprara después. Mover el número de 5 a 7 protegió a los compradores de dos compilaciones más y no hizo nada por el siguiente.

La regla de octubre tenía un segundo agujero, en la tercera fila. Necesitaba leer el recibo, y si no podía, decía que no. Actualizar en un avión significaba quedarte fuera hasta recuperar la señal.

## Una línea

A las 11:15 de esa noche añadí un solo ajuste, muro de pago activado, y lo puse en falso. El mensaje del commit es la línea que cité al principio. Con el ajuste apagado, nada lleva candado, el muro de pago nunca aparece y la sección Pro desaparece de los ajustes.

El comentario que dejé junto al interruptor dice qué hacer cuando vuelva a encenderse: la primera compilación con muro de pago debe ser más nueva que el límite, para que quienes compraron antes conserven lo que compraron. Nueve minutos después se preparó, con el interruptor apagado, la compilación de la 1.2.0 que se envió a la tienda. El historial no muestra ninguna compilación entre la fusión y el plegado, así que, hasta donde puedo saber, la versión con candados nunca salió de mi máquina.

Plegarlo tuvo un costo, y la siguiente función lo dejó ver. El 29 de octubre construí los regalos, para que pudieras comprarle Pro a otra persona. Sus filas en los ajustes solo aparecen cuando el muro de pago está encendido. El commit explica por qué: con el muro apagado, todo el mundo tiene ya Pro, así que un regalo no tiene nada que desbloquear. Se quedó ahí escondido, terminado y sin nada que hacer.

![Qué funciones estaban abiertas, con candado, en Plus o en Pro en tres momentos]({img}/tiers.gif "Listas de funciones según el código de cada momento. El núcleo gratuito, registrar lo que tienes y ver tu fecha, no aparece porque nunca cambió.")

## Cuando volvió

El 7 de noviembre el muro de pago volvió con otra forma. La app pasó a ser de descarga gratuita, con un plan gratis, Plus y Pro, los dos últimos a la venta como suscripción o de por vida. El commit no dice por qué cambió el modelo. Lo que sí dice, en su título, es la condición que yo le había puesto: quienes pagaron por la app reciben Pro de por vida.

Esa condición resultó ser la mayor parte del trabajo. «Pagó por la app» es fácil de decir e incómodo de comprobar. La nueva regla sigue un orden.

![El orden en que la app decide que ya pagaste]({img}/flow.png "Según el código actual. Cada sí termina en Pro de por vida.")

Primero, ¿hay una marca en el llavero? El llavero es el lugar del teléfono donde las apps guardan las contraseñas y, a diferencia de los datos normales de una app, sobrevive a borrarla y reinstalarla. Si la marca está ahí, eres Pro y no se comprueba nada más.

Segundo, ¿puede la app leer el recibo? Si puede, y la primera compilación que descargaste fue la 12 o una inferior, pagaste. La compilación 12 fue la última que se vendió como descarga de pago. Un comentario encima de ese número advierte que la versión gratuita debe ser una compilación posterior, y que debe salir el mismo día en que el precio baje a cero.

Tercero, si el recibo no se puede leer, lo que casi siempre significa que no tienes conexión, la app hace otra pregunta. Cuando esta versión se abrió por primera vez en tu teléfono, ¿había ya activos o registros en ella? Quien acaba de descargar una app gratuita la tiene vacía. Quien lleva meses usándola, no. La respuesta se anota en esa primera apertura y no cambia nunca, así que añadir activos después no cuenta.

Cuando cualquiera de ellas dice que sí, la marca entra en el llavero, de modo que la pregunta se responde una sola vez.

Pasa a las mismas cinco personas por ahí y todos los que compraron salen con todo abierto, incluidos quien actualizaba en un avión y quien borró la app y la volvió a instalar.

## El widget volvió a Pro

Hay algo en los niveles de noviembre que se parece al error de octubre. El widget, que la fusión quitó de la lista Pro porque ya se había regalado, está otra vez en Pro.

La diferencia es a quién afecta. Todos los que tenían ese widget sin pagar aparte lo recibieron en una versión por la que pagaron, y todos ellos tienen ahora Pro de por vida según la regla de arriba. Quienes se encuentran con el candado son descargas nuevas y gratuitas que nunca tuvieron el widget. Nadie pierde algo que tenía.

El mismo commit añadió una protección más, dirigida al otro lado del mostrador. Si en un dispositivo la app no ha logrado cargar ni una sola vez los productos Plus y Pro del App Store, ahí no bloquea nada. Eso cubre una compilación que llegue a la gente antes de que existan los productos, para que nadie quede detenido por una compra que no podía hacer. Una vez que un dispositivo ha visto los productos, los candados funcionan con normalidad, incluso sin conexión.

El regalo que llevaba escondido desde el 29 de octubre salió por fin. Ya había algo que pudiera abrir.

## Lo que cuesta ahora

Registrar lo que tienes, cada activo y cada deuda, y ver la fecha en que podrías dejarlo es gratis en [Toesagak]({app}), igual que el 13 de octubre. Las calculadoras y el libro de operaciones están en Plus. La vista previa del día en que renuncias, el informe trimestral, la sincronización con iCloud, la importación de inversiones y el widget están en Pro. Si pagaste por la app antes de que fuera gratis, no tienes que hacer nada. Ábrela, y la app averigua por sí sola que ya lo hiciste.
