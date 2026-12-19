---
title: La nota que borré volvió
description: Mi app de diario advertía que una nota borrada no se podía recuperar. Y luego la recuperaba. Había dos razones, y yo ya me había topado con las dos.
---
Cuando borras una nota en mi app, primero se detiene y pregunta. "¿Borrar esta nota?" Debajo, en letra más pequeña: "Una vez borrada, no se puede recuperar". Pulsas Borrar y la nota desaparece.

Hasta el 15 de diciembre, la app podía deshacerlo de todos modos. Cerrabas la app, la abrías de nuevo, y la nota de la que te habías librado podía estar en la lista, donde siempre había estado.

La app es [Mochimo]({app}), un diario que llevas conversando con un pequeño personaje. La gente lo usa para anotar lo que no salió bien: la alarma que apagó, el bocado de medianoche. Es el tipo de nota que alguien podría querer que desapareciera, y es el tipo que yo estaba trayendo de vuelta.

![La pantalla de notas, con un menú de tres puntos en cada nota]({img}/notes.png "La lista de todo lo que has escrito, llena de notas de ejemplo. Borrar está detrás de los tres puntos.")

Había dos caminos distintos para que pasara. Me había topado antes con cada uno de ellos, en otra parte de la app, y allí lo había arreglado.

## Una nota vive en dos lugares

La nota que ves en la pantalla es una copia en la memoria de trabajo del teléfono. La de verdad está en un archivo. Cuando cambias algo, la pantalla cambia primero y el archivo se pone al día después.

El sistema de almacenamiento de Apple hace ese segundo paso por ti. No le dices que guarde. Nota que algo cambió y lo escribe un momento después. Mi app dependía de eso en todas partes desde que la rehice.

Un momento después está bien, salvo que la app deje de existir dentro de ese momento. Puede fallar y cerrarse. El sistema puede cerrarla para liberar memoria. Puedes cerrarla tú deslizando. Lo que estuviera esperando a ser escrito se pierde, y nada te avisa.

![Una nota borrada en pantalla pero todavía en el disco cuando se cierra la app, y los mismos pasos tras el arreglo]({img}/comeback.gif "Un esquema de las dos copias, antes y después del arreglo.")

Con una nota que acabas de escribir, eso significa que la próxima vez no está. Con una nota que acabas de borrar, significa lo contrario. El archivo nunca se enteró del borrado, así que el archivo todavía tiene la nota, y el archivo es lo que lee la app al arrancar.

## Una regla de mayo de 2025

El segundo camino es más antiguo, y solo afecta a quienes llevan mucho tiempo con la app.

La versión 1 guardaba sus notas en un tipo de almacén. En mayo de 2025 pasó a otro más nuevo. Las notas antiguas tenían que venir también, así que un fragmento de código se ejecutaba cada vez que se abría la app. Comparaba los dos almacenes por identificador y copiaba todo lo que el viejo tuviera y el nuevo no. Si lo ejecutas dos veces, nada se copia dos veces. Era una regla sensata para una mudanza.

También se ejecutaba para siempre. El almacén viejo nunca se vació, y el código nunca dejó de mirarlo. Así que piensa en lo que significa "el almacén nuevo no tiene esta nota" un año después. Podría significar que la nota aún no se ha mudado. También podría significar que la borraste anoche. La regla no sabe distinguirlos, y trata ambos casos como el primero.

Copié la regla vieja y la nueva a un pequeño script y las ejecuté con las mismas tres notas.

![Una tabla de tres notas antiguas con la regla vieja y la nueva, una de ellas borrada]({img}/rules.png "Las dos reglas tal como están en el código, pasadas a un script. Con la vieja, la nota B vuelve en cada arranque, por muchas veces que la borres.")

Una nota escrita en la versión 1 no se podía borrar de ningún modo en la versión 2. Podías quitarla cuantas veces quisieras, y volvía a estar ahí la siguiente vez que abrías la app.

## En septiembre ya lo sabía

Lo curioso es que el 28 de septiembre escribí el problema con palabras claras.

Ese día añadí en los ajustes un botón que lo borra todo. Pregunta dos veces y te hace escribir una palabra antes de seguir. Al principio del archivo que hace el borrado hay una advertencia que me dejé a mí mismo. Dice que, si no se vacía también el almacén viejo, el código de copia traerá de vuelta las notas antiguas en el siguiente arranque. Y luego dice: que una nota borrada vuelva a la vida es el peor fallo que puede tener esta función.

Así que borrarlo todo vacía también el almacén viejo. Era el arreglo correcto para eso, y sigue funcionando así.

El botón de borrar una sola nota estaba ahí desde el 29 de julio. Tiene el mismo problema, a menor escala, por la misma razón. El commit de ese día no lo toca.

## Y la otra mitad en noviembre

El 25 de noviembre pasé un día leyendo la app entera en busca de lugares donde pudiera cerrarse o perder algo. Ese día no podía leer los informes de fallos, así que leí el código.

Una de las cosas que encontré fue el guardado. La nota de esa mañana en la lista dice que en ningún punto de la app se pide guardar, así que todo lo escrito justo antes de que la app muera se pierde. Añadí una pequeña función que escribe en el archivo de inmediato y la llamé en todos los sitios donde introduces algo: al terminar una conversación, al editar una nota, al añadir una meta, y así.

![Una lista de ocho acciones y el día en que cada una empezó a guardar de inmediato]({img}/saves.png "Contado a partir de los tres commits. Siete acciones recibieron el guardado inmediato el 25 de noviembre, y borrar lo recibió tres semanas después.")

Esa mañana incluso abrí la función de borrar. Allí vivía otro error, por el que la app podía cerrarse si otra ventana ya había quitado la nota, y añadí una línea para evitarlo. La línea que guarda fue a otros siete lugares y no a ese.

El comentario de la nueva función dice "lo que el usuario escribió se escribe en el acto". Todo en las notas de ese día trata de perder palabras. Borrar no es escribir. Pero un borrado es un cambio como cualquier otro, y espera en la misma cola.

## 14 de diciembre

Una ronda de pruebas terminó el 14 de diciembre con un veredicto de no apto. Una de las razones era una nota borrada que había vuelto.

El arreglo entró a las dos de la madrugada del 15, y cerró las dos puertas a la vez. Borrar una nota ahora guarda de inmediato. Y el código de copia se ejecuta una vez. Cuando termina, deja una marca y no vuelve a abrir el almacén viejo.

Había un caso incómodo. Quien actualice desde la regla vieja todavía no tiene marca, y puede que ya haya borrado notas antiguas. Si el código nuevo simplemente copiara todo una última vez, las traería de vuelta como acto final. Así que razona de esta manera. La copia original se guardó toda de golpe. Si en el almacén nuevo hay aunque sea una nota antigua, la mudanza ya ocurrió, y lo que falte falta porque lo borraste. En ese caso no copia nada y deja la marca.

La prueba que escribí para eso tiene dos líneas. Con las notas antiguas A y B y un almacén nuevo vacío, copia ambas. Con B presente y A ausente, no copia ninguna.

Debo ser sincero en una cosa. El commit nombra las dos causas, y no tengo registro de con cuál se topó la prueba en realidad. Las dos eran agujeros de verdad, y las dos producen exactamente este síntoma.

## Diecinueve meses

![Seis fechas de mayo de 2025 a diciembre de 2026]({img}/dates.png "Del registro de commits.")

La regla que causó la mitad de esto se escribió en mayo de 2025 y era razonable para aquella semana. Falló por seguir de guardia cuando la mudanza ya había terminado. En septiembre estuve a una pantalla de dar con ella, y en noviembre, a una línea.

Las dos veces el arreglo fue al lugar donde había aparecido el problema, y ahí se quedó. En septiembre, la pregunta que lo habría descubierto era quién más borra. En noviembre era qué más, aparte de escribir, cambia el archivo.

Mientras escribo esto, el arreglo tiene unos pocos días, así que puede que la versión de la tienda aún no lo tenga. [Mochimo se puede descargar gratis]({app}), con espacio para tres metas antes de necesitar Pro. El cuadro que pregunta antes de borrar sigue diciendo lo que decía, que una nota borrada no se puede recuperar. Desde el 15 de diciembre, la app está de acuerdo.
