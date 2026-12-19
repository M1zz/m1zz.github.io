---
title: La mejor forma de usar mi app es no abrirla nunca
description: Mi app es un teclado. Se puede usar a diario sin abrir la app ni una vez, y casi todo lo que yo había construido estaba esperando a que alguien la abriera.
---
Un amigo te pide tu número de cuenta. Cambias de teclado, pulsas la tecla que dice «Bank account» (cuenta bancaria) y el número ya está en el mensaje. Luego guardas el teléfono.

Acabas de usar [ClipKeyboard]({app}) y no la has abierto. La app es el lugar donde guardas lo que estás cansado de escribir: una dirección, un saludo, un número fiscal. Después, todo eso queda en un teclado que aparece dentro de cualquier otra app. Si funciona como debe, no tienes ningún motivo para volver.

Tardé demasiado en tomármelo en serio. Seguía construyendo cosas que empezaban con las palabras «cuando se abra la app».

![El teclado de ClipKeyboard, una plantilla y la lista dentro de la app]({img}/app.png "Las dos primeras pantallas son el teclado, tal como se ve en la vista previa de la propia app. Solo la tercera es algo para lo que necesitarías la app.")

## Un teclado que no puede avisar a nadie

Quería saber cuántos días la usaba la gente de verdad. Sin nombres y sin texto, solo si una copia concreta de la app se había usado ese día.

En una app corriente lo anotas cuando la app se abre. Un teclado es otra cosa. En un iPhone es un programa pequeño y aparte, con muy poca memoria, y la gente hace bien en desconfiar de uno que se conecta a internet. El mío no se conecta. Solo puede dejar una nota en un espacio de almacenamiento que comparte con la app, y es la app la que tiene que entregar esa nota.

Así que el 30 de abril hice que el teclado sumara uno a un número cada vez que aparecía. Cuando se abría la app, enviaba el número y lo ponía otra vez a cero.

Eso deja fuera justo a las personas por las que yo preguntaba. Si nunca abres la app, el número crece y nadie se entera. Por eso, tres horas después, esa misma noche, añadí una segunda parte. Una app de iPhone puede pedirle a iOS que la despierte en segundo plano de vez en cuando. El momento lo elige iOS. Mi app se despertaría, enviaría el número y volvería a dormirse.

El comentario que escribí encima dice que así se puede seguir a quienes solo usan el teclado.

## Dos maneras de no contar

No fue así, y por dos motivos distintos.

El primero es que un número no lleva fechas. Pongamos que usas el teclado de lunes a viernes y que la app se despierta el sábado. Lo que llega es «cinco veces», el sábado. Cinco días de uso se han convertido en uno, y es un día en el que ni lo tocaste.

El segundo llegó en julio, cuando me deshice del servicio de analítica que venía usando y empecé a enviar los recuentos a mi propio almacenamiento en los servidores de Apple. La parte de segundo plano conservó su forma antigua. Empezaba a enviar y, en la línea siguiente, le decía a iOS que había terminado. iOS le cree a la app. La volvía a dormir con el mensaje a medio salir por la puerta.

Mi nota del 9 de agosto lo dice sin rodeos: el camino pensado para contar a quienes no abren la app no era capaz de enviar nada.

![Las mismas dos semanas, contadas por tres versiones]({img}/days.gif "Dos semanas inventadas, pasadas por las tres versiones de la regla. iOS despierta la app los días 7 y 14. En agosto, los días se rellenan tarde, pero en su sitio.")

El arreglo fue un pequeño diario. Ahora el teclado apunta la fecha, con un recuento al lado. Cuando la app tiene ocasión, envía cada día con su propia fecha, espera a que ese día haya llegado de verdad y solo entonces lo tacha. El día de hoy siempre se queda sin enviar, porque hoy todavía no ha terminado.

Si abres la app al cabo de dos semanas, esas dos semanas aparecen donde les corresponde. El recuento llega tarde. No llega mal.

## Alguien la habrá abierto

Que la despertaran tuvo otro efecto secundario, y este tardé más en verlo.

Cuando iOS despierta una app, la app arranca. Se ejecuta el mismo código que cuando tocas el icono. Cualquier línea que diga ahí «la app se abrió» lo está diciendo ahora sin nadie delante de la pantalla. En julio, esa línea estaba ahí. A una persona que solo usaba el teclado se la anotaba como alguien que abre la app, que es justo lo único que no hace. Desde agosto, la app espera a estar de verdad en pantalla para decirlo.

Ese mismo mes añadí una protección contra los cierres inesperados al arrancar. Si un arranque no llega a completarse, el siguiente empieza en un modo prudente, con la sincronización y las copias de seguridad en reposo durante un rato. Ya ves por dónde va esto. Una app a la que despiertan en segundo plano y vuelven a dormir tampoco termina de arrancar. Para esas personas, la protección veía una app que se colgaba una y otra vez. Me enteré en noviembre, cuando me puse a mirar una cifra preocupante de arranques fallidos y resultó que la mayoría no había fallado nunca.

![Cómo leen tres partes de la app un arranque sin nadie delante]({img}/wake.png "El mismo hecho, leído de tres maneras.")

Repasando el código para este artículo encontré un tercero. La app solo pide una valoración después de haberse abierto cinco veces, entre otras condiciones. Ese contador sube cada vez que la app arranca, la arranque quien la arranque. Así que iOS puede arrancar mi app unas cuantas veces en segundo plano y acercar a alguien al momento en que le preguntan qué le parece. Hoy sigue siendo así.

## La puerta del final

Hay un momento en que la gente sí tiene que abrir la app, y es el primero. Tiene que guardar algo y después entrar en los ajustes del iPhone y activar el teclado. Sin esa segunda parte, la app es una lista de notas.

Yo sabía que era el paso más importante y lo puse el último. Mi razonamiento era que un viaje a los ajustes rompe el ritmo, así que es mejor enseñar antes todo lo demás. En la versión del 6 de agosto, todo lo demás era mucho. Creabas un fragmento y lo probabas. Creabas una plantilla y la probabas, luego convertías un fragmento en plantilla, luego creabas una tecla que guarda varios valores. Después de todo eso, llegabas al teclado.

Dos semanas más tarde dejé escrito qué fallaba. Le estaba dando a la gente nueva una casilla vacía cuatro veces, y nunca le había enseñado para qué servía la app.

![Lo que pedía cada primer uso, en orden]({img}/firstrun.png "El orden de los pasos en cuatro versiones del primer uso, sacado de las notas de cada cambio.")

El 20 de agosto las casillas desaparecieron. Ya había algunas teclas preparadas y solo tenías que pulsarlas. El teclado seguía siendo lo último.

Y el último paso tenía un agujero. Si cerrabas la página que explicaba cómo activar el teclado, la app lo daba por hecho y no volvía a mencionarlo. La persona que más ayuda necesitaba era justo aquella a la que dejaba de ayudar.

## ¿Está activado?

Hasta preguntar si el teclado estaba activado salió mal, y en los dos sentidos.

Al principio la app buscaba una marca que el teclado deja la primera vez que aparece. Así que, si lo habías activado y aún no lo habías usado, te decía que no estaba activado. El 6 de agosto hice que revisara también la lista de teclados del iPhone y que le bastara con cualquiera de las dos cosas.

Pero esa marca no la borra nadie. El teclado no puede recoger lo suyo cuando lo quitas de los ajustes, porque para entonces ya no se está ejecutando. Así que cualquiera que lo hubiera usado una vez quedaba «activado» para siempre. Llegó un aviso desde un teléfono en el que el teclado no estaba configurado y no aparecía ninguna ayuda.

![Cuatro situaciones y lo que concluyó cada versión]({img}/switch.png "En naranja, los casos en que la app se equivocaba. Ahora la marca solo se usa cuando no se puede leer la lista.")

Desde el 25 de agosto decide la lista. La ayuda tampoco tapa ya la pantalla. Es una franja en la parte de arriba y no tiene botón de cerrar. Se va cuando el teclado está activado.

## Un buen momento

El primer uso se rehízo otra vez el 25 de octubre. Quien llega ve una página en blanco y un dibujo breve de la idea. Copia algo, lo pega, lo envía, y después hace lo mismo pulsando una sola tecla. Luego guarda una cosa suya.

La página del teclado llega justo después de ese guardado. En el código hay una nota que explica por qué. La app no puede saber cuándo te has ido a otra app y has echado de menos tener allí el teclado. Así que pregunta en el momento en que es más probable que lo quieras, cuando acabas de guardar algo.

Puedes decir «más tarde». Una línea se queda encima de la lista hasta que lo hagas.

## Lo que sigo sin ver

Todavía falta gente. Si alguien configura el teclado, no vuelve a abrir la app y iOS nunca la despierta, su diario se queda en su teléfono. Pasados 120 días empieza a soltar las páginas más antiguas. Y si no le ha dado al teclado lo que Apple llama Acceso total (Full Access), puede que ni siquiera consiga escribir en el diario.

Podría cerrar ese hueco dejando que el teclado se conectara a internet. Prefiero quedarme con el hueco. Lo que la app sí envía está detallado en su página de privacidad, igual que el hecho de que no hay un interruptor para desactivarlo. Lo que guardas y las palabras que escribes no forman parte de eso.

Todas las funciones de [ClipKeyboard]({app}) son gratis hasta que la hayas usado cien veces para insertar algo. Ábrela una vez, guarda tu dirección, activa el teclado. No me importa si no vuelvo a verte.
