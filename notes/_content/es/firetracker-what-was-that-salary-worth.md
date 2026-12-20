---
title: ¿Cuánto valía de verdad aquel sueldo?
description: Una subida del 20% fue un recorte de sueldo en Estados Unidos y una subida real en Japón. Metí en mi app los precios de 19 países y luego tuve que decidir qué dice cuando no sabe.
---
Supongamos que ganabas 4000 dólares al mes en 2019 y 4800 en 2024. Es una subida del 20% en cinco años, y también es un pequeño recorte de sueldo. Los precios en Estados Unidos subieron un 22.7% en ese mismo tiempo, así que solo para quedarte donde estabas habrías necesitado 4908 dólares.

Nadie te lo dice. La cifra del recibo de nómina era más grande cada vez.

Hago [Toesagak]({app}), una app para calcular cuándo puedes permitirte dejar de trabajar. El nombre es coreano, algo así como «parece que ya es hora de renunciar». Lleva la cuenta de lo que tienes y te da una fecha. El 1 de agosto le añadí una calculadora que hace la cuenta de arriba para cualquier sueldo que recuerdes, en diecinueve países. La cuenta en sí es una división. Lo que se llevó el resto del año fue todo lo que la app no sabía, y qué hacía al respecto.

![Un sueldo de 4000 dólares de 2019 crece con los precios hasta superar los 4800]({img}/worth.gif "Precios de Estados Unidos según la tabla de la app. Los sueldos son inventados.")

## Una subida, diecinueve respuestas

Tomas el sueldo y lo divides entre el nivel de precios de ese año. Lo haces para dos años, comparas, y tienes lo que los economistas llaman salario real. El Ministerio de Trabajo de Corea lo define igual.

Así que lo único que necesita la app es una lista de niveles de precios. La app lleva una por cada país, desde 1995, generada por un pequeño script que consulta al Banco Mundial. Lo vuelvo a ejecutar cuando sale un nuevo año de cifras.

Aquí está el mismo 20%, a lo largo de los mismos cinco años, pasado por las diecinueve listas.

![Lo que valió una subida del 20% entre 2019 y 2024 después de los precios en 19 países]({img}/raise.png "La cuenta de la app, ejecutada en un script sobre sus propias tablas de precios.")

En Japón o en Suiza esa subida fue buena. En Alemania fue casi exactamente nada. En el Reino Unido habrías ido hacia atrás, y en la India habrías perdido casi una décima parte de lo que podías comprar.

La tabla tiene dos huecos que yo conozca. Taiwán no está en esta serie del Banco Mundial, y tampoco hay una cifra única para la zona del euro, así que ninguno de los dos está en la app.

## El año que aún no se ha contado

Los precios de un año solo quedan fijados cuando el año ha terminado. Pero el sueldo que la gente más quiere comprobar es el que tiene ahora.

Mi primera tabla lo resolvía con una suposición. Era solo para Corea, armada a mano, y para 2026 había puesto un número basado en la previsión del banco central. Tenía el mismo aspecto que los demás números de la lista. Ese mismo día, según mi lista de tareas, tiré la tabla y dejé que la escribiera el script. La previsión se fue con ella. Ahora cada lista se detiene en el último año publicado, y cualquier sueldo posterior se mide con los precios de ese último año.

Para Corea es 2025. Para Estados Unidos es 2024.

![Niveles de precios de Estados Unidos de 2019 a 2024, y después el nivel de 2024 repetido]({img}/lastyear.png "La lista de Estados Unidos que hay hoy en la app.")

Eso es más honesto, pero no es inofensivo. Introduce 5000 dólares para 2024 y 5300 para 2026, y la app dice que estás un 6% mejor, porque hasta donde ella sabe los precios se quedaron quietos dos años. Hay una frase sobre esto debajo de la explicación, y aun así creo que la cifra principal debería llevar ella misma la advertencia. Una previsión se habría equivocado por poco. Esto se equivoca en una sola dirección, siempre la que halaga, y la que sale favorecida es la subida más reciente.

Encontré otro hueco mientras revisaba este artículo. Mis notas de la versión decían que el trabajo en el extranjero se calcula con los precios de ese país. Eso se cumple si todos tus sueldos vienen de un mismo país. El país es un único ajuste para toda la lista, así que si ganaste yenes durante tres años y luego volviste a casa a ganar wones, cambiar a Japón pasa todas las filas a yenes. No hace ninguna conversión, solo cambia el símbolo que va junto al número. Puedes comprobar un país cada vez, y las notas deberían haberlo dicho.

## La app que no se abría

La calculadora de sueldos entró en mi proyecto a las 21:05 del 1 de agosto. Treinta y dos segundos antes había entrado el arreglo de algo mucho peor: la app se cerraba en el momento en que la abrías.

La causa estaba todo lo lejos de los sueldos que se puede estar. El 22 de julio le había dado permiso a la app para usar iCloud, para que la gente pudiera enviarme comentarios desde dentro. Ese era el único motivo. Pero la parte del sistema que almacena tus registros también mira ese permiso. Si encuentra uno y tú no has dicho otra cosa, da por hecho que quieres tus registros sincronizados y activa la sincronización.

La sincronización tiene reglas sobre cómo se organizan los registros, y los míos no las cumplían. Así que los registros no se cargaban. Y para ese caso yo había dejado una línea con la que empiezan muchísimos proyectos, la que dice: si esto falla, detén la app.

El arreglo es un único ajuste que dice que no se sincronice. Por mi historial no puedo saber si la versión rota llegó al teléfono de alguien. Las notas de la versión 1.0.2 sí dicen que se corrigió.

![Qué pasaba cuando la app no podía abrir sus registros, en tres fechas]({img}/open.png "Tres etapas del mismo fallo.")

Fíjate, eso sí, en la fila del medio. Había quitado un motivo para que los registros no se abrieran y había dejado tal cual la respuesta de la app a todos los demás. Tardé hasta el 2 de noviembre en cambiar eso. Ahora, si tus registros no se pueden abrir, la app no toca el archivo y arranca de todos modos con una página vacía. Te dice que no se ha borrado nada, pero que lo que añadas ahora no se guardará.

Hasta entonces, cualquiera en esa situación habría tenido una app que se cerraba sola cada vez, con todos sus registros a salvo dentro y sin forma de saberlo.

## Una subida que te costaba dinero

Había un número más en la app que parecía más seguro de lo que era.

Otra calculadora dibuja tu dinero a lo largo de toda tu vida, y para eso tiene que convertir un sueldo antes de impuestos en uno después de impuestos. Desde junio lo hacía con seis porcentajes. Por debajo de 30 millones de wones al año te quedas con el 90%, por debajo de 50 millones con el 86%, y así hasta bajar al 62%. El porcentaje se aplicaba al sueldo entero.

![Sueldo neto con los seis porcentajes antiguos y con las reglas reales]({img}/steps.png "Las dos reglas ejecutadas en un script para sueldos de 70 a 90 millones de wones.")

Así que había un precipicio en cada escalón. A un won de los 80 millones, la app decía que te llevabas a casa 65.6 millones. Con ese último won, te llevabas 60.8 millones. Una subida de un won te costaba 4.8 millones. Los impuestos de verdad no funcionan así, porque un tipo más alto solo afecta a la parte que queda por encima de la línea.

Duró hasta el 7 de diciembre, el día en que añadí otras monedas. De haberlo dejado, un sueldo en euros se habría medido con esos escalones coreanos. Sustituí los seis porcentajes por las reglas reales, primero para dieciséis países y luego para treinta y dos, contrastadas con calculadoras oficiales o calculadoras de nóminas allí donde pude encontrar alguna.

Y esta vez dejé escrito qué hacer con el resto. Suiza no está en la lista, porque el mismo sueldo puede variar un 15% después de impuestos según el cantón en el que vivas. Si usas euros en un país que no he hecho, la app no finge que eres alemán. Dice que no está calculando impuestos y te pide que escribas lo que cobras neto. Para Estados Unidos y Canadá te avisa justo debajo del resultado de que faltan los impuestos estatales y provinciales.

## Lo que dice ahora

![La fecha para dejar el trabajo, una calculadora de préstamos y la base del cálculo del sueldo neto]({img}/app.png "Toesagak hoy, con datos de ejemplo. Todas las cifras de estas pantallas son inventadas.")

Esa pantalla de la derecha es de la que me gustaría que aprendiera la calculadora de sueldos. Muestra qué reglas usó, de qué año, qué dejó fuera y de dónde salió cada regla. La calculadora de sueldos sabe que su lista termina en 2024, y debería decirlo junto a la respuesta, donde lo verías antes de alegrarte por tu subida.

Llevar la cuenta de lo que tienes y ver tu fecha es gratis en [Toesagak]({app}), y también lo es el cálculo del sueldo neto. La calculadora de sueldos forma parte del plan de pago Plus. La cuenta, como has visto, cabe en el reverso de un recibo de nómina: 4800 dividido entre 4000, dividido entre 1.227. Menos de 1 significa que no fue una subida.
