---
title: ¿Cuándo debería una app volver a preguntar?
description: Mi app de diario pregunta cómo te fue con eso en lo que te atascaste. Durante tres meses y medio lo preguntó todos los días, respondieras lo que respondieras.
---
Un amigo te pregunta cómo te fue con eso en lo que estabas atascado, y le dices que se te olvidó. Es una buena conversación. Ahora imagina al mismo amigo preguntando otra vez a la mañana siguiente, y a la siguiente, sin recordar lo que dijiste. Al final de la semana lo estarías evitando.

Mi app hizo eso desde el 28 de julio hasta el 14 de noviembre.

La app es [Mochimo]({app}), un diario que llevas conversando con un pequeño personaje. Su frase más importante es una pregunta: "How did that go?" (¿cómo te fue con eso?). Es lo que dice el personaje cuando abres la app y hay algo que anotaste como atascado y a lo que nunca volviste. He cambiado cuáles son las respuestas, qué hacen y cuándo vuelve la pregunta, cinco veces. Cada cambio trataba de lo mismo: con qué frecuencia puedes preguntarle algo a alguien antes de que deje de ser amable.

![La pantalla de inicio, con una pregunta y cuatro respuestas para tocar]({img}/home.png "La pregunta tal como se ve ahora, con notas de ejemplo.")

## Por qué pregunta siquiera

La razón está en el commit del 28 de julio. Si anotas que algo no funcionó y después no pasa nada, la nota se endurece y queda como una entrada en una lista de fracasos. Alguien tiene que preguntar, o la historia no tiene final.

El mismo commit puso algunos límites. El personaje te cita con tus propias palabras, porque si la app te resume, las palabras pasan a ser de otro. No dice más de dos cosas cuando abres la app, ya que una pantalla llena de cosas que decir es presión por sí sola. Y si respondes que al final lo hiciste, la nota atascada no se sobrescribe. Se cierra, y se añade una nota nueva a su lado, para que la próxima vez que te atasques en el mismo punto haya constancia de cómo saliste.

Aquel primer día había tres respuestas: lo hice, todavía no y quizá más tarde.

## Tres respuestas, luego cuatro

Duraron hasta las diez de la mañana siguiente.

"Todavía no" escondía dos situaciones distintas. Si se te olvidó, la meta simplemente no estaba delante de ti. No hay nada en lo que escarbar, y una app que se pone a analizarlo se está inventando un defecto. Si lo sigues dejando para después, es otra cosa. Suele significar que aquello todavía es demasiado grande, y eso sí merece una conversación sobre cómo hacerlo más pequeño.

![Las tres respuestas del 28 de julio pasan a cuatro el 29 de julio, y lo que hace cada una]({img}/answers.png "Las respuestas del primer día y las de después. La columna derecha es el comportamiento actual.")

Así que "todavía no" se partió en dos, y solo "I keep putting it off" (lo sigo dejando para después) lleva a una conversación. "I forgot about it" (se me olvidó) recibe una respuesta corta y relajada, y la app pasa al día de hoy.

"Lo hice" también cambió. Se convirtió en "I did it, just didn't log it" (lo hice, solo que no lo anoté). El commit dice que hacerlo y no anotarlo es el caso más común de todos, y que la redacción anterior lo pedía como si estuvieras anunciando un logro.

## Un botón que no hacía nada

Once minutos después quité una respuesta de otra pantalla.

La primerísima vez que abres la app todavía no hay ninguna meta, y el saludo del personaje tenía dos respuestas debajo. Una era animarse a escribir algo, y la otra decía "Later" (más tarde). Había añadido "Later" para darle a la gente una salida. Al pulsarla recibías una frase del personaje y luego nada. Sin una meta, no había otra pantalla a la que ir.

El commit lo llama decoración, y dice que un botón que no hace nada te enseña a dejar de confiar en los botones. No pulsar nada ya es "más tarde". Desde entonces la primera pantalla tiene una sola respuesta.

Conservé "Maybe later" (quizá más tarde) en la pregunta de seguimiento, y dejé escrito por qué: esa sí hace algo. Cierra la pregunta para que la app no vuelva a preguntar esta vez.

"Esta vez" carga con mucho peso en esa frase.

## No estaba escuchando

Significaba hasta mañana. La regla que decidía si preguntar era corta. ¿Hay una nota marcada como atascada, anterior a hoy, que no se haya resuelto? Entonces pregunta por la más reciente. La única respuesta que resolvía una nota era "lo hice". "Se me olvidó" y "quizá más tarde" recibían una respuesta del personaje y no cambiaban nada que la regla pudiera ver. Cada mañana miraba la misma nota, la encontraba sin resolver y preguntaba.

Reconstruí en un script la regla antigua y las posteriores y les di la misma nota.

![Una cuadrícula de dieciséis días que se va llenando para mostrar cuándo pregunta cada regla]({img}/days.gif "Las tres versiones de la regla, copiadas del historial de la app y ejecutadas día a día para alguien que abre la app todas las mañanas.")

Supongamos que el primer día respondes "se me olvidó". Con la regla de julio te preguntan los dieciséis días. Tampoco había fecha final. Por una nota de hace un mes se habría preguntado exactamente igual.

Los commits de julio dicen más de una vez que la app no debe presionar, y que preguntar demasiado pronto es una forma de meter prisa. Después, durante tres meses y medio, el código repitió su pregunta todos los días. El commit que lo arregló, el 14 de noviembre, empieza con "no volver a hacer al día siguiente una pregunta ya respondida". El comentario en el código es más directo: si oyes una respuesta y vuelves a preguntar al día siguiente, es lo mismo que no haber escuchado.

## Una vez, luego tres días, luego nunca

La regla ahora lleva la cuenta, en cada nota, de cuántas veces se ha preguntado por ella.

- Cualquier respuesta cierra la pregunta sobre esa nota. La excepción es "quizá más tarde", que le permite a la app preguntar una vez más, tres días después.
- Si hay una nota más reciente sobre la misma meta, la antigua no se menciona nunca. La historia ya siguió adelante.
- Todo lo que tenga más de dos semanas se queda donde está.

![La cuadrícula completa: dieciséis preguntas con la primera regla, una o dos con la segunda]({img}/calendar.png "El último fotograma. Los cuadros son los días en que la app pregunta, y el número de la derecha es el total.")

El límite de dos semanas tiene en el código una razón propia. Si has estado fuera, una cola de preguntas atrasadas que salen una detrás de otra convierte a la app en alguien que te revisa la tarea.

Ese commit también cambió aquello por lo que se pregunta. Si tu nota atascada incluía un siguiente paso, algo como "dejar el teléfono en la sala a las 11:30", el personaje ahora cita eso y pregunta cómo va. El plan de ayer es mejor punto para retomar que el problema de ayer.

El 27 de noviembre escribí las primeras pruebas unitarias de la app, diecinueve, y seis tratan de esto. No el mismo día. No cuando la historia ya siguió adelante. Tres días de descanso tras "quizá más tarde". No después de una respuesta. No pasadas dos semanas. Primero la nota más reciente. La línea al principio del archivo de pruebas dice que comprueban si la promesa de no insistir está en la aritmética.

## La meta que nadie quería de verdad

La aritmética cubría las notas atascadas. No cubría las metas.

El cambio del 9 de diciembre vino de alguien que escribió. Había tecleado cualquier cosa como primera meta, y el personaje le preguntaba por ella todos los días. La manera de pararlo existía, pero había que ir al menú, entrar en la lista de metas y deslizar sobre la meta.

![La antigua ruta de cinco pasos para abandonar una meta y la nueva de dos]({img}/exits.png "La ruta de arriba es la que describe el commit de ese día.")

Así que ahora, cuando el personaje saca una meta a la que no has llegado, una de las respuestas es "Stop asking about this" (deja de preguntar por esto). Es la misma acción que soltar una meta desde la lista, con la misma confirmación antes, y tus notas sobre ella se quedan. No aparece el día en que sí lo hiciste, porque quedaría raro al lado de una felicitación.

Esa salida tenía un agujero. Seis días después lo tapó un arreglo surgido de una ronda de pruebas: una meta que habías soltado todavía podía aparecer en la pantalla de inicio. Si la habías cumplido ese mismo día, el personaje te felicitaba por ella. Si tenía una nota atascada abierta, la pregunta de seguimiento seguía llegando. La regla ahora comprueba primero que la meta siga siendo tuya. Es el par de filas de abajo en la cuadrícula.

## Lo que hace hoy

Una sola pregunta abierta a la vez. Pregunta una vez. Si dices que quizá más tarde, pregunta una vez más, tres días después. Pasadas dos semanas, o tras cualquier otra respuesta, o si has soltado la meta, la app no vuelve a mencionarlo. La nota en sí se queda en tu lista de notas.

A lo largo de los cinco cambios, la pregunta misma apenas se movió. Lo que cambió es lo poco que se hace, y que una de las respuestas ahora le dice que pare.

[Mochimo se puede descargar gratis]({app}), y en la versión gratuita caben tres metas. Si le dices que se te olvidó, lo dejará ahí.
