---
title: Dos estaciones, un nombre y la regla con la que empecé
description: Mi app de transporte para Japón empezó uniendo las estaciones que comparten nombre. Las estaciones japonesas rompen esa regla en los dos sentidos, y cada ruptura pidió una lista escrita a mano.
---
En Ginza puedes hacer transbordo a la línea Yurakucho, pero no en Ginza. Su andén está en Ginza-itchome, una estación con otro nombre, y entre las dos no hay ningún túnel. Sales por los torniquetes, subes a la calle y caminas un par de cientos de metros hasta otra entrada. Desde 2020 ese paseo es un transbordo oficial.

Mi app muestra una línea de texto para ese momento: "Exit the ticket gates and walk outside. Leaving is correct" (sal por los torniquetes y camina por fuera, salir es lo correcto). Tardé un tiempo en aprender que la app necesitaba decirlo.

Hago [Japan Transit]({app}), una app para iPhone pensada para quien viaja en tren por Japón, sobre todo para quien no sabe leer los carteles. Busca una ruta, muestra qué dice de verdad el cartel que buscas y puede comprobar con la cámara si el tren que tienes delante es el correcto. Esto va de algo que está debajo de todo eso. Antes de que una app pueda decirte dónde cambiar de tren, tiene que saber qué estaciones son la misma estación.

## La regla con la que empecé

La primera versión entró la noche del 21 de octubre. Tenía 20 líneas de Tokio y decidía dónde se podía hacer transbordo con una regla sencilla: dos paradas con el mismo nombre son una estación.

Esa regla acierta casi siempre. Shinjuku es el caso más claro. Hoy la app tiene ocho líneas que paran allí: la Marunouchi, dos líneas de Toei, cuatro de JR y la Keio New Line. En todas ellas el cartel dice 新宿. Únelas por el nombre y obtienes una estación grande en la que se puede cambiar, que es lo que es Shinjuku. Hoy la app tiene 181 estaciones donde varias líneas se encuentran bajo un mismo nombre, y la regla se ocupa de todas sin ninguna ayuda.

El archivo de datos para las excepciones ya estaba ahí esa noche. Se llamaba transfers.json, y su descripción decía que las estaciones con el mismo nombre se unen solas, así que solo hay que anotar las de nombre distinto. La lista de grupos que contenía estaba vacía.

![Una cuadrícula de dos por dos, con nombres iguales o distintos y lugares iguales o separados]({img}/four.png "Todas las parejas de estaciones que conoce la app caen en una de estas cuatro casillas. Solo la de arriba a la izquierda sale gratis.")

## Siete minutos después

El cambio siguiente entró siete minutos después del primero. Añadió 22 grupos a mano, cada uno con un enlace a la fuente de donde salía: las páginas de estación de los propios Toei y Tokyo Metro, o el artículo de la estación en la Wikipedia en japonés.

La mayoría está en la casilla de abajo a la izquierda. Daimon, en las líneas de Toei, y Hamamatsucho, en JR, son nombres distintos de un mismo lugar, unidos por un pasillo. Con Akasaka-mitsuke y Nagatacho pasa lo mismo. Otemachi y Tokio son dos nombres para un paseo bajo tierra. Un grupo une 市ヶ谷 y 市ケ谷, que es una sola estación escrita de dos maneras, con una ケ pequeña y con una de tamaño completo. Ahora la app iguala las dos grafías antes de comparar ningún nombre.

Ocho de los 22 eran de la casilla de abajo a la derecha, y esos necesitaban algo nuevo. De Ginza a Ginza-itchome, de Tsukiji a Shintomicho, de Meiji-jingumae a Harajuku. En cada caso sales por los torniquetes y caminas por la calle. Una ruta que te pide eso debería decirlo en voz alta, porque salir de una estación se siente como renunciar a ella. El mismo cambio hizo que la búsqueda de rutas contara esos paseos como más costosos que un cambio en el andén, y más todavía que un paseo por dentro hasta una estación de otro nombre.

También había una entrada en la casilla de arriba a la derecha, la que me parece más difícil de ver venir. Kuramae, en la línea Asakusa y en la Oedo, tiene un nombre y dos estaciones separadas, y para cambiar de una a otra sales a la calle. Mi regla las había unido como si solo hubiera que cruzar un andén.

Esa misma noche, el cambio le enseñó además a la app el caso contrario. Si dos estaciones están unidas por un pasillo, llegar a una cuenta como llegar a la otra. El ejemplo del commit son la estación Haneda Terminal 1 del monorraíl y la de Haneda Terminales 1 y 2 de Keikyu. Si pediste una, la app no debería decirte que no hay manera de llegar a ella desde la otra.

## Más ciudades, más nombres repetidos

Cinco días después, el 26 de octubre, la app pasó de Tokio a nueve ciudades y 59 líneas. El commit tiene una línea sobre la regla, y es la importante: las estaciones se distinguen ahora por ciudad y nombre.

Hasta entonces una estación se identificaba solo por su nombre. Con una ciudad eso bastaba. Con nueve deja de bastar, porque Japón reutiliza los nombres. Hay un Kyobashi en Tokio y un Kyobashi en Osaka, a 400 kilómetros de distancia. Nihonbashi, en Tokio, y Nippombashi, en Osaka, se escriben con los mismos caracteres. Motomachi está en Kobe y en Sapporo. Con la regla antigua, una ruta podía, en principio, bajarse de un tren en Osaka y subirse a otro en Tokio, porque las dos estaciones tenían el mismo nombre y la app no tenía nada más en lo que apoyarse.

Así que ahora cada estación es una ciudad más un nombre, y una estación de Osaka nunca puede unirse a una de otra ciudad.

La lista escrita a mano creció ese día hasta 34 grupos, y la casilla de arriba a la derecha recibió dos entradas nuevas. Ryogoku tiene una estación de JR y otra de la línea Oedo a más de 300 metros. Kyobashi, en Osaka, no tiene ninguna puerta de conexión entre JR y el metro, así que sales por los torniquetes y tomas un pasillo subterráneo.

Volví atrás y apliqué la primera regla a los datos que la app tiene hoy, 85 líneas en total, para ver en qué se equivocaría ahora.

![La primera regla produce 16 uniones erróneas entre ciudades, 4 entre empresas, 3 paseos por la calle tratados como interiores, y se le escapan 61 grupos]({img}/rules.png "Mi copia de la regla de estaciones de la app, ejecutada con los archivos de líneas de hoy. Cada fila es un tipo distinto de error.")

Hay dieciséis nombres que aparecen en más de una ciudad. Tres estaciones con el mismo nombre necesitan la calle. Y la regla no puede ver ninguno de los 61 grupos de estaciones con nombres distintos que en realidad son un solo transbordo, porque lo único que compara son nombres.

## El mismo nombre, otra empresa

La segunda fila de esa imagen llegó la última. El 21 de noviembre la app creció hasta 85 líneas, con las que van al aeropuerto de Kansai, las rutas a Arashiyama, en Kioto, y a Nara, y el Tsukuba Express. Algunas trajeron una versión nueva del viejo problema. En Kioto hay una estación Arashiyama en la línea Hankyu y otra en el tranvía Randen, a unos 650 metros. Ahora están en la misma ciudad, con el mismo nombre, y no son una sola estación.

Ciudad más nombre no podía separarlas. Así que cada una de esas estaciones recibió un segundo nombre, con el que la archiva la app, mientras que el nombre del cartel se queda como está. La de Hankyu pasa a ser Hankyu Arashiyama. La estación del Tsukuba Express en Asakusa pasa a ser TX Asakusa, a unos 610 metros de las otras. Imazato de Kintetsu y Amagasaki de Hanshin recibieron el mismo trato. En la pantalla sigues viendo 嵐山, porque eso es lo que verás en el andén.

![Cómo crecieron en un mes los grupos de transbordo escritos a mano]({img}/groups.png "Contados en transfers.json en cada commit. Los grupos naranja implican salir por los torniquetes.")

La lista de grupos llegó ese día a 61, y 40 de ellos implican salir por los torniquetes. La mayor parte del crecimiento es Osaka y Kioto. Solo la zona de Umeda tiene estaciones llamadas Umeda, Higashi-Umeda, Nishi-Umeda, Osaka-Umeda, Kitashinchi y Osaka, todas unidas a pie y todas fuera de los torniquetes.

## Un nombre dentro de un nombre

El mismo día arreglé un problema que no estaba en los datos. Estaba en las personas.

Shinjuku-sanchome no es la estación de Shinjuku. Es una estación de metro aparte, en las líneas Marunouchi, Toei Shinjuku y Fukutoshin, y lleva la palabra Shinjuku ahí mismo, en el nombre. Si quedas con alguien «en Shinjuku» y la buscas, aparecen las dos, y elegir la equivocada te deja en la calle correcta pero en el edificio que no es.

Ahora la app mira, para cada estación, si hay cerca una más grande cuyo nombre esté dentro del suyo. La misma ciudad, a menos de 1.5 kilómetros, y gana la que tenga más líneas, porque esa es la estación en la que piensa la gente cuando dice el nombre corto. Si encuentra una, el selector de estaciones añade una línea debajo del nombre: "Not the same as Shinjuku Station, about 430 m away" (no es la estación de Shinjuku, que está a unos 430 m). Si las dos están conectadas por un pasillo dentro de los torniquetes, como Shinjuku-nishiguchi, dice eso en su lugar.

![Seis estaciones cercanas a Shinjuku cuyo nombre contiene Shinjuku]({img}/shinjuku.gif "La regla de la app para estaciones parecidas, ejecutada de nuevo con los datos de hoy. Las posiciones son las coordenadas reales.")

Aplica esa regla a todas las estaciones y encuentra 116 parecidas. Ueno tiene tres. Umeda tiene tres. Cinco de las 116 están unidas por un pasillo interior. Las otras 111 son estaciones aparte que cualquiera podría confundir fácilmente con la grande.

## Siete líneas, cuatro marcas

Esa mañana, unas horas después, llegó otro arreglo, y es el mismo problema visto desde la pantalla.

Cada estación de la app se dibuja con sus números de línea, las marcas cuadradas de color que se ven en los carteles de las estaciones japonesas. Shinjuku tenía entonces siete líneas. La pantalla dibujaba como mucho cuatro marcas, y las cuatro que cabían eran las de las líneas Marunouchi, Oedo, Shinjuku y Saikyo. La que quedaba cortada era JY17, la marca de la línea Yamanote.

![Las marcas de Shinjuku antes y después del arreglo]({img}/marks.png "Redibujado a partir del commit y de los datos de líneas de ese día.")

El commit dice por qué importaba. Harajuku es JY19. Si ibas de Shinjuku a Harajuku, nada en la pantalla te decía que estaban en la misma línea. Ahora se dibujan todas las marcas, que pasan a una segunda fila cuando hace falta. Cuando hay una ruta, la marca de la línea que vas a tomar va primero, con el nombre de la línea al lado, y las demás se atenúan. Así que Shinjuku muestra un JY17 verde y Harajuku un JY19 verde, uno encima del otro.

Es poca cosa, pero es otra vez el mismo error. La app sabía que Shinjuku y Harajuku estaban conectadas y la pantalla lo ocultaba, igual que la primera regla veía que las dos paradas de Kuramae coincidían y ocultaba la calle que hay entre ellas.

## Para qué sirve ahora el nombre

El nombre del cartel sigue siendo lo más importante que muestra la app. Es lo que vas a buscar en la pared, así que cada estación se dibuja con él en grande y en japonés. Lo que cambió es que el nombre ya no es lo que usa la app para decidir nada.

Las estaciones se unen por ciudad y nombre, salvo donde un segundo nombre diga otra cosa. Las de nombre distinto se unen solo donde lo dice un grupo de transfers.json, y cada grupo lleva un enlace a su fuente. Un paseo fuera de los torniquetes dice que es por fuera, y cuando dos estaciones están lo bastante lejos como para que importe, a unos 150 metros o más, el dibujo del transbordo muestra la distancia y los minutos a pie.

[Japan Transit es gratis]({app}), y las 85 líneas están guardadas en el teléfono, así que nada de esto necesita conexión. Pruébala en Kuramae: un solo nombre en el mapa, y dos estaciones cuando llegas.
