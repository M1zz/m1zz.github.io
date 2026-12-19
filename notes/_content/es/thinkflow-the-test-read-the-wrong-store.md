---
title: La prueba nunca leyó mi archivo
description: Una prueba del plan anual de mi app fallaba de vez en cuando. Culpé al simulador, luego a un ajuste de un archivo y luego a la propia app. Solo una de esas culpas estaba equivocada, y fue la primera.
---
El 1 de diciembre le di a una de las pruebas de mi app una salida. Si no conseguía que una compra quedara registrada después de tres intentos, se detenía, llamaba al problema «el entorno del simulador» y se marcaba como omitida. Ni aprobada ni fallida. Omitida.

Lo que estaba omitiendo resultó ser la señal más clara del verdadero problema. La prueba nunca había leído la tienda que yo había escrito para ella.

La app es [ThinkFlow]({app}), una app de notas para ideas que necesitan más de una sentada. Desde el 7 de noviembre tiene un plan de pago. Puedes tener cinco hilos gratis, y Pro te da todos los que quieras, más widgets y un temporizador para pensar en la pantalla de bloqueo. Pro se ofrece semanal, mensual, anual o de por vida.

Esto trata de la prueba que comprueba eso, y de las tres cosas distintas a las que culpé cuando fallaba.

## Una tienda de mentira

No puedes gastar dinero de verdad cada vez que quieres comprobar una pantalla de compra. Por eso Apple te deja escribir un pequeño archivo que describe tus productos: sus nombres, precios, periodos de suscripción y ofertas. Cuando una prueba abre ese archivo, obtiene una tienda de mentira. Comprar es instantáneo y gratis, y puedes hacer borrón y cuenta nueva entre una prueba y otra.

El archivo de ThinkFlow entró con el plan de pago el 7 de noviembre, junto con un conjunto de pruebas. La mayoría comprueba reglas que no necesitan ninguna tienda, como el límite de cinco hilos. Unas pocas usan la tienda de mentira. Una comprueba que todos los productos que vende la app estén en el archivo, y que el plan anual venga con la oferta que le da el archivo: el primer año a mitad de precio. Otra compra el plan anual y comprueba que se abre Pro.

Durante tres semanas eso era todo lo que sabía de ellas. Estaban ahí.

## El primer diagnóstico: el simulador

El 1 de diciembre la prueba de la compra anual fallaba con tanta frecuencia que me senté con ella.

El síntoma era extraño. La prueba compraba el plan anual y luego buscaba un registro de la compra, y no había ninguno. La lista de transacciones estaba vacía. El error decía que no había cuenta. Comprar algo que no deja rastro parecía un mal día de la tienda de mentira.

![Tres tarjetas: 1, 8 y 18 de diciembre, cada una con lo que se culpó y lo que se cambió]({img}/diagnoses.png "De los commits. La primera tarjeta es la única que culpó a algo de fuera del proyecto.")

Así que escribí la prueba para que se las arreglara. Intenta la compra. Si no hay registro, inténtalo de nuevo, hasta tres veces. Si sigue sin haber nada, omítela, porque sin compra no hay nada que juzgar. Y si hay un registro pero Pro no se abre, falla de todos modos, porque eso sería culpa de la app.

Es una regla que suena razonable. Separa «la máquina de pruebas me falló» de «mi app está rota», y solo informa de lo segundo. El problema es que decide cuál es cuál solo por el síntoma. Yo había decidido que una lista vacía significaba la máquina.

Tres días después hice un cambio más, y ese sí era correcto: las pruebas que usan la tienda de mentira ahora se omiten cuando se ejecutan en un iPhone de verdad. El archivo vive en el proyecto, en mi Mac, y un teléfono que ejecuta las pruebas no puede verlo.

## El segundo diagnóstico: un valor en un archivo

El 8 de diciembre apareció la verdadera razón, y llevaba ahí desde el primer día.

El archivo de la tienda de mentira tiene al final una pequeña sección de ajustes. La mayoría son cuestiones de orden. Una entrada es un identificador interno de la app, y en el archivo de ThinkFlow estaba puesta en «0».

![La línea de ajustes del archivo de StoreKit antes y después del 8 de diciembre]({img}/line.png "El único cambio de ese commit. Los productos y los precios no se movieron.")

Un valor ahí les dice a las herramientas de Apple que ese archivo es una copia vinculada a la configuración real de productos en App Store Connect, y no un archivo que escribiste tú. Así que StoreKit no usaba lo que había en el archivo. Pasaba de largo por la tienda de mentira hasta la tienda de pruebas de la propia Apple, el sandbox, y le mostraba a la prueba los productos configurados allí.

Esos productos son bastante reales, pero no son los de mi archivo.

![De dónde creía la prueba que sacaba los productos, y de dónde los sacaba en realidad]({img}/paths.png "Del commit del 8 de diciembre. Cada línea del recuadro rosa era un síntoma que yo había visto.")

El sandbox daba los precios en dólares. Su plan anual no tenía descuento de primer año, así que fallaba la comprobación de la mitad de precio. Y cuando la prueba compraba allí una suscripción, recibía «no hay cuenta». La lista vacía de transacciones de la que había culpado al simulador una semana antes era esto.

El arreglo fue dejar ese valor vacío. Entonces el archivo se lee como lo que es, un archivo local, y la prueba ve la tienda para la que se escribió. La comprobación de la mitad de precio y la prueba de la compra anual volvieron a ejecutarse como debían.

Pon las dos semanas una al lado de la otra y el primer parche se ve distinto. La regla era omitir la prueba cuando la compra de una suscripción no dejara registro. El sandbox daba exactamente eso, todas las veces. Así que la condición que había construido para reconocer una máquina caprichosa era la condición que aparecía cuando la prueba hablaba con la tienda equivocada. Durante una semana, la señal más clara del problema se informó como una prueba omitida.

## El tercer diagnóstico: la app llegó antes

Diez días después, el 18 de diciembre, la comprobación de productos volvió a fallar. No siempre. Solo a veces, y más cuando la Mac estaba ocupada.

Esta vez el archivo estaba bien. El problema era la app.

Cuando una prueba se ejecuta, no lo hace por su cuenta. Primero arranca la app, y la prueba corre dentro de ella. Y cada vez que ThinkFlow pasa al frente, le pide a Apple los productos más recientes y comprueba tus compras, por si compraste Pro en otro dispositivo o recibiste un reembolso. Para una persona, eso es lo que debe hacer. Cuando es una prueba la que abre la app, significa que la app le está pidiendo productos al sandbox real en el mismo momento en que la prueba monta su tienda de mentira.

![Dos ejecuciones de la misma prueba, una en una máquina tranquila y otra en una ocupada]({img}/race.gif "Dibujado a partir de la explicación del commit del 18 de diciembre, no medido. Lo que importa es el orden de las barras, no su longitud.")

En una máquina tranquila, la prueba solía conseguir primero su propia tienda. En una ocupada, la petición de la app podía llegar antes, se tomaba el plan anual del sandbox, y otra vez no había primer año a mitad de precio.

El arreglo fue pequeño. Si a la app la ha abierto una prueba, no va a buscar productos cuando pasa al frente. En todos los demás casos sigue haciéndolo.

## El mismo síntoma, tres veces

Mira otra vez las tarjetas y algo salta a la vista. El síntoma del 8 de diciembre y el del 18 eran el mismo: la prueba veía un plan anual sin descuento de primer año. Las dos veces la causa también era la misma. Algo que no era mi archivo le estaba respondiendo a la prueba. La primera vez fue un ajuste que la mandaba al sandbox. La segunda fue la app, que iba allí por su cuenta.

Y el síntoma del 1 de diciembre, la compra sin registro, venía también del mismo sitio. Las tres veces, la prueba fue sincera sobre lo que veía. Era yo quien seguía dando por hecho que miraba adonde yo le había señalado.

El 18 de diciembre las pruebas pasaron a formar parte de una lista corta de cosas que tienen que funcionar en cada versión. La de las compras dice: cinco hilos gratis, una propina que no desbloquea nada y un plan anual que muestra el precio de su primer año y abre Pro cuando lo compras. Cada una de esas comprobaciones se ejecuta contra la tienda de mentira. Hicieron falta tres intentos para asegurarse de que esa es la tienda que de verdad ve.

[ThinkFlow se puede descargar gratis]({app}), y los primeros cinco hilos no cuestan nada. En algún lugar del proyecto hay un pequeño archivo que se hace pasar por una tienda, y últimamente las pruebas sí lo están leyendo.
