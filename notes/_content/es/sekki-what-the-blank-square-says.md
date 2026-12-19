---
title: Quité todas las casillas vacías de mi diario de comidas. Después devolví cinco.
description: En julio decidí que los huecos vacíos eran lo que hacía que la gente abandonara un diario de comidas. En los cinco meses siguientes los huecos fueron volviendo, y tuve que averiguar cuáles estaban permitidos.
---
Imagina una casilla dibujada para la cena del jueves, sin nada dentro. El jueves comiste algo. Simplemente no lo fotografiaste. Una semana después la casilla sigue ahí, teñida de rojo y con un borde rojo, y si usas VoiceOver te dice que ahí fue donde se rompió tu racha.

Esa casilla estuvo en mi app hasta julio. Hago [Sekki]({app}), un diario de comidas hecho de fotos. Sekki significa en coreano las tres comidas de un día, y lo llevas fotografiando lo que comes. Este texto trata de los huecos vacíos que tiene: de cómo decidí que eran el problema, los quité todos y luego pasé el resto del año dejando volver a algunos.

## Lo que dice un hueco

La nota de diseño que escribí en julio enumera tres razones por las que la gente abandona un diario de comidas. El perfeccionismo: si no puedes llenarlo todo, para qué llenar nada. Evitar los días malos: los días en que más comiste son los que menos quieres tener registrados. Y el simple cansancio de registrar.

Después nombra la causa que quería atacar. La cuadrícula dibujaba las casillas que se suponía que debías llenar antes de que las llenaras. Así que una casilla vacía se leía como un fracaso, y la nota dice que ningún color más suave cambiaría eso mientras la casilla existiera.

Dejé escrito el razonamiento. No dejé escrito de dónde venía. El commit dice que el cambio se apoya en investigación sobre por qué la gente deja de registrar lo que come, y ahí se detiene.

## Quitarlas

El primer paso llegó el 24 de julio, y fue el más directo. Hasta entonces un día solo contaba para tu racha si estaban el desayuno, el almuerzo y la cena. Dos comidas registradas eran una racha rota. Desde ese día, una comida bastaba para conservar el día.

El rojo también se fue. La casilla del día en que se rompía tu racha tenía un fondo rojo pálido y un borde rojo sólido, y VoiceOver la leía como "Tu racha se rompió aquí". Pasó a ser la misma casilla gris punteada que cualquier otra vacía, y la etiqueta hablada pasó a ser "Sin registrar, se retoma con tu próxima entrada". En las estadísticas, "racha más larga", que puede volver a caer a cero, se sustituyó por "días registrados", que solo puede crecer.

Dos días después se fue la cuadrícula. La pantalla de inicio se convirtió en un feed: solo lo que habías registrado, en orden de hora, sin dibujar nada por lo que no. Si el jueves no registraste nada, el jueves no estaba en el feed. La cuadrícula se quedó detrás de un ajuste, para quien la quisiera.

![La misma semana en la cuadrícula antigua, en el feed de julio y en la tira de fotos de hoy]({img}/week.png "Un dibujo con una semana inventada y las fotos de muestra de la app. Las reglas de lo que enseña cada versión salen del código.")

Pensé que esa era la respuesta. En el feed no había nada que se pudiera leer como un fracaso, porque no había nada que no estuviera hecho.

## La primera que volvió

Pasaron cinco semanas antes de que volviera a dibujar una casilla vacía.

El problema de un feed de cosas terminadas es que no te recuerda nada. La comida que estás a punto de hacer no está ahí hasta que la has comido, y para entonces puede que no la hayas fotografiado. El 1 de septiembre añadí lo que el código llama ghost (fantasma): un hueco punteado para la comida que viene.

Sigue unas reglas que dejé escritas en el commit. Aparece una hora antes de la hora de comida que fijaste y se queda hasta dos horas después. Muestra una sola comida cada vez, la primera que esté abierta. Está en el feed exactamente en el lugar donde iría la comida una vez registrada, así que tomar la foto lo llena donde ya está. Si lo tocas, se abre la cámara para esa comida. Y si pasa la hora, desaparece.

![Un hueco punteado para el almuerzo aparece antes de la hora de comer y se llena o desaparece]({img}/ghost.gif "Un dibujo del feed, con la ventana real del fantasma: de una hora antes a dos horas después. La app dibuja el hueco con una línea de puntos.")

El commit da la razón de esa última regla en una frase. No deja atrás los fallos pasados, para que no se forme un montón de huecos vacíos que añada presión. Un hueco vacío sobre la próxima hora es una invitación. El mismo hueco, conservado cuando la hora ya pasó, es otra vez la casilla roja.

## Siete días de puntos

La segunda puso a prueba esa línea, y no estoy seguro de que la pasara.

El 17 de octubre añadí una tarjeta en lo alto del feed. Era una pequeña cuadrícula de puntos: las comidas que habías elegido cuidar, en vertical, y los últimos siete días, en horizontal. Un punto relleno por cada comida que registraste. Un punto gris por cada una que no. En la versión de hoy, las comidas que faltan del día en curso llevan en cambio un contorno punteado, porque el día no ha terminado. Encima había un recuento de los días en que estaban todas las comidas elegidas.

La razón está en un comentario del código. El feed solo muestra lo que registraste, así que si estás comiendo con regularidad tiene que verse en otro sitio. Es verdad. Pero una cuadrícula de comidas por día, con gris donde no, y un recuento de días completos es la cuadrícula de julio con casillas más pequeñas.

El 4 de noviembre la tarjeta pasó a estar oculta por defecto. Todavía puedes abrirla con un botón, y la barra de objetivo que la acompañaba se quitó. El commit enumera los dos cambios y no dice por qué.

## Un calendario de lo que comiste

El tercer regreso fue un calendario, el 20 de noviembre. Los días en que comiste muestran una foto de la comida de ese día en lugar de un número. En lo alto de la pantalla de inicio, una tira muestra los últimos siete días de la misma manera.

![La tira de fotos de siete días en la pantalla de inicio de Sekki hoy]({img}/strip.png "Con las comidas de muestra de la app, todos los días de esta semana tienen foto.")

Las reglas de los cuadros vacíos de la tira están en un comentario al principio de su archivo, y son la declaración más clara que he hecho de toda la idea. Un día pasado sin nada es un cuadro gris y callado, sin nada que diga que te lo saltaste. Hoy, si sigue vacío, no es un día vacío. Es un hueco por llenar, dibujado como un contorno con una cámara dentro. El comentario dice que la gracia está en que, al abrir la app, ves la foto de ayer y, a su lado, sitio para una de hoy.

Esa es la distinción que llevaba buscando a tientas desde septiembre, puesta por escrito. Un hueco en el pasado es un hecho, y la app no debería decirlo más alto que cualquier otro hecho. Un hueco en el presente es un sitio donde poner algo.

## Tres casillas el primer día

En diciembre volvieron dos más, y las dos eran casillas en el sentido más simple.

El 3 de diciembre añadí una pantalla para el primer arranque. Muestra una tarjeta de hoy con tres casillas, desayuno, almuerzo y cena, y te pide que toques cada una y tomes una foto. Cada foto recibe el mismo sello de fecha y hora que tendría una entrada real. La idea es enseñar cómo se llena un día, así que las casillas están vacías a propósito. Estas fotos de práctica no se guardan. En la última página puedes fotografiar la comida que de verdad estás a punto de hacer, o dejarla para más tarde.

Esa es la promesa original de la cuadrícula, tres casillas que se llenan hasta formar un día, mostrada una sola vez, como algo que haces y no como algo que debes.

## La casilla que alguien pidió

El último regreso no fue idea mía. El 14 de diciembre trabajé en una petición que había llegado con los comentarios. La persona quería una manera más fácil de añadir fotos de los días que se le habían pasado: tocar una fecha en el calendario, tocar desayuno, almuerzo o cena, y añadir la foto enseguida.

Hasta entonces, quien usaba la versión gratuita solo podía abrir días pasados en el calendario si ese día había comido algo. Un día vacío de un mes anterior no se podía abrir de ninguna manera. Así que el pasado no estaba solo callado. Estaba cerrado.

Ahora, al abrir un día, arriba aparece "Add a photo" (añadir una foto), con una fila para cada desayuno, almuerzo o cena que aún no tenga foto. Para hoy, solo aparecen las comidas cuya hora ya ha pasado. Para un día pasado, la hoja se abre primero en tu álbum de fotos, porque no vas a fotografiar ahora una comida del martes.

Eso es una lista de comidas que faltan, y en julio la habría quitado. La diferencia está en quién la pidió y en dónde vive. Aparece cuando abres un día para llenarlo. No te espera en la pantalla de inicio.

## Las reglas a las que llegué

Mirando atrás las cinco, puedo escribir qué decidió qué huecos vacíos se quedaban.

![Fechas en que se quitaron huecos vacíos y fechas en que volvieron]({img}/dates.png "De los commits, de julio a diciembre.")

- Un hueco sobre el ahora se puede mostrar. Un hueco sobre el pasado no se conserva en la pantalla principal.
- Los días pasados que están vacíos son grises, igual que cualquier otro fondo. Nunca rojos, nunca en tu contra.
- Contar lo que no hiciste va detrás de un botón que eliges pulsar.
- Mostrar lo que falta está bien cuando has venido a llenarlo.

El 5 de diciembre escribí una versión de esto en un commit sobre los recordatorios diarios de las reglas de dieta: cuidar, no vigilar, y sin puntuaciones, sin avisos por quedarte corto, sin comprobaciones posteriores. Es la misma idea en otra parte de la app.

No todo está ordenado. Las estadísticas siguen mostrando una racha actual, aunque ahora baste una comida para conservarla. La cuadrícula antigua sigue ahí, detrás de un ajuste. Y no puedo decirte, por lo que consta, en qué investigación se apoyaba la nota de julio, solo a qué conclusión llegó.

La casilla vacía del jueves del principio de este artículo ya no existe. Si abres [Sekki]({app}) un viernes, el jueves es un cuadro gris en una tira, y tienes que tocarlo y entrar para descubrir qué faltaba.
