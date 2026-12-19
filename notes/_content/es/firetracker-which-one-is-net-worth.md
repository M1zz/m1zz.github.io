---
title: ¿Cuál es el patrimonio neto? Cambié las palabras tres veces
description: Dos términos, activos totales y patrimonio neto, y una app que no dejaba de confundirlos. En cuatro meses las etiquetas se invirtieron, la página de ayuda contradijo a la app y una previsión contó deuda en silencio.
---
Supongamos que tienes cosas por valor de 300 millones de wones: un piso, unos ahorros, unas pocas acciones. También debes 100 millones de wones. Pregúntale a cualquiera en un banco y te dará dos números con dos nombres. Tus activos totales (Total assets) son 300 millones de wones. Tu patrimonio neto (Net worth) son 200 millones, lo que queda una vez pagada la deuda.

Durante más de cinco semanas de este verano, mi app tuvo esos nombres al revés. Durante cuatro meses y medio también los tuvo al revés la página de ayuda de su sitio web, y durante parte de ese tiempo la app y la página se contradijeron entre sí.

Hago [Toesagak]({app}), una app para calcular cuándo puedes permitirte dejar de trabajar. El nombre es coreano, algo así como «parece que ya es hora de renunciar». Anotas lo que tienes y lo que debes, y te da una fecha. Casi todos sus números parten de uno de esos dos términos. Así fue como los confundí, más de una vez, y lo que cada error hizo con los números que la gente estaba mirando.

![El mismo hogar etiquetado de cinco maneras distintas]({img}/labels.png "Cómo llamaron la app y su página de ayuda a las mismas dos cantidades en distintos momentos. Fechas del historial de commits.")

## La primera versión estaba bien

El 4 de junio, la primera semana de la app, la pantalla de activos recibió un interruptor con dos lados, activos totales y patrimonio neto. Solo aparece si has introducido una deuda, porque sin ella los dos números son iguales. Esa parte estaba bien, y así sigue funcionando hoy el interruptor.

Los problemas empezaron en el panel, con una tarjeta pensada para responder a una pregunta más pequeña: ¿qué ha cambiado desde la última vez que miraste?

## La deuda contada como activo

A la una de la madrugada del 8 de junio reescribí esa tarjeta y dejé una regla dentro. El commit lo dice en una línea: la deuda también es un activo. Activos totales = activos + deuda. Patrimonio neto = activos − deuda. Si tu deuda sube 11 millones de wones, los activos totales suben 11 millones y el patrimonio neto baja 11 millones.

El texto de ayuda de la tarjeta explicaba por qué. La deuda forma parte de tu lista, decía, así que cuando crece, crece también la cantidad de dinero con la que trabajas.

Esto es lo que hace esa regla, aplicada al hogar del principio.

![La deuda sube 11 millones y dos reglas informan de cambios distintos]({img}/debt.gif "La regla del 8 de junio y la de hoy, ante el mismo cambio. El hogar es inventado. Las reglas están copiadas del código de la app.")

No se compró nada. No se vendió nada. Simplemente creció un préstamo, y la tarjeta del 8 de junio te decía que tus activos totales habían aumentado. Con el significado normal, los activos totales no se movieron en absoluto.

En el otro caso es peor. Pide prestados 11 millones de wones y gástalos en acciones, y las acciones ya aparecen en tu lista de cosas que tienes. La regla suma entonces el préstamo encima, así que la tarjeta dice que los activos totales subieron 22 millones. El mismo dinero se cuenta una vez como las acciones y otra como la deuda que las pagó.

En el mismo commit, el número grande de la pantalla de activos cambió su etiqueta de Total assets (activos totales) a Sum of assets (suma de activos). Así que el 8 de junio la palabra total significaba una cosa en el panel, y en la pantalla de activos se la habían quitado al número que antes nombraba.

## Diecisiete minutos con razón

Tres días después, a la 1:00 de la madrugada del 11 de junio, rehíce la tarjeta del cambio con barras que van a izquierda y derecha desde el cero. Esta vez la regla era la corriente. Los activos van a la derecha, la deuda a la izquierda, y el patrimonio neto es lo que queda entre ambos. El texto de ayuda daba incluso el ejemplo correcto: pide prestados 11 millones de wones para comprar acciones, y los activos suben 11 millones, la deuda 11 millones y el patrimonio neto, nada.

A la 1:17 hice otro commit llamado «unificar los términos». Tomó aquella tarjeta correcta y les cambió el nombre a sus filas. La barra de lo que tienes pasó a ser patrimonio neto. La barra de lo que queda después de la deuda pasó a ser activos totales. Luego llevó esos nombres por toda la app: la pestaña de evolución, la pantalla de activos, la página de desglose, el interruptor.

Los comentarios que dejé en el código dicen que estaba adoptando «los términos del usuario». El commit no dice de quién eran esos términos ni por qué ganaron. Lo que sí puedo ver es el resultado. Desde esa noche hasta el 19 de julio, la app usó los nombres cambiados en casi todos los lugares donde los mostraba. Era coherente, y estaba al revés.

![Dos sucesos pasados por tres juegos de reglas del historial de la app]({img}/rules.png "Calculado con las reglas de cambio que había en el código en cada fecha.")

La tabla de arriba es la manera más clara que he encontrado de verlo. La regla del 8 de junio se equivoca en el total. Los nombres del 11 de junio se equivocan en las dos filas, pero de una forma ordenada, lo que los hacía más difíciles de notar. Cada fila por sí sola parece razonable. Solo al lado de las demás ves que la app ha dado tres respuestas distintas a la misma pregunta.

## Una página de ayuda escrita en la peor noche

A la noche siguiente, el 12 de junio, le puse nombre a la app y publiqué una página de ayuda con unas breves preguntas frecuentes. Una de ellas era qué significan los dos términos. La respuesta se escribió cuando la app estaba más coherentemente equivocada que nunca, así que coincidía con la app: el patrimonio neto es la suma de lo que tienes, los activos totales son eso menos tu deuda.

El 19 de julio devolví los nombres a su sitio. El commit de ese día dice que los términos se estandarizaron para que los activos totales sean siempre al menos tan grandes como el patrimonio neto. Las notas de la versión 1.0.1, escritas esa misma noche, admiten que antes algunas pantallas los mostraban invertidos.

Nadie tocó las preguntas frecuentes.

![Una cronología de dónde estaban mal las palabras]({img}/timeline.png "Cada tramo rojo empieza y termina con un commit.")

Así que desde el 19 de julio la app decía una cosa y su propia página de ayuda decía la contraria. Siguió así hasta el 24 de octubre. El arreglo es una línea en un commit largo que tradujo la app y su sitio web a 24 idiomas, anotada entre las páginas de idiomas y un texto promocional acortado. La respuesta llevaba en la página desde el 12 de junio.

## El interruptor que se fue y siguió funcionando

La línea inferior de esa cronología es otro tipo de error. Este no intercambió una palabra. Cambió un número.

En septiembre reduje el panel de doce tarjetas a ocho. Una de las que quité era la composición de activos, porque la pestaña de activos muestra el mismo gráfico con las mismas palabras. Era un recorte justo. Pero esa tarjeta llevaba el interruptor de activos totales y patrimonio neto, y cuando se fue la tarjeta, se fue también el interruptor.

La previsión de fin de año del panel seguía leyendo el interruptor. Partía del número que el interruptor tuviera seleccionado, y como ya nadie podía tocarlo, se quedó en su valor inicial. El valor inicial era activos totales.

Así que desde el 11 de septiembre, si tenías un préstamo, tu patrimonio previsto para fin de año partía de todo lo que tenías, con la deuda todavía dentro. Para el hogar de este artículo, la previsión empezaba 100 millones de wones por encima. Una pequeña etiqueta al lado sí decía que se basaba en los activos totales. Simplemente ya no había forma de cambiarlo, ni razón alguna para sospechar que debías hacerlo.

Se arregló el 16 de octubre, en el mismo commit que una nueva primera pantalla. El arreglo en el código es una línea. Ahora la previsión parte siempre del patrimonio neto. El comentario que dejé al lado dice que el panel no tiene interruptor, así que la previsión tiene que partir del número con la deuda ya descontada, y que antes de esto había estado inflada exactamente por la deuda.

El mismo commit arregló otros dos nombres que se habían alejado de lo que medían. Una tarjeta llamada «desde el mes pasado» en realidad comparaba con la semana pasada. «Tasa de ahorro reciente» era la tasa que habías planeado, no la que tenías. Siempre el mismo tipo de cosa: la etiqueta decía una cosa y la cuenta hacía otra.

## Seis tarjetas en cinco días

Hay una cosa más en los commits de junio que quiero dejar por escrito, porque creo que explica el resto.

![Seis diseños para la misma tarjeta del panel]({img}/cards.png)

Entre la noche del 7 de junio y la noche del 12 de junio, la tarjeta del cambio tuvo seis diseños. Un gráfico de barras. Números a secas. Una barra apilada. Barras desde el cero. Un interruptor con un total que rueda. Barras que se deslizan una dentro de otra cuando accionas el interruptor. Cada commit trataba de cómo debía verse la tarjeta, y en el historial la definición se mueve junto con el dibujo. La regla que contaba la deuda como activo llegó con los números a secas. La barra apilada llegó con total = neto + deuda. Las barras desde el cero llegaron con la deuda en el lado negativo, y el cambio de nombres vino diecisiete minutos después.

El último de esos seis commits también arregló algo real. Se aseguró de que las barras siempre sumaran lo mismo que la lista de elementos que tienen debajo, para que puedas ver qué activo o qué préstamo produjo el cambio. Ese es el instinto correcto. Los números deberían poder comprobarse contra algo. Las palabras no se podían comprobar contra nada, salvo mi recuerdo de lo que habían significado la noche anterior.

## Lo que dice ahora

![La pantalla de activos con el interruptor de activos totales y patrimonio neto]({img}/app.png "La pantalla de activos actual, con los datos de muestra de la app.")

El interruptor de la pantalla de activos dice Total assets y luego Net worth. Los activos totales son todo lo que tienes. El patrimonio neto es eso menos tu deuda, así que nunca puede ser el mayor de los dos. La página de desglose escribe la cuenta con tus propios números, activos totales menos deuda, para que puedas comprobarla contra la lista de abajo. La previsión de fin de año parte siempre del patrimonio neto, y la página de ayuda dice lo mismo que la app.

Nada de eso es ingenioso. Son dos términos usados como los usa un banco, escritos una vez y luego dejados en paz.

Si tienes un préstamo, abre [Toesagak]({app}) y acciona ese interruptor. La diferencia entre los dos números es tu deuda, y esa es toda la comprobación. A finales de junio habrías visto exactamente la misma diferencia, con los nombres en los lados equivocados.
