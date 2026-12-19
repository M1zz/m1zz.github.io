---
title: Cada red de seguridad que construí traía de vuelta lo que habías borrado
description: Hice copias de seguridad para que nunca se perdiera nada. Con cuatro dispositivos, se convirtieron en caminos por los que volvían las tareas borradas. La solución fue sincronizar el propio borrado.
---
Borras una tarea en tu iPhone. Un momento después, en tu iMac, se abre una ventana: algunas cosas han desaparecido desde la última vez, ¿quieres recuperarlas? Pulsas que sí, y la tarea que acabas de borrar está de vuelta en tus cuatro dispositivos. Si pulsas que sí en dos de ellos, tienes dos.

Esa ventana era mía. La construí el 12 de octubre a las 5:59 de la tarde para que mi app nunca perdiera nada. A las 11:30 de esa misma noche hice el commit con el arreglo de lo que provocaba en cuatro dispositivos.

Hago [Rainbow of Desire]({app}), una app para iPhone que dibuja qué tan llenas están tus semanas, con una lista de tareas al lado. Tiene una versión para Mac, y las dos comparten una sola lista a través de iCloud. Esto trata del otoño en que la sincronización por fin funcionó y el problema se puso del revés.

## Primero no llegaba, después no se iba

Durante casi todo septiembre, el problema con la sincronización era que las cosas no llegaban. Cuando empezaron a llegar, las quejas cambiaron de dirección. Lo que borraba volvía. De una cosa salían dos.

Al principio, el 3 de septiembre, "lo borré y sigue apareciendo" resultó tener una causa sencilla en el iPhone. Había cuatro lugares donde borrar una tarea, y hacían cosas distintas. El menú de la pulsación larga quitaba la tarea y dejaba atrás sus pasos, junto con la línea que había dibujado en el arcoíris. Esa línea vivía solo en el iPhone, así que se veía ahí y en ningún otro sitio. Hice que los cuatro lugares pasaran por una sola función, que quita primero la línea del arcoíris y después la tarea.

Ese mismo día descubrí que borrar un evento se saltaba iCloud en silencio en tres situaciones: la sincronización apagada, iCloud fuera de alcance o un nombre de registro ausente. El teléfono borraba su propia copia de todos modos. La copia de iCloud se quedaba y volvía en la siguiente sincronización. Ahora la app borra primero de iCloud y solo después del teléfono, y si no puede llegar a iCloud, no te deja borrar.

Aquello era un solo dispositivo que perdía la cuenta de sus propios borrados. La versión difícil necesitaba más dispositivos.

## Tres redes

En las semanas siguientes fui añadiendo cosas cuyo único trabajo era evitar que los datos desaparecieran.

El 2 de septiembre, tras una noche en que la sincronización había estado rota, añadí una red de seguridad para las tareas. Al abrirse, la app guardaba una copia de la lista en un archivo. Si alguna vez la lista se abría completamente vacía, volvía a poner la copia.

Había también una más antigua: una copia de seguridad manual en iCloud, con su restauración, para los eventos.

Y el 12 de octubre añadí la más grande al Mac. La llamé la bóveda. Antes de cada actualización y una vez al día copia entero el archivo del almacén. Cada vez que guardas, escribe todo en una copia de seguridad y la pone también en iCloud Drive. Y cuando la app se abre, o cuando iCloud cambia algo, compara lo que hay con la última copia. Si falta algo, te pregunta si quieres recuperarlo.

Cada una era razonable en un solo dispositivo. Todas tenían el mismo punto ciego. Ninguna podía distinguir "una persona borró esto" de "esto desapareció".

![Cada red, y lo que hacía en los demás dispositivos]({img}/paths.png "Las tres se construyeron para proteger una lista. Ninguna conocía la diferencia entre perdido y borrado.")

En un solo dispositivo eso casi nunca importa. Lo borraste tú, así que no pulsarás el botón para recuperarlo. En cuatro dispositivos importa mucho. Borra una tarea en el iPhone y el borrado se sincroniza con los otros tres. Para cada uno de ellos, una tarea se ha esfumado. La bóveda hace exactamente aquello para lo que se construyó. Se da cuenta y se ofrece a restaurarla. La antigua restauración de eventos podía devolver eventos borrados a los cuatro dispositivos.

## Dos listas que no eran la misma lista

Esa misma tarde encontré otra cosa que hacía que los dispositivos no coincidieran.

El 2 de septiembre, mientras pensaba cómo cobrar por usar dos dispositivos juntos, había añadido una regla: una tarea escrita en un dispositivo que no había pagado no se mostraba en el otro lado. La regla ocultaba las cosas en lugar de bloquearlas, porque el motor de sincronización no puede enviar en una sola dirección.

En octubre la sincronización ya era gratuita. La regla seguía ahí. Así que a las 6:11 de la tarde del 12 de octubre, el Mac y el iPhone mostraban cada uno solo lo que tenían en común. Dos dispositivos en una misma cuenta, cada uno con una lista distinta, y nada que te dijera por qué. Quité la regla en los dos lados con menos de dos segundos de diferencia.

## Dejar el borrado por escrito

A las 11:30 de esa noche el arreglo entró en las dos apps, con nueve segundos de diferencia. Es un nuevo tipo de registro que llamé marca de borrado.

Cuando borras algo en un dispositivo, la app escribe una pequeña nota: qué se borró, cuándo y en qué dispositivo. La nota pasa por iCloud como todo lo demás. Antes de que cualquiera de las redes devuelva algo, comprueba si hay una nota. Si la hay, no pregunta. Lo borró una persona.

![Borrar una tarea en uno de cuatro dispositivos, sin marcas y con ellas]({img}/marks.gif "Sin la marca, los otros tres ven que falta algo. Con ella, ven algo borrado.")

Dos detalles se llevaron casi toda la reflexión.

La marca se escribe automáticamente para todo lo que se borra en la lista principal de ese dispositivo. No la llamo a mano desde cada botón de borrar. Ya había varios lugares donde borrar cosas, y si me saltaba uno, ese único lugar devolvería cosas en silencio.

Y la marca no se escribe cuando la app borra un duplicado. Cuando se fusionan dos copias de lo mismo, una se quita, pero la cosa sigue existiendo. Si ese borrado dejara una marca, la marca cubriría la copia que se quedó, y si esa copia llegara a perderse de verdad, la bóveda nunca se daría cuenta.

Las otras redes recibieron la misma comprobación. La restauración de la lista vacía se salta todo lo que tenga una marca y vuelve a comprobarlo justo antes de devolver algo. La bóveda, cuando encuentra que falta algo, espera sesenta segundos y compara otra vez antes de preguntar. Cuando pulsas restaurar, compara una vez más y devuelve solo lo que te mostró. La antigua restauración manual de eventos quedó oculta, y sus subidas se detuvieron.

## La otra dirección: de una, dos

Los duplicados venían del mismo lugar que las resurrecciones. Dos dispositivos tienen cada uno una copia de algo, y las dos copias bajan como registros separados.

La app tiene un paso de limpieza para eso desde el 2 de septiembre. Busca bloques planificados con el mismo título, en el mismo día de la misma semana, y conserva uno. (Hoy, si uno de ellos tiene una reseña escrita, se queda ese, porque lo ha tocado una persona.)

El 12 de octubre descubrí que esa regla borraba planes reales. Dos reuniones el mismo lunes, una a las 10:00 y otra a las 3:00 de la tarde, las dos llamadas "Reunión". El mismo título, el mismo día, la misma semana. La limpieza conservaba una y borraba la otra cada vez que se abría la app, y como era un borrado de verdad, se extendía a todos los dispositivos.

![La regla de limpieza de septiembre y la de octubre, aplicadas a los mismos cuatro bloques]({img}/dedupe.png "Las reglas están copiadas del código de la app. La de septiembre borra una reunión que alguien quería tener.")

El arreglo fue añadir la hora de inicio, hasta el minuto. Si dos dispositivos suben el mismo plan, las horas coinciden. Si una persona creó dos reuniones, no.

## Dieciocho segundos

Quedaba una suposición que no noté hasta diciembre. La limpieza se ejecutaba una sola vez, al abrirse la app.

El 10 de diciembre, el Mac se abrió e hizo su limpieza. Dieciocho segundos después llegó la copia de todo que tenía otro dispositivo: 53 tareas, 71 bloques, además de categorías y proyectos. La limpieza ya había pasado. Así que el tablero de tareas mostraba dos veces los mismos proyectos y las mismas tareas, y así seguiría hasta la próxima vez que se abriera.

![10 de diciembre: lo que llegó cuando la limpieza ya había terminado]({img}/late.png "Antes: limpiar una vez al abrir. Ahora: después de cada lote de iCloud, esperar veinte segundos y limpiar de nuevo.")

Desde el 10 de diciembre, el código del Mac también limpia después de que entren cambios de iCloud. Primero espera veinte segundos de calma, porque ordenar duplicados mientras todavía llega un lote significa elegir entre copias cuando solo has visto la mitad.

Entre esas dos fechas hubo un pariente del mismo error que era peor. El 28 de noviembre, la app de Mac se cerraba nada más abrirse. Una pantalla que dibujaba el día construía una tabla de consulta dando por hecho que no había dos piezas con el mismo ID. Cuando aparecieron dos piezas con el mismo ID, la suposición se rompió y la app se detuvo. La cambié para que conserve la primera y siga adelante. Una pantalla nunca debería ser quien descubre un duplicado.

## Qué es un borrado

Cuando empecé, un borrado era la ausencia de algo. Algo estaba ahí y ahora no está. En un solo dispositivo eso basta, porque el dispositivo que lo borró se acuerda.

Con cuatro dispositivos, una ausencia en uno de ellos podía significar cualquier cosa: borrado aquí, borrado en otra parte, todavía sin llegar, perdido. Todas las redes que había construido leían cada ausencia como "perdido", porque perder datos era lo que me daba miedo. El dato que de verdad causaba problemas era un hecho que yo no había guardado en ningún sitio: que alguien quiso quitarlo.

Así que ahora ese hecho viaja por su cuenta. Tiene una clave, una hora y el dispositivo del que vino, y pasa por iCloud igual que una tarea.

[Rainbow of Desire está en el App Store]({app}). La bóveda sigue ahí, y sigue preguntando. Solo que no pregunta por las cosas que tiraste tú.
