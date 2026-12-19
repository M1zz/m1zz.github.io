---
title: Cuatro días libres por Chuseok, y la app decía que no habías descansado
description: Hice un recordatorio que calcula cuándo te toca un descanso. Durante tres meses y medio solo creyó en el descanso que venía con una solicitud de vacaciones.
---
Corea tuvo un otoño generoso en 2026. Las fiestas de Chuseok, la gran festividad coreana de la cosecha, empezaron en jueves, así que con el fin de semana fueron cuatro días libres seguidos. Una semana después, un festivo en sábado pasó su día libre al lunes, y cuatro días más tarde llegó otro festivo, en viernes. Son diez días lejos del trabajo en tres semanas, sin que nadie gastara un solo día de vacaciones.

Piensa en alguien cuya última ausencia registrada fueron dos días a finales de agosto. El martes después de todo eso, la regla que mi app usaba desde junio le habría dicho que habían pasado 46 días desde su último descanso, y lo habría puesto en la franja más grave.

Hago [Goldweek]({app}), una app para iPhone que lleva la cuenta de tus días libres y encuentra los que unen un festivo con un fin de semana. También intenta darse cuenta de cuándo llevas demasiado tiempo sin parar. Esto trata de lo que esa segunda parte entendía por descanso.

![Una tira de calendario del 21 de septiembre al 13 de octubre con dos contadores, uno que sube hasta 46 y otro que vuelve a cero en cada festivo]({img}/count.gif "Las mismas tres semanas contadas por la regla antigua y por la actual.")

## Una noche de junio

El registro del 20 de junio tiene cuatro commits entre las 19:04 y las 19:27, y entre los cuatro está la función entera.

La idea salió de dos cosas que había leído sobre las vacaciones. Una era que el empujón que te da el tiempo libre se desvanece más o menos al mes de volver. La otra, que unos descansos cortos cada par de meses sientan mejor que unas vacaciones largas al año. No soy quién para defender ninguna de las dos, y la app no diagnostica nada. Las usé como dos números, 30 y 60.

Con ellos construí tres cálculos. El primero es una reserva: cada descanso pasado la rellena, uno largo más que uno corto, y se vacía del todo en 30 días. El segundo es tu propio ritmo, el intervalo habitual entre tus descansos, con 60 días como sustituto hasta que tengas unos cuantos registrados. El tercero hace avanzar los dos primeros para encontrar la fecha en la que entrarías en la peor franja si nada cambiara.

A las 19:12 la pantalla de inicio tenía un indicador para la reserva y una línea que decía la fecha. A las 19:27 la app podía mandar un aviso en un mal día y ofrecer con él el puente barato más cercano.

![Seis commits de la noche del 20 de junio, los cuatro primeros añadiendo y los dos últimos quitando]({img}/evening.png "Las horas son las de los commits. La última entrada es de justo después de medianoche.")

Ahora mira el final de esa lista. A las 23:40 el indicador y la línea de previsión salieron de la pantalla de inicio, y la previsión pasó a ser un anillo de puntos alrededor de una semana del calendario, con una tarjeta encima para explicarlo. Cuarenta y siete minutos después se fue también la tarjeta. Mi nota de ese commit dice que se quede solo la marca ligera. Un indicador de combustible para personas había durado cuatro horas y media.

Lo que quedó fue la aritmética de debajo, y no me había fijado bien en lo que le estaba dando.

## Descanso con solicitud

El motor trabaja sobre una lista de descansos. De dónde salía la lista lo decía una función corta, y su comentario explicaba qué contaba: las ausencias que se descuentan de tus días y los viajes de trabajo, porque un viaje te saca de la rutina.

Los festivos no estaban en la lista. Tampoco el fin de semana pegado a tus vacaciones. Dos días libres, jueves y viernes, entraban como dos días, y la app te consideraba de vuelta en el trabajo el sábado.

Las once pruebas que escribí esa noche pasaron todas, y nunca iban a detectarlo. Cada una le daba al motor una lista de descansos que yo había escrito a mano. Comprobaban que las cuentas estuvieran bien para una lista dada. Ninguna preguntaba quién hacía la lista.

Así que el recordatorio solo veía el descanso que habías solicitado. En una app cuyo trabajo entero son los festivos, es una idea rara del descanso, y ahí estuvo 109 días.

## Los días que de verdad libraste

El arreglo es del 7 de octubre, y su nota lo dice sin rodeos: la app solo contaba los registros de vacaciones, así que a quien había descansado durante un puente festivo le decía que llevaba mucho sin descansar.

Ahora un descanso es una serie de días en los que de verdad estuviste fuera. La app parte de dos tipos de ancla, una ausencia que tomaste y un festivo que cae en día laborable, y desde cada una camina hacia fuera por los días libres que estén pegados. Un festivo en viernes se convierte en tres días. Una semana de vacaciones de lunes a viernes se convierte en nueve.

Hay dos cosas que deja fuera a propósito. Un fin de semana corriente sin nada pegado no es un descanso, porque si contaran todos los fines de semana, a nadie le tocaría nunca uno y el recordatorio no hablaría jamás. Y un festivo que cae en sábado no es un ancla, porque ese sábado lo habrías tenido libre de todos modos.

![Dos barras de puntuación del 13 de octubre, una en 0,71 en la franja más fuerte y otra en cero]({img}/verdict.png "La persona del principio de este artículo, puntuada con las dos reglas.")

La palabra de la tarjeta de inicio también cambió ese día, en cuatro idiomas. Decía «vacaciones». Ahora dice «descanso», que es lo que yo había querido decir desde el principio.

Había un segundo grupo al que la regla antigua trataba peor. Si nunca habías introducido ninguna ausencia, la app no tenía descansos con los que trabajar, así que te decía que no constaba ningún descanso y te daba una puntuación más alta que a la persona de arriba. Una de las pruebas del 7 de octubre es para ese caso. Con el historial vacío, el 13 de octubre, la respuesta tiene que ser dos días.

## Un viaje de trabajo no es un descanso

Eso arregló el descanso que la app no veía. En diciembre alguien escribió para decir que la fecha de su último descanso estaba mal, y esta vez la app estaba viendo descanso donde no lo había.

Vuelve al comentario de junio. Los viajes de trabajo contaban, a propósito. Yo había razonado que un viaje rompe tu rutina, y sigo pensando que es cierto. Tampoco es descanso, como sabe cualquiera que haya vuelto de uno. Mientras tanto, un día compensatorio, que es casi el descanso más puro que existe, no contaba, porque no se descuenta de tus días. Y desde que existieron las ausencias por horas, dos horas libres para una cita ponían el reloj a cero igual que una semana en la playa.

![Una tabla de diez tipos de día y si cada uno contaba como descanso en junio, octubre y diciembre]({img}/kinds.png "Tres versiones de la misma lista.")

Había estado usando «¿gasta vacaciones?» como sustituto de «¿descansaste?», y las dos solo coinciden por casualidad.

Desde el 16 de diciembre la app lo pregunta. Cada ausencia tiene un interruptor que dice si la tomaste para descansar. Empieza en una posición razonable: encendido para las vacaciones anuales, los medios días, los días compensatorios y los permisos especiales, y apagado para las bajas por enfermedad, los permisos oficiales, los viajes de trabajo y las ausencias por horas. Luego puedes cambiarlo, en cualquier dirección. Un día de vacaciones que se fue esperando al fontanero se puede marcar como no descanso. Una baja que se convirtió en tres días tranquilos se puede marcar como descanso. Una de las pruebas nuevas reserva un día de recados en noviembre y comprueba que la cuenta siga partiendo del puente del Día del Hangul.

## El número del aviso

El mismo mensaje sacó a la luz un fallo en el propio aviso.

![Dos dibujos de avisos, el anterior dice 36 días y el posterior dice 37 con la fecha del último descanso]({img}/alert.png "Aquí el lunes es 16 de noviembre, y el último descanso terminó el 11 de octubre.")

El aviso antiguo se escribía en el momento en que abrías la app y se programaba para sonar a las diez de la mañana siguiente. Así que el número que llevaba ya tenía un día de retraso al llegar. Peor aún, una vez programado, la app lo daba por enviado y no lo volvía a tocar en una semana. Si abrías la app, veías la advertencia y reservabas un día libre en ese mismo momento, el aviso sonaba igualmente por la mañana para decirte que no habías descansado.

Ahora el aviso pendiente se tira y se rehace cada vez que abres la app y cada vez que cambia una ausencia. La cuenta se hace para el minuto en que va a sonar. Y debajo del título hay una línea con la fecha de tu último descanso, para que, si crees que el número está mal, puedas ver desde qué día cuenta y decírmelo.

## Lo que queda en la pantalla

El recordatorio es más discreto que la noche en que lo construí. El calendario sigue dibujando el anillo de puntos alrededor de la semana que le preocupa. El gráfico de tu ritmo solo aparece en la pantalla de inicio cuando hay una advertencia que dar, y puedes plegarlo durante una semana. El aviso tiene un interruptor en Ajustes.

![El calendario de Goldweek hoy, con una leyenda que incluye festivos, vacaciones, fines de semana y el anillo de puntos]({img}/app.png "El anillo es el último elemento de la leyenda.")

Aquella noche de junio la dediqué a las cuentas, al desgaste y a la previsión. Lo que estuvo mal durante tres meses y medio fue la lista que les daba. Incluso después de octubre seguía mal en la otra dirección, e hizo falta el mensaje de alguien en diciembre para que lo viera.

[Goldweek se descarga gratis]({app}), y también son gratis llevar la cuenta de tus días libres y el interruptor que dice que un día fue para descansar. Si la fecha que hay bajo el aviso no es la última vez que descansaste, el interruptor está en la página de esa ausencia.
