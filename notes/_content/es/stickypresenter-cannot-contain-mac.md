---
title: Tres versiones perdidas por la palabra Mac
description: Mi control remoto para iPhone maneja un temporizador en un Mac. En dos días, los servidores de Apple rechazaron sin ruido tres versiones seguidas, por una frase de Siri.
---
"Start a Mac timer with Remote Controller" (inicia un temporizador del Mac con Remote Controller). Es una frase perfectamente correcta para decirle a Siri. Remote Controller es mi app para iPhone, un control remoto de un temporizador que funciona en un Mac, y esa frase lo inicia.

Para la noche del 28 de octubre, esa frase me había costado tres versiones de la app. Cada una se subió sin quejas, entró en el procesamiento de Apple y nunca salió por el otro lado. Entre la primera y la tercera, lo único que cambié fue el número de versión y el título de las notas de la versión.

[StickyPresenter]({app}) es una app de Mac para gente que da charlas. Hace flotar notas y una cuenta atrás sobre tus diapositivas, y una app de iPhone aparte te deja iniciar, pausar y ajustar el temporizador desde el otro lado de la sala. Esto va de la parte de hacer una app que ningún usuario ve jamás: los números y los textos cortos que la tienda lee antes que ninguna persona, y cuántas veces fue ahí donde murió una versión.

## Los números solo suben

Las primeras lecciones fueron sobre números, y una de ellas tuve que aprenderla tres veces.

Toda app tiene dos números. La versión es la que ves en la tienda, como 1.0.5. El número de compilación es un contador de cada subida. Yo daba por hecho que una versión nueva empezaría su propia cuenta. El 19 de agosto subí la 1.0.5 de la app de Mac como compilación 1, y la tienda la rechazó.

> Este paquete no es válido. El valor de la clave CFBundleVersion [1] en el archivo Info.plist debe contener una versión superior a la de la versión subida anteriormente [6].

En una app de Mac, el número de compilación es un solo contador para toda la vida de la app. Nunca retrocede, pase lo que pase con la versión. La 1.0.4 había sido la compilación 6, así que la 1.0.5 pasó a ser la 7. Escribí la regla en el archivo del proyecto y en mi lista de tareas para no volver a hacerlo.

El 25 de agosto volví a hacerlo, de una forma más ingeniosa. Calculé el número siguiente a partir de mi propia copia del código, que iba atrasada. La versión anterior, la 1.0.6, ya se había subido como compilación 8, pero mi copia no se había puesto al día, así que elegí el 8. La tienda respondió con la misma frase y otro número entre los corchetes. Esa vez la lección fue traer el código más reciente antes de contar.

Después subí la 1.0.8 como compilación 1. La misma respuesta, con un 9 entre los corchetes.

![Los números de compilación de la app de Mac, con los tres intentos rechazados]({img}/builds.png "Cada marca naranja es una subida que la tienda devolvió antes de que nadie la mirara.")

Parte de la razón por la que seguía tropezando es que el control remoto del iPhone sigue otra regla. En iOS, una versión nueva puede volver a contar desde 1. La 1.0.8 del control remoto era de verdad la compilación 1, y estaba bien. Dos apps en un mismo proyecto, con reglas opuestas sobre el mismo número. La nota que encabeza el archivo con los números del control remoto dice ahora, con todas las letras, que no hay que copiar la regla de la app de Mac ni intentar llevar las dos a la par.

## Un dispositivo que no pensaba admitir

Al día siguiente del primer rechazo, rechazaron el control remoto por otro tipo de razón.

> ... tienes que incluir todas las orientaciones Portrait, PortraitUpsideDown, LandscapeLeft y LandscapeRight para admitir la multitarea del iPad.

No me había propuesto hacer una app de iPad. El proyecto decía que el control remoto funcionaba en iPhone y iPad, y una app de iPad tiene que funcionar en todas las orientaciones. Un control remoto que sostienes con una mano va en vertical por naturaleza, y cada línea de texto de sus pantallas estaba escrita para un teléfono. Así que lo dejé solo para iPhone. En un iPad se puede instalar y usar igual que cualquier otra app de iPhone.

Todo esto era molesto, y nada de ello era misterioso. La tienda decía qué no le gustaba, citaba el número y cortaba el paso en la puerta. Octubre fue distinto.

## 28 de octubre

Esta es la noche del control remoto, tal como la cuenta el registro.

![Las subidas del control remoto y sus notas de la versión durante dos días]({img}/day.png "Las horas son de los commits. Las compilaciones 4, 5 y 6 nunca llegaron a revisión.")

La noche del 27 de octubre subí la versión 1.0.9 como compilación 4. Era una grande para el control remoto: 24 idiomas y una explicación mucho mejor de qué hacer cuando no encuentra tu Mac.

No le llegó a nadie. Al atardecer siguiente, a las 19:16, moví sus notas de la versión a un título nuevo, para que el mismo texto saliera con lo que viniera después. Cuatro minutos más tarde subió la compilación 5, como 1.0.10. A las 20:30 volví a cambiar el título para que coincidiera con ese número. A las 22:17 lo cambié otra vez, porque la 1.0.10 tampoco le había llegado a nadie. A las 22:30, la compilación 6, como 1.0.11.

![Las mismas notas de la versión bajo cuatro títulos]({img}/notes.gif "El archivo real. El texto no cambió nunca, solo el número de encima.")

Las notas son el registro más claro de ese día. Todas las versiones del texto son las mismas cuatro líneas, sobre idiomas y conexión, y no dejaban de prometérselas a un número que no llegaba.

## Una palabra

A las 23:32 quité una frase de la app, en los 24 idiomas.

El commit tiene una sola oración. Dice que "Start a Mac timer with …" fue rechazada en todos los idiomas con las palabras "cannot contain mac" (no puede contener mac), y que eso era lo que había hecho fallar las compilaciones 4, 5 y 6 durante el procesamiento. La única frase que le queda a Siri es "Start a timer with Remote Controller" (inicia un temporizador con Remote Controller).

![Las dos líneas que detuvieron una subida]({img}/lines.png "De los commits del 28 de octubre y del 9 de noviembre. La palabra Mac sigue en la segunda línea.")

La frase había entrado el 17 de octubre, cuando le añadí atajos de Siri al control remoto. La compilación 4 fue la primera subida que la llevaba dentro. Así que el control remoto no podía publicarse mientras existiera esa frase. Se había traducido a todos los idiomas que habla la app, y la rechazaron en todos y cada uno.

La compilación 7 subió veinte minutos después del arreglo. A partir de ahí, las notas de la versión dejaron de mudarse.

## Otra vez, once días después

El 5 de noviembre el control remoto ganó una app para Apple Watch. La muñeca recibe un toque cinco minutos y un minuto antes del final, y puedes iniciar o pausar el temporizador desde el reloj. Una de sus acciones de Siri venía con una descripción: "inicia o pausa el temporizador de tu Mac a través del control remoto del iPhone".

El 9 de noviembre, la compilación 10 del control remoto se topó con el mismo código de error. Esta vez la palabra era iPhone. El arreglo llegó ocho minutos después del commit de la compilación 10. Ya había aprendido dónde mirar.

Esta es la parte que no entiendo del todo. La nueva descripción sigue diciendo "your Mac" (tu Mac). El commit señala que una descripción que mencionaba Mac ya había pasado en el lado del iPhone, así que dejé esa palabra en paz, y el comentario que puse después en el código dice que pasó. Por lo que puedo ver en mis propios registros, lo que se comprueba son los nombres de dispositivos, y el lugar donde aparecen importa. A una frase que dices en voz alta se le aplica una regla más estricta que a una oración que describe una acción. Cuento lo que pasó, no una regla que haya visto escrita.

## Nombres que siguen ocupados

No todo lo que perdí fue una compilación.

A principios de noviembre configuré los planes de pago. Los identificadores de producto, los nombres internos que usa una tienda para algo que puedes comprar, se crearon primero en la app equivocada, el control remoto en lugar de la app de Mac, y después se borraron. Un identificador de producto borrado no se puede volver a usar. Así que el 7 de noviembre los planes de la app de Mac recibieron identificadores nuevos, acabados en .mac. Es el único lugar del proyecto donde añadir la palabra Mac arregló algo.

## Una lista que conservo

Vistos en conjunto, los mensajes de la tienda son en realidad educados. Cada uno cita la línea que no le gustó.

![Los rechazos de la tienda, citados, con lo que cambió]({img}/said.png "Citas de los mensajes de los commits, recortadas donde se indica.")

Lo que tienen en común es que ninguno trataba de lo que hace la app. Trataban de un contador que yo había entendido mal, de un dispositivo en el que no había pensado y de unas pocas palabras que había escrito para Siri sin imaginar que alguien las revisaría.

La acción del reloj lleva ahora una advertencia encima de su descripción, en el código, para quien la edite después. Dice que un nombre de dispositivo como iPhone bloquea la subida, y que Mac pasó.

[StickyPresenter está en la App Store]({app}), con la app de Mac y el control remoto del iPhone en la misma página. Puedes pedirle a Siri que inicie un temporizador. Eso sí, no menciones el Mac.
