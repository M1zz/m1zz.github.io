---
title: El panel de salidas casi nunca nombra tu parada
description: En Japón, un panel te dice dónde termina el tren, no dónde para. Hice una app que lo lee por ti, y su primera versión mandaba a la gente en la dirección equivocada.
---
Estás en la estación de Shinjuku, ya entrada la noche, y vas a Hachioji. En el panel hay tres trenes. Uno dice Takao, otro dice Toyoda y otro dice Ome. Ninguno dice Hachioji.

El tren a Takao te lleva. El de Toyoda va en la dirección correcta por la línea correcta y termina una parada antes de la tuya. El de Ome sigue tu línea con la misma fidelidad hasta Tachikawa, y ahí se desvía por otra.

![Tres trenes en un panel de Shinjuku y adónde va de verdad cada uno]({img}/three-trains.gif "Los trenes son de uno de mis paneles de prueba. La ruta y las paradas salen de los datos de líneas de la propia app.")

Hago [Japan Transit]({app}), una app para iPhone pensada para quien viaja en tren por Japón y no sabe leer el panel, o sabe leerlo y aun así no se aclara. Te busca una ruta, pero eso ya lo hacen bien muchas apps. Lo que yo quería que hiciera es la parte que ocurre en el andén: apuntas la cámara al panel o al frontal del tren, y te dice si debes subir.

Suena a un trabajo de leer letras. Resultó ser, sobre todo, un trabajo de saber lo que las letras se callan.

## Un viaje de cada diez

Un panel te da el tipo de tren y el lugar donde termina. Tu parada solo aparece ahí arriba si da la casualidad de que vas hasta el final de la línea.

Para este artículo conté con qué frecuencia pasa eso. La app tiene 85 líneas. Si tomas todos los viajes posibles que no salen de una sola línea, de cualquier estación a cualquier otra, hay 24 604.

![De 24 604 viajes posibles, solo 2360 terminan en la última parada de una línea]({img}/rides.png "Es un recuento de viajes posibles, no de cuánta gente los hace.")

Así que, si buscas tu estación en el panel, nueve de cada diez veces estás buscando algo que no está.

Hay que darle la vuelta a la pregunta. Olvídate de tu parada. ¿Cuáles de los nombres que hay ahí arriba te llevarían a través de ella?

## La lista de nombres buenos

La primera versión que funcionaba quedó lista el 21 de octubre, con 20 líneas de los alrededores de Tokio. Cuando eliges una ruta, construye dos listas de nombres de estaciones. Una contiene tu parada y todo lo que hay más allá, y un tren que vaya a cualquiera de esos sitios te sirve. La otra contiene los sitios que no te sirven, los que quedan detrás de ti o demasiado pronto. La cámara lee una fila, la app busca un nombre de cualquiera de las dos listas, y te sale verde o rojo.

Hay una segunda comprobación, porque la dirección correcta no basta. Un tren a Wakoshi desde Shibuya pasa por Kita-sando, salvo que el panel diga también exprés, en cuyo caso pasa de largo. Así que la app lleva listas de qué tipos paran dónde, y 29 de las 85 líneas tienen algún tipo con el que hay que tener cuidado.

Las listas tienen que llegar mucho más lejos que la app. En Japón es frecuente que un tren se salga por el final de su propia línea y continúe por la de otra compañía. Un tren local desde Shibuya puede decir Kotesashi, que queda muy lejos, en otro ferrocarril. Si la app nunca ha oído ese nombre, no puede decirte que ese nombre raro es un tren perfectamente válido para ir a un sitio que está a dos paradas.

![El número de líneas de la app y el número de nombres lejanos que tiene que conocer]({img}/names.png "Contado a partir de los datos de esas tres fechas. Las barras naranjas son destinos que aparecen en los paneles y a los que la app no tiene ruta.")

Aquella primera noche tenía 20 líneas, y 75 nombres de sitios a los que no podía llevarte.

## El tren que se desvía

Y luego estaba esto. Estás en Shimbashi y vas a Nishi-Magome, la última parada de la línea Asakusa. Llega un tren local con destino a Misakiguchi.

La versión del 21 de octubre dice: sube.

Lo sé porque volví a ejecutarla para este artículo. Está mal. Los trenes a Misakiguchi dejan la línea Asakusa a medio camino, en Sengakuji, y se van hacia el sur por otro ferrocarril. Nishi-Magome está en el otro ramal.

Mi lista de esa línea tenía una nota que decía que los trenes pueden salirse en Sengakuji, con los nombres de los sitios a los que van. Yo había archivado esos nombres como buenos, porque van hacia delante y no hacia atrás. Para alguien que baja antes de Sengakuji, son buenos. Para alguien que sigue más allá, son la única clase de tren que parece correcta todo el camino y no lo es. Incluso llega hasta la bifurcación por tu línea, parando en tus estaciones.

![Lo que dijeron tres versiones de la app sobre los mismos trenes]({img}/verdicts.png "Ejecuté el código y los datos de cada fecha sobre las mismas filas de texto. El recuadro vacío es un tren que la app hacía bien en rechazar, por un motivo que no era cierto.")

El arreglo llegó el 26 de octubre, junto con 39 líneas más. Ahora la app mira dónde cae la bifurcación. Si está antes de tu parada, todos los nombres de ese ramal van a la lista mala. Si tú bajas antes, se quedan en la buena. El mismo tren puede ser verde para ti y rojo para la persona que tienes al lado, y eso es lo correcto.

De las 85 líneas que tiene hoy la app, 18 tienen una bifurcación así.

## No, pero por el motivo equivocado

Fíjate en el único recuadro vacío de ese gráfico.

Hasta finales de noviembre, el tren a Toyoda recibía una luz roja, que es lo correcto, y las palabras «opposite direction» (dirección contraria), que es un disparate. Va exactamente hacia donde vas tú. Solo que se rinde una parada antes.

La app tenía dos listas, así que tenía dos respuestas, y a todo lo que estaba en la lista mala lo llamaba dirección contraria. Si lees eso en un andén, lo sensato es cruzar al otro lado. Entonces sí que irías en la dirección equivocada. Una luz roja con un motivo falso puede hacer tanto daño como una verde falsa.

El 21 de noviembre esos trenes recibieron su propia respuesta: no llega tan lejos. Quien lee eso se queda en el mismo andén y espera al siguiente tren, que es lo que debe hacer.

## Quince paneles que dibujé

¿Cómo se prueba algo así sin estar en un andén?

El 21 de noviembre escribí un script que dibuja paneles de salidas, quince imágenes en total, cada una con una respuesta correcta conocida. Está el tren rápido que puedes tomar, el tren rápido que no, el que termina antes, el que se desvía, y la línea circular, donde la única pista es una palabra que indica en qué sentido gira. Las imágenes pasan por el mismo reconocimiento de letras que usa la cámara, y la respuesta tiene que coincidir.

![Tres de los paneles de prueba con las respuestas de la app]({img}/boards.png "Tres de los quince. Los dos primeros muestran la misma línea: un tren local con un nombre extraño, y luego un exprés con uno conocido.")

Sirven para pillarme cuando rompo algo. También son limpios, rectos, con luz uniforme y dibujados por la misma persona que escribió el código. Mi lista de lo que toca hacer a continuación sigue empezando por probar la cámara en una estación de verdad.

## Sacarla a tiempo

Al principio la cámara era un sitio al que tenías que ir. Abrías la ruta, buscabas el botón y lo pulsabas. En un andén, con una maleta, mientras entra un tren, son demasiados pasos.

A lo largo de finales de noviembre se fue acercando. Pasó a formar parte de la guía paso a paso, ya abierta en la pantalla mientras esperas. Después bastó con agitar el teléfono para que apareciera, preparada para el tren que te toca tomar. La respuesta llega también como una vibración, de un tipo para el sí y de otro para el no, así que puedes seguir mirando el tren.

![Buscar un lugar, elegir una ruta y el cartel que hay que buscar]({img}/app.png "Japan Transit hoy. El panel oscuro muestra las palabras tal como están escritas en el cartel del andén.")

La pantalla de la ruta hace una versión más discreta del mismo trabajo antes de que salgas. Dibuja la línea con tu parada marcada, y enumera los nombres con los que puedes subir y aquellos con los que no, con la escritura que verás en el panel.

Esa lista es la app, en realidad. La cámara es una forma rápida de consultar algo en ella.

[Japan Transit es gratis]({app}), y funciona sin conexión, porque las 85 líneas están guardadas en el teléfono. Elige un sitio al que te gustaría ir y mira los nombres con los que dice que puedes subir. La mayoría no serán el lugar al que vas.
