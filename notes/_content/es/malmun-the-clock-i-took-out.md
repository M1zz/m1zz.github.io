---
title: La app de idiomas que sabía qué hora era
description: Construí un banner que ofrecía el indonesio que ibas a necesitar a esa hora exacta. Toda la noche, todas las noches, tuvo exactamente una idea.
---
A las nueve de la noche, mi app de idiomas te sugería practicar una conversación en el vestíbulo de un hotel. Sugería lo mismo a las diez, a medianoche y a las tres de la madrugada. Si ya habías terminado esa conversación, le ponía una marca verde y seguía sugiriéndola.

Lo hizo durante nueve horas cada noche, toda la semana. La había construido para que fuera útil.

[Malmun]({app}) es una app para iPhone con la que se practican conversaciones triviales. Eliges una escena, alguien dice algo, tú escoges qué contestar, y la conversación toma un rumbo distinto según tu respuesta. Hoy cubre seis idiomas. En primavera solo cubría el indonesio, con cinco conversaciones que no tenían nada que ver entre sí.

![Un banner que sigue al reloj a lo largo de un día y se queda atascado en una escena desde las 21:00]({img}/banner.gif "Un dibujo del banner, no una captura de pantalla. Las escenas salen de ejecutar la regla del 9 de septiembre para cada hora de un miércoles.")

## Cien palabras

Las conversaciones llegaron primero, en abril. El 10 de mayo puse cien palabras a su lado, elegidas para un viaje de trabajo. Hola, por favor, cuánto cuesta, izquierda, derecha, la cuenta. Cada palabra venía con dos frases de ejemplo, y estaban ordenadas en tres niveles, con las imprescindibles arriba.

Una lista así da gusto recorrerla, porque se puede contar. El problema aparece cuando abres la boca. El indonesio tiene más de una manera de decir casi todo, y cuál es la correcta depende de quién tengas delante.

Así que las palabras que añadí al día siguiente venían casi todas por parejas. Hay una frase para tu jefe y una frase para tu amigo, marcadas como formal o informal. También añadí una forma de leerlas como un chat, la formal a la izquierda como si hablara otra persona, la informal a la derecha como si fueras tú.

![Tres parejas de frases en indonesio, la formal a la izquierda y la informal a la derecha]({img}/register.png "Tres de las parejas añadidas el 11 de mayo.")

Eso es mejor que una lista. Pero las palabras estaban en una parte de la app y las conversaciones en otra, y una pareja de frases no puede enseñarte a quién se las estarías diciendo.

## La respuesta incorrecta no es incorrecta

Aquí va una frase que cualquier principiante puede decir: «Jalan-jalan aja.» Significa «solo ando de paseo». La gramática está bien y un amigo asentiría al oírla.

Ahora díselo a un agente de inmigración que acaba de preguntarte, con toda formalidad, cuál es el motivo de tu visita.

![La escena de inmigración con una respuesta completa a un lado y una respuesta informal al otro]({img}/scene.png "Parte de la primera escena del día en Bandung, con las frases de la propia app.")

En la app, esa respuesta te trae más preguntas. ¿Cuánto tiempo se queda? ¿Dónde? La frase completa, con el motivo, el número de días y la ciudad, hace que te dejen pasar sin más. Una nota bajo la informal explica que «aja» es propio de una charla relajada, y que en ese mostrador suena un poco grosero.

Ninguna tarjeta de vocabulario puede decirte eso. Las palabras son correctas en los dos lados. Es el lugar lo que vuelve incorrecta una de ellas, así que el lugar tiene que estar en la lección. Esta escena viene del curso que escribí en septiembre, y el lugar es por donde empieza ese curso.

## Tres días, dieciocho escenas

El 9 de septiembre dejé de reunir conversaciones sueltas y, en su lugar, escribí tres días.

Está el primer día de un viaje a Bandung, desde el mostrador de inmigración hasta el hotel. Está el primer día en una oficina nueva, que empieza en el asiento de atrás de un mototaxi. Y está un fin de semana en un barrio, con un mercado, una barbería y un mercado nocturno. Cada día tiene seis escenas, cada escena tiene una hora y un lugar, y entre ellas hay pequeñas notas sobre cómo se llega de una a la siguiente.

![Tres días dibujados como líneas con seis escenas cada una, de las 07:30 a las 21:30]({img}/days.png "Las dieciocho escenas y sus horas.")

Me gusta lo que un día le hace a una lección. Nadie se acuerda de la unidad siete. Pero sabes lo que viene después de aterrizar en un aeropuerto, así que sabes por dónde vas en el curso sin que te lo digan.

Volví atrás y comparé la lista de palabras de mayo con estas escenas. De las cien palabras, 62 aparecen en algún punto de las dieciocho conversaciones. Entre las otras 38 están «izquierda», «derecha» y «todo recto». Resulta que en ninguno de mis tres días tienes que preguntar cómo llegar a un sitio.

## Así que añadí un reloj

En cuanto cada escena tuvo una hora, el siguiente paso parecía evidente. Tu teléfono también sabe qué hora es.

Dividí el día en seis franjas, le di a cada curso sus días de la semana y puse un banner en lo más alto de la pantalla de inicio. Ahora: miércoles, 12:10. Aquí tienes la comida de equipo, practícala. La línea de debajo decía que eran palabras que la gente usa de verdad a esa hora.

Fue más allá del banner. Una línea roja en el horario del día mostraba el momento presente, una insignia marcaba la escena que ocurría «ahora», y podías ordenar el curso para que empezara por la hora actual. En la cuadrícula semanal, la celda de esa hora tenía un borde rojo.

Había incluso una regla de reserva. Si ninguna escena caía en la franja actual del día, la app buscaba la más cercana.

## Nueve horas en el vestíbulo

Para este artículo tomé esa regla y la ejecuté para cada hora de una semana.

Cinco de las seis franjas del día duraban tres horas. La sexta se llamaba noche, e iba de las nueve de la noche a las seis de la mañana. De las dieciocho escenas, exactamente una caía dentro: el vestíbulo del hotel a las 21:30, donde preguntas en recepción por el día siguiente.

![Una semana de 168 horas con las nueve horas nocturnas de cada día marcadas]({img}/week.png "Un cuadrado es una hora. En rosa, cuando el banner tenía el vestíbulo del hotel y nada más.")

Son 63 horas de 168. Y como de noche siempre había una escena, la regla de reserva nunca se ejecutó. Estaba esperando una franja vacía, y no había ninguna.

El día era raro a su manera. El mostrador de inmigración es la primera escena del viaje, la que querrías dominar antes de aterrizar. La regla lo ponía en lo alto del banner durante quince minutos el sábado y quince el domingo, poco después de las nueve de la mañana. Entre semana nunca salía el primero, porque a las nueve el curso de la oficina también tenía una escena, y ganaba esa.

Nada de esto es un fallo. El código hizo lo que yo le había pedido. Lo que le había pedido era la pregunta equivocada. La hora del teléfono es la hora de quien aprende, y la hora de la escena pertenece al día de la historia. Alguien que aprende indonesio en un sofá de Seúl a las once de la noche no está en el vestíbulo de un hotel. Puede que vuele el viernes, y lo que necesita es inmigración.

## Quitarlo

El 19 de octubre, poco después de medianoche, quité el reloj. El banner, la línea roja, la insignia, el orden y la celda resaltada se fueron todos, junto con el código que elegía escenas según la hora. Se borraron más de ochocientas líneas, la mayoría traducciones de frases sobre el momento del día.

El commit enumera todo lo que se eliminó y no dice por qué. Lo que sí puedo decir es que el reloj nunca llegó al App Store. Los tres días sí, en la versión que salió al día siguiente.

Lo que quedó es la parte que no tiene nada que ver con el ahora. Las escenas siguen teniendo hora, porque un día necesita una forma. La cuadrícula semanal sigue ahí, y te cuenta algo que el reloj no podía.

![La cuadrícula semanal con escenas aprendidas y por aprender]({img}/grid.png "Un dibujo de la cuadrícula con un progreso inventado. El viaje a Bandung no tiene día de la semana, así que en la app tiene su propia fila debajo.")

Puedes ver en qué partes de la semana ya sabrías salir del paso hablando, y en cuáles no. Toca una celda y puedes practicar lo que ocurre ahí, a la hora que quieras.

## No hace falta empezar por el principio

Una tarjeta pequeña pasó por el cambio sin que nadie la tocara. Está al final de cada curso, y le lleva la contraria al horario que tiene encima. Dice que no tienes que empezar por el principio. Los días de verdad tampoco llegan en orden. Cada escena es una conversación por sí misma, y puedes abrir cualquiera sin haber hecho la anterior.

Creo que esa tarjeta tuvo la idea correcta antes que el resto de la pantalla. El horario está para que encuentres tu sitio dentro de un día. Qué parte del día necesitas es algo que solo sabes tú, y a la app le va mejor cuando te lo deja a ti.

Los tres días se pueden practicar gratis. Para encontrarlos, pon el indonesio como el idioma que estás aprendiendo.

[Malmun está en el App Store]({app}). Si tienes un vuelo a la vista, empieza por el mostrador de inmigración, sea la hora que sea.
