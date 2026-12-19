---
title: Escondí los beneficios para la salud en julio. Los borré en diciembre.
description: Mi app de luz solar salió con diecisiete consejos de salud llenos de porcentajes. Se fueron de la pantalla meses antes de irse de la app, y entre medias volvieron como las etiquetas de un ajuste.
---
Desde el 1 de diciembre, si abres los ajustes de mi app para elegir un objetivo diario, una de las cuatro opciones se llama “45 min - Lo mejor para la depresión”. La línea de abajo dice que es el tiempo de exposición más eficaz para aliviar los síntomas de la depresión. La opción de encima promete que te dormirás 23 minutos antes, con un 25% menos de cortisol.

Hice una captura de esa pantalla para la página del App Store. El 18 de diciembre lo quité todo y repetí la captura. Mientras escribo esto, ese cambio está en la próxima versión, que aún no ha salido.

![Las opciones de objetivo diario en la captura del 5 de diciembre, y la misma pantalla el 18 de diciembre]({img}/goal.gif "Capturas reales de la app, recortadas a la sección del objetivo.")

Hago [Photosynthesis]({app}), una app para iPhone que cuenta los minutos que pasas a la luz del día. Tu objetivo diario llena un pequeño sol de doce rayos y, cuando has estado afuera lo suficiente, está completo. Hasta este mes se llamaba Sunny Sunflower. Esto trata de las afirmaciones sobre salud que llevó encima durante casi un año, de cómo se fueron de la pantalla sin irse de la app, y de por qué importaba esa diferencia.

## Diecisiete consejos

La app salió por primera vez el 9 de febrero. El commit con el que se publicó enumera sus funciones, y una de ellas es “un sistema de consejos de salud, diecisiete datos científicos”. Una tarjeta de la pantalla principal mostraba uno al azar.

La mayoría eran suaves. La luz del día ayuda al cuerpo a producir vitamina D. La luz de la mañana ayuda a poner en hora el reloj biológico. Pero siete de ellos tenían dentro un número preciso o el nombre de una enfermedad.

![Siete de los diecisiete consejos, los que llevan una cifra o una enfermedad]({img}/tips.png "Abreviados a partir del texto en inglés de la app.")

La luz del sol baja el cortisol un 25%. Un escritorio junto a la ventana sube la productividad un 15%. Sesenta minutos de sol reducen la presión arterial sistólica un 11%. Suficiente vitamina D recorta los resfriados y la gripe un 40%. Las personas con insomnio duermen 51 minutos más. La calidad del sueño sube un 30%. Treinta minutos al día son eficaces para tratar la depresión estacional.

Nada en el registro dice de dónde salió cada número. Los consejos no tenían fuentes propias. En los ajustes había una lista aparte, “Beneficios de la luz solar para la salud”, con cinco filas de 10 a 60 minutos, y una sola línea debajo que nombraba cinco fuentes a la vez, de un pódcast a un estudio universitario, sin decir qué afirmación venía de cuál.

La app mide cuánto tiempo estuviste afuera. Nunca le ha medido el cortisol a nadie.

## Fuera de la pantalla

El 2 de julio la pantalla principal se simplificó. Tenía once secciones, y se quedó en seis. El commit dice que los consejos de salud, las horas de salida y puesta del sol, la lista de sesiones y el gráfico semanal pasaban a la pestaña del historial.

Los consejos nunca llegaron. Repasando el historial del proyecto, después de julio ninguna pantalla de la app los mostraba. La lista de diecisiete consejos seguía en el código, junto con una función para elegir uno al azar, y nada la llamaba.

Así que las afirmaciones se habían ido de la pantalla, y yo te habría dicho que se habían ido de la app. No era así. Estaban guardadas en un archivo, y lo siguiente que les pasó fue la traducción.

En octubre la app pasó del coreano a muchos idiomas. La traducción de una app para iPhone parte de un único catálogo con todos los textos que contiene el código, y los consejos estaban en el código, así que estaban en el catálogo. Para diciembre, cada consejo, y cada frase larga que llevaba debajo, se había traducido a 25 idiomas. Nadie podía ver ninguno.

![Dónde estaban las afirmaciones sobre salud, mes a mes]({img}/where.png "Línea continua: en pantalla o en la tienda. De puntos: en el código y las traducciones, en ninguna pantalla.")

La lista de los ajustes no se escondió nunca. “45 min - Lo mejor para la depresión” llevaba en los ajustes desde el 9 de febrero, en una sección debajo de los controles, sobre su línea de fuentes.

## De vuelta en la pantalla

El 1 de diciembre rediseñé la pantalla principal y los ajustes. Uno de los cambios fue el objetivo diario. Hasta entonces era un control deslizante con 24 posiciones, de 5 a 120 minutos. Veinticuatro opciones son muchas para una pregunta que la mayoría contesta una vez, así que pasaron a ser cuatro: 15, 30, 45 y 60 minutos.

Cuatro opciones necesitan cuatro nombres. El comentario que escribí ese día encima de ellas lo dice sin rodeos: pegar directamente a cada opción el motivo para elegirla, el efecto sobre la salud. Y un segundo comentario dice que el texto reutiliza las traducciones de la lista de efectos.

Ese segundo comentario es la razón práctica. La lista de efectos ya tenía filas para 15, 30, 45 y 60 minutos, ya en 25 idiomas. Usarlas hacía que la nueva pantalla de objetivos funcionara en todos los idiomas desde el primer día. Así que la lista de consulta del final de los ajustes desapareció, y sus filas se convirtieron en los cuatro botones de la parte superior de la sección del objetivo, con la frase de la depresión en el tercero.

Ese mismo día, las afirmaciones pasaron de ser algo que podías dejar atrás deslizando a algo que tenías que leer para elegir un objetivo. Con esa pantalla salieron cuatro compilaciones, entre el 3 y el 11 de diciembre, y el 5 de diciembre entró en un nuevo juego de capturas para la tienda.

## 18 de diciembre

El 18 de diciembre se fueron todas, en dos commits con cerca de media hora de diferencia.

Los cuatro objetivos describen ahora solo una cantidad de tiempo. 15 minutos es Quick (rápido), un respiro en un día ocupado. 30 es Everyday (de cada día). 45 es Relaxed (con calma). 60 es Plenty (de sobra). La línea que nombraba cinco fuentes se sustituyó por una que dice que la app no da consejos médicos y que hables con un médico si te preocupa tu salud.

También cambió el comentario que hay encima de los objetivos. Ahora dice que aquí no se escribe ninguna enfermedad, ningún tratamiento ni ninguna cifra de efecto, y cita la directriz 1.4.1 de App Review, la regla de Apple para las apps médicas y de salud que podrían dar información inexacta.

Dos notificaciones llevaban el mismo tipo de promesa desde febrero.

- “Con solo 15 minutos empieza a fluir la serotonina” pasó a ser “Hasta un paseo corto es un buen cambio de aires”.
- “Los minutos de sol de hoy te ayudarán a dormir mejor esta noche” pasó a ser “Hoy has tomado esta cantidad de minutos de sol”.

Y esta vez los diecisiete consejos, la función que elegía uno y todas sus traducciones se borraron, no se quedaron simplemente sin usar. El commit lo llama el código de consejos y recomendaciones de salud que no se usaba en ninguna pantalla.

El segundo commit fue el de las palabras clave del App Store, las palabras ocultas que ayudan a que la búsqueda encuentre la app. Desde octubre incluían palabras para la depresión y la depresión estacional en varios idiomas. En diciembre se les había sumado “therapy” (terapia) en inglés. Salieron de trece idiomas a la vez.

![Palabras clave retiradas el 18 de diciembre y las que las sustituyeron]({img}/keywords.png "De APPSTORE.md, el archivo a partir del cual se publica la ficha de la tienda.")

La captura se repitió esa tarde, en los 25 idiomas.

## Qué era la línea de puntos

A juzgar por la pantalla principal, las afirmaciones se habían ido en julio. Eso era falso por partida doble. La lista de los ajustes seguía ahí. Y los consejos, que de verdad habían desaparecido de todas las pantallas, seguían en el código, se seguían traduciendo y seguían a disposición de la próxima persona que quisiera un texto ya hecho.

Esa próxima persona fui yo, en diciembre, y el texto ya hecho era lo más cómodo del proyecto, porque ya estaba traducido. Esconder una frase hace que siga siendo barato traerla de vuelta. Borrarla es la única versión en la que no puede volver por accidente.

## Qué dice ahora

La app cuenta los minutos a la luz del día y te dice cuántos son. El objetivo es una cantidad de tiempo que eliges tú. La luz del sol sigue teniendo los efectos que tiene, y encontrarás mucho escrito sobre ellos. No encontrarás nada de eso presentado como un resultado de esta app.

Contar, el objetivo diario, los minutos de tu Apple Watch y tu historial son gratis en [Photosynthesis]({app}). Elige 15 minutos si tienes un día ocupado. Ahora se llama Quick, y eso es todo lo que promete.
