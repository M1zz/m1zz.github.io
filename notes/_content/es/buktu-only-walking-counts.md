---
title: Camina y no se guarda nada, conduce y aparece un paseo
description: Se supone que mi mapa solo registra lo que se camina. Durante dos meses, las comprobaciones que lo garantizan fallaron en las dos direcciones, y los dos errores fueron silenciosos.
---
Un auto detenido en un semáforo en rojo y una persona de pie en la acera de al lado se mueven a la misma velocidad. Los dos van a cero. Si lo único que sabes de un teléfono es a qué velocidad va, no puedes decir a cuál de los dos pertenece.

Hago [Buktu Buktu]({app}), una app para iPhone con un mapa que empieza como una hoja de papel en blanco y se va llenando por donde caminas. Tiene una regla de la que depende todo lo demás: solo cuenta caminar. Cruzar la ciudad en auto no debería dejar marca.

Esa regla es una frase. Cumplirla exigió una fila de comprobaciones, y durante dos meses las comprobaciones fallaron en las dos direcciones. Quien caminaba recibía un mapa vacío. Después, un auto que se detenía en un semáforo recibía un paseo que nunca dio.

![El mismo trayecto inventado con las reglas de antes y de después del 13 de octubre]({img}/drive.gif "Un trayecto que me inventé, pasado segundo a segundo por las reglas de la app de antes y de después del arreglo. Los puntos naranjas son el auto.")

## Una regla, dos comprobaciones

El 13 de agosto la app dejó de registrar los lugares donde te quedabas y empezó a registrar el camino entre ellos. Mi nota de esa noche dice cómo se cumpliría la regla. El sensor de movimiento del teléfono dice si estás caminando o corriendo, y la app solo escucha posiciones mientras lo diga. Como segunda línea de defensa, se descarta cualquier posición que se mueva a más de 6 metros por segundo. Son unos 21 km/h, más de lo que la mayoría puede correr durante mucho rato.

Así que había dos comprobaciones, el sensor de movimiento y el límite de velocidad. Si a la primera se le escapaba un auto, la segunda lo atraparía.

Las dos estaban escritas para dejar fuera a los autos. Nada en esa nota habla de la otra dirección, la de una comprobación que rechaza a alguien que camina.

## Las comprobaciones que no dijeron nada

Una posición tiene que pasar varias de estas antes de convertirse en un punto. Las llamaré puertas. Para el 19 de agosto había encontrado cuatro que podían cerrarse sin avisar a nadie.

![Las seis puertas que pasa una posición, y cuándo se arregló cada una]({img}/gates.png "Las puertas en el orden en que una posición las encuentra. La última no existió hasta octubre.")

La peor era el sensor de movimiento. Si le has negado a una app el permiso para leer el movimiento, iOS no manda un error cuando la app pregunta. Simplemente no responde nunca. Mi código esperaba la palabra “caminando” antes de registrar, la palabra no llegaba, y por eso el paseo no empezaba. La persona no había hecho nada mal, que ella pudiera ver. En algún momento había tocado “No permitir” en una pregunta sobre movimiento y actividad física, y ahora su mapa estaba en blanco.

El 13 de agosto hasta había escrito una línea para esto. Si el dispositivo no disponía de movimiento, la app registraría de todos modos y dejaría el trabajo al límite de velocidad. Pero un teléfono que tiene el sensor y una persona que dijo que no es otro caso, y ese se colaba entero.

La ubicación tenía la misma forma. La app solo seguía registrando con la pantalla apagada si habías elegido “Siempre” para la ubicación. iOS lo pregunta en un segundo aviso, un tiempo después del primero, y es fácil pasarlo por alto. A quien se le pasaba, solo le quedaban puntos mientras caminaba con la app abierta en la mano.

Luego estaba el banco. iOS pausa por su cuenta las actualizaciones de ubicación cuando cree que has dejado de moverte. Yo no había escrito el trozo de código que se entera de la pausa, así que nada las volvía a poner en marcha. Te sentabas a mitad de un paseo, y el resto del paseo desaparecía.

Arreglé todo esto el 19 de agosto, en dos commits con menos de tres horas de diferencia. Si el movimiento está denegado, la app no espera. Si el movimiento no ha dicho nada en 25 segundos, deja de esperar. El registro en segundo plano funciona con el permiso de ubicación normal. Una pausa se reanuda.

Cuatro días después descubrí que los 25 segundos tenían un agujero. A veces el sensor contesta con poca confianza, o con “desconocido”. Yo contaba eso como respuestas, lo que desactivaba la red de seguridad de los 25 segundos. En el modo de ahorro de batería, que no usa los pasos, un “caminando” de verdad podía entonces no llegar nunca.

![Si un paseo se guarda con tres versiones de la comprobación de movimiento]({img}/motion.png "Las mismas cuatro situaciones con tres versiones del código. El naranja significa que caminaste y no quedó nada.")

## Una pantalla que cuenta lo que tiró

El problema de todas era el mismo. Desde fuera, una puerta cerrada por un buen motivo y una puerta atascada se ven idénticas. Las dos te dan papel blanco.

Así que el 19 de agosto añadí también una pantalla que en realidad es una herramienta de desarrollador, y la dejé donde cualquiera puede abrirla. Está en los ajustes, se llama Tracking Status (estado del registro), y cuenta cuántas posiciones se descartaron en cada puerta desde que abriste la app, con el motivo al lado de cada número. No se detectó que caminaras. Poca precisión. Más rápido que caminar. Demasiado cerca del punto anterior. También muestra los permisos y si el modo de bajo consumo está activado.

Mi nota de ese día dice para qué sirve: para contestar “caminé, ¿por qué no hay ninguna línea?” sin adivinar.

Ese mismo día cambié lo que pasa con una posición dudosa. La app dibuja un punto solo si la posición tiene una precisión de 25 metros o mejor, pero guarda todo lo que llegue hasta 60. El razonamiento está en el código. El dibujo puede mejorar más adelante. Un punto que no guardé hoy no se recupera con ningún método.

## Lo que dejé entrar

Hubo un cambio más el 19 de agosto, y es el que salió mal.

El sensor de movimiento tarda decenas de segundos en decidir que estás caminando. Hasta que lo decide, la app no escucha, así que en cada paseo faltaban los primeros 100 a 200 metros desde tu puerta. El contador de pasos del teléfono es mucho más rápido. Los pasos empiezan a llegar en pocos segundos. Así que dejé que los pasos abrieran la puerta. Si el contador había contado algo, estabas caminando.

Escribí un comentario encima de ese código. Los pasos solo encienden el registro, dice. Distinguir los autos sigue siendo cosa del sensor de movimiento, y el límite de velocidad ya protege la regla.

Ese día también le enseñé a la app lo que es un semáforo en rojo, el de los peatones. Si el sensor dice que te has detenido pero diste un paso en los últimos 90 segundos, el registro continúa. Esperar para cruzar y mirar un escaparate son parte de un paseo.

Junta esas dos cosas y súbete a un auto.

El contador de pasos no manda los pasos nuevos. Manda un total acumulado. Después de tu primer paseo del día el total está por encima de cero y ahí se queda, así que “¿ha contado algo?” es verdad todo el día. En el auto, el sensor de movimiento dice “en vehículo” y el registro se detiene. Entonces el auto vibra, el contador cree que eso fueron uno o dos pasos, y avisa. El total está por encima de cero. El registro arranca otra vez, y empiezan los 90 segundos de gracia.

Ahora la única comprobación que queda es el límite de velocidad, y estás en un semáforo en rojo. Tu velocidad es cero. Cero pasa.

## Cincuenta y cinco días

Eso estuvo en el código desde el 19 de agosto hasta el 13 de octubre. En el trayecto del principio, las reglas antiguas dejan 33 puntos que ningún pie hizo: tres donde el auto arrancó, uno en el semáforo y 29 a lo largo de un tramo de tráfico lento. A 14 km/h, un atasco es una velocidad de trote perfectamente digna.

![Puntos que dejó cada tramo del trayecto, antes y después]({img}/stretches.png "El mismo trayecto, contado por tramos. Las actualizaciones de pasos dentro del auto son mi suposición de lo que produce un auto que vibra, dos o tres pasos cada vez.")

El arreglo del 13 de octubre empieza por el error pequeño. Los pasos se cuentan por cuánto subió el total, no por si está por encima de cero.

Eso no basta por sí solo, porque un auto que vibra de verdad suma un paso o dos. Así que ahora hay una sexta puerta. Una vez que la app ha visto indicios de un vehículo, deja de registrar hasta que haya indicios de que te has bajado. Que el sensor de movimiento diga “en vehículo” cuenta como indicio de un vehículo. También dos posiciones rápidas seguidas. Bajarse significa que el sensor de movimiento dice “caminando”, o que el contador suma 16 pasos en 20 segundos. Una persona que camina da treinta o cuarenta pasos en ese tiempo, y un auto en un semáforo consigue unos pocos como mucho.

Con ella llegaron tres reglas más pequeñas. Si el sensor dice “en vehículo” y “caminando” a la vez, cosa que a veces hace, la app se cree lo del vehículo. Mi nota da el motivo: un “caminando” equivocado dibuja una línea que no existe, y un “en vehículo” equivocado solo hace que la app llegue unos segundos tarde. Una parada dentro de un vehículo ya no recibe los 90 segundos. Y cuando la app se da cuenta de que vas en auto, vuelve atrás y borra los puntos de los últimos tres minutos, hasta el último momento en que estaba segura de que ibas a pie. Esos son los de salir del estacionamiento.

Tiene un costo. En mi trayecto inventado, el paseo de después de estacionar empieza doce segundos tarde con las reglas nuevas, y tiene un punto menos.

Las dos puertas nuevas pasaron a la pantalla de estado ese mismo día, cada una con su propia cuenta.

![La pantalla de estado después del trayecto inventado]({img}/status.png "Un dibujo, no una captura. El texto es el de la app, y las cuentas son las que dan las reglas nuevas en el trayecto de arriba.")

## El mismo error dos veces

Los mapas vacíos de agosto y el paseo fantasma de octubre parecen opuestos. Al releer el código para este artículo, creo que fueron un solo error.

Las dos veces había escrito una comprobación y solo me la había imaginado fallando en una dirección. La de movimiento estaba ahí para dejar fuera a los autos, así que nunca pregunté qué le hacía a quien camina cuando no tenía nada que decir. La de los pasos estaba ahí para dejar entrar antes a quien camina, así que nunca pregunté qué dejaba entrar detrás. Y había confiado en que el límite de velocidad cubriera a las dos, cuando no puede ver la diferencia entre una persona parada y un auto parado.

Las notas de la versión 1.0.7 tienen una línea para esto: los lugares donde te detuviste en auto ya no quedan en el mapa como un paseo. La pantalla de estado sigue en los ajustes. Si alguna vez tu mapa se queda en blanco después de un paseo, es el primer sitio donde yo miraría, y casi siempre dirá qué puerta fue.

El mapa y el diario de [Buktu Buktu son gratis]({app}). Sigue sin poder saber, por tu velocidad, en el semáforo de quién estás esperando. Espera a oír dieciséis pasos.
