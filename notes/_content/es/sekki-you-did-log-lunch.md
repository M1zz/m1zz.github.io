---
title: Registraste el almuerzo. El teléfono de tu amigo decía que no.
description: En un diario de comidas compartido con amigos, un espacio vacío dice algo de una persona. El mío lo decía cada vez que fallaba una subida.
---
"Leeo hasn't logged any food today" (Leeo no ha registrado ninguna comida hoy). Debajo de esa línea hay un botón que dice Nudge (dar un toque). Lo pulsas y la app le manda a Leeo un pequeño empujón por la comida que no ha registrado.

Ahora supón que Leeo sí la registró. Tomó la foto a las 12:40, en un restaurante sin señal, y está en su propio diario con un aspecto perfectamente normal. La foto nunca salió de su teléfono. Nada en ninguna de las dos pantallas lo dice.

Hago [Sekki]({app}), un diario de comidas hecho de fotos. Sekki significa en coreano las tres comidas del día. Tomas una foto antes de comer y el día se va llenando solo. También puedes conectarte con amigos, ver las comidas de los demás y animarse entre todos. Mientras el diario era solo para ti, un hueco era solo un hueco. En cuanto los amigos pudieron verlo, un hueco significaba que no habías hecho algo, y mi app repartía huecos con mucha soltura.

![Una foto de almuerzo que no llega a enviarse, vista en el teléfono de un amigo con la regla antigua y con la nueva]({img}/nudge.gif "Un dibujo, con el texto real de la app y sus reglas de envío antigua y nueva. La comida es de muestra.")

## Almuerzos a medianoche

Los primeros problemas que arreglé fueron los que se podían ver.

En julio rehíce la función de compartir para que funcionara sobre iCloud. Hasta finales de agosto, cada comida en la pantalla de un amigo se había comido a las 12:00 AM. La app estaba enviando la hora de la subida, que ya de por sí era lo que no había que enviar, y el teléfono del otro extremo ni la leía. Mostraba la fecha de la comida como si fuera una hora, y una fecha sin hora es medianoche.

Las fotos también salían recortadas. La tarjeta tenía una altura fija, y la imagen se ampliaba hasta llenarla, así que desaparecían la parte de arriba y la de abajo.

![La misma tarjeta de comida antes y después del 31 de agosto]({img}/crop.png "Reconstruida con las medidas del código, con una foto de muestra. Una imagen cuadrada perdía unas dos quintas partes de sí misma.")

El 31 de agosto las fotos recuperaron su propia forma, y la hora pasó a ser el momento en que de verdad tomaste la foto. En los registros más antiguos, para los que nunca se había enviado la hora real, la tarjeta ahora no pone la hora. Lo prefiero a la medianoche.

Esas eran respuestas equivocadas, y una respuesta equivocada al menos se ve rara. Nadie come bibimbap a medianoche todos los días sin falta. Una comida que falta no se ve rara en absoluto.

## Enviado, o eso creía

Cuando guardas una comida, Sekki apunta ese día en una lista corta de cosas por enviar. Cinco segundos después las envía.

El código antiguo tachaba primero todo lo de la lista y luego intentaba enviar. Si el envío fallaba, escribía una línea en un registro que nadie que usara la app iba a ver jamás, y pasaba a anunciar que la subida estaba completa. Además, la lista solo vivía en la memoria, así que cerrar la app en mal momento tenía el mismo efecto.

Había una versión aún más silenciosa. Si la app todavía no había confirmado qué cuenta de iCloud estabas usando, el paso de envío simplemente regresaba sin hacer nada. La parte que lo había llamado lo tomaba como un éxito.

El lado de la lectura cometía el mismo error desde la otra dirección. Si el teléfono de tu amigo no podía cargar tus comidas, rellenaba esos días como vacíos. De modo que una mala conexión en cualquiera de los dos teléfonos salía como la misma frase, la de que tú no habías registrado nada.

## Un error estaba encubriendo a otro

Arreglé todo eso el 19 de octubre. Lo que me sorprendió fue cuánto tiempo podría haber seguido oculto, y el motivo era otro error, arreglado menos de un día antes.

En agosto había cambiado la manera en que la app decide qué enviar. Antes enviaba siempre los últimos tres días, así que si corregías una comida más antigua tus amigos nunca veían el cambio. La versión nueva sacaba una huella de cada día, un número calculado a partir de sus comidas, notas y fotos. Si el número de un día era distinto del que se guardó la última vez, ese día había cambiado y había que enviarlo.

La herramienta que usé para sacar esos números da a propósito resultados distintos cada vez que arranca una app. Está documentado, y es algo bueno para aquello para lo que fue creada. Para un número que quieres guardar y comparar mañana, no sirve. Después de cada reinicio, todos los días parecían cambiados. En un teléfono real con 44 días de comidas, la primera foto nueva volvía a enviar los 44.

Es un desperdicio terrible. Pero también significaba que una foto que había fallado el lunes era arrastrada con todo lo demás la siguiente vez que reiniciabas la app y registrabas algo. El desperdicio estaba escondiendo la pérdida.

![Cuatro versiones de la regla de envío, aplicadas a la misma foto perdida]({img}/retry.png "Reescribí las cuatro versiones como un pequeño script y las ejecuté en las mismas situaciones. La tercera existió solo unas horas.")

Mira la tercera columna. En la madrugada del 19 de octubre hice que las huellas se mantuvieran iguales entre reinicios, y el desperdicio desapareció. Con solo ese arreglo puesto, una foto que fallaba desaparecía para siempre de la vista de tus amigos, a menos que por casualidad cambiaras otra cosa de ese mismo día. El segundo arreglo entró esa noche, y la siguiente versión salió después de los dos.

Ahora la lista se guarda en el teléfono, y un día que falla vuelve a ella. Basta con abrir la app para intentarlo de nuevo. Y cuando el teléfono de tu amigo no puede cargar tus comidas, dice que no pudo cargarlas y ofrece reintentar.

## Huecos que tendrían que haber estado

Esa misma noche repasé el resto de lo que ocurre entre dos personas, y una parte era el problema contrario. Cosas que deberían haber desaparecido seguían ahí.

Borrabas una comida de tres y tus amigos seguían viéndola, porque la app enviaba las dos que quedaban y nunca mencionaba la tercera.

Eliminar a un amigo era más extraño. En Sekki, una amistad son dos notas, una escrita por cada persona, y solo puedes tocar la tuya. Para eliminar a alguien, la app borraba tu nota. La suya seguía ahí, diciendo todavía "amigo". Mi app veía una nota de esa persona sin respuesta tuya, y sacaba la única conclusión que conocía.

![Lo que muestra mi teléfono cuando elimino a un amigo, antes y después]({img}/unfriend.png "La regla de la app para leer las dos notas. Un recuadro naranja es lo que recibí por eliminar a alguien.")

Eliminabas a una persona y, la siguiente vez que la pantalla se actualizaba, esa persona te estaba pidiendo ser tu amiga. Así que ahora tu nota no se borra. Se cambia para que diga que no. No tener respuesta y haber dicho que no se parecen cuando lees el código deprisa, y no podrían estar más lejos si eres tú quien lo dijo.

El trabajo de ese día añadió también lo que tendría que haber estado desde que la gente pudo ver las fotos de los demás y escribir debajo: bloquear, denunciar y una invitación que puedes enviarle a alguien que todavía no tiene la app.

## Todavía lo decía, a veces

Cuando comprobé cada afirmación de este artículo con el código, resultó que la frase del principio no estaba arreglada del todo. La primera versión del artículo terminaba reconociéndolo. La versión 2026.52.3 de la app lo arregla, así que ahora cuento qué quedaba pendiente.

![La pantalla de amigo cuando fallaba la carga, antes del arreglo, con dos mensajes que se contradicen]({img}/still.png "Dibujado a partir del código anterior al arreglo. Los dos mensajes se decidían por separado, y solo uno de ellos sabía que la carga había fallado.")

Si tu amigo abría tu página y no cargaba nada, el centro de la pantalla lo reconocía. Pero la línea de arriba se decidía por su cuenta. Solo comprobaba si tenía alguna de las comidas de hoy, y no tenía ninguna. Así que las dos convivían en una misma pantalla: la primera decía que no habías registrado nada, con un botón de Nudge, y la segunda decía que la app no tenía ni idea. Ahora la primera línea aparece solo cuando tu día se ha cargado de verdad y no hay nada en él.

Había otro caso que tardaba más en notarse. Para ahorrar datos, el teléfono de un amigo conserva lo que ya ha visto. Los días de hace más de tres días se quedaban como estaban, incluidos los vacíos, porque yo había dado por hecho que el pasado no cambia. Pero una foto que llega tarde cambia el pasado. Ahora, cuando tu amigo vuelve a mirar un día vacío, su teléfono pregunta otra vez, como mucho una vez al día, hasta que ese día tiene más de un mes.

El último estaba en el lado del envío. Para entonces la lista ya se guardaba en el teléfono, pero cada día se seguía tachando justo antes de enviarlo, así que si la app se cerraba a la mitad, ese día se podía perder. Ahora un día sale de la lista solo cuando se sabe que ha llegado.

Los tres venían de la misma costumbre que el primer error. Cada vez que el código no estaba seguro, anotaba la respuesta que tenía más a mano.

![Sekki hoy, con las comidas de un día y una comida abierta]({img}/app.png "La app de hoy con comidas de muestra.")

[Sekki]({app}) está en el App Store, y registrar comidas y compartirlas con amigos es gratis. Si un amigo te da un toque por un almuerzo que ya registraste, por favor no te enfades con él. Puede que la foto todavía no haya salido de tu teléfono. Abre la app cuando tengas señal y se enviará.
