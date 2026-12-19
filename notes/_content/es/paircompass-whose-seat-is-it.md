---
title: Dos personas, un asiento
description: Mi app de brújula le daba a cada persona de un grupo un asiento numerado, y escribía cada asiento como un solo registro. Hice cinco arreglos en seis días antes de preguntarme lo que había debajo. ¿De quién es el asiento?
---
Alguien de un grupo mira su teléfono, y una de las flechas lleva el nombre de otra persona. El mismo color, el mismo lugar en la lista, un nombre nuevo. Un poco después puede volver a cambiar. Nadie se ha ido y nadie se ha cambiado el nombre.

La app es [PairCompass]({app}). Hasta cuatro personas comparten el código de un grupo, y cada teléfono muestra una flecha que apunta a las demás, estén donde estén. Si se giran para quedar frente a frente al mismo tiempo, ambos teléfonos se dan cuenta. Este artículo trata de la idea más antigua de la app, la que decide qué flecha es de quién, y de la semana en que se vino abajo.

## Un asiento es un color, y un registro

El primer commit, de julio, describe un grupo como cuatro asientos fijos. El asiento 1 es naranja, el 2 celeste, el 3 verde, el 4 rosa. El número del asiento es el color, así que la misma persona tiene el mismo color en todos los teléfonos del grupo sin que nadie tenga que ponerse de acuerdo en nada.

En el servidor estaba igual de ordenado. Cada asiento es un registro, con el código del grupo y el número del asiento por nombre. Tu teléfono escribe tu posición en el registro de tu asiento cada cierto tiempo, y lee los otros tres.

![Cuatro asientos, cada uno con su color y su propio registro en el servidor]({img}/seats.png "Un grupo. Cada asiento es un solo registro en el servidor, con el nombre del grupo y del asiento.")

Ese diseño lleva dentro una suposición silenciosa, y estaba escrita. Junto al código que guarda un asiento, un comentario explicaba que gana quien guarda el último, «que es exactamente lo correcto: solo mi dispositivo escribe en mi asiento».

Hasta diciembre, nada en los registros dice lo contrario.

## 9 de diciembre

Entonces, en una sola noche, la del 9 de diciembre, entraron dos funciones. Ahora podías estar en más de un grupo a la vez. Y quien creaba un grupo podía sacar a alguien de él.

Las dos cargaban peso sobre el asiento. Con varios grupos, la app tenía que llevar la cuenta de qué asiento tenías en cada grupo y a quién habías visto allí. Con las expulsiones, tenía que averiguar quién estaba sentado en un asiento para poder despedirlo.

Lo que siguió fueron seis días de arreglar cosas que parecían problemas separados.

![Cinco arreglos entre el 9 y el 15 de diciembre, cada uno con la parte que creía culpable]({img}/fixes.png "De los commits. Los cuatro primeros arreglaron algo real, y ninguno de ellos era la causa del quinto.")

Esa misma noche, un grupo nuevo empezó a mostrar nombres de uno anterior. Cuando solo había un grupo, la app guardaba una lista de las personas que conocía. Esa lista ahora se pegaba al siguiente grupo que crearas, fuera cual fuera. La pasé solo al primer grupo y limpié los nombres que se habían extraviado.

Tres días después, alguien no podía ocupar ningún asiento. El servidor decía que no tenía permiso para escribir ese registro. El registro lo había creado la cuenta de otra persona, y por defecto solo la cuenta que crea un registro puede cambiarlo. Abrí la escritura en esos registros. Ese fue el día en que se reescribió el comentario de arriba.

![El mismo comentario en el código de sincronización antes y después del 12 de diciembre]({img}/comment.png "La primera línea es del código original. La reescritura admite que un asiento puede cambiar de manos.")

Antes del 12 de diciembre decía que solo mi dispositivo escribe en mi asiento. Después decía que un asiento podía haberlo creado otra persona, porque los asientos se heredan. Escribí esa frase como un arreglo. Al leerla ahora, es el problema entero dicho en voz alta. Si un asiento puede cambiar de manos, puede haber dos manos sobre él.

A la noche siguiente, nombres del grupo que acababas de dejar se colaban en el que acababas de abrir. Si cambiabas de grupo mientras la app todavía esperaba una respuesta, la respuesta llegaba y se archivaba en el grupo nuevo. Eso también significaba que una expulsión podía comprobarse contra el grupo equivocado. Hice que la app descartara cualquier respuesta que llegara después de haber cambiado.

La tarde después de esa, al sacar a alguien de un grupo se sacó a otra persona. Como un registro de asiento puede pasar de una persona a otra, la app había estado leyendo quién creó el registro para decidir qué cuenta bloquear. El creador era quien se había sentado allí por primera vez, que no era necesariamente quien estaba sentado ahora. Lo cambié para que leyera a la última persona que escribió. También hice que, al salir de un grupo, se borrara el registro de tu asiento solo si todavía era tuyo.

Cada uno de estos era un error real con un arreglo real. Cada vez, traté el asiento como algo que simplemente resultaba compartirse de vez en cuando.

## El asiento que parecía vacío

El quinto, el 15 de diciembre, fue el de los nombres que se intercambiaban. El informe traía los nombres de dos personas reales. Las llamaré B y C.

Esto es lo que hacían las reglas antiguas, en orden.

![La antigua regla del asiento como secuencia: B deja de compartir, C ocupa el asiento 2 y después los dos siguen escribiendo el mismo registro]({img}/swap.gif "Dibujado a partir de la explicación del arreglo del 15 de diciembre, con letras en lugar de nombres. No es una grabación.")

B desactivó la ubicación compartida. La app lo trató como una salida y borró el registro de B. Luego C entró en el grupo. La app buscó un asiento vacío, y en el asiento 2 no había registro, así que a C le tocó el 2. Cuando B volvió a compartir, el teléfono de B todavía creía estar en el asiento 2, así que escribió en el 2. El teléfono de C escribía en el 2. Los demás teléfonos leían el asiento 2 y veían a quien hubiera escrito el último. La flecha celeste era de B, luego de C y luego de B.

Dejar de compartir no era la única entrada. La app también daba por vacío un asiento cuando su registro llevaba quince minutos sin actualizarse. Así notaba que alguien se había ido. Pero quince minutos de silencio son también el aspecto que tiene una noche con la app cerrada.

Para comprobarlo, copié de la app la regla antigua y la nueva a un script corto y ejecuté las dos en las mismas situaciones.

![Qué asiento recibe quien acaba de llegar con la regla antigua y con la nueva, en cuatro situaciones]({img}/rules.png "Las dos reglas, copiadas de la app. El rosa significa que a quien llegó le dieron un asiento que otra persona seguía usando.")

Con la regla antigua, B perdía el asiento en tres de los cuatro casos. En el primero no importaba cuánto tiempo llevara B ausente, porque el registro ya no existía. Con la nueva, B conserva el asiento hasta que pasa una semana.

## De quién es

El código antiguo hacía una sola pregunta sobre un asiento: ¿lo está usando alguien ahora mismo? La pregunta que importaba era otra. ¿De quién es?

Así que desde el 15 de diciembre un asiento pertenece a quien está en él durante siete días desde la última vez que escribió. Dejar de compartir ya no borra nada. Deja en tu asiento un registro con tu nombre y sin posición. Dice que el asiento está ocupado sin decir dónde estás. Cerrar la app por la noche no libera tu asiento, y un fin de semana largo tampoco. La app se niega además a escribir sobre un asiento que tiene otra persona. Primero comprueba la copia del servidor, y el guardado está preparado para fallar si el registro cambió entretanto. Si resulta que otra persona llegó antes, tu teléfono deja su registro en paz y te pasa a un asiento libre. Tu color cambia. Tu nombre se va contigo.

Hay una excepción, y va en el otro sentido. Si quien creó el grupo saca a alguien, su asiento queda libre al instante.

Con este cambio llegaron diez pruebas. Cubren dejar de compartir, tres días de silencio, ocho días de ausencia, una persona expulsada, un grupo lleno, el orden en que se ofrecen los asientos y la regla de que nadie escribe sobre un asiento que tiene dueño.

## Los teléfonos que no se han actualizado

Hay algo a lo que un arreglo así no puede llegar. Las versiones antiguas de la app leen un registro de asiento sin posición como un asiento vacío, como han hecho siempre. Dos personas con versiones antiguas todavía pueden acabar en un mismo asiento.

Por eso cada registro lleva ahora el número de compilación de la app que lo escribió. Si alguien de tu grupo tiene una versión más antigua, la app te lo dice una vez, y la pantalla del grupo tiene un botón que le envía un enlace para actualizar. No puede obligar a nadie a actualizar. Al menos puede decirte por qué un nombre podría verse mal, y a quién pedírselo.

## Lo que cambió por debajo

Cuatro de esos cinco arreglos siguen importando. Un grupo nuevo no debería mostrar los nombres de otro. Una respuesta que llega tarde no debería archivarse en el grupo equivocado. Una expulsión debería alcanzar a la persona correcta. Pero cuatro veces arreglé lo que podía ver y conservé la idea del asiento que lo causaba. El comentario reescrito del 12 de diciembre fue lo más cerca que estuve de decirlo, antes de que el quinto error lo dijera por mí.

Hoy, el asiento en [PairCompass]({app}) sigue siendo un color y sigue siendo un solo registro. Lo que cambió es que tiene dueño, y su dueño lo conserva durante una semana de silencio.
