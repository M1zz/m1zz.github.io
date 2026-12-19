---
title: Tienes dos sartenes, pero un solo par de manos
description: Hice un temporizador de cocina que llevaba dos sartenes a la vez. Hicieron falta cuatro versiones más para entender bien a quien cocina.
---
Los espaguetis con ajo y aceite se hacen en unos quince minutos y casi sin ingredientes. También tienen un momento, cerca del final, en que hay que sacar la pasta del agua y retirar el ajo del fuego. Si cualquiera de los dos espera, la cena sale peor.

Las recetas no te preparan para eso. Están escritas como una lista, un paso detrás de otro, y los fogones no funcionan como una lista.

Hago [Geusaie]({app}), un temporizador de cocina para platos que necesitan dos sartenes a la vez. El nombre significa «mientras tanto» en coreano, como cuando dices: la pasta está hirviendo y, mientras tanto, haces la salsa. Ahora mismo dice una sola cosa cada vez, y sabe si esa cosa puede esperar.

![Dos pantallas de la app, una para cortar el ajo y otra para freírlo]({img}/app.png "Verde significa que no hay prisa. Rojo significa que no se puede dejar para después. Solo las sartenes tienen cuenta atrás.")

Llegar hasta ahí me llevó cinco versiones del mismo plato de pasta. Cada una de las cuatro primeras dibujaba un gráfico más ordenado que la anterior, y cada una se equivocaba con quien cocina.

## Todo al mismo tiempo

El primer commit es del 20 de julio, a las 4:33 de la tarde. Había tomado una receta real y la había convertido en un gráfico medido en segundos. Había una fila para la pasta, otra para la salsa y otra para terminar el plato. Donde dos barras quedaban una encima de la otra, esas cosas ocurrían a la vez.

Esa era toda la idea. Cocinar no es una línea, son varias líneas a la vez, y una app podía mostrarlas.

![El primer gráfico, con dos tareas para las manos que se solapan cerca del final]({img}/first-chart.png "Dibujado con los datos de la receta del primer commit.")

El gráfico acierta con la comida. El agua tarda cinco minutos, la pasta tarda ocho, y el ajo que empieza en el minuto ocho está listo cuando lo está la pasta. Pero fíjate en el 12:45. Estás removiendo el ajo, que se quema si lo dejas, y a la vez estás sacando una taza del agua de la pasta. El gráfico no ponía ninguna objeción, porque son dos filas distintas.

También se había dejado otra cosa. El ajo entra en la sartén en el minuto ocho, y nada en el gráfico dice que alguien lo haya cortado.

## Un par de manos

Cuarenta y ocho minutos después hice el commit de una regla nueva, y el mensaje empieza con ella: solo tienes un par de manos.

Dos sartenes pueden ir a la vez. Dos tareas para las manos, no. Así que las filas dejaron de ser partes del plato y pasaron a ser quién hace el trabajo. Una fila era para tus manos, en orden estricto, sin que nada pudiera solaparse. La otra era para las cosas que siguen sin ti, como el agua que se calienta o la pasta que se cuece. Añadí una comprobación que recorre una receta y detecta dos tareas de manos que se toquen.

Ahora cortar y picar tenían que ir en algún sitio, y cabían mientras el agua se calentaba. Fue la primera versión que parecía una persona cocinando, y no un plato que se cocina.

Después me pasé. La fila nueva tenía huecos, unos tres minutos en total, y los traté como un desperdicio. Catorce minutos después de la primera regla hice el commit de una segunda: las manos nunca deben estar quietas. Rellené los huecos con rallar queso, calentar los platos y sacar cosas del armario, hasta que el número de segundos con las manos vacías fue cero.

![La fila de tus manos en tres commits de la misma tarde]({img}/hands.png "Las barras pequeñas son echar la pasta y escurrirla. A las 5:35 ya no queda ni un segundo libre.")

En ese commit también le di a cada sartén su propia fila, de modo que un plato con dos sartenes tenía tres temporizadores, uno por sartén y uno para ti. Esa parte ha durado. El cero, no.

A la mañana siguiente le cambié el nombre al proyecto. Después de eso no hay ningún commit durante dos meses.

## Alguien tiene que encender el fuego

Cuando volví el 23 de septiembre, una de las cosas que eché en falta fue el fuego.

El gráfico decía que el agua se calienta de 0:00 a 5:00, como si lo hiciera sola. Alguien tiene que llenar la olla y encender el fogón. Así que cada tramo de tiempo que una sartén pasa sola tenía que empezar ahora con algo que hace una persona, y también escribí una comprobación para eso.

Ese mismo día fui a por la sensación de que te persiguen. Sin huecos en tu fila, siempre había un número bajando y siempre otra tarea detrás. Quité la cuenta atrás de lo que estuvieran haciendo tus manos y la sustituí por una barra que se va llenando, junto a palabras como «take your time» (tómate tu tiempo). Eliminé el aviso que te decía que una tarea de manos había terminado. Desde entonces, el teléfono solo te llama cuando una sartén está lista.

Ese día pasaron todas mis comprobaciones. Sin solapamientos, sin segundos de inactividad, sin nada que empezara solo. Sobre el papel era el mejor horario que había hecho, y lo sustituí antes de la mañana siguiente.

## El horario no sabía que ibas tarde

Todas las versiones hasta entonces tenían algo en común. Cada paso llevaba una hora escrita. Echa la pasta a los 5:00. Empieza el ajo a los 7:20. Escurre a los 12:40. La app se aferraba a un solo dato, el momento en que pulsabas inicio, y calculaba todo lo demás a partir de él.

Eso solo funciona si lo haces todo a tiempo. Pongamos que el agua hierve a los cinco minutos y tú sigues picando, así que la pasta entra dos minutos tarde. El gráfico no lo sabe. A los 12:40 te dice que escurras una pasta a la que le faltan dos minutos, junto a un ajo que te hizo empezar dos minutos antes de tiempo.

![El mismo plato con horas fijas y con el plan nuevo, cuando la pasta entra dos minutos tarde]({img}/late-pasta.gif "Arriba, las horas escritas en la receta del 23 de septiembre. Abajo, las reglas de planificación actuales de la app, ejecutadas para este artículo con la pasta echada tarde.")

Podías pausarlo, pero era un único reloj para todo, y tu sartén no se pausa.

Así que en la madrugada del 24 de septiembre quité las horas. Una receta en la app ya no dice cuándo ocurre nada. Solo dice qué va después de qué. La pasta entra después de que hierva el agua. Escurrir viene después de que la pasta esté hecha. La app mira lo que has terminado de verdad y cuándo lo terminaste, y calcula el resto a partir de ahí, una y otra vez, mientras cocinas.

La salsa se planifica hacia atrás. Está atada al momento en que sale la pasta, así que la app cuenta hacia atrás desde ahí para decidir cuándo debe entrar el ajo. Si la pasta va tarde, el ajo también va tarde, y eso es justo lo que quieres.

## Lo que puede esperar

Quitar las horas dejó una pregunta que había estado esquivando. Si todo puede moverse, ¿qué pasa cuando dos cosas te reclaman a la vez?

No son iguales. Si te paras a mitad de un diente de ajo y vuelves tres minutos después, sigue siendo medio diente de ajo. Si te paras a mitad de escurrir la pasta, se pasa. Yo había estado poniendo las dos cosas en la misma fila y llamándolas tareas de manos.

Así que ahora hay tres clases de trabajo, y la nota al principio del archivo de recetas dice que esta clasificación es toda la app:

- **Trabajo en la tabla.** Cortar, rallar, medir. Siempre puede esperar.
- **Trabajo en los fogones.** Tienes las manos ocupadas mientras lo haces, y parte de él no puede llegar tarde.
- **Tiempo que la sartén pasa sola.** Empieza cuando tú lo empiezas, y después ya no espera a nadie.

![El plan actual de la misma receta, ordenado en tres clases de trabajo]({img}/three-kinds.png "La flecha es la parte que va hacia atrás: cuándo empezar el ajo se cuenta desde el momento en que sale la pasta.")

El trabajo en la tabla ya no se mide con el reloj. La app cuenta cuánto llevas hecho. Cuando la olla te necesita, el corte se queda donde está. Cuando has atendido la olla, sigue desde el mismo punto.

Por eso también las dos pantallas del principio se ven tan distintas. Cortar el ajo es verde y te dice que no hay prisa. Freírlo es rojo. Las dos son tareas para las mismas dos manos, y hasta aquella noche la app las había tratado como la misma clase de trabajo.

## Veinte segundos

El plan actual de este plato dura 15 minutos y 20 segundos, que son 20 segundos más que el antiguo. Hay en él 20 segundos en los que tus manos no tienen nada que hacer, justo antes de que entre el ajo.

En julio habría buscado una tarea que poner ahí. Ya no la busco. Un horario sin margen solo le sirve a alguien que nunca va tarde, y de todos modos el margen nunca fue el problema. El fallo era tratar un diente de ajo y una olla de pasta como si tuvieran la misma prisa.

Los tiempos de las recetas siguen siendo estimaciones. Tu fogón no es el mío, y una olla ancha no hierve igual que una alta. La app puede seguirte cuando vas tarde, pero solo se entera de lo que ha pasado cuando se lo dices, pulsando Next (siguiente) o diciéndolo en voz alta si tienes las manos mojadas.

[Geusaie está en el App Store]({app}), y los espaguetis con ajo y aceite de este artículo son gratis, junto con una pasta con tomate y nata. Pon primero el agua. El ajo puede esperar.
