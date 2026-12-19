---
title: Todos los revisores ya tenían Pro
description: Convertí un metrónomo de pago en una app gratuita con Pro y prometí a los compradores anteriores que lo conservarían todo. La regla que cumplía esa promesa también le daba Pro a cada persona de App Review.
---
El 7 de julio apareció una línea nueva en la página web de la app. Era la última semana para comprarla con un pago único. Después pasaría a ser gratuita con una mejora a Pro, y todos los que la habían comprado conservarían todas las funciones para siempre.

En la mañana del 10 de julio, la primera versión que intentaba cumplir esa promesa ya había vuelto de App Review. La persona que revisaba no encontraba nada que comprar.

Yo hago [Not My Tempo]({app}), un metrónomo que manejas con la voz, para que tus manos puedan quedarse en el instrumento. Hasta principios de julio era una app de pago. Esto trata de la semana en que dejó de serlo, y de la única línea de lógica que decidía quién había pagado ya.

## Quién había pagado ya

El 9 de julio la app se dividió en dos. El metrónomo en sí, el control por voz y todas las funciones de accesibilidad siguieron siendo gratis. Tres herramientas de práctica pasaron detrás de Pro: el modo de práctica, el editor de acentos con sus ajustes predefinidos y el afinador cromático. Pro podía ser una suscripción anual o una compra única.

Quedaba la promesa. Quienes habían pagado por la app entera no podían despertarse y encontrar una parte bloqueada. Tampoco habían comprado Pro, porque Pro no existía. Apple no tiene una lista de "personas que compraron la versión de pago" que se pueda consultar. Lo que sí tiene es un registro de la primera copia de la app que descargó cada persona. En el iPhone, ese registro lleva el número de compilación de esa primera descarga.

Las versiones de pago habían sido las compilaciones 1 y 2. La versión gratuita con Pro sería la 3. Así que la regla que escribí esa mañana era corta: si la primera compilación que descargaste es inferior a 3, compraste la app de pago, y Pro es tuyo. La respuesta se guardaba en el teléfono en cuanto volvía un sí, para no tener que preguntar nunca más.

Es una buena regla para el App Store. Era una mala regla en todos los demás sitios.

## La respuesta de la tienda de pruebas

Apple tiene dos tiendas. La real le vende la app a la gente. La otra es un sandbox, un entorno de pruebas donde las compras usan dinero ficticio y no se cobra nada. Las versiones de TestFlight funcionan contra el sandbox. App Review también.

En el sandbox, el registro de tu primera descarga no contiene un número de compilación real. Dice "1.0". La regla toma la parte anterior al punto, obtiene 1, ve que 1 es menor que 3 y decide que compraste la app cuando costaba dinero.

Cada persona que probaba, y cada persona que revisaba, era un cliente fiel de la primera hora. Pro se les desbloqueaba en el momento en que abrían la app. La pantalla de compra aparece cuando tocas algo bloqueado, y no había nada bloqueado.

![Lo que vio App Review antes y después del 10 de julio]({img}/review.gif "Abrir el afinador es un ejemplo. Con cualquiera de las tres herramientas Pro pasaba lo mismo.")

El rechazo citaba la directriz 2.1(b): la persona que revisaba no pudo localizar las compras dentro de la app. Estaban en la app. Simplemente no estaban a la venta para alguien que ya las tenía.

## Una advertencia que ya había escrito

Lo extraño es que el propio comentario de la regla, de la mañana del 9 de julio, lo decía. Señalaba que TestFlight y el sandbox informan de la primera versión como "1.0", así que ahí quienes prueban parecerían compradores anteriores, y que los valores de producción eran reales.

El comentario lo trataba como una nota sobre quienes prueban. App Review también prueba.

Esa tarde las cosas se enredaron más, porque la misma regla causó otro problema en las versiones que ejecutaba desde Xcode. En ellas no hay ningún recibo del App Store. Pedir el registro de la primera descarga hace entonces que el sistema muestre una hoja de inicio de sesión de la cuenta de Apple, justo encima de la pantalla de compra que yo intentaba probar.

El arreglo de las 16:46 fue saltarse la regla por completo en las versiones hechas para desarrollo. Eso hizo desaparecer la hoja de inicio de sesión y permitió probar la pantalla de compra. El comentario de ese arreglo menciona tanto la hoja como el "1.0", y dice que, de otro modo, todos los que prueban parecerían compradores anteriores. Pero el salto solo cubría las versiones de desarrollo.

![Dos preguntas que el arreglo del 9 de julio trató como una]({img}/two-axes.png "Si una versión se hizo para desarrollo o para lanzamiento es una pregunta. Con qué tienda habla es otra.")

No alcanzaba. "¿Es esta una versión de desarrollo?" y "¿es esta la tienda real?" son preguntas distintas. App Review instala una versión de lanzamiento. Una versión de lanzamiento no se salta nada. Solo que resulta que está hablando con el sandbox, que responde "1.0".

A las 22:52 de esa misma noche, las versiones de desarrollo empezaron a desbloquear Pro de entrada, porque uso las herramientas Pro a diario y la pantalla de compra no debería estorbar. Una opción de arranque vuelve a poner la barrera real cuando quiero probar una compra. Eso hizo que mi propia copia se pareciera todavía menos a la de la revisión.

## Hacer la pregunta correcta

El arreglo de la mañana del 10 de julio es una línea. Antes de que se ejecute la regla, la app comprueba de qué entorno vino el registro de la primera descarga. Solo cuenta el App Store real. En cualquier otro sitio la regla no se aplica, y ves la misma pantalla de compra que alguien que la descargó ayer.

El número de compilación pasó de 3 a 4, y volvió a revisión.

![Quién recibía Pro gratis con la regla en tres momentos]({img}/verdicts.png "Pasé cada versión de la regla a unas líneas de Python y le di las mismas cinco personas. El naranja significa que el resultado era erróneo para esa persona.")

Escribir la regla como una tabla, tal como se lee arriba, es lo que debería haber hecho el 9 de julio. Cada columna es una versión de la regla. Cada fila es un tipo de persona que abre la app. La persona para la que existía toda la función, la que compró la versión de pago, recibe Pro en todas las columnas. Nunca corrió peligro. Todo lo que salió mal ocurrió en las filas de personas que ni siquiera existen en la tienda real.

## Precios que llegaban de uno en uno

En esos mismos dos días hubo una versión más pequeña del mismo error, en la parte de la pantalla de compra que muestra los precios.

Cuando la pantalla se abría, le pedía a Apple los dos productos, el plan anual y la compra única. Esa mañana, la petición podía volver vacía sin contar como un error. La pantalla se quedaba en "Cargando precios…" sin nada que le dijera que parara. El cambio de las 16:46 trata una respuesta vacía como un fallo: dice que los precios no están disponibles en este momento, ofrece intentarlo de nuevo y vuelve a preguntar cuando la pantalla se abre sin nada que mostrar.

Una hora después encontré el caso intermedio. Los productos nuevos no aparecen en todas partes a la vez. Uno puede estar listo y el otro no. La app solo volvía a preguntar mientras no tuviera nada. Si tenía un producto, se quedaba con ese y no preguntaba más, así que la segunda opción seguía oculta hasta que se cerraba la app y se volvía a abrir. A las 17:52 empezó a preguntar de nuevo siempre que tuviera menos de dos.

![Lo que mostraba la pantalla de compra a medida que llegaban los productos]({img}/products.png "Según el código de compras del 9 de julio, antes y después de los dos cambios.")

Los dos tienen la misma forma que el problema de la revisión. El código daba por hecho que la respuesta que recibía era la respuesta completa.

## Dónde vive ahora

Dos semanas después, el código de compras pasó a una estructura nueva, y la regla fue con él sin cambios: solo producción, primera compilación inferior a 3, la respuesta guardada en cuanto es un sí. El comentario que tiene encima explica ahora el rechazo de la revisión en unas líneas, así que la próxima vez que la toque leeré por qué está ahí la comprobación de la tienda antes de caer en la tentación de quitarla para ordenar.

La promesa de la página web era que quienes pagaron lo conservan todo. En lo que respecta a la regla, así es. Si algún comprador anterior encontró de todos modos Pro bloqueado alguna vez, es algo que los commits no registran.

[Not My Tempo]({app}) está en el App Store. El metrónomo y el control por voz son gratis.
