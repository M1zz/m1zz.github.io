---
title: Tres diagnósticos equivocados, y por qué todos los fallos parecían el mismo
description: Durante casi un año, los informes de fallos que me enviaba mi app se detenían todos en el mismo sitio, el principio. Así malinterpreté tres problemas antes de darme cuenta.
---
Durante casi un año, cada informe de fallo que enviaba mi app tenía exactamente 4.000 caracteres. No unos 4.000. Exactamente. Y todos terminaban en el mismo sitio, que era el principio mismo de la app, la parte que es idéntica tanto si falla como si no.

Hago [ClipKeyboard]({app}). Guardas lo que estás cansado de escribir, como una dirección, un saludo o un número de cuenta, y se convierte en teclas de un teclado que funciona dentro de cualquier otra app. Este artículo trata de cinco semanas de finales del verano en que la app se congeló unas cuantas veces en los teléfonos de la gente, y yo me equivoqué de causa tres veces seguidas. Cada vez estaba seguro de algo que en realidad no había comprobado.

![Las cinco semanas, según el registro de commits]({img}/days.png)

## Un bloqueo que cerré demasiado pronto

El 23 de agosto, a las 6:58 de la tarde, llegó un informe de la versión 5.0.1. La app se había congelado 1,28 segundos.

Un informe de bloqueo es una lista de muestras. Mientras la app está parada, el teléfono mira qué está haciendo unas cien veces por segundo y lo anota. Este seguía un único camino todo el tiempo. Eso suele significar una sola llamada detenida en un sitio y esperando, no muchas cosas un poco lentas.

Para leerlo bien hacen falta los símbolos de la app, el archivo que convierte direcciones en nombres de funciones. Miré mis compilaciones guardadas, vi que la más reciente era la 4.4.8 y concluí que no tenía los de la 5.0.1. Además, el informe se cortaba antes de su parte más profunda. Así que a la mañana siguiente escribí: causa sin confirmar.

Aun así quité lo que encajaba con la forma. Cuando la app pasa al frente, mira lo que acabas de copiar para ofrecerte guardarlo. Esa comprobación se hacía en el hilo principal, el que también dibuja la pantalla. Leer el portapapeles parece leer un valor, pero en realidad es una conversación con otro proceso. Si el portapapeles universal está activado y acabas de copiar algo en tu Mac, espera al Mac. El 24 de agosto a las 11:38, todas las lecturas automáticas del portapapeles salieron del hilo principal.

La tarde siguiente encontré la compilación 5.0.1. Había estado todo el tiempo en la carpeta de archivos, hecha 21 minutos antes del bloqueo. Yo había buscado la más reciente en el lugar equivocado y había parado. Con los símbolos puestos, el bloqueo estaba justo donde se vacía de la cola principal el código que se ejecuta al aparecer una pantalla. Ahí estaba la comprobación del portapapeles. La suposición que había dado por no confirmada era correcta.

Así que el primer diagnóstico equivocado no fue sobre la causa. Fue «esto no se puede saber», escrito por alguien que no había terminado de buscar. Ahora el documento tiene una línea para quien venga después: busca en todas las carpetas de archivos, por fecha.

## El sospechoso obvio

El 29 de agosto empezó a llegar otro tipo de informe desde la 5.0.4. iOS había cerrado la app a la fuerza. Cuando una app no termina de dibujar una pantalla a tiempo, o no se va cuando se lo piden, iOS deja de esperar y la termina.

Estos informes también dicen cuánto tiempo de procesador usó la app antes de que la terminaran. Aquí era casi todo el que le habían dado, 9,7 segundos de 10 en uno de los informes. La app no estaba parada esperando. Estaba trabajando a tope.

¿Qué podía trabajar tanto en la 5.0.4? Había exactamente un candidato. Esa versión había añadido un vídeo corto para compartir que mostraba el tiempo que la app te había ahorrado. Eran 102 fotogramas de 1080 por 1920, y todos se dibujaban en el hilo principal en cuanto se abría la hoja de compartir.

Lo arreglé. El dibujo salió del hilo principal, y cerrar la hoja ahora lo cancela. En el simulador, lo máximo que el hilo principal se quedaba quieto pasó de 484 milisegundos a 60. También escribí, en el mismo commit, que esto no estaba confirmado. Ni siquiera antes del arreglo el simulador se acercaba a los diez segundos. Mi suposición era que el codificador de vídeo de un teléfono real, más rápido, quitaba las pequeñas pausas que salvaban al simulador. No podía comprobar esa suposición.

Había tenido el cuidado de decirlo. Aun así escribí el documento como si fuera la causa.

## El único informe que coincidía

Dos horas después tenía un informe de un teléfono con una versión de iOS cuyos símbolos estaban por casualidad en mi Mac, y coincidían exactamente. Por primera vez podía leer por su nombre el lado del sistema de la pila.

No decía vídeo. Decía foco.

![El bucle del foco antes y después del arreglo]({img}/loop.gif "Lo que mostraba la pila, en palabras sencillas. Antes, cada paso se llamaba desde dentro del de arriba.")

En la app hay un campo de texto que construí yo, con los huecos de las plantillas resaltados. Cuando SwiftUI lo redibujaba, mi código miraba si el campo debía tener el cursor y, si era así, lo ponía ahí mismo. Poner el cursor en un campo suena a fijar un valor. No lo es. Envía un aviso hacia arriba por las vistas, y el campo contesta diciendo que ha empezado la edición. Mi código respondía a eso poniendo «con foco» en true, que es un cambio de estado, en mitad de un redibujado. SwiftUI responde a un cambio de estado redibujando. Y eso te devuelve al principio.

El arreglo fue esperar un compás. El cursor se mueve cuando el redibujado ha terminado y, si «con foco» ya tiene el valor que está a punto de recibir, nada lo vuelve a escribir. Las pruebas no comprueban el valor. Comprueban cuándo cambia. Volví a poner el código antiguo y las ejecuté, y fallaron dos de las cuatro.

Después volví al documento del vídeo y añadí una nota arriba del todo: este diagnóstico falló. No lo borré. Se queda como registro de lo que pasa cuando tratas las circunstancias como una causa. El arreglo del vídeo seguía siendo un buen arreglo. Solo que no era el arreglo de esto.

## Por qué no podía ver mi propio código

Quedaba una pregunta que debería haberme hecho al principio. ¿Por qué necesitaba una versión de iOS afortunada para ver algo? ¿Por qué ninguno de estos informes mostraba mi propio código?

La app recoge sus propios informes de fallos y bloqueos con el sistema de Apple para ello, y los envía a un almacenamiento que puedo leer. Antes de enviarlos, el código empaquetaba cada pila como texto y la cortaba a los 4.000 caracteres.

El problema era la forma de ese texto. La pila venía como datos anidados con sangría, así que cada marco estaba dentro del anterior y más sangrado. Cada marco costaba más caracteres que el anterior. Y el nombre de la biblioteca a la que pertenecía cada uno se escribía después de los marcos que llevaba dentro. Una vez que el texto entraba en los hijos del primer marco, nunca volvía a salir para escribir un nombre.

Reproduje el corte para verlo con mis ojos, con una pila inventada de 39 marcos en el mismo formato.

![Lo que quedaba de una pila después del corte]({img}/cut.png "Una recreación con una pila inventada. Los informes reales salían igual: 13 marcos y ningún nombre de biblioteca.")

Sobreviven trece marcos, y ni un nombre de biblioteca. Los trece son el cargador, main y el bucle de ejecución, la parte que todas las apps tienen en común. El extremo profundo, donde la app se había parado de verdad, era siempre lo que se cortaba. Al agrupar los fallos por lo que quedaba, casi cada fallo formaba su propio grupo. No podía preguntar cuál ocurría más, porque ninguno parecía tener relación con otro.

El 30 de agosto la app empezó a enviar una línea corta por marco, numeradas desde el lugar donde murió. Si el texto se alarga demasiado, descarta marcos del extremo de la raíz, no del que importa. Las pruebas escriben sus datos de ejemplo a mano, porque construirlos a partir de un diccionario barajaría el orden de las claves, y el orden de las claves era todo el accidente.

Los informes ya recogidos no se podían reparar. Hubo que tirarlos.

## Boca abajo

Un mes después, el 29 de septiembre, todos los informes de bloqueo que la app había enviado desde aquel arreglo tenían el mismo título. Todos señalaban como culpable a la función main de la app.

El código nuevo había dado algo por cierto sobre qué extremo de la pila era la raíz. Creía que la raíz estaba en el exterior y daba la vuelta a la lista para poner primero el marco más profundo. En realidad, el marco más profundo ya estaba en el exterior. El código había puesto boca abajo una lista correcta. Luego, lo que elegía al culpable tomaba el primer marco mío desde arriba, y ese era siempre main.

![La misma pila, tal como se enviaba antes y después del 29 de septiembre]({img}/order.png)

Las pruebas habían pasado todo el tiempo. Yo había escrito sus datos de ejemplo con la misma creencia que el código, así que estaban de acuerdo entre sí y los dos estaban mal.

El arreglo dejó de dar por cierto nada sobre eso. Mira los marcos. Si el cargador del sistema está al principio, la lista está boca abajo, así que le da la vuelta. Ahora las pruebas incluyen las dos formas.

## Tres maneras de estar seguro

Visto ahora, ninguno de los tres era un fallo difícil. Cada uno era yo estando seguro de algo en la dirección equivocada. «Esto no se puede saber», cuando sí se podía. «Esta es la causa», cuando solo era lo más probable que había en la habitación. «Este extremo es la raíz», en un código y unas pruebas que coincidían porque los dos los había escrito yo.

Lo que ha cambiado es sobre todo cómo escribo las cosas. El documento del bucle del foco tiene dos partes separadas, una para lo confirmado y otra para lo que solo es circunstancial. La lista de comprobación del final tiene una pregunta que me habría ahorrado un mes: ¿aparece alguno de los marcos en informes de distintas versiones de iOS? Si aparecen, esos son los de la app. Si no aparece ninguno, los marcos de la app nunca estuvieron en el informe. Y el código que lee las pilas ya no se fía para nada de mi idea del formato. Mira cada vez lo que tiene delante.

En noviembre una pila legible apuntó a un sitio donde yo nunca habría mirado: la app y el teclado esperando los dos a un archivo de ajustes compartido, porque cada vez que se dibujaba una pantalla se escribía en él el temporizador del periodo de prueba. Ahora se escribe una vez por hora.

[ClipKeyboard está en el App Store]({app}). Si alguna vez se te congela, el informe que envía ahora termina donde se detuvo, no donde empezó.
