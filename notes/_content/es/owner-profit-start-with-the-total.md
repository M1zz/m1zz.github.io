---
title: Empieza por el número que ya conoces
description: Mi app para dueños de negocios pedía los costos uno por uno, así que le decía a un restaurante en apuros que era rico. Pedir primero un total aproximado arregló la respuesta.
---
Imagina un restaurante pequeño que vende ₩26 millones de comida al mes. La primera versión de mi app miraba eso y le decía al dueño que su sueldo de este mes era de ₩26 millones.

No era un error en las cuentas. El sueldo es las ventas menos los costos, y todavía no se había escrito ningún costo. Así que la app no le restaba nada a veintiséis millones y mostraba el resultado en sus letras más grandes.

La app es [Shop Check]({app}), y existe para decir justo lo contrario. Las ventas no son ganancia. Un negocio puede estar lleno todo el día y dejarle a su dueño menos que el salario mínimo, y la app está ahí para mostrar esa cifra, por mes y por hora. No es para llevar la contabilidad. La idea es abrirla más o menos una vez al mes y ver si las cosas van bien.

Hizo falta un día para lograr que la primera respuesta no fuera un disparate. Lo que cambió fue el orden de las preguntas.

## Cada casilla vacía contaba como cero

En la primera versión, del 5 de diciembre, los costos venían en una lista de seis: ingredientes, personal, el local, comisiones, impuestos y todo lo demás. Abrías cada uno y escribías lo que pagabas. La app los sumaba, restaba la suma de tus ventas y llamaba sueldo a lo que quedaba.

Eso es correcto cuando los seis están llenos. Hasta entonces está mal, y siempre en la misma dirección. Un costo que aún no has escrito se trata como un costo que no tienes. Cuanto más vacío el formulario, más rico pareces.

Este es el negocio de ejemplo que uso para las capturas de pantalla de la app. A la izquierda está la regla de la primera versión. A la derecha, la regla que la app tiene ahora, con los mismos seis costos en el mismo orden.

![Dos versiones de la app mientras se escriben seis costos uno por uno]({img}/fill.gif "Las dos reglas, copiadas del código de la app y ejecutadas sobre el mismo negocio inventado. La parte gris de la barra izquierda es dinero que la primera versión nunca mencionó.")

A la izquierda, el sueldo empieza en ₩26 millones y cae con cada línea. Después de los ingredientes es 16.2. Con tres de los seis, sigue en ₩9 millones, lo que sería un mes muy bueno. Tendrías que llegar a la última línea para que el número significara algo, y nada en la pantalla te lo decía.

Mira también dónde termina. Con todas las casillas llenas, el lado izquierdo dice ₩2.9 millones. El derecho dice ₩2 millones. Los últimos ₩900,000 son dinero que sale cada mes y no pertenece a ninguna línea que el dueño sepa nombrar. La primera versión no tenía cómo mostrarlo, porque solo sabía lo que le habían dicho.

## La gente conoce el total antes que las partes

Pregúntale a alguien cuánto gastó en sus últimas vacaciones y probablemente te dará una respuesta. Será redonda, y será más o menos correcta. Pídele que la divida en comida, taxis y entradas, y va a necesitar un rato.

Con un negocio pasa algo parecido. La cifra de ventas está en la terminal de tarjetas. Lo que salió de la cuenta en un mes es algo que un dueño al menos puede estimar. Cuánto de eso fueron verduras es una pregunta mucho más difícil, y mi lista empezaba por las difíciles.

Así que el 6 de diciembre la app recibió una sección nueva cerca de la parte superior de su primera pantalla, llamada "Start with the totals" (empieza por los totales). Tiene dos casillas, ventas del mes y costos del mes, y debajo una línea que dice que los números aproximados están bien.

Escribe 26 millones y 24 millones, y tu sueldo es de ₩2 millones. Esa es la respuesta después de dos números. Es tan aproximada como lo sea tu estimación, pero está en la zona correcta, y la primera versión necesitaba casi todas las líneas para acercarse.

Después de eso, llenar los detalles cumple otra función. Tu sueldo no se mueve cuando anotas los ingredientes. Lo que se mueve es la división entre los costos que conoces y los que no. Al principio, los ₩24 millones enteros son desconocidos. Anota ingredientes, personal y local, y quedan 7 millones. Anota todo lo que se te ocurra, y al negocio de ejemplo todavía le quedan ₩900,000 sin nombre.

Ese número tiene un color propio. La app lo pone en naranja y dice que el gasto que no puedes explicar es por donde se escapa el dinero.

## La regla ya estaba ahí dentro

Lo curioso es el poco código que hizo falta. La primera versión ya sabía cómo conservar una estimación.

Si escribías una cifra para los ingredientes y más tarde la dividías en carne, verduras y salsas, la app conservaba tu primera cifra. Sumaba las partes, las comparaba con la estimación y mostraba la diferencia como sin clasificar. Es la misma idea, funcionando desde el primer día, en cada casilla de la lista.

Solo que no podía ocurrir con los costos en conjunto. Una estimación se guardaba en el momento en que dividías una casilla, y yo había lanzado los costos ya divididos en seis. Nunca hubo arriba una casilla vacía donde escribir una estimación.

![En la primera versión, los ingredientes podían conservar una estimación y el total de costos no]({img}/one-level-down.png "La regla de la primera versión, con un nivel de diferencia. El lugar más útil para una estimación era el único donde no cabía.")

La app incluso pedía una corazonada en otra parte. En los ajustes básicos había una casilla para lo que crees que te llevas a casa, para poder compararlo después con el resultado. Quería tu estimación sobre lo único que iba a calcular por ti, y no tenía dónde poner tu estimación sobre lo que sí necesitaba.

El cambio fueron unas veinte líneas en la parte que hace la aritmética. Si una casilla no tiene nada dentro, el número que escribes es el importe. Si ya tiene partes, el número que escribes se conserva como tu estimación del conjunto, y las partes se miden contra ella.

## Cuando la estimación está mal

Un total aproximado plantea una pregunta obvia. ¿Y si es demasiado bajo?

Supón que el dueño del negocio de ejemplo estima ₩20 millones en vez de 24. La app empieza mostrando ₩6 millones de sueldo, lo cual es demasiado amable. A medida que entran los costos, nada cambia durante un rato, porque todavía caben dentro de la estimación. Entonces entran las comisiones, las líneas suman ₩21.25 millones, y la estimación ya no es posible.

![Sueldo mensual después de cada costo, para la primera versión y para dos estimaciones distintas]({img}/wrong-guess.png "Los mismos seis costos, de tres maneras. En cuanto las líneas suman más que la estimación, la app se queda con las líneas.")

A partir de ahí la app les cree a las líneas. Te dice que las partidas de dentro suman más que el total que escribiste, cuenta la cifra mayor, y tu sueldo baja en consecuencia. Una estimación baja termina en los mismos ₩2.9 millones en los que terminaba la primera versión. Así que estimar por lo bajo no puede dejarte peor que no estimar. Solo significa que empiezas en ₩6 millones en vez de 26. Si estimas demasiado alto, el sobrante se queda en el montón de lo desconocido, en naranja, donde puedes cuestionarlo.

Y si no conoces en absoluto alguno de los seis, hay un botón para eso. Llena la línea con un promedio aproximado para tu tipo de negocio y la marca con un signo de interrogación, para que no se haga pasar por algo que escribiste tú.

## No todo se conoce por mes

La app llegó al App Store el 9 de diciembre con los totales en su primera pantalla. Dos días después arreglé otra vez el mismo error, en un lugar más pequeño.

Todas las casillas pedían un importe por mes. Pero nadie paga un horno por mes, y el seguro muchas veces llega como una sola factura al año. Las ventas del día son lo que ves cuando cierras por la noche. En todos esos casos el dueño conocía un número, y la app le pedía otro distinto.

Ahora cada línea te deja elegir cómo lo conoces: por día, por mes, por año o en un solo pago. La app hace la conversión.

![Cuatro importes en las unidades que conoce un dueño, convertidos a importes mensuales]({img}/units.png "Importes inventados en wones coreanos, pasados por la conversión de la app. Los días salen de cuántos días a la semana dices que trabajas, aquí seis.")

También contempla un descuido frecuente. Si escribiste las ventas de un día en la casilla mensual y luego te das cuenta, cambias la unidad a "per day" (por día) y el número se queda tal como lo escribiste. Solo cambia su significado. Le dijiste a la app algo cierto, así que no debería hacértelo decir dos veces.

## Dos números

![La pantalla de resultados con los totales, y la pantalla de costos con lo conocido y lo desconocido]({img}/app.png "El negocio de ejemplo en la app. Con 286 horas al mes, ₩2 millones equivalen a ₩6,993 la hora, por debajo del salario mínimo de Corea, que es de ₩10,320.")

Un formulario que empieza por los detalles es fácil de construir, porque ese es el orden en que corre la aritmética. Primero van las partes, luego la suma. La persona que tiene el teléfono en la mano lo tiene al revés. Tiene la suma, más o menos, y le vendría bien algo de ayuda con las partes.

[Shop Check es gratis]({app}), sin cuenta, y tus cifras se quedan en tu dispositivo. Calcula en wones coreanos y usa el salario mínimo de Corea. La versión que está en la tienda está en coreano mientras escribo esto, y la versión en inglés de estas imágenes está terminada y sale con la próxima actualización. Si tienes un negocio, podrías contestar sus dos primeras preguntas antes de que hierva el agua, y la que viene después es la interesante: ¿adónde fue a parar el resto?
