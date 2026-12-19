---
title: Estacionar una preocupación
description: Mi app le pedía a la gente que guardara una preocupación hasta las seis, y daba el motivo en una línea de letra pequeña. Al día siguiente reescribí los primeros cinco minutos.
---
Pon el pulgar en el extremo izquierdo de la línea de puntos y arrastra. El papel se abre detrás de las tijeras, el resguardo empieza a colgar, y notas un pequeño toque bajo el pulgar a cada décima parte del recorrido. Detente al sesenta por ciento y levanta el pulgar, y el ticket vuelve a cerrarse como si no hubiera pasado nada. Tienes que querer hacerlo de verdad.

![Un ticket rasgado hasta el sesenta por ciento vuelve a cerrarse, y luego uno rasgado más allá del ochenta y cinco por ciento se desprende]({img}/tear.gif "Dibujado con las reglas de la propia app sobre dónde empieza un corte, dónde aguanta y dónde no.")

Lo que has arrancado es una preocupación. Ya está estacionada, y vuelve a las seis.

[Worry Parking]({app}) es una app para iPhone pensada para esos pensamientos que dan vueltas y vueltas. Escribes uno, dices del uno al cinco cuánto ruido hace y lo estacionas. Hasta que llega tu Worry Time (la hora de preocuparte) de cada día, el texto aparece difuminado en su ticket, y el recordatorio solo dice qué plaza está lista, nunca lo que hay en ella. Entonces le dedicas quince minutos, respondes si aquello que temías pasó de verdad, y lo dejas ir, lo conviertes en un siguiente paso o lo estacionas otra vez.

Lo de rasgar no estaba en la primera versión. Tampoco había una respuesta de verdad a la primera pregunta que alguien podría hacerse, que es por qué demonios iba a ayudar esto.

## Una línea de letra pequeña

El primer commit es del 18 de septiembre, poco después de las tres de la tarde. Al abrir la app por primera vez te encontrabas con tres páginas. La primera saludaba. La segunda se llamaba «How it works» (cómo funciona) y tenía tres pasos numerados: escríbela, apárcala, ve a la barrera de salida. La tercera preguntaba a qué hora te gustaría preocuparte.

Al pie de la segunda página había una línea más, más pequeña que el resto. «Basada en el aplazamiento de la preocupación, una técnica de la terapia cognitivo-conductual (TCC).»

Esa era toda la explicación. La página te decía qué hacer, tres veces seguidas, y no decía nada de por qué. Para un temporizador estaría bien. Aquí, la app le estaba pidiendo a alguien que tomara lo que más le inquietaba, lo tecleara en un teléfono y luego no lo mirara hasta la tarde siguiente. «Es una técnica» es un motivo muy flojo para hacer eso.

Once minutos después añadí un ejemplo. Seguía una preocupación a lo largo de la app: «¿Y si mañana me quedo en blanco en la presentación y todos deciden que no doy la talla?». Se estaciona a las 11:40 de la noche con un volumen de cuatro. Sale a las seis de la tarde siguiente, y para entonces es un uno. Las páginas avanzaban solas cada cuatro segundos.

El ejemplo sigue ahí, y sí explica los pasos. Pero fíjate en lo que muestra. Una preocupación inventada pasa de cuatro a uno porque yo tecleé un cuatro y luego un uno. Te sientas a ver cómo le ocurre a otra persona.

## Tres razones, con nombres y apellidos

La tarde siguiente, el 19 de septiembre, salieron los tres pasos numerados y entró una página llamada «Why it works» (por qué funciona).

![Los tres pasos de la primera versión con una línea pequeña al pie, junto a las tres razones que los sustituyeron]({img}/pages.png "Redibujado a partir del código de la app, con el texto abreviado. El contorno amarillo es mío.")

Da tres razones, y cada una viene acompañada de la investigación en la que se apoya.

La primera tiene que ver con fijar una hora. Las preocupaciones aparecen en la cama, en la ducha, de camino a casa. La idea es que, si preocuparse tiene su propio hueco, el resto del día deja de ser para eso. Los psicólogos lo llaman control de estímulos. En los estudios que cita la app, las personas que trasladaron sus preocupaciones a un rato corto cada día pasaron menos tiempo preocupándose, y declararon menos ansiedad y menos problemas de sueño.

La segunda tiene que ver con escribir. Aquí los estudios encontraron que hacer un plan concreto evitaba que las tareas sin terminar se colaran en los pensamientos de la gente, y que cinco minutos de escritura antes de acostarse ayudaban a dormirse más rápido.

La tercera es la que explica la barrera de salida. Cuando personas con preocupación crónica llevaron la cuenta de aquello que les preocupaba, el 91 por ciento no se cumplió. Así que la app te lo pregunta cada vez, y lleva la cuenta.

Debajo de las tarjetas puedes abrir la lista de artículos, seis en total, de 1983 a 2020. Más abajo hay una frase que pone los artículos en su sitio: la investigación describe efectos promedio, los resultados varían de una persona a otra, y esto es una herramienta de autoayuda, no un producto sanitario ni un tratamiento.

Un promedio, eso sí, es algo raro para dárselo a una sola persona con una sola preocupación. Puedes creerte todos los artículos de la lista y seguir sin tener ni idea de si a ti te servirá de algo. Así que ese mismo commit añadió una segunda cosa.

## Ahora con una de las tuyas

Después de la explicación, la app dice ahora «Try it now» (pruébalo ahora) y te pide una preocupación que tengas en la cabeza. Una de verdad. No es una demostración que se tira cuando acaba la introducción. Va a la primera plaza y vuelve a tu Worry Time como cualquier otra.

Dices cuánto ruido hace. La estacionas. Entonces la app dice: «Respira una vez, despacio. Ahora mismo no hay nada que hacer al respecto». Durante unos dos segundos no te pregunta nada, y el botón Next sigue atenuado. Solo entonces aparece la pregunta: ahora que está estacionada, ¿cuánto ruido hace?

La respuesta arranca en el número que elegiste antes, el que sea. Si no la tocas, has dicho que nada cambió. Podría haberla hecho empezar un punto más abajo, y a mucha gente se le habría dicho que se sentía mejor.

Luego pregunta qué tal ha sido, y hay tres respuestas.

![Tres respuestas, un poco más ligera, más o menos igual, me ronda más, cada una con su propia contestación]({img}/answers.png "Las contestaciones de la propia app, abreviadas.")

Dos de las tres significan que la app no ha ayudado, al menos todavía, y tiene que ser capaz de escucharlo. Si está más o menos igual, te dice que es normal, y que el efecto suele acumularse a lo largo de días, no de minutos. Si la preocupación creció, la app dice que eso puede pasar cuando miras una de frente, y que no tienes que resolverla ahora. Ninguna respuesta te lleva a una pantalla alegre que ignore lo que acabas de decir.

La pregunta vuelve una vez más, cuando la primera preocupación ya ha salido por la barrera. Si te inquietó más mientras estaba estacionada, esa contestación termina diciendo que, si la preocupación se está interponiendo en tu día a día, hablar con un profesional puede ayudar de verdad. Tus respuestas aparecen más tarde en el registro, bajo «Your experience» (tu experiencia). Para entonces el promedio de los artículos ya tiene algo de compañía.

Hubo que mover una cosa pequeña para hacer sitio. La app necesita permiso para enviar recordatorios, y si la prueba lo hubiera pedido, un cuadro del sistema habría caído encima de la respiración lenta de alguien. La petición está ahora en la página donde eliges tu hora, antes de que empiece la prueba.

También puedes saltártelo todo. Hay un «Skip for now» (omitir por ahora) debajo del botón. No todo el mundo tiene una preocupación lista cuando se la piden, ni quiere teclearla en una app que conoció hace tres minutos.

## Una línea de puntos que no hacía nada

En aquella versión estacionaas una preocupación tocando un botón amarillo que decía «Park it» (estacionar).

Funcionaba como funcionan los botones. Mientras tanto, la app llevaba hablando de tickets desde el primer día. Los dibujaba en papel color crema con una línea de puntos y una muesca en cada extremo, y la línea de puntos no hacía nada. A última hora del 23 de septiembre el botón desapareció, y la línea pasó a ser la manera de estacionar.

Rasgar necesitó más reglas de las que habría imaginado a partir de rasgar papel. Tiene que empezar más o menos en el tercio izquierdo del ticket, para que un dedo que cruza por el medio sin querer no haga nada. Solo avanza: echa el pulgar hacia atrás y el papel no se recompone debajo. Suelta antes del 85 por ciento y se cierra de golpe. Llega al 98 y se desprende sin esperar a que sueltes.

Tiene un coste, y es que arrastrar es más difícil que tocar. Para quien usa VoiceOver, el ticket entero actúa como un solo botón, y activarlo lo rasga. Con Reduce Motion (reducir movimiento) activado, el resguardo se desvanece en lugar de caer.

En la introducción, el corte recibió una página para él solo, entre escribir la preocupación y soltar el aire. Tu propia frase está impresa en el ticket mientras todavía lo tienes en la mano. Debajo hay un botón para volver atrás y cambiar las palabras. Una vez arrancado, la frase se difumina.

![El ticket estacionado con el texto difuminado, la barrera de salida a la hora de preocuparse y el registro de lo que pasó de verdad]({img}/app.png "Pantallas de la propia app, rellenas con preocupaciones de ejemplo.")

## Lo que puede prometer con honestidad

Desde entonces la app ha aprendido unas dos docenas de idiomas, y ahora puedes decirle una preocupación a tu reloj. Los primeros minutos siguen el orden en que quedaron aquella semana: por qué podría funcionar, un ejemplo, tu hora, y después una preocupación tuya y un ticket que rasgar.

Cada página hace un trabajo que las otras no pueden hacer. Los artículos pueden decirte qué les pasó a otras personas en promedio. El ejemplo te dice dónde están los botones. Ninguno de los dos puede decirte cuánto ruido hará tu propia preocupación a las seis, y la app no finge saberlo. Te pregunta antes, te pregunta después y apunta las dos cosas.

[Worry Parking]({app}) está en el App Store. Si lo que te da vueltas pesa más de lo que cabe en una plaza de estacionamiento, por favor, llévaselo primero a una persona.
