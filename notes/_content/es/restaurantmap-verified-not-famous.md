---
title: Cada frase necesita una cita
description: Mi app de restaurantes empezó a describir sitios famosos. Entonces comparé cada frase con sus fuentes, y en Macao ocho de doce decían algo que nadie había dicho.
---
Kau Kee es un local de falda de ternera en Central, Hong Kong. Su plato más conocido es la falda en un caldo claro, con hierbas medicinales chinas. La tarde del 4 de diciembre, la descripción de Kau Kee que mi app estaba a punto de mostrar decía que el caldo era intenso y oscuro de soja, con notas cálidas de especias, y que debajo había fideos elásticos.

Se leía bien. Sonaba a alguien que había estado allí. Ninguna de las páginas que citaba como fuentes decía nada de eso.

Hago [Insaeng Matjip]({app}), un mapa y diario de los restaurantes en los que has estado. Guardas un sitio, registras cada visita y la app va aprendiendo poco a poco tus gustos. Esto trata de una función que añadí en diciembre y que te habla de restaurantes a los que todavía no has ido, y de lo que hizo falta para que pudiera fiarme de una sola de sus frases.

## Un mapa de tu gusto

La app coloca cada visita en dos escalas. Una es lo contundente que era la comida, la otra es cuánto picante y cuánta sal tenía. Tus visitas forman un punto en ese mapa, y ese punto es «tu gusto».

El 2 de diciembre, a las seis y veinte de la mañana, añadí cincuenta restaurantes conocidos de Seúl al mismo mapa. Cada uno tenía unas cuantas frases sobre a qué sabe la comida, una posición en las dos escalas y entre dos y cuatro enlaces a las páginas en que se basaban las frases. La idea era simple. Si tu punto está cerca del suyo, puede que te gusten.

A las ocho de esa misma mañana había 138 sitios, en Seúl, Busan, Tokio y 48 ciudades del extranjero, en los 24 idiomas de la app.

Esa velocidad da una pista de cómo se hizo. No leí yo mismo cientos de reseñas. Un modelo de IA se encargó de leer y de escribir, siguiendo una guía que tenía en el proyecto. Lee varias reseñas públicas, decía la guía, y escribe solo el sabor con tus propias palabras. No copies frases, no incluyas valoraciones ni nombres de quienes reseñan.

La guía pedía fuentes. No preguntaba en qué se apoyaba cada frase.

## Veintidós minutos

A las 21:16 de esa noche entraron nueve sitios de Hong Kong y doce de Macao. Con ellos llegó un cambio en la forma de publicar el trabajo. A partir de entonces, cada ciudad iría directa a los datos de la app sin que yo la revisara, así que la guía decía que las reglas tenían que ser estrictas.

Lo que pasó en los siguientes veintitrés minutos está en el historial del proyecto, minuto a minuto.

![Cronología de la noche del 4 de diciembre, una regla tras otra]({img}/evening.gif "Horas de los commits de esa noche, hora de Corea. El azul es una regla nueva, el rojo es algo retirado.")

Tres minutos después entró la primera regla nueva. Un sitio tenía que llevar abierto más de diez años, o haber sido valorado por una guía seria año tras año. Las publicaciones patrocinadas y las listas de pago dejaron de contar como fuentes. Dos minutos después llegó una regla sobre la velocidad: comprobar un sitio cada vez y, si no puedes leer una fuente, dejar el sitio para más tarde.

A las 21:28 una tarea automática publicó quince sitios de Taipéi. Dieciséis segundos después los retiró, porque la guía había cambiado bajo sus pies. La nota de esa retirada enumera lo que estaba mal. La mayoría de sus fuentes eran blogs personales de viajes y artículos de listas. Muchos años de fundación no estaban confirmados. Un sitio abrió en 2020, otro era una sucursal de una cadena.

Luego, dos reglas más. Busca primero certificados oficiales para locales antiguos, que no se pueden comprar. Y todos los sitios tienen que estar abiertos ahora, confirmado con algo fechado en los últimos doce meses.

A las 21:38 Macao pasó de doce sitios a dos.

## Qué estaba mal en Macao

Las descripciones de Macao se habían vuelto a comprobar, frase por frase, con las páginas que citaban. Parte de lo que salió era corriente, como una dirección de antes de una mudanza, o un local que había cambiado de manos. La mayor parte era otra cosa.

![Los doce sitios de Macao, coloreados según lo que encontró la comprobación]({img}/macau.png "Del archivo de comprobación del proyecto. Se quedaron dos. Se fueron diez, ocho de ellos por escribir cosas que ninguna fuente decía.")

Ocho de los doce tenían descripciones del sabor con detalles que no estaban en ninguna fuente. No eran disparates. Ese era el problema. El pollo de Restaurante Litoral venía en «una salsa espesa de leche de coco, ajo, mantequilla y pimentón». La página de Michelin describe un pollo a la africana con coco y cebolla caramelizada. La mantequilla, el ajo y el pimentón son lo que esa salsa podría llevar, dentro de lo razonable. Nadie dijo que los llevara.

Castiço figuraba por su arroz con pato. Su página de Michelin no menciona en absoluto el arroz con pato. Los platos que nombra son un guiso de cerdo con almejas y buñuelos de bacalao. Tres sitios tenían el nombre chino mal por un carácter.

Era siempre el mismo patrón. Cuando una fuente daba poco, el hueco se llenaba con lo que suele ser un plato como ese. Kau Kee es el caso más claro. Sus dos fuentes eran un artículo de lista y una página de listado de Michelin que da nombres y ninguna descripción. En ninguna de las dos había nada sobre el caldo, así que el caldo acabó descrito igualmente, como suele serlo el de los fideos con ternera.

Un minuto después se fueron también ocho de los nueve sitios de Hong Kong. Uno más se fue de Seúl, una tienda de bagels que abrió en 2021. Era famosa, pero no llevaba mucho tiempo siéndolo.

## Un libro de registro

El arreglo de esa noche fue a un segundo archivo por ciudad, uno que la app nunca ve. Lo llamo el libro de registro.

Para cada sitio, el libro guarda un enlace y una cita corta por cada afirmación: que lleva mucho tiempo, que está abierto ahora, su dirección, su plato estrella. Y para la descripción, una cita por frase, en orden, tomada palabra por palabra de una página de la lista de fuentes de ese sitio, cuarenta palabras como mucho.

Ahora un script de comprobación rechaza cualquier ciudad en la que una frase no tenga cita. La guía expone la regla de escritura con claridad. Si la fuente solo dice que la textura es suave, escribe «suave» y para ahí. No añadas métodos de cocción, ingredientes ni temperaturas por sentido común. Si no hay suficiente para dos frases, el sitio no entra.

![La descripción de Kau Kee el 4 de diciembre y hoy, con las citas de hoy]({img}/kau-kee.png "Kau Kee volvió más adelante con una descripción nueva. Cada frase se apoya en la cita que tiene debajo.")

El libro tiene también una lista de sitios que se estudiaron y se dejaron fuera, con un motivo para cada uno, para que nadie los investigue dos veces. Esas listas resultaron ser la parte más interesante del proyecto.

Cantón terminó la mañana siguiente sin nada dentro. Se habían estudiado catorce sitios. Uno, un local de arroz en cazuela de barro con más de treinta años, tenía la historia y estaba confirmado como abierto. Una ciudad necesitaba al menos tres sitios así de seguros, y ese estaba solo. Jeonju, que los coreanos consideran la ciudad de la comida del país, tiene un sitio en la app y diecinueve en su lista de descartados. Uno de esos diecinueve abrió en 1952 y tiene el certificado oficial para locales de larga trayectoria. Nadie pudo encontrar una reseña, fuera de un anuncio, que dijera a qué sabe su comida.

![Sitios en la app y sitios anotados como descartados, en ocho ciudades]({img}/cities.png "De los archivos de ciudades y los libros de registro de hoy.")

## Una cita puede hablar de otro

Durante la noche, seis tandas de investigación recorrieron ciudades en paralelo. A las diez de la mañana siguiente había 572 sitios. Todos tenían su libro de registro.

El 7 de diciembre se eligieron dieciocho y se compararon uno a uno con sus fuentes. El libro había hecho imposible un tipo de error y había dejado otro abierto de par en par.

Una pizzería de Nápoles tenía una cita para cada frase. Una de las citas era una frase sobre la pizza napolitana en general, no sobre esa pizzería. Su plato estrella era uno que la fuente mencionaba por el precio. Y sus dos fuentes, que contaban como dos, pertenecían al mismo grupo de medios.

El script puede comprobar que una cita existe, que es corta y que su enlace está en la lista de fuentes. No puede leer la cita y decidir si sostiene la frase. Eso todavía hay que hacerlo leyendo.

Así que las reglas sobre las fuentes se endurecieron. Algunos sitios web parecen independientes pero aceptan solicitudes o pagos de los restaurantes, y esos quedaron bloqueados por su nombre. Las páginas de opiniones de usuarios dejaron de contar como reseña. Dos medios de la misma empresa pasaron a ser uno. Las reglas nuevas atraparon 174 sitios. Para 141 de ellos se encontraron fuentes mejores. Se borraron seis frases porque nada podía sostenerlas, y se quitaron 29 sitios. Esa misma tarde ya se había quitado un sitio de Nápoles, así que la lista pasó de 571 a 542.

## De famosos a verificados

El 8 de diciembre le cambié el nombre a la función. Había sido «restaurantes famosos». Que fueran famosos nunca fue algo que yo pudiera avalar. Ni siquiera podía comprobarlo. Lo que sí podía comprobar era más estrecho, y la app dice ahora exactamente eso debajo de las fuentes de cada sitio:

> Solo elegimos sitios con una larga trayectoria, al menos dos reseñas independientes que no sean publicidad y las puertas abiertas hoy. Las notas de sabor se reescriben usando solo lo que dicen esas reseñas.

Esa misma mañana volví a endurecer las reglas. En el extranjero, un sitio cuyo sabor se apoyara en un solo medio quedaba fuera, aunque ese medio fuera bueno. La web del propio local dejó de contar como prueba de a qué sabe su comida. En Corea permití una excepción. Un local con el certificado oficial de larga trayectoria necesita una sola descripción independiente, porque el certificado ya demuestra los años.

Eso quitó otros 51. La lista pasó de 599 a 548.

![Número de sitios en la lista del 2 al 18 de diciembre]({img}/count.png "Contado en los archivos de datos con cada cambio. No se ha movido desde el 8 de diciembre.")

Los sitios de la primera mañana de todas pasaron por las mismas comprobaciones, ya que se habían escrito antes de que existiera ningún libro de registro. De aquellos 138, 52 ya no están en la app.

## Qué dice ahora

Hoy hay 548 sitios en 102 ciudades. Cada uno tiene una descripción corta en todos los idiomas, el plato por el que se lo conoce, su lugar en las dos escalas de sabor y enlaces a las páginas que hay detrás. Las listas de descartados reúnen 797 sitios de esas mismas ciudades, más de los que muestra la app.

El script de comprobación sigue ejecutándose con cada cambio. No pasa un sitio con poca confianza y menos de dos fuentes distintas para su sabor. Tampoco uno cuya prueba de que «está abierto ahora» sea más de un año anterior a la fecha de la investigación. Nada de eso hace que las descripciones sean ciertas por sí solo. Hace que cada frase señale las palabras de las que salió, para que, cuando una esté mal, cualquiera pueda averiguar por qué.

Tres de los sitios de Macao que quité esa noche han vuelto. El plato estrella de Castiço es ahora el guiso de cerdo con almejas. Y si vas a Kau Kee, la app te dirá que el caldo es claro y lleva hierbas.

[Insaeng Matjip es gratis]({app}) para tus primeros 30 restaurantes, y puedes consultar los sitios verificados y sus fuentes sin pagar. Cada sitio tiene un botón que dice que la información está mal. Si una frase te suena mal, ese es el que hay que tocar.
