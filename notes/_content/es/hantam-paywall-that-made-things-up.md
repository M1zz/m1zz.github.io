---
title: La pantalla de pago decía 4,8 estrellas. Nada lo había medido.
description: Durante siete meses, la pantalla de pago de mi app mostró una valoración, un número de usuarios y un descuento escritos a mano. Al quitarlos apareció un producto que la tienda no podía vender.
---
Cinco estrellas amarillas, luego "4.8" y luego "10K+ creators" (más de 10 000 creadores). Esa línea estaba en la parte de arriba de la pantalla de pago de mi app, y parece de esas cosas que una app lee de algún sitio. No era así. Era una línea de texto en el código, igual que un título. Nunca se consultó ninguna valoración ni se contó a ningún creador.

Entró el 3 de marzo, junto con una insignia verde sobre el plan anual que decía "Save 64%" (ahorra un 64%) y una línea bajo los planes que prometía 7 días de prueba gratis. La insignia también estaba escrita a mano. Y la prueba, igual. El 18 de octubre quité las tres cosas.

Hago [Hantam]({app}), una app para iPhone que convierte una foto en un patrón para cuentas termoadhesivas o punto de cruz. En marzo todavía se llamaba PixelMe y era un editor de pixel art. En octubre le cambié el nombre y la rehíce alrededor de los patrones, y como parte de eso reescribí la pantalla de pago desde cero. Esto trata de lo que encontré en la antigua y del lío que había detrás, que solo salió a la luz cuando la pantalla empezó a decir la verdad.

## Lo que había en la pantalla

![La pantalla de pago antigua y la nueva, redibujadas a partir del código]({img}/paywall.gif "Simplificadas y redibujadas a partir del código, no son capturas. La pantalla antigua también tenía planes semanal y de por vida.")

En la pantalla antigua había tres cosas que eran texto fijo.

La primera era la valoración y el número de usuarios. Nada en la app podía conocer ninguno de los dos. El comentario que Xcode generó para el texto "10K+ creators", cuando pasó al archivo de traducciones, lo describía como "una descripción del número de creadores que han usado la app". El 9 de octubre, mientras rellenaba huecos en la traducción al coreano, los dos textos recibieron su versión en coreano. Nueve días después ya no estaban en la pantalla.

La segunda era la prueba. Si elegías el plan anual o el mensual, la pantalla decía que incluía 7 días de prueba gratis, y el botón decía Start Free 7-Day Trial (empieza la prueba gratis de 7 días). Lo decía tanto si ese producto tenía de verdad una prueba gratis configurada en el App Store como si no, y tanto si todavía tenías derecho a una como si no. Apple solo da una oferta de introducción a quien no la ha tenido antes. La pantalla antigua nunca lo preguntaba.

La tercera era la insignia, y es la que más me enseñó.

## De dónde salió el 64%

"Save 64%" compara el precio anual con doce meses del precio mensual. Eso solo tiene sentido si se calcula a partir de los dos precios que hay en la pantalla. El mío no. Se escribió a mano el 3 de marzo.

La app obtiene los precios reales del App Store cuando puede. Cuando no logra cargar los productos, muestra en su lugar unos precios escritos en el código. Esos precios de respaldo cambiaron mucho en primavera. Repasé el historial y los puse uno al lado del otro.

![Los precios de respaldo del código en cinco momentos]({img}/prices.png "Tomados del código en cada commit. La última fila coincide con lo que cobraba de verdad la tienda.")

El 1 de marzo, el plan mensual costaba 4.900 wones y el anual 29.900. Un día después eran 6.600 y 49.000. El 3 de marzo volvieron a cambiar, a 6.900 y 29.900, con un plan semanal de 2.500 y uno de por vida de 89.000. Es el mismo commit que añadió la valoración y la insignia.

Así que calculé la insignia con cada conjunto de precios.

![El ahorro anual con cada conjunto de precios, junto al 64% que anunciaba la insignia]({img}/save.png "Cada barra es uno menos el precio anual dividido entre doce meses del mensual, redondeado.")

Con los números del 3 de marzo, el 64% es correcto. Con cualquier otro conjunto, incluidos los precios que la tienda cobraba de verdad, no lo es. El plan anual de la tienda ahorraba un 44%. La insignia acertaba con lo que una tarde se supuso que costarían las cosas, y siguió diciendo 64% mientras todo a su alrededor se movía.

Las tres cosas siguen el mismo patrón. Cada una era cierta, o pretendía serlo, en el momento en que se escribió. Ninguna estaba conectada con aquello que describía.

## La pantalla nueva pregunta primero

La reescritura del 18 de octubre empieza con unas cuantas reglas escritas como comentarios al principio del archivo. Una dice que la línea de la prueba solo aparece cuando el App Store tiene de verdad una prueba y cumples los requisitos. Otra dice, con esas mismas palabras, que cifras como las valoraciones y el número de usuarios no se inventan. Una tercera explica por qué ahora el pago único va primero: las manualidades son un pasatiempo que se retoma de vez en cuando, así que pagar una sola vez encaja mejor.

No hay valoración ni número de usuarios. No hay de dónde leerlos, así que no están.

La insignia de ahorro se calcula con los dos productos que devolvió la tienda, el mensual y el anual. Si alguno no se cargó, no hay insignia. Si el ahorro redondeado es menor del cinco por ciento, tampoco.

La línea de la prueba solo aparece si el producto de la tienda tiene una prueba gratis asociada y la tienda dice que tienes derecho a ella. Cuando aparece, indica los días que dice la tienda, no siete porque lo dijera yo. Si no, el botón dice simplemente Continue (continuar), y la letra pequeña explica cuánto se te cobrará y cuándo.

Ese mismo día entraron dos cambios más discretos. Al tocar algo bloqueado, como un tablero más grande o más colores, ahora se abre la pantalla de pago. Antes, algunos de esos toques abrían los ajustes y otros no hacían nada. Y la pantalla de inicio ganó un camino de vuelta a los ajustes, donde está Restore Purchases (restaurar compras). Hasta entonces no había ninguno.

## El producto que no podía ser una suscripción

Ahora que la pantalla le preguntaba a la tienda qué vendía en realidad, la respuesta de la tienda resultó extraña. Esa misma noche, a las 23:22, entró otro commit.

Los planes mensual y anual, com.pixelme.pro.monthly y com.pixelme.pro.yearly, se habían creado en App Store Connect como compras únicas, no como suscripciones. El tipo de un producto no se puede cambiar una vez creado. La única salida eran productos nuevos. Así que un grupo de suscripciones llamado Hantam Pro recibió dos ID nuevos, com.hantam.pro.monthly y com.hantam.pro.yearly, y son los que la pantalla vende ahora.

Los ID antiguos no podían desaparecer sin más. Quien los hubiera comprado tenía que seguir siendo Pro. Por eso la app ahora tiene dos listas. Una es lo que vende. La otra es lo que respeta.

![Los ID de producto que se venden desde el 18 de octubre y los que solo se respetan]({img}/ids.png "El pago único conservó su ID antiguo, porque siempre debió ser una compra única.")

El comentario encima de esa lista decía antes que los ID de producto eran un contrato con la tienda y con los recibos existentes, así que no había que cambiarlos. Ahora dice: un ID que se ha vendido nunca se borra.

El mismo commit hizo que la pantalla decidiera qué plan es cuál, y si mostrar una prueba, a partir del ID del producto y no de lo que la tienda hubiera cargado en ese momento. Así la pantalla sigue siendo correcta aunque los productos no lleguen.

## Tres sitios haciendo la misma pregunta

A la mañana siguiente, a las 00:41, ordené lo que había detrás de la pantalla. Si tenías Pro o no se calculaba en tres sitios. Uno era el código de suscripciones. Los otros dos leían una copia de la respuesta guardada en los ajustes de la app, con el nombre de una compra única más antigua. Esas copias podían no coincidir con la respuesta real, así que las quité, y ahora hay un solo sitio que decide.

La misma limpieza borró dos pantallas de pago antiguas que seguían en la app y el código de un límite de "3 conversiones gratis al día" que ya no usaba nada. También quitó el plan semanal de los caminos que aún podían venderlo. El semanal había dejado de venderse el 18 de octubre, pero quien lo tenía conserva Pro.

## Igualar a la tienda

La última pieza eran los precios de respaldo. Después de la reescritura eran 4.900 al mes y 59.000 el pago único. La tienda cobraba 6.600 y 77.000. El 21 de octubre cambié el código a los precios reales de la tienda: 6.600 al mes, 44.000 al año y 77.000 el pago único. En ese momento, descargar la app también costaba 6.600.

Esos números solo aparecen cuando no se puede llegar a la tienda. Pero cuando aparecen, son los que de verdad pagarías.

## Lo que hay ahora

En noviembre la app volvió a cambiar de forma, a una descarga gratis con planes de pago, y esa es otra historia. Las reglas de octubre vinieron con ella. Los precios de la pantalla de pago son los de la tienda. Una prueba o un precio de introducción solo se menciona si la tienda lo tiene para ese producto y cumples los requisitos. No hay ninguna valoración.

Si quieres verla, [Hantam se descarga gratis]({app}), y los patrones pequeños ni siquiera necesitan la pantalla de pago. Haz uno a partir de una foto: el número de cuentas que aparece abajo es el real, calculado a partir de tu imagen.
