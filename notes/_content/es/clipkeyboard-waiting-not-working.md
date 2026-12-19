---
title: Mi app no era lenta. Estaba esperando.
description: Cuatro versiones seguidas de mi app de teclado no llegaron al App Store. El fallo que detuvo la última casi no usó tiempo de procesador, y ese único número cambió lo que yo estaba buscando.
---
El informe del fallo tenía dos líneas sobre el tiempo. En el tramo anterior a que iOS diera por perdida mi app, el procesador del teléfono hizo 22,46 segundos de trabajo. La parte de mi app fue de 0,135 segundos.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez, como una dirección o un número de cuenta. Las guardas en la app y se convierten en teclas. Este artículo trata de un mes de agosto en el que la app no se le abría a un revisor del App Store, de lo que hice antes de saber por qué y de cómo un solo número de un informe resultó importar más que todo lo que había supuesto.

## Cuatro versiones que no salieron

La versión 4.4.3 era la última que tenía la gente. Después, la 4.4.4, la 4.4.5, la 4.4.6 y la 4.4.7 se compilaron, se numeraron y se documentaron, y ninguna llegó al App Store. El commit de las notas de la 4.4.6 lo dice claramente. Quien actualizara saltaría directamente de la 4.4.3 a lo que viniera después.

La 4.4.7 al menos tenía un motivo registrado. App Review la detuvo porque fallaba al arrancar. La abrí en el simulador, el iPhone suplente que funciona en un Mac, y se abrió bien. Todas las veces.

No es tan raro como suena. Mucho de lo que hace una app al arrancar solo ocurre en un teléfono de verdad. La mía tenía una lista de esas cosas justo al principio: preparar iCloud, registrar el trabajo en segundo plano, suscribirse a los informes de rendimiento del propio teléfono, leer el almacén de claves y valores de iCloud. El simulador se salta muchas a propósito. Así que el código del centro del arranque era un código que yo nunca ejecutaba mientras construía la app.

## Recordar en lugar de impedir

El 16 de agosto no sabía cuál de ellas era. Así que escribí algo que no necesitaba saberlo.

El commit resume la idea en una línea. Hay fallos que no se pueden capturar, así que, en vez de intentar pararlos, recuérdalos. El arranque se convirtió en una serie de pasos con nombre, y antes de cada uno la app anota dónde está y lo guarda en disco enseguida. Si la app muere, la próxima vez el nombre sigue ahí.

A partir de eso, el siguiente arranque puede actuar. Si el anterior no terminó, la app se abre en un modo seguro que se salta los pasos opcionales. Si el mismo paso opcional detiene dos veces un arranque, se desactiva hasta la próxima versión. Los pasos que protegen tus datos y tus compras no se desactivan nunca, porque saltárselos hace más daño que un fallo. El nombre del paso que falló también se me envía una vez, que era la única manera de enterarme de un fallo que nunca ocurre en mi propia mesa.

También moví después de la primera pantalla todo lo que la primera pantalla no necesita. iOS le da a una app un tiempo limitado para mostrar algo y, si tarda demasiado, el sistema la cierra y lo archiva como un fallo. Así que, cuanto menos ocurra antes de la primera pantalla, mejor.

Todo eso era sensato. Nada de eso era un diagnóstico. Era una red, colgada porque no podía ver dónde estaba la caída.

## Veintidós segundos de nada

Al día siguiente había un informe de fallo de un teléfono real con la 4.4.6. El 18 de agosto lo cotejé con la compilación archivada y convertí las direcciones en bruto en nombres de funciones de mi propio código. El commit dice que se redujo a una línea.

Pero el número que cambió la búsqueda vino antes.

![Tiempo de CPU de todo el teléfono comparado con el de mi app durante el bloqueo]({img}/cpu.png "Las dos cifras del informe del fallo. La barra de mi app está ahí. Solo que es muy corta.")

Si una app es lenta porque hace demasiado, su propio tiempo de procesador es alto. Está ocupada y se le acaba el tiempo. El de la mía era casi cero. El teléfono estaba ocupado con otra cosa, y mi app estaba ahí sentada.

Así que había estado buscando la clase de cosa equivocada. Código de arranque lento, un archivo pesado, demasiado trabajo antes de la primera pantalla. Lo que tenía que encontrar era una línea que se paraba y esperaba a algo que no contestaba.

Esto es lo que mostró el informe descifrado.

![La cadena de llamadas desde dibujar la primera pantalla hasta la espera]({img}/stack.png "Del informe, de arriba abajo. Cada casilla llamó a la de debajo.")

Mientras dibujaba la primera pantalla, la app tocó por primera vez su servicio de copias de seguridad. Crear ese servicio significaba pedir el contenedor de iCloud de la app. En el código parece que creas un valor corriente. Por debajo, envía un mensaje a un proceso aparte del sistema que se encarga de iCloud y espera una respuesta. Cuando ese proceso no contesta, el código que preguntó simplemente se queda quieto. No hay error que capturar. Solo espera.

Estaba casi en el peor lugar posible. En el hilo que dibuja la pantalla, así que no podía aparecer nada. Dentro de una preparación que solo se ejecuta una vez, así que cualquier otra cosa que necesitara el servicio de copias hacía cola detrás. Y en un código que el simulador se salta por completo.

La línea tenía una buena razón para estar ahí. En junio descubrí que la copia automática solo empezaba si en algún momento habías abierto la pantalla de copias. A quien no la abría nunca, nunca se le hacía copia. Así que hice que la app arrancara el servicio al iniciar. La idea era correcta. Hacerlo mientras se dibujaba la primera pantalla era lo equivocado.

## Hacerlo imposible, no solo incorrecto

El arreglo del 18 de agosto no fue una regla como «no crees el contenedor en el hilo principal». Reglas así se olvidan. Fue un único lugar en el código que crea contenedores, y a nada más se le permite hacerlo.

Ese lugar está hecho para que el trabajo ocurra siempre lejos de la pantalla. Cualquier código puede pedirle un contenedor, incluido el que dibuja la pantalla. El código que pide se aparta y espera sin bloquear, y la pantalla sigue dibujándose. El propio servicio de copias ya no toca iCloud al arrancar. Lo hace la primera vez que de verdad copia algo.

![El primer arranque antes y después del cambio]({img}/watchdog.gif "Un dibujo de los dos órdenes, no una grabación. Antes, la pantalla espera a iCloud. Después, nadie espera a iCloud.")

Seis sitios de la app habían estado creando contenedores por su cuenta. Los seis pasan ahora por ese único lugar. Uno de ellos era el motor de sincronización, que también arranca cada vez que vuelves a la app, así que podría haber causado el mismo bloqueo fuera del arranque. Un pequeño script rechaza ahora cualquier commit que cree un contenedor en otro sitio.

El commit termina con un aviso para mí. Este camino se salta en el simulador, así que 731 pruebas superadas no demuestran nada sobre él. No publiques sin abrir la app en frío en un iPhone de verdad.

## La red tenía un agujero

Mientras leía el informe encontré algo peor sobre la red de dos días antes.

![Pasos del arranque con y sin marca para la primera pantalla]({img}/markers.png "Los nombres son los nombres reales de los pasos en el código.")

La protección anotaba un nombre antes de cada paso. Entre el último paso anterior a la primera pantalla y el primero posterior no había ningún nombre. Ahí es exactamente donde ocurrió este fallo.

Si el fallo de la 4.4.6 hubiera ocurrido con la protección puesta, el siguiente arranque habría encontrado «tips» como último nombre escrito, el paso que prepara los pequeños consejos que muestra la app. Le habría echado la culpa a tips. Después de dos así, habría desactivado tips para el resto de la versión. La causa real habría seguido congelando la app, y mi propio informe habría señalado a la única parte inocente.

Así que el hueco recibió un nombre, first-frame (primera pantalla), y es uno de los pasos que nunca se pueden desactivar. No fue lo último en lo que se equivocó la protección. Más tarde contó como arranque atascado el de la app despertándose en segundo plano, sin ninguna pantalla. Eso está en otro artículo.

## 386 líneas

Esa misma tarde escribí las notas de la siguiente versión, la 4.4.8.

En el proyecto había una costumbre. Una versión que no salía quedaba absorbida por la siguiente, así que sus notas llevaban todo lo de las anteriores. Es razonable cuando se salta una versión. Se habían saltado cuatro.

![Número de líneas de las notas de versión, de la 4.4.3 a la 4.4.8]({img}/notes.png "Contadas en los archivos tal como estaban el 18 de agosto.")

El primer borrador de la 4.4.8 tenía 386 líneas. Tres minutos después de hacer el commit lo recorté a 84, y conservé solo lo que había cambiado en esta versión: la app que se congelaba al abrirse, la recuperación tras un arranque fallido y un arreglo de la sincronización.

El commit del recorte es honesto sobre el coste. Si solo salen estas notas, todo lo hecho en esas cuatro versiones llega sin que nadie lo haya presentado nunca: el teclado en la primera pantalla, los fragmentos con imagen, leer texto de una foto, la extensión para compartir, copiar desde el Centro de control, los ajustes ordenados. La gente lo recibiría todo sin que nadie le dijera que estaba ahí.

También dice lo que no se recortó. Las comprobaciones antes de publicar siguieron igual de largas, porque esta compilación sería la primera en sacar todo ese código del edificio. Había que registrar dos productos nuevos en la tienda, y la estructura de datos de iCloud tenía que publicarse antes que la app. Unas notas más cortas no significaban una lista más corta de cosas que podían salir mal.

## Lo que miro primero ahora

El documento que guardo sobre este fallo termina con tres pasos para la próxima vez.

- Mira primero el tiempo de procesador de la propia app. Cerca de cero significa que estaba esperando. Cerca del total, que estaba trabajando de verdad. Son dos búsquedas distintas.
- Coteja el informe con la compilación archivada y descífralo antes de suponer. Esta vez bastó con ese paso.
- Lee la cadena de llamadas descifrada de abajo arriba. La última línea es la que llamó a las demás.

El primero es el paso que más me habría ahorrado. La red del 16 de agosto no fue un desperdicio. Todavía me envía el nombre del último paso cuando un arranque no termina. Pero la construí porque no podía ver, y el informe me lo habría enseñado si hubiera leído antes el número de arriba.

[ClipKeyboard está en el App Store]({app}). Si alguna vez se te queda parada al abrirse, al menos recibiré el nombre del paso en el que se detuvo.
