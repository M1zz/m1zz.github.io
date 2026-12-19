---
title: Dos semanas de «aquí las vacaciones no funcionan así»
description: Mi app de vacaciones sabía lo que era un día libre. Entonces empezó a escribir gente de otros países, y cada mensaje se llevó algo que la app daba por hecho.
---
El 29 de septiembre, todo lo que mi app sabía sobre los fines de semana era una línea de código. Si el día es sábado o domingo, no trabajas.

La línea era nueva de ese mismo día y corregía un fallo de verdad. Trece días después ya no existía. En su lugar había una pregunta mucho más larga, y la pantalla de ajustes tenía su propia primera pregunta nueva: ¿cómo trabajas?

Hago [Goldweek]({app}), una app para iPhone que lleva la cuenta de tus días libres y muestra dónde un día libre une un festivo con un fin de semana. Para eso tiene que responder a una cosa sobre cada fecha del calendario. ¿Te habría tocado trabajar?

![Una semana libre contada para seis vidas laborales distintas, que van apareciendo fila a fila]({img}/week.gif "Seis personas se toman libre la misma semana. Las cuentas salen de la regla de la app, ejecutada en un pequeño script.")

## La línea que acababa de escribir

Hasta finales de septiembre, Goldweek contaba casillas. Si reservabas de viernes a lunes, te quitaba cuatro días, fin de semana incluido.

El arreglo fue dejar de contar casillas y contar días laborables. Le di a la app un único lugar que decide si una fecha es un día libre, e hice que todas las pantallas le preguntaran. La respuesta entera eran tres comprobaciones: si es sábado o domingo, si es un día que añadiste tú o que forma parte de las vacaciones de tu propio centro de estudios, si es festivo en tu país.

Parecía terminado. Una regla tan corta suele parecerlo.

## Una semana de mensajes

El primero que aparece en mi registro de commits es del 6 de octubre, de alguien de Sudáfrica. Su país no estaba en la app, y quería escribir sus propios festivos. A las tres y cuarto de esa tarde había una entrada al final de la lista de países para cualquier otro lugar. No tiene festivos hasta que los añades tú, y trae un interruptor para que uno se repita cada año.

Es una función pequeña. Lo que hizo fue quitar lo primero que la app daba por sentado, que es saber dónde estás.

El segundo llegó de Oriente Medio, y hablaba de mi línea. En Arabia Saudí y en Catar, el fin de semana es viernes y sábado. Mi regla le habría cobrado a alguien de allí un día de vacaciones por descansar un viernes y le habría regalado el domingo. Poco más de dos horas después del primer cambio, la app tenía tres países del Golfo, cada uno con su fin de semana, y quien había introducido su propio país podía elegir el suyo.

Entonces alguien preguntó si podía elegir si trabaja los fines de semana.

No se me había ocurrido que eso fuera un ajuste. Pero el selector ya existía para los países que se introducen a mano, así que 75 minutos después estaba abierto para todos: el fin de semana habitual de tu país, sábado y domingo, viernes y sábado, jueves y viernes, un solo día o ninguno. El código todavía guarda esa elección con un nombre que dice que es para países personalizados. Lo fue, durante una hora y cuarto.

![Una tabla de nueve suposiciones con la hora en que se quitó cada una y de dónde venía el mensaje]({img}/assumptions.png "Nueve cosas que la app creía, en el orden en que dejó de creerlas.")

## ¿De quién es el festivo?

El mensaje de la mañana siguiente era de España, e iba a por la tercera comprobación, la de los festivos.

Las comunidades autónomas de España fijan algunos de los suyos. Si vives en Cataluña y trabajas en Madrid, un día puede ser festivo en tu calle y un miércoles normal en la oficina. Yo tenía una casilla para «tu región». Hacían falta dos, y hacía falta que yo decidiera a cuál de ellas siguen tus vacaciones.

Siguen al trabajo. Los festivos de donde vives salen en el calendario como un anillo vacío, algo que conviene saber sin que sea un día libre. Hay un interruptor para decir que esos también los descansas, y empieza apagado, porque yo no podía adivinarlo.

Esa noche la misma idea volvió más grande. La sede de la empresa de alguien estaba en otro país, y sus festivos influían en su semana. Así que la segunda casilla admite ahora un país entero.

Entre esos dos mensajes, una persona que trabaja en la administración pública escribió sobre algo que yo nunca habría encontrado por mi cuenta. En su trabajo no se pueden pedir días libres en las fechas que rodean a un festivo. Para una app cuyo gran truco es encontrar el día de al lado de un festivo, es duro de oír. El ajuste que salió de ahí bloquea uno, dos, tres o cinco días laborables a cada lado, y la app deja de sugerirlos. Si reservas uno de todos modos, te avisa y te deja.

## Un día que no es un día

A las 20:36 de esa noche se fue la palabra «día».

En Italia hay un tipo de permiso que se toma por horas. Te vas dos horas antes y salen de un saldo. Goldweek tenía días enteros y medios días.

Así que ahora una ausencia puede ser de horas y minutos, y la app pregunta cuánto dura tu jornada. Empieza en ocho horas. Dos horas son un cuarto de día mientras no le digas otra cosa. Cinco días después, otro mensaje de Italia señaló que la jornada no dura lo mismo toda la semana, así que puedes fijarla por día de la semana. Una hora en un viernes de siete horas es un séptimo de día.

Diecisiete minutos después de las horas, los Países Bajos. Esta persona trabaja a tiempo parcial y libra los viernes. Un viernes no es su fin de semana ni es un festivo, y desde luego no debería costarle vacaciones. Algunas semanas lo cambia por otro día.

Añadí días de la semana en los que nunca trabajas, y una forma de mover uno durante una sola semana. En el lugar que responde a la pregunta, eso supuso cambiar dos líneas. Los días libres del tiempo parcial simplemente se suman al fin de semana. Esa es la ventaja de haber preguntado en un solo sitio. La persona de los viernes y el país del viernes y sábado llegan a la misma respuesta por puertas distintas.

![Las tres comprobaciones del 29 de septiembre encima de las nueve que hace hoy el mismo código]({img}/rule.png "La lista de arriba es la regla que yo creía completa.")

## Treinta horas de síes

Mira las horas de esa tabla. Del primer cambio al octavo hay menos de treinta horas. Dije que sí a todos los mensajes. Cada uno era de una persona con la que la app se había estado equivocando en silencio.

Pero yo había estado contestando cartas, y no había mirado el resultado desde la silla de alguien que trabaja de lunes a viernes en una oficina. Para esa persona, a Ajustes acababan de salirle una segunda región, una regla sobre festivos de la que nunca había oído hablar, una duración de la jornada y una fila de días de la semana que preguntaba cuáles no trabaja. La compilación del 9 de octubre le muestra esa fila a todo el mundo. Cada una de esas cosas era la respuesta al mensaje de una persona, y para todos los demás era una pregunta sobre una vida que no tienen.

También había un enredo más pequeño dentro de la cuenta. Goldweek guarda instantáneas de tus registros para que puedas volver atrás, y al restaurar una, los medios días se convertían en días enteros. La instantánea nunca había guardado cuánto duraba una ausencia. El commit que añadió las horas lo corrigió, porque para entonces la duración era algo que toda ausencia tenía que llevar.

## Primero, preguntar cómo trabajan

El 12 de octubre la app recibió una pregunta que va antes que las demás. ¿Cómo trabajas? Días fijos, tiempo parcial o turnos.

![Tres tarjetas para los patrones fijo, a tiempo parcial y por turnos, y lo que abre cada una]({img}/pattern.png "La tercera llegó con la pregunta, después de un mensaje de alguien que trabaja por turnos.")

Elige fijo y no ves nada más. Tiempo parcial abre los días de la semana. Turnos era nuevo de ese día, para quienes tienen días libres que cambian cada semana: marcas las fechas como trabajo o descanso, semana a semana, y esas marcas mandan sobre todo lo demás, así que librar un festivo en el que te toca trabajar cuesta un día de vacaciones como cualquier otro. Las ausencias por horas tuvieron su propio interruptor en el mismo cambio. Apagado, desaparecen los botones de horas y el ajuste de la jornada.

El patrón que eliges también decide lo que se cuenta. Si pones los viernes libres a tiempo parcial y más adelante pasas a fijo, la app conserva tus viernes pero deja de usarlos.

La nota que dejé junto a ese código da el motivo en una línea: cada persona registra sus días libres de una manera. Más que añadir un montón de funciones, lo que hice esa semana fue descubrir que «un día libre» era un montón de preguntas, y que se las había puesto todas en una pantalla a todo el mundo. Preguntar primero por el patrón hace que la mayoría conteste una y no vea nunca las demás.

## Sigue siendo un solo sitio

Los mensajes no pararon. En noviembre alguien me contó que su año de vacaciones empieza el día en que lo contrataron, el 21, y alguien de Estados Unidos me explicó los días libres que se acumulan un poco con cada nómina. Las dos cosas están dentro.

Lo que sobrevivió de septiembre es la forma, un lugar que responde y todas las pantallas preguntándole. La línea en sí desapareció en una semana. Yo había adivinado cómo trabaja la gente a partir de un solo caso, y el sitio donde puse la suposición resultó valer más que la suposición.

![El calendario de Goldweek hoy, con los fines de semana y los festivos coloreados según el país elegido]({img}/app.png "La app de hoy.")

[Goldweek se descarga gratis]({app}), y llevar la cuenta de tus días libres no cuesta nada. Si la semana que dibuja no es la semana que trabajas, ese es un mensaje que me gustaría recibir. El formulario está en Ajustes, en Ayuda.
