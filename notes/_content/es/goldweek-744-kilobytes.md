---
title: La pantalla de Ajustes necesitaba 744 KB de pila
description: Una pestaña de mi app de vacaciones se cerraba cada vez que la tocabas. Mi primer arreglo fue muy seguro y estaba equivocado. El segundo llegó después de medir adónde se iba la memoria.
---
Un iPhone le da a la parte principal de una app un megabyte de espacio de trabajo, que se llama pila (stack). Es donde un trozo de código deja las cosas que tiene entre manos mientras trabaja. El 4 de noviembre compilé una versión de mi app cuya pantalla de Ajustes pedía 744 kilobytes de ese megabyte de una sola vez, antes de haber dibujado una sola fila.

Tocar la pestaña de Ajustes cerraba la app. Todas las veces.

Hago [Goldweek]({app}), una app para iPhone que lleva la cuenta de tus días libres y busca dónde uno de ellos alarga más un festivo. Ajustes es donde le dices tu país, cuántos días tienes y qué días trabajas. Si esa pestaña no se abre, no hay mucho que puedas hacer con la app.

![Veintinueve pasos que apilan copias del formulario de ajustes en una pila de un megabyte, y luego los mismos pasos con el formulario envuelto]({img}/pile.gif "Una ilustración de lo que mostró la medición. Los números son reales, los bloques ordenaditos son cosa mía.")

## En mi mesa se abría bien

La versión 2.4.2 se compiló a las ocho de la mañana del 4 de noviembre. Añadía dos cosas a Ajustes: días libres que se van acumulando un poco con cada nómina y un año de vacaciones que puede empezar cualquier día del mes.

En el simulador, Ajustes se abría. El simulador es una copia de un iPhone que funciona en un Mac. Es un programa de Mac, y no limitaba el hilo principal al megabyte de un teléfono. Una pantalla que necesita tres cuartos de megabyte se abre ahí sin protestar.

Los informes de fallos que volvían de teléfonos reales decían todos lo mismo. Venían de ocho modelos distintos, todos de esa única compilación, y el fallo se daba en iOS 27.1. Todos los informes se detenían en el mismo punto, dentro del código que construye la pantalla de Ajustes.

## Una primera respuesta muy segura

Los informes señalaban la instrucción exacta en la que moría la app. Era una pieza de la maquinaria propia de Swift, la parte que monta la descripción de un tipo la primera vez que hace falta.

Eso encajaba con una historia que yo ya me creía a medias. La pantalla de Ajustes era un solo formulario, y el formulario tenía 1.165 líneas. En SwiftUI, el tipo de una pantalla se construye con todo lo que lleva dentro, así que un formulario con cien filas tiene un tipo parecido a una frase con cien subordinadas. El mío llevaba todo el otoño alargándose. Parecía evidente que el entorno de ejecución se había atragantado al montarlo.

Así que a las 19:39 de esa tarde hice commit del remedio para eso. Corté el formulario en nueve grupos de secciones, cada uno construido por separado, para que ningún tipo fuera enorme. Moví más de mil líneas y no cambié ninguna. Escribí un comentario encima del código nuevo para explicar que un solo formulario grande hace el tipo demasiado grande. Escribí la línea para las notas de la versión.

En iOS 27.1 seguía muriendo, en el mismo sitio.

Había leído dónde se caía la app y lo había tomado por el motivo de la caída. Son cosas distintas. Si te quedas sin espacio, te quedas sin él en lo que sea que estuvieras haciendo con lo último que quedaba.

## Un simulador tan estrecho como un teléfono

Lo que todavía no había hecho era ver el fallo con mis propios ojos. La diferencia entre mi mesa y un teléfono resultó ser la pila. Puse el hilo principal del simulador en un megabyte, como en un teléfono real, abrí Ajustes, y la app murió en mi mesa por primera vez.

Eso vale más que cualquier teoría. Un fallo que puedes provocar cuando quieras es un fallo que puedes medir.

Un depurador puede detener un programa y listar todos los pasos que tiene a medias. Cada uno de esos pasos se llama marco (frame), y cada marco tiene un tamaño, que es cuánta pila está usando. Fui bajando por la lista mirando los tamaños. Uno de ellos era de 744 KB.

![Un marco que usa 744 KB de una pila de 1 MB antes del arreglo, y Ajustes abriéndose en 512 KB después]({img}/stack.png "La segunda barra es una prueba, no una medida de uso: recorté la pila a la mitad y se siguió abriendo.")

El marco pertenecía al código que monta la pantalla de Ajustes. Dejaba 280 KB para todo lo demás que la app tenía a medias en ese momento, y no bastaba.

## Veinte kilobytes, unas cuantas decenas de veces

El formulario en sí no ocupaba 744 KB. Como valor, es decir, lo que el código va pasando de mano en mano para describir esa pantalla, ocupaba unos 20 KB. Es mucho para un valor así, pero no se acerca ni de lejos al límite.

El problema era lo que venía después. En SwiftUI le añades comportamiento a una pantalla poniendo líneas debajo. Una dice que se muestre esta hoja cuando un interruptor esté activado. Otra, que se muestre esta alerta, y otra, que se guarde el perfil cuando cambie un campo. Cada una de esas líneas toma la pantalla tal como va y devuelve una nueva con el comportamiento añadido encima.

Ajustes tenía 29. Once eran hojas, seis eran alertas y ocho vigilaban cambios. Y en cada paso, la descripción de 20 KB se volvía a dejar en la pila, una copia nueva para que la recogiera la línea siguiente.

Para este artículo repasé las versiones anteriores y las conté.

![El número de pasos añadidos al formulario de ajustes en cuatro versiones: 23, 24, 25 y 29]({img}/chain.png "Cada bloque es una hoja, una alerta o un gestor de cambios añadido al formulario.")

En la 2.4.2 no pasó nada espectacular. El formulario creció unas cien líneas y el montón ganó cuatro pisos, que es como había ido cada versión. No sé lo cerca que estuvieron las anteriores, porque solo medí la última. Pero no había un único cambio malo que encontrar. Había ido caminando hacia el borde paso a paso, y cada paso era una función que alguien podía usar.

Eso explica también por qué no sirvió de nada cortar el formulario en nueve trozos. Había cambiado la forma de construir la descripción, y una vez construida seguía ocupando 20 KB. Los 29 pasos la seguían copiando.

## Un envoltorio

El arreglo es una sola palabra de código alrededor del formulario.

Swift tiene una caja sencilla en la que puedes meter cualquier pantalla. Desde fuera, la caja tiene siempre el mismo tamaño pequeño, porque no contiene la pantalla, solo una nota que dice dónde está guardada. Mete el formulario en la caja antes de las 29 líneas, y cada línea copia esa nota. El formulario sigue ocupando 20 KB. Solo que se queda quieto en un sitio.

Con eso, Ajustes se abrió en iOS 27.1 con una pila de un megabyte. Recorté la pila a 512 KB para ver cuánto margen había, y se abrió otra vez.

El mismo commit deshizo mi primer arreglo. No había hecho daño, pero había movido mil líneas por un motivo que resultó ser falso, y no quería que la próxima persona que leyera ese archivo se creyera el comentario. La próxima persona soy yo. Eran las 21:35, menos de dos horas después de la respuesta equivocada.

## Publicar solo el arreglo

Dieciséis minutos después hice una nueva compilación. Entonces hice algo que normalmente llamaría inofensivo.

![Siete entradas del registro de commits entre el 4 y el 6 de noviembre]({img}/timeline.png "Las horas son las de los commits.")

A las once de esa noche volví a la función que había dejado a medias, una forma de empezar tu saldo de días a partir de una fecha y una cifra de los registros de tu empresa. La guardé a medio hacer en un commit, en la misma línea de trabajo de la que sale la versión. También tocaba la pantalla de Ajustes.

Dos horas después la volví a sacar. La nota que dejé dice lo que quería: esta versión lleva el arreglo de Ajustes y nada más. La función se fue a esperar a una rama propia. Nueve minutos más tarde, a la 1:09 de la madrugada, salió una segunda compilación de la 2.4.3.

Acababa de publicar un fallo hecho de pequeños añadidos a una pantalla. Añadir algo más a esa misma pantalla, en la versión que tenía que arreglarla, no era cosa para aquella noche.

## Un mes del mismo fallo

El 6 de diciembre repasé todos los informes de fallos que había recogido la app. El de Ajustes seguía llegando. Algunos informes figuraban como 2.4.3 y otros como 2.4.4, dos versiones que ya tenían el arreglo.

¿No había funcionado el envoltorio en algunos teléfonos?

Cada compilación de una app lleva un identificador, un código largo que pertenece a ese programa compilado exacto y a ningún otro. Los informes lo incluyen. Lo comprobé, y todos y cada uno de aquellos informes, pusiera lo que pusiera arriba como versión, tenían el identificador de la 2.4.2. Eran el mismo fallo de la misma compilación, entregados tarde, cuando el teléfono ya se había actualizado. Un segundo repaso al día siguiente dio lo mismo.

Es poca cosa, pero me alegro de haber mirado el código y no la etiqueta. La etiqueta me habría mandado a buscar un segundo error en una pantalla que funcionaba.

## Cómo es Ajustes ahora

El formulario grande ya no existe. La primera página de Ajustes es una lista corta que lleva a páginas interiores, y la parte del código que la dibuja tiene 118 líneas donde antes había 1.165. Cada página interior va dentro del mismo tipo de caja, con una nota al lado que remite a la 2.4.2.

![La primera página de los ajustes de Goldweek hoy, una lista corta que lleva a páginas interiores]({img}/app.png "De la app actual.")

Al repartir las cosas en páginas interiores apareció un defecto más en aquel montón de hojas y alertas. Una confirmación pedida desde una página interior, como la que sale antes de borrar tus registros de ausencias, no aparecía nunca, porque estaba enganchada a la primera página y la primera página no estaba en pantalla. El 15 de diciembre las pasé a un sitio que está siempre ahí.

La prueba que me habría gustado tener en noviembre es fácil de describir. Abrir cada pantalla una vez con la pila de un teléfono, no con la de un Mac. Entonces no la tenía, y lo que tenía en su lugar era una explicación muy ordenada.

[Goldweek se descarga gratis]({app}), y llevar la cuenta de tus días libres no cuesta nada. El comentario que hay encima de la caja ocupa tres líneas. Da el tamaño del formulario, el tamaño del montón y el tamaño de la pila, en ese orden, para que quien añada la línea treinta sepa sobre qué está de pie.
