---
title: Cerrada mientras dormía
description: En julio dejé escrito un riesgo que no iba a correr con los datos de mi app. Un valor predeterminado ya lo había corrido por mí, y cerraba la app cuando nadie la estaba usando.
---
La mayoría de los cierres inesperados tienen un testigo. Tocas algo, la pantalla se congela, la app desaparece y sabes qué estabas haciendo cuando pasó. El de esta historia ocurre con el teléfono en un bolsillo. La app no está en la pantalla. Puede que nadie la haya abierto ese día. El sistema la arranca en silencio, la pone a dormir y luego la cierra.

El informe que deja lleva un código, 0xdead10cc. Si lees en voz alta las letras y los números en inglés, sale "dead lock". Apple lo usa cuando una app se cerró porque se durmió mientras mantenía bloqueado un archivo.

Mi app es [Mochimo]({app}), un diario que llevas conversando con un pequeño personaje. En noviembre llegaron tres de estos informes, de tres versiones distintas. Detrás estaba una decisión que había tomado en julio, y que había dejado por escrito: no mover los datos del diario a un lugar arriesgado. Los datos se habían mudado allí de todos modos.

![Una app abre su diario en una carpeta compartida, la ponen a dormir y la cierran]({img}/asleep.gif "Un esquema de lo que describen los informes, en cuatro pasos.")

## El riesgo al que dije que no

El 29 de julio la app estrenó un widget para la pantalla de inicio y la de bloqueo. Muestra al personaje y una frase suya, y nada más.

Tuve cuidado con cómo le llega esa frase al widget. El commit dice que el widget no juzga nada. Cada frase la escribe la app y la deja donde el widget pueda recogerla, y el widget solo dibuja. Si dos lugares deciden lo que dice el personaje, tarde o temprano dirán cosas distintas, y entonces deja de ser un solo personaje.

Para que el widget pueda recoger algo, la app y el widget necesitan un sitio al que ambos lleguen. En un iPhone eso es una carpeta compartida, y la consigues dando a los dos el mismo permiso. Lo hice, y puse allí un pequeño archivo de ajustes.

El diario en sí no lo toqué, y dejé escrito por qué. Para que el widget pudiera leer el diario habría tenido que mover la base de datos a la carpeta compartida, lo que significa mover los datos de personas que ya usaban la app. El commit termina esa idea así: no es un riesgo que valga la pena correr para añadir un widget.

## Lo que hizo el permiso

No escribí ningún código que moviera el diario. Tampoco escribí ningún código que dijera dónde debía estar.

El sistema de almacenamiento que usa la app tiene un ajuste para eso, y yo lo había dejado en su valor predeterminado. La documentación de Apple sobre ese valor tiene una sola frase: le dice al sistema que use el contenedor de grupo principal de la app como ubicación raíz del almacenamiento. Un contenedor de grupo es la carpeta compartida. Antes del 29 de julio la app no tenía ninguno. Desde ese día lo tuvo, así que allí se creó el diario.

![Tres esquemas: el plan de julio, dónde estaba realmente el diario y dónde está ahora]({img}/where.png "La columna del medio es el diagnóstico del 27 de noviembre. En el código, lo único que la separa de la izquierda es un valor predeterminado.")

Así que el widget nunca leyó el diario, tal como estaba previsto, y el diario estaba en la carpeta compartida, al lado del único archivo pequeño que el widget sí leía. Tenía el riesgo sin tener la función.

## Tres informes

No falló nada que alguien pudiera ver. La app se abría y guardaba como siempre.

Una carpeta compartida tiene una regla que la carpeta propia de una app no tiene. Otros programas pueden llegar a ella, así que el sistema no deja que una app dormida mantenga bloqueada una base de datos allí. Si la app se ha dormido con un bloqueo en la mano, el sistema no espera a averiguar si alguien más necesita el archivo. Cierra la app.

Casi siempre, una app no tiene ningún bloqueo cuando se duerme. Abre la base de datos al arrancar, en una fracción de segundo, mucho antes de que nadie suelte el teléfono. Pero los iPhone también arrancan apps en segundo plano, por adelantado, para que se abran más rápido cuando por fin las tocas. A una app arrancada así la pueden poner a dormir en cualquier momento.

Uno de los tres informes lo pilló en el acto. El hilo principal estaba dentro de la primera función de la app, atravesando el sistema de almacenamiento y entrando en el código de la base de datos, abriendo el diario. De ahí nunca volvió. La app se había arrancado en segundo plano, la pusieron a dormir a medio abrir sus propios datos y por eso la cerraron.

## Leyendo el código no se podía encontrar

Dos días antes del diagnóstico, el 25 de noviembre, había pasado un día leyendo la app entera en busca de lugares donde pudiera cerrarse. Ese día no podía acceder a los informes de fallos, así que leí el código fuente y arreglé lo que encontré en cuatro tandas: el micrófono, la voz del personaje, las fotos, las importaciones.

Este no estaba ahí para que lo encontrara. Todos los fallos que arreglé ese día estaban en algo que yo había escrito. Este estaba en algo que no había escrito, una ubicación que nadie eligió. Puedes leer cada línea de una app y no ver un valor predeterminado, porque un valor predeterminado no tiene línea.

![Cinco fechas de julio a noviembre de 2026]({img}/dates.png "Del registro de commits. El punto azul es el día de la lectura, dos días antes de leer los informes.")

El 27 de noviembre tenía los informes, y el arreglo del cierre en sí fue un argumento. Donde la app prepara su almacenamiento, ahora dice que el contenedor de grupo es ninguno. El diario se abre en la carpeta propia de la app, donde ningún otro programa puede llegar y la regla sobre dormir no se aplica.

Quedaba lo que me había negado a hacer en julio. Ahora había diarios en la carpeta compartida, y había que moverlos.

## Una base de datos son cuatro cosas

Es tentador pensar en el diario como un archivo. Es un conjunto. Está el archivo principal, dos acompañantes que la base de datos usa mientras trabaja y una carpeta oculta para los valores grandes, que aquí son las fotos. Si mueves tres de los cuatro y algo te detiene, lo que tienes en el sitio nuevo no es un diario más pequeño. Es uno roto.

Así que la mudanza es todo o nada. Reúne cada pieza del conjunto y las mueve una por una. Si falla una sola, devuelve a su sitio las que ya había movido, y en ese arranque la app abre el diario donde siempre ha estado. Sigues viendo tus notas. La próxima vez lo intentará de nuevo.

También tiene que soportar que la ejecuten otra vez, porque se ejecuta en cada arranque. Si ya hay un diario en la carpeta propia de la app, no toca nada.

![Contenido de las carpetas antes y después de la mudanza en tres casos]({img}/move.png "La regla de la mudanza, copiada a un script y ejecutada con archivos vacíos de reemplazo: un primer arranque, un segundo arranque y un arranque en el que una pieza está bloqueada.")

El commit dice que lo probé en una carpeta temporal antes de publicarlo: el conjunto se mueve, los demás archivos de la carpeta compartida se quedan y una segunda ejecución no cambia nada. La tabla de arriba es esa prueba repetida para este artículo, con el caso bloqueado añadido.

## Lo que no he visto

Ese commit termina con una frase que debo repetir aquí. Si las notas existentes siguen apareciendo en un teléfono real después de actualizar es algo que tiene que comprobar una persona. No tengo ningún registro que diga que se comprobó, ni ninguno que diga que los informes 0xdead10cc cesaron. El arreglo salió en la versión 2.3.2, cuyas notas de versión solo dicen que la app podía cerrarse de repente y que ya no debería.

Lo que puedo decir es más limitado. La preparación del almacenamiento ya no deja la ubicación en manos de un valor predeterminado. La nombra. Y el widget sigue leyendo un archivo pequeño y nada más, como se pretendía desde el principio.

[Mochimo se puede descargar gratis]({app}), con espacio para tres metas antes de necesitar Pro. En julio pensaba que el riesgo era mover los datos de la gente. Los datos llevaban todo ese tiempo en el lugar arriesgado, y moverlos era la salida.
