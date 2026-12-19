---
title: La pestaña en torno a la que construí mi app de metro, y el día que la borré
description: Korea Navi empezó siendo una app para guardar sitios que encuentras en Instagram. El metro era la tercera pestaña. Cuatro meses después, lo de guardar ya no estaba.
---
La primera descripción que escribí de mi app de metro no contiene la palabra metro. Es una línea en japonés al principio de un archivo readme, y dice: encuéntralo en Instagram, ve con KORA.

Era el 25 de mayo. La app tenía cinco pestañas. La primera era Guardar, donde pegabas el enlace de una cafetería que alguien había publicado y la app lo convertía en una ficha con nombre y dirección. Luego venía Ir, un mapa que trazaba una ruta entre tus sitios guardados. La tercera pestaña era el transporte público. Después estaban Ahora, para ver qué había abierto cerca, y Compartir, para las reseñas.

[Korea Navi]({app}) es aquello en lo que se convirtió esa app: una guía del metro de Corea para quien está de visita, en una sola pantalla y sin pestañas. Esta es la historia de la primera pestaña, la que escondí la primera noche, recuperé dos días después, puse delante de todo y luego cargué durante cuatro meses antes de borrarla.

![Las pestañas de la app en cinco momentos entre mayo y septiembre]({img}/tabs.gif "Dibujadas a partir del código de la barra de pestañas en cada uno de esos cinco guardados. Los nombres estuvieron en inglés, coreano y japonés según la época, y aquí están traducidos.")

## La tercera pestaña se llevó el día

El primer commit es de las 12:30 del mediodía. A la 1:25 ya había añadido una lista de estaciones para cada línea, los nombres en japonés y en inglés, marcas en los sitios donde se puede cambiar de línea y una primera versión de la guía de viaje. Todo eso entró en la tercera pestaña.

A las 11:51 de esa noche quité las pestañas. La nota dice que la app era ahora una sola pantalla para una sola pregunta: adónde vamos ahora. Se fueron las tablas de tarifas, y también el plano de líneas y el autobús fluvial.

Lo de guardar no lo borré. Lo escondí. El comentario que dejé en el código dice que los datos que hay detrás se quedan en su sitio, de modo que los enlaces que mandes a la app se conservan y «will be picked up automatically when the Save UI is reintroduced» (se recogerán solos cuando vuelva la pantalla de guardar). En el mismo commit que escondía la pestaña añadí una extensión para compartir. Es esa pequeña parte de una app que aparece cuando pulsas Compartir en Instagram, para mandarle una publicación directamente. Había construido una entrada nueva a una pantalla que ya no existía.

Así que, cuando digo que esa noche reduje la app a una pantalla, es verdad solo a medias. Detrás había otra app entera, doblada.

## De vuelta en dos días

La mañana del 27 de mayo volvió la segunda pestaña. Se llamaba «quiero ir», y tenía una lista y un mapa con un pin de color para cada sitio.

Tardé menos de dos horas en descubrir que la idea principal no funcionaba. Se suponía que pegabas un enlace de Instagram y obtenías el sitio. Pero Instagram no entrega los detalles de una publicación a un programa que se los pide. Mi código no recibía nada, se lo callaba y buscaba en el servicio de mapas el propio enlace. Esa búsqueda encontraba cero sitios, todas las veces.

El arreglo fue dejar de fingir. Al pegar un enlace, la app te pedía ahora que escribieras tú el nombre del sitio. Cinco minutos después añadí un camino más rápido que guardaba solo el nombre y el enlace. Esos sitios no tenían ubicación, y un mapa lee eso como cero grados norte, cero grados este. Es un punto en el mar frente a África occidental, así que el mismo cambio tuvo que sacarlos del mapa.

La función cuya única promesa era «pega un enlace» se había convertido en «pega un enlace y luego escribe qué era».

Seguí de todos modos. El 28 de mayo los sitios guardados pasaron a ser la primera pestaña, la que se abre con la app. Cada sitio recibió fotos y horarios de un servicio de mapas coreano. La extensión para compartir aprendió a leer el texto de una imagen y a ofrecerte las líneas que parecían el nombre de un sitio. El 29 de mayo, a las dos menos veinte de la madrugada, rehíce la pestaña en torno al mapa, con más fotos de un segundo servicio. Esa misma mañana quité un pequeño diálogo que preguntaba desde dónde salías, y 43 minutos después lo volví a poner.

![Líneas de código de los sitios y de la guía de metro en siete fechas]({img}/lines.png "Contadas en los archivos Swift de cada guardado. La extensión para compartir cuenta con los sitios, y el widget, con la guía de metro.")

A finales de mayo las dos mitades tenían más o menos el mismo tamaño.

## Lo que costaba conservarla

Una función cuesta más que su propio código. Esto es en lo que se apoyaba cada mitad de la app.

![Lo que guardar sitios necesitaba de fuera de la app, junto a lo que necesitaba la guía de metro]({img}/needs.png "Según el código tal como estaba justo antes del 19 de septiembre.")

Casi todo lo de la derecha ya está en el teléfono. La columna de la izquierda está llena de servicios ajenos, cada uno con una clave que cuidar, y de un segundo programita que hay que compilar, firmar y pasar por revisión junto con el primero.

Fue en la revisión donde empecé a pagar. La primera versión volvió rechazada de la revisión de Apple a principios de junio. Un motivo era que los mensajes de permiso estaban en japonés, fuera cual fuera el idioma del teléfono. Había tres mensajes de esos. Uno era para la fototeca, que solo usaba la función de guardar. Otro era para la cámara, que no usaba nada en toda la app.

El segundo motivo era el iPad. Esa noche añadí compatibilidad con iPad, y parte de ese trabajo fue que la cuadrícula de fichas de sitios guardados se viera bien en una pantalla de 13 pulgadas. Veinte minutos después, cuando Apple rechazó la compilación por la rotación de pantalla, volví a quitar el iPad. La cuadrícula se quedó en el código.

Dos días más tarde rechazaron el widget. Había dejado el widget de muestra que crea Xcode, con un emoji y un reloj. Necesitaba poner algo de verdad ahí, y usé la lista. Desde el 4 de junio el widget mostraba tus tres últimos sitios guardados.

Esa misma semana me puse a buscar código al que no llegara nada. Encontré unas 1500 líneas: la pestaña Ir, la pestaña Ahora y la pantalla de reseñas de la primera mañana. No habían estado en pantalla desde la primera noche. Llevaban una semana compilándose en cada versión.

## Treinta y tres commits

El 5 de junio simplifiqué la pantalla de metro. Tenía una sección que mostraba, como atajos, tus sitios guardados cerca de la estación en la que estabas. La quité. Desde entonces las dos pestañas tuvieron poco que decirse. Quedaba un botón en la ficha de cada sitio que le pedía indicaciones a la pestaña de metro.

Después trabajé en la app durante tres meses y medio.

![Cada commit del 25 de mayo al 19 de septiembre como un cuadradito, coloreado según si tocó el código de los sitios]({img}/ticks.png "La última columna es el 19 de septiembre. El cuadrado naranja que hay en ella es el commit que lo borró todo.")

En ese tiempo la app aprendió a saber dónde estaba el tren combinando los datos de trenes en tiempo real de la ciudad, el GPS, el movimiento y el horario. Ganó una cámara que lee el cartel del andén. Pasó de Seúl a 928 estaciones de todo el país. El número de versión fue de 1.0.0 a 1.0.4.

Contando el del 5 de junio, son 33 commits, y ninguno cambió un archivo que perteneciera a los sitios guardados. Nadie corrigió un error ahí ni cambió una palabra. La primera pestaña de la app, la pantalla con la que se abría, pasó un verano entero sin que nadie trabajara en ella, y la única persona que podía hacerlo era yo.

No tengo ninguna nota de ese verano que diga por qué. Tengo la lista de lo que elegí hacer cada día que me senté a trabajar, y guardar sitios no estuvo nunca en ella.

## 19 de septiembre

El commit que la quitó abarca 57 archivos. Veintinueve se borraron por completo.

![Los archivos borrados agrupados por lo que hacían, con su número de líneas]({img}/deleted.png "8313 líneas en 29 archivos. El commit entero eliminó 9299.")

El grupo más grande es el raro. Es un archivo con 307 textos para las pantallas de sitios guardados, y para entonces ya no lo leía nada. Las pantallas recibían sus palabras por otro camino, y el archivo viejo se quedó atrás. Más de un tercio de lo que borré ese día ya había dejado de hacer nada.

El resto estaba vivo. Se fueron las pantallas, el mapa, la extensión para compartir, los dos servicios de búsqueda y sus claves, y con ellos el permiso de la fototeca. El widget perdió la lista y se quedó en un solo botón que abre las indicaciones.

Se fue una cosa que me habría gustado conservar. La app podía decirte por qué salida ir, con una lista de 1836 entradas de estación guardada en el teléfono. Pero funcionaba midiendo desde las coordenadas de un sitio guardado. Sin sitios guardados no tenía desde dónde medir, así que también la quité.

La nota de la versión dice que la app es ahora una sola pantalla centrada en guiarte por el metro. Es todo lo que dejé escrito sobre la decisión.

## Lo que volvió

Las salidas volvieron el 13 de octubre, construidas al revés. Ya no parten de un sitio que hayas guardado. La app parte de la estación y enumera lo que hay cerca de cada salida, con datos que la empresa del metro publica para las líneas 1 a 8 de Seúl y parte de la 9. Los nombres de los sitios se quedan en coreano para que puedas compararlos con los carteles de la estación.

El 26 de octubre pudiste volver a escribir un sitio. El buscador de estaciones ahora conoce también 82 lugares de interés. Escribes COEX y te muestra la estación de Samseong, salidas 5 y 6, y desde ahí eliges la estación. Todos los lugares están en un archivo que viene con la app, con su fuente anotada. Solo rellené las salidas que pude confirmar, así que siete de los 82 muestran la estación sin ninguna.

Comparado con lo que hacía la primera pestaña, es poco. No puede guardar nada, no muestra fotos y no hay enlace que pegar. Pero responde a la pregunta que tiene quien está de visita y va camino de algún sitio, y funciona sin conexión y sin clave.

El readme está reescrito desde entonces, e Instagram no aparece en él. La línea antigua sigue ahí, en el primer commit, describiendo una app que duró unas once horas.

[Korea Navi está en el App Store]({app}). Buscar una ruta es gratis. La lista de salidas se abre en tus tres primeros viajes guiados, y después forma parte de una compra única.
