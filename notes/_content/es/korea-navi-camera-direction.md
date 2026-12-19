---
title: El verde significa que el tren pasa de tu parada
description: Mi guía del metro lee con la cámara el cartel del tren y te dice si subir o no. Encontrar el significado correcto del verde me llevó un día, y descubrir un error en cuatro letras, tres meses.
---
En la línea 4 de Seúl, un tren que lleva Sadang en el frente va hacia el sur. Si estás en Seoul Station y quieres ir al hipódromo, el sur es lo correcto. El tren está en el andén que toca y mira hacia donde toca, y terminará su recorrido tres estaciones antes de que llegues.

Un coreano lee ese cartel sin pensar. Quien está de visita ve dos trenes a los dos lados de un andén, cada uno con una palabra en un alfabeto que no sabe leer, y tiene más o menos un minuto.

[Korea Navi]({app}) es mi guía del metro para quienes visitan Corea, y esta es la parte que se ocupa de ese minuto. Levantas el teléfono hacia el cartel y la pantalla se pone verde o roja.

![El recuadro de la cámara sin veredicto, luego verde para un tren a Oido y luego rojo para un tren a Sadang]({img}/camera.gif "Dibujado con los textos y colores de la app. El viaje va de Seoul Station a Seoul Racecourse Park.")

Tardé un día en averiguar qué debía significar el verde. Un error en la forma de leer los nombres tardó tres meses en dejarse ver.

## Un solo nombre no bastaba

Antes de la cámara, la app hacía lo habitual. Mostraba en letras grandes el nombre de la última estación de la línea como el tren que debías buscar. En la línea 4 hacia el sur, es Oido.

El problema es que no todos los trenes que van al sur dicen Oido. Algunos terminan antes, en Geumjeong o en Ansan, y para la mayoría de los viajes sirven igual. Así que llevaba a mano una lista, línea por línea, de los sitios donde los trenes dan la vuelta antes de tiempo. La app calculaba cuáles quedaban más allá de tu parada y los mostraba como nombres extra debajo del principal. Cuando aquello se llenó demasiado, lo recorté a dos nombres y la cuenta de los restantes.

En esa lista solo podían estar los puntos de vuelta que yo conocía. Y respondía a la pregunta equivocada. Enumeraba trenes que servían, cuando la pregunta del viajero es por el único tren que tiene delante, que quizá no esté en ninguna lista.

## Dejar que lo lea el teléfono

A las tres de la madrugada del 19 de junio añadí la cámara. El teléfono lee el texto coreano en el propio dispositivo, sin necesidad de conexión, y compara lo que ve con la ruta.

La primera regla fue la evidente. Cualquier estación por la que vaya a pasar tu tren es buena señal. El final de la línea en tu sentido, también. Cualquier estación que quede detrás de ti es mala señal.

Diez horas y media después ya había escrito por qué eso estaba mal, con el tren de Sadang como ejemplo.

![La línea 4 con cada estación coloreada según la primera regla y según la segunda]({img}/line4.png "Las dos reglas están copiadas del código de ese día y aplicadas al mismo viaje.")

Sadang es una estación por la que pasa tu tren camino del hipódromo. Así que, con la primera regla, un cartel que dijera Sadang era verde. Pero el cartel del frente de un tren no te dice por dónde pasa. Nombra el lugar donde deja de circular.

La segunda regla es la que la app sigue usando. Verde es tu parada y todo lo que hay más allá. Rojo es todo lo que hay antes de tu parada, y eso cubre los trenes que van en sentido contrario y los que se rinden pronto. Aquella tarde, todo el tramo central de la línea cambió de color.

El mismo cambio quitó de la pantalla el nombre grande del final de la línea. La nota dice que un solo nombre engaña, porque hay muchos válidos, porque algunos trenes en el sentido correcto se quedan cortos y porque no puedo enumerarlos todos. Tres días después volvió una versión más pequeña del nombre, como algo con lo que comparar, pero ahora quien juzga es la cámara.

## Cuarenta y un minutos en un recuadro pequeño

La noche siguiente saqué la cámara de una hoja a pantalla completa y la puse en una ventana de la pantalla principal. Luego la guardé cinco veces en 41 minutos.

![Cinco versiones del recuadro del veredicto de la noche del 20 de junio]({img}/pane.png)

La primera versión mostraba un borde de color y una notita que decía lo que había leído. La nota estaba ahí, en palabras del commit, para que el verde y el rojo no fueran un misterio. Dos minutos después el nombre era más grande. Seis minutos más tarde llenaba el recuadro, a 72 puntos, sobre un fondo de color, con el veredicto en una línea pequeña debajo. El nombre que ha leído el teléfono es la razón del color, y yo había decidido que la razón debía ser lo más grande del recuadro.

Después deshice una parte. A las 00:24, pasada la medianoche, estaba repasando la app para que quien la usa en japonés no se topara nunca con una palabra coreana suelta, y traduje este nombre junto con todo lo demás. Cinco minutos después volví a poner el coreano arriba. Quien acaba de apuntar la cámara a una palabra en coreano y ve «Sadang» en letras latinas tiene que fiarse de mí. Si ve las mismas formas coreanas, puede compararlas con el cartel que está mirando. La traducción va debajo, más pequeña.

En medio de esa racha hay un arreglo más. El recuadro conservaba el color después de bajar el teléfono. Escaneabas un tren bueno, te girabas hacia el otro andén y la pantalla seguía verde. Ahora, tres fotogramas seguidos sin nada reconocible borran el veredicto.

## El cartel de la pared

La segunda regla estaba escrita para el letrero de un tren. Pero en un andén hay otros carteles, y la gente apunta la cámara a cualquier cosa que tenga palabras.

El cartel más común de cualquier estación es el de la pared, con el nombre de la estación en el centro y una flecha hacia la siguiente. El 19 de septiembre escribí lo que la app hacía con él.

![Lo que decía la app sobre un cartel de pared antes y después del 19 de septiembre]({img}/sign.png "El ejemplo es el del commit. El texto del veredicto es el de la app.")

Estás en Express Bus Terminal y vas a Ogeum. La pared dice Gyodae con una flecha. Gyodae es justo la estación siguiente, exactamente hacia donde quieres que vaya el tren. También está antes de tu destino, y según mi regla todo lo que había antes de tu destino era rojo. La app tenía delante la prueba de que estabas en el andén correcto y te decía que no subieras.

Durante tres meses, la estación en la que estabas también figuró en la lista roja.

Así que la regla ganó una excepción. La estación en la que estás ya no cuenta para nada. La siguiente es un verde suave. Y cuando el cartel muestra las dos vecinas, una en cada sentido, la app no da veredicto, porque ese cartel se ve igual desde los dos andenes.

## Yeoksam se convirtió en Sam

Ese mismo día encontré algo peor, y llevaba ahí desde la primera noche.

Los carteles coreanos ponen una palabra corta detrás del nombre de la estación. Ogeum-haeng es un tren con destino a Ogeum. Yangjae-bangmyeon es la dirección de Yangjae. Seoul-yeok es la estación de Seúl. Para comparar los nombres limpios había escrito una pequeña función que quita esas terminaciones: haeng, bangmyeon, bang y yeok.

Las quitaba de cualquier parte del nombre. Tenía que quitarlas solo del final.

![Cuatro nombres de estación y lo que quedaba de ellos tras la limpieza antigua]({img}/names.png "Pasé la función antigua y la nueva por todos los nombres de estación que había en la app ese día.")

Yeoksam se escribe con dos sílabas, yeok y sam. La función quitaba la primera y la app se ponía a buscar «sam», una sola sílaba que aparece en otros catorce nombres de estación. Daebang perdía la segunda mitad y se quedaba en «dae», que aparece en todas las estaciones que llevan el nombre de una universidad. Si tu viaje ponía Daebang en la lista roja, el cartel de cualquiera de un centenar de estaciones podía volver roja la pantalla.

Veintiún nombres estaban dañados así, y catorce se quedaban en una sola sílaba. El arreglo fue pequeño. El texto de la cámara se deja tal cual, salvo los espacios, porque «Ogeum-haeng» ya contiene «Ogeum». Un nombre de estación solo pierde un yeok final.

## Trenes que pasan de largo

En octubre la regla se encontró con otra clase de tren equivocado. La línea 9 tiene trenes exprés que paran en 16 estaciones y se saltan las demás. Un exprés hacia la terminal correcta es verde según todas las reglas anteriores, y aun así puede pasar de largo por tu parada.

Por eso la app ahora lee la fila entera. Si la fila con un buen destino lleva también la palabra coreana para exprés, y el exprés no para donde subes o donde bajas, hay un tercer veredicto: este tren se salta tu parada, toma uno local. Tuve que evitar además que reconociera la palabra inglesa «Express», porque está escrita por toda la estación de Express Bus Terminal.

En diciembre cambiaron dos cosas más. Antes la cámara solo comprobaba el tren que estabas a punto de tomar. Ahora un cartel se compara con todos los tramos del viaje, así que puedes usarla en un transbordo sin decirle a la app dónde estás. Y tiene zoom, de 2 y de 5 aumentos en los teléfonos que lo permiten, para los paneles colgados al fondo del andén.

Hay límites que conozco. La lista de exprés cubre la línea 9 y ninguna otra todavía. Un simulador no tiene cámara, así que pruebo el veredicto dándole líneas de texto, y los cambios de diciembre aún no han estado conmigo en un andén de verdad.

La comprobación con la cámara es gratis en [Korea Navi]({app}), en cualquier tramo del viaje. Si la pantalla se pone roja con un tren que parece el bueno, lee el nombre del centro. Será el coreano del cartel, y es la razón.
