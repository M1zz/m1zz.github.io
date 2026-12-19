---
title: Al revisor le salió un error, y yo arreglé lo que no era
description: App Review no pudo comprar la mejora de mi app en un iPad. Primero arreglé el código. Los productos que intentaba comprar no existían en la tienda.
---
El 29 de septiembre, alguien en Apple tomó un iPad Air, abrió mi app, tocó la mejora y recibió un error. La versión fue rechazada. En mi Mac, el mismo botón abría la hoja de pago todas y cada una de las veces.

Hago [Rainbow of Desire]({app}), una app para iPhone que dibuja qué tan llenas están tus semanas en forma de arcoíris, con una lista de tareas al lado. En septiembre cambié su forma de cobrar, de una sola compra a un plan anual, un plan mensual y una opción de por vida. Esto trata de las tres semanas de App Review que vinieron después, y del rechazo en el que arreglé algo real que no era el problema.

![Las siete veces que la tienda dijo que no, del 10 de septiembre al 17 de octubre]({img}/rejections.png "Cada fila es un rechazo o una detención, con la app afectada. Solo el primero estaba dentro de la propia app.")

## Un error en el iPad de otra persona

El rechazo fue por la directriz 2.1(b): la persona que revisaba había intentado comprar Rainbow Pro en un iPad Air con iPadOS 27, y la compra falló.

Lo leí como un problema de código, porque código era lo que estaba mirando. Cuando una app pide comprar algo, el sistema tiene que decidir en qué ventana mostrar la hoja de pago. Mi código de compra le dejaba esa elección al sistema. Un iPhone tiene una ventana. Un iPad puede tener varias, y ahí la suposición puede fallar. Una hoja en el lugar equivocado parece un fallo.

Era una debilidad real, y el arreglo quedó limpio. La pantalla de pago ya sabía en qué ventana estaba, así que hice que la entregara al iniciar una compra. Para permitirlo tuve que actualizar el código de compras compartido que usan mis apps. El commit es de las 10:58 de esa mañana. La compilación 20 fue a revisión con el arreglo dentro.

## El mismo rechazo

Al día siguiente, la compilación 20 volvió con el mismo rechazo, por el mismo motivo.

En cierto modo, fue útil. El arreglo de la ventana estaba en esa compilación, así que la ventana no era. Lo que fuera que fallaba tenía que estar en un lugar donde yo no había mirado. Mi nota de ese día en el archivo de pendientes lo dice en una línea: ahora, sospechar de App Store Connect.

App Store Connect es el sitio web donde quien desarrolla le dice a la tienda qué vende una app. Cada producto tiene ahí un ID, un precio y un estado de revisión. La app le pide a la tienda los productos por su ID, y la tienda responde con lo que tenga.

Así que fui a ver qué tenía. La pantalla de pago pedía tres ID: anual, mensual y de por vida. App Store Connect no tenía ninguno. Tenía un solo producto, el antiguo desbloqueo de pago único que yo vendía desde finales de agosto, aprobado y a la espera. La pantalla de pago pedía tres cosas, no recibía nada y mostraba un error.

## Por qué mi Mac nunca lo vio

La razón por la que el botón me funcionaba era un archivo.

Xcode te deja tener en el proyecto una lista local de productos de prueba, para que puedas probar el proceso de compra sin tocar la tienda real. Cuando ejecutaba la app en mi escritorio, respondía ese archivo. Tenía los tres productos, con nombres y precios, porque yo los había escrito ahí. La pantalla de pago preguntaba, el archivo decía que sí y aparecía la hoja de pago. Todas las veces.

![Adónde iba la pregunta de la pantalla de pago]({img}/two-paths.png "En mi escritorio respondía un archivo local. En el iPad de la revisión respondió la tienda real, y no tenía ninguno de los tres.")

El iPad de la revisión no tenía ese archivo. Le preguntó a la tienda real. La tienda real jamás había oído hablar de esos ID. Yo los había inventado en un lugar y nunca los había creado en el otro.

![La pantalla de pago pidiendo sus tres productos, antes y después]({img}/paywall.gif "Las mismas tres preguntas, hechas al archivo local, a la tienda el 30 de septiembre y a la tienda después del arreglo.")

Nada de esto se veía en lo que yo ejecutaba. El código compilaba. Las compras de prueba salían bien. La única máquina que podía habérmelo dicho era la de la sala de revisión.

## Cuál era el arreglo de verdad

El 30 de septiembre hice que la pantalla de pago pidiera productos que la tienda tuviera de verdad.

Crearlos trajo su propia sorpresa. El ID anual que venía usando, terminado en `.pro.yearly`, no se podía usar. App Store Connect decía que ya lo había tomado otra suscripción. El nuevo termina en `.pro.annual`, y el comentario que tiene encima dice que no es `.yearly`, para que no vuelva a intentarlo.

Para la opción de por vida no creé nada nuevo. Reutilicé el antiguo producto de pago único. Ya estaba aprobado, así que no había nada más que revisar, y quienes lo habían comprado antes pasaron a tener Pro de por vida sin que yo tuviera que hacer nada por ellos.

También hice que la pantalla de pago fuera más difícil de romper. Si los planes no se cargan, muestra un botón para cargarlos de nuevo en lugar de un aviso naranja. Si la primera petición vuelve vacía, lo intenta una vez más un segundo y medio después. Si el plan que elegiste no está, elige uno que sí esté, así que el botón de comprar nunca es un botón muerto.

Ese día puse además esta nota encima del interruptor que activa los planes:

> Antes de enviar esta versión, los tres deben estar en App Store Connect como "Ready to Submit" (listo para enviar). Si no, la pantalla de pago vuelve con las manos vacías y un error, como en la 1.1.8.

## El precio de las suscripciones

Pasar a las suscripciones resultó traer consigo una lista de otras cosas que la tienda quería, y ninguna de ellas vivía en mi código.

El 3 de octubre, la app de iPhone fue rechazada por la 3.1.2. Una app con suscripciones de renovación automática tiene que enlazar sus condiciones de uso y su política de privacidad en la descripción de la tienda, y explicar cómo funciona la renovación. Añadí un apartado breve a la descripción en los tres idiomas que tenía entonces su página. La descripción en inglés ya estaba cerca del límite de 4000 caracteres, así que recorté unas frases para que cupiera.

El 15 de octubre, la revisión de la app de Mac se detuvo por el mismo motivo. Doce días antes había arreglado la descripción del iPhone y no la del Mac. Esta vez el apartado entró en los 23 idiomas.

Entre una cosa y la otra, el 13 de octubre, la compra dentro de la app del Mac necesitó una captura de pantalla para la revisión. Las hice de 640 por 920. El siguiente commit, un minuto y medio después, dice que fueron rechazadas, porque 640 por 920 es un tamaño de iPhone. Pasaron a ser de 2880 por 1800.

## Una palabra en una captura

El 17 de octubre, la app de iPhone fue rechazada por la 2.3.7, y este rechazo me enseñó algo sobre las palabras.

La sexta captura de la página de la tienda trataba de los precios. Decía que el corazón de la app es gratis y enumeraba los extras. Abajo, en letras grises pequeñas, decía "Yearly with a free week · Monthly · Lifetime" (anual con una semana gratis, mensual, de por vida).

![Las seis capturas de la tienda, y la que desapareció]({img}/screenshots.png "Cinco se quedaron. La sexta se hacía en 23 idiomas y 3 tamaños.")

Yo pensaba que un precio era un número. Para la tienda, "gratis", "semana gratis" y "de por vida" son todas afirmaciones sobre el precio, y el precio no tiene lugar en las capturas, donde puede quedar desactualizado. Saqué la sexta captura de la plantilla, así que ya ni siquiera se genera. Eso borró 69 imágenes, una por cada uno de los 23 idiomas en tres tamaños, y 24 más que esperaban para subirse. Ahora se habla de precios en la descripción.

## El que sí podía vigilar

Hay un rechazo anterior en el que sigo pensando, porque fue al revés.

El 10 de septiembre, la app de Mac fue rechazada por la 5.1.1(iv). En los ajustes había un botón que decía "Allow calendar access" (permitir el acceso al calendario). Al pulsarlo aparecía enseguida el aviso de permiso del propio sistema. Lo que plantea la directriz es que, si tu botón ya dice "permitir", la persona ha aceptado a medias antes de que aparezca la pregunta de verdad.

![El botón del calendario antes y después]({img}/allow.png "A la izquierda, el botón rechazado. A la derecha, lo que lo reemplazó y las palabras que ahora detienen la compilación.")

El arreglo fue poner primero la explicación y cambiar el botón a "Continue" (continuar). Si alguien ya dijo que no, volver a pulsar no hace nada, así que el botón lo lleva a la página correspondiente de Ajustes del Sistema.

Ese rechazo trataba de palabras de mi propio código, así que pude ponerle un guardián. Un pequeño script se ejecuta ahora con cada compilación de la app de Mac. Si "Allow", "Grant", "Authorize" o sus equivalentes en coreano aparecen en los textos de la app, la compilación se detiene. Hoy se sigue ejecutando.

No podía escribir un script así para el rechazo del iPad. El error no estaba en nada que la compilación pudiera leer. Estaba en el hueco entre un archivo en mi escritorio y un sitio web que no había abierto. La nota encima del interruptor es lo más parecido a un guardián que tengo ahí, y solo funciona si la leo.

[Rainbow of Desire está en el App Store]({app}). Si hoy tocas la mejora en un iPad, la hoja de pago se abre en la ventana que estás mirando. El primer arreglo nunca fue la respuesta a aquel rechazo, pero valía la pena conservarlo.
