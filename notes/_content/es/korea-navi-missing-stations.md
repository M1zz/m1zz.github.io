---
title: City Hall faltó en la línea 1 durante cinco meses
description: Escribí las líneas del metro de Seúl en una tarde y creí que esa parte estaba terminada. La lista siguió estando mal de maneras nuevas, y cada una pedía su propio tipo de arreglo.
---
Hasta el 26 de octubre, si le preguntabas a mi app de metro cuántas paradas había de Dongdaemun a Seoul Station por la línea 1, decía que dos. Son cinco. Tres estaciones en pleno centro de Seúl, Jongno 5-ga, Jongno 3-ga y City Hall (el ayuntamiento), no aparecían en ese tramo de la app.

Hago [Korea Navi]({app}), una app que te lleva por el metro de Corea y te dice cuándo bajarte, con cada estación nombrada en coreano, inglés, japonés y chino. Todas las rutas que encuentra parten de una simple lista de estaciones, una por línea, escritas en orden. Las líneas de Seúl las escribí el primer día y las traté como la parte terminada, la de abajo del todo, la que no tendría que volver a mirar.

Esto trata de cuántas maneras tiene de estar mal una lista de estaciones, y de lo que cada una le pidió a la app.

## Una estación es su nombre

Hay una decisión de diseño detrás de casi todo lo que sigue. En mi app, una estación es su nombre en coreano. La línea 1 es una lista de nombres, y la línea 2 también. Dos líneas se encuentran allí donde el mismo nombre aparece en ambas. Nadie escribe los transbordos. Salen solos de la ortografía.

Es sencillo, y significa que las listas cargan con más peso del que parece. Un nombre que falta no es solo un punto que falta en un mapa. Es un transbordo que falta, un número de paradas equivocado y un momento equivocado para bajarse.

## Traducido, no transcrito

El primer problema fueron los nombres en inglés, el segundo día.

Los nombres de las estaciones coreanas se transcriben con letras latinas, no se traducen. Soyosan es Soyosan, aunque san signifique montaña. Unas pocas estaciones tienen nombres oficiales en inglés que sí son traducciones, como City Hall, y esos se quedan. Cuando repasé la lista el 26 de mayo, ocho estaciones estaban traducidas a un inglés que no usa ningún cartel de Corea. «Soyo Mountain». «Osan College». «Dongdaemun-gu Entrance» para una estación que en realidad lleva el nombre de la Universidad Dongguk.

![Nueve nombres de estación en inglés antes y después del 26 de mayo]({img}/names.png "Quien está en el andén lee en la pared la columna de la derecha. La de la izquierda solo existió en mi app.")

Arreglar ocho nombres es fácil. No crear un noveno es la parte que dura. Así que añadí dos comprobaciones. Una se ejecuta dentro de la app mientras la desarrollo y protesta si algún nombre en inglés contiene una palabra como Mountain, Hospital u Office, salvo que esa estación esté en la lista de traducciones oficiales. La otra es un pequeño script que lee el mismo archivo sin pasar por la app. En su primera ejecución, 383 estaciones pasaron y 31 estaban en la lista oficial.

Once minutos después de ese commit, la comprobación de dentro de la app atrapó uno que se me había escapado. Seokchon Ancient Tombs pasó a ser Seokchongobun.

## El mismo nombre dos veces

El siguiente problema vino de los nombres en chino, unas horas más tarde, justo después de medianoche.

Los nombres en chino vivían en un diccionario, una tabla que va de cada nombre coreano a su nombre en chino. Tres estaciones, Itaewon, Gwanghwamun y Yeouido, estaban escritas dos veces. Swift se da cuenta al compilar la app, pero solo como advertencia, y la app se compila igual. Luego, cuando la app llena esa tabla por primera vez, se detiene. Una clave duplicada en una tabla así no es un error que deje pasar.

Por eso, cuando en junio añadí tres estaciones al norte de Danggogae en la línea 4, dejé una de ellas fuera del archivo de coordenadas a propósito. Byeollae Byeolgaram ya estaba en esa tabla. Escribirla otra vez habría cerrado la app la primera vez que alguien buscara una ubicación. Esa ampliación se había inaugurado en 2022, así que, durante las primeras cuatro semanas que trabajé en la app, su línea 4 terminaba donde terminaba antes la línea real.

## Un nombre, cuatro líneas

En julio añadí el resto del país: Busan, Daegu, Gwangju, Daejeon, Incheon, GTX-A y un grupo de líneas más nuevas en torno a Seúl, 928 estaciones en total.

Ahí los nombres dejaron de bastar. Busan tiene una estación City Hall. Daejeon también. Si una estación es su nombre, y las líneas se encuentran donde coinciden los nombres, entonces la línea 1 de Busan cruza ahora la línea 2 de Seúl.

![Cuatro líneas con una estación llamada City Hall, unidas por el nombre y mantenidas aparte]({img}/cities.png "Es un dibujo, no una pantalla. Las líneas y los nombres de la derecha son los de la app.")

Dos cambios lo impidieron. Cada línea pertenece ahora a una región, y una ruta no puede pasar de una región a otra. Y unas treinta estaciones que comparten nombre con otra de otro lugar recibieron una etiqueta entre paréntesis: City Hall (Busan), City Hall (Daejeon), Yangpyeong (Seoul), Bujeon en la línea Donghae. Cuando la app pregunta por una de ellas al servicio de llegadas en tiempo real, vuelve a quitar los paréntesis, porque el servicio solo conoce el nombre a secas. Antes de publicar esa versión, la comprobación de transbordos encontró cero enlaces entre regiones.

La misma versión arregló una estación que simplemente faltaba. En la línea Gyeongui-Jungang, Hongik University no estaba en la lista. Además, la Sinchon de esa línea estaba enredada con la Sinchon de la línea 2, que es otra estación.

## Tres estaciones en el centro

Y llegó el 26 de octubre, y la línea con la que empecé.

La línea 1 iba de Dongdaemun directa a Jonggak, y de Jonggak directa a Seoul Station. Así estaba en el segundo commit de todo el proyecto, el 25 de mayo, dieciocho minutos después del primero. Durante cinco meses la app no dio ninguna señal, porque no tenía manera de saberlo. No había nada roto que notar. Las rutas salían. Solo que eran cortas.

![La línea 1 entre Dongdaemun y Seoul Station en la lista de la app, antes y después del 26 de octubre]({img}/line1.png "Las tres estaciones en rojo estuvieron todo el tiempo en el centro de Seúl. La línea de la app pasaba de largo por ellas.")

Ese hueco estropeaba dos cosas. El número de paradas salía con tres de menos. Y City Hall es donde la línea 1 se encuentra con la línea 2. Sin City Hall en la línea 1, la app no podía ver ese transbordo.

El arreglo fue una línea de datos, más las coordenadas y los nombres en inglés y japonés de Jongno 5-ga, la única de las tres estaciones que la app no conocía por ningún otro lado. Más útil a la larga es una prueba que ahora se ejecuta con las demás. Recorre la línea 1 desde Dongdaemun y comprueba que los cinco nombres siguientes son Jongno 5-ga, Jongno 3-ga, Jonggak, City Hall y Seoul Station, y que City Hall está en la línea 1. Si la lista vuelve a perderlas, las pruebas lo dirán.

## La costura del círculo

La línea 2 tenía el problema contrario. Estaban todas las estaciones. Lo malo era dónde empezaba la lista.

La línea 2 es un círculo. Una lista tiene que empezar en algún sitio, y la mía empieza en City Hall y da la vuelta hasta Chungjeongno, que es la parada justo anterior a City Hall. En la lista están en extremos opuestos. En el tren están a una parada.

La app sabía que la línea 2 era un círculo. Lo usaba para decir en qué sentido giraba el tren. Pero el paso que recortaba un viaje de la lista no lo usaba. Miraba las dos posiciones y tomaba las estaciones que había entre ellas, y eso está bien para una línea recta. Si le pedías de City Hall a Chungjeongno, tomaba la lista entera, 42 paradas por el camino largo.

![Un viaje de Hongik University a City Hall por la línea 2, recortado de la lista de la manera antigua y de la nueva]({img}/loop.gif "Las dos son ese único paso de la app, antes y después del 20 de noviembre, aplicado a la lista real de la línea 2 de la app.")

Desde el 20 de noviembre, en un círculo, la app mide los dos sentidos y toma el más corto. De Hongik University a City Hall se pasó de 38 paradas a 5. La prueba nueva pide de City Hall a Chungjeongno y espera recibir exactamente esos dos nombres.

## La que encontró otra persona

El 4 de diciembre arreglé tres cosas que habían avisado personas que usan la app, y una de ellas era una estación que faltaba. La línea 8 iba de Bokjeong directa a Sanseong, y Namwirye no estaba. Entró ese mismo día, con sus nombres en inglés, japonés y chino.

Son cinco meses, una tabla de nueve nombres, una comprobación de traducciones, un duplicado que cerraba la app, una regla de regiones, unos treinta paréntesis, dos pruebas y un aviso de fuera. Nada de eso dependió de que el código que busca rutas fuera listo o no. Todo salió de las listas.

## Qué son ahora las listas

Lo que más ha cambiado es cómo pienso en los datos. El primer día eran la parte que había terminado. Ahora cada tipo de error que ha ocurrido tiene algo que lo atraparía la próxima vez: la comprobación de traducciones para los nombres en inglés, la regla de regiones para los nombres que comparten varias ciudades y una prueba para cada uno de los dos tramos que estaban mal. Las estaciones que faltan son el único tipo que nada atrapa por sí solo. Tres estaban en el centro de Seúl y una la encontró otra persona.

[Korea Navi está en el App Store]({app}), y buscar una ruta es gratis. Si una estación que usas no está, o el número de paradas entre dos estaciones parece corto, vale la pena que me lo cuentes. La última persona que lo hizo es la razón de que la línea 8 tenga Namwirye.
