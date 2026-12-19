---
title: Diez minutos de olas ocupan 231 MB en cuanto los abres
description: Mi app para dormir se congelaba al darle a reproducir. Había encontrado el motivo en junio, lo había anotado y lo estuve rodeando durante cinco meses.
---
El archivo de diez minutos de olas del mar de mi app pesa 9.6 MB. Antes de que tu teléfono pudiera reproducir la primera ola, tal como yo lo había escrito, ese archivo tenía que abrirse hasta ocupar 231 MB. Mientras eso ocurría, no podía moverse nada más en la pantalla. En la versión que la gente tenía en octubre, tardaba unos dos segundos.

Dos segundos son mucho tiempo para quedarse mirando un botón que acabas de pulsar. Son más largos cuando estás tumbado a oscuras y el botón es una luna.

Hago [Dalbit]({app}), una app para dormirse con sonido. Eliges un fondo como la lluvia o las olas, le pones encima sonidos pequeños, como gotas de agua, pájaros o un cuenco tibetano, y programas un temporizador que lo va apagando todo cuando ya te has dormido. Esto trata de una idea que había en su código de audio, y de cuánto tiempo la mantuve después de saber que estaba mal.

![El tamaño de los archivos de cuatro sonidos de la app, y lo que ocupan una vez abiertos]({img}/sizes.png "Medido en los propios archivos de sonido de la app. Las barras naranjas son lo que el código antiguo armaba en memoria antes de tocar una nota.")

## Empaquetado y abierto

Un mp3 va muy apretado. Descarta lo que tu oído no va a echar de menos y guarda el resto de forma compacta. Un altavoz no puede usar esa forma. Antes de que salga nada, algo tiene que volver a convertirlo en simples números, uno por cada instante diminuto de sonido, para cada oído.

En un archivo de alta calidad son 48 000 números por segundo y por oído. Mi código guardaba cada uno en cuatro bytes. Diez minutos de olas, abiertos así, son 231 MB. Es unas veinticuatro veces el archivo.

Hay dos maneras de manejarlo. Puedes abrir un poco cada vez, justo por delante de donde va sonando, y tirarlo cuando ya se ha oído. O puedes abrirlo todo de golpe, tenerlo en memoria y reproducir desde ahí.

Hasta noviembre, la app hacía lo segundo. Tiene un atractivo real. Una vez abierto el sonido, repetirlo es trivial y nada puede entrecortarse porque el almacenamiento vaya lento. El costo llega primero, todo entero, antes de que empiece el sonido. Y el código estaba pagando ese costo en el hilo principal, la misma parte del teléfono que dibuja la pantalla y responde a tu dedo.

## Junio: le puse nombre y luego lo esquivé

El 22 de junio la luna dio un tirón. En Dalbit deslizas la luna hacia un lado para pasar al siguiente sonido, y ella rueda. Algunas veces, el primer fotograma de ese giro se atascaba.

Encontré el motivo esa mañana y lo anoté con claridad. El gesto llamaba al código que reproduce un sonido, ese código abría el mp3 entero en el hilo principal, y durante unas decenas de milisegundos la pantalla no podía dibujar. Solo pasaba a veces porque dependía de la duración del archivo, de cuántas capas estuvieran sonando y de si el teléfono había leído el archivo hacía poco.

El diagnóstico es correcto. Lo que hice con él fue otra cosa.

El giro dura 0.6 segundos. Así que cambié el gesto para que actualizara el color y el nombre de inmediato, y esperara 0.62 segundos desde tu último deslizamiento antes de cargar el sonido. Si deslizabas cinco veces deprisa, solo se abriría el último sonido. El comentario que dejé dice que ahora el bloqueo ocurriría sobre una luna que ya se había detenido, así que nadie lo notaría.

![Tres líneas de tiempo: el deslizamiento de junio, pulsar reproducir en la versión 4.1.1 y pulsar reproducir ahora]({img}/wait.gif "Un diagrama. Los dos segundos vienen de un informe de bloqueo de la versión 4.1.1. La pausa de junio se describió como decenas de milisegundos y está dibujada más grande para que se vea.")

El giro quedó suave. La pausa no se fue a ninguna parte. La había movido a un momento en que la pantalla estaba quieta, lo que la hacía invisible al deslizar. No servía de nada para el momento en que pulsas reproducir y miras la luna, esperando a que responda.

## Octubre: le puse una etiqueta

En octubre añadí registros y marcas de tiempo por toda la app, para ver adónde se iba el tiempo. Una de ellas rodeaba el código que abría el sonido de fondo. Al lado escribí que aquello era lo más pesado que hace la app.

Así que en octubre tenía la causa escrita en un commit de junio y una etiqueta en el código que lo llamaba el paso más pesado. El código bajo esa etiqueta seguía igual.

## 12 de noviembre: los dos segundos

Entonces llegó un informe sobre la versión 4.1.1. Los teléfonos de la gente se habían quedado bloqueados, y el informe señalaba esa función. Pulsabas reproducir, la app abría diez minutos de estéreo a 48 kHz en unos 230 MB y la pantalla se detenía unos dos segundos.

El arreglo entró esa noche. La app ya no abre el fondo en absoluto. Le entrega el propio archivo al sistema de audio, que lo lee del almacenamiento a medida que suena. Para repetirlo, la app pone en cola el archivo entero dos veces. Cada vez que se gasta una pasada, pone en cola otra más. Siempre hay dos en la fila, así que el final de una pasada se une al principio de la siguiente sin hueco.

![La forma antigua de repetir y la nueva]({img}/loop.png "Antes no sonaba nada hasta que se abría el archivo entero. Ahora el archivo se lee mientras suena, y siempre hay una pasada de reserva esperando.")

Un detalle exigió más cuidado que los demás. Detener el sonido también le dice a la app que una pasada ha terminado. Si la app se lo creyera, pondría otra pasada en cola después de que hubieras pulsado detener. Así que cada vez que arranca la repetición recibe un número, y una pasada con un número más antiguo no puede poner nada en cola.

## 21 de noviembre: la misma costumbre, en todo lo demás

El fondo era un lugar. No era el único.

El 21 de noviembre fui tras un cierre inesperado que ocurría al probar sonidos, uno tras otro, en la pantalla donde armas una mezcla. Las capas tenían su propia copia de la misma costumbre. Cada sonido que añadías se abría entero y se guardaba en una caché, para que la próxima vez fuera rápido. Nada vaciaba nunca esa caché. La descripción del arreglo lo dice tal cual.

![Los sonidos que puedes poner en capas, y cuánta memoria ocupa cada uno abierto del todo]({img}/studio.png "Medido en los archivos de la app. City Rain por sí solo dura casi diez minutos.")

La mayoría de esos sonidos son unos segundos de agua goteando o de un pájaro. No cuestan casi nada. City Rain dura casi diez minutos, y abierto son 205 MB. Suma todas las capas y llegan a 482 MB, y todo eso podía seguir en memoria junto a un fondo abierto y un sonido suelto abierto. El commit calcula la biblioteca entera, abierta, en unos 3.8 GB. Ahora cada capa conserva su propio archivo y lee de él mientras suena, igual que el fondo.

Esa misma tarde descubrí que la vía de los sonidos sueltos también lo hacía, así que cambió también. Y al quitar todas esas copias enormes aparecieron dos cierres inesperados que estaban tapando.

El primero era cuestión de tiempos. Cuando una capa terminaba una pasada, la siguiente se organizaba desde un hilo en segundo plano, y ese código escribía en la lista de capas activas. Si añadías o quitabas una capa en el hilo principal en ese mismo instante, dos partes de la app estaban cambiando una lista a la vez. Eso puede cerrar la app. Ahora la siguiente pasada se organiza también en el hilo principal.

El segundo era cuestión de formato. La mayoría de los archivos de la app son de 44.1 kHz, unos pocos de 24 kHz y otros pocos de 48 kHz. El reproductor de fondo se conectaba una sola vez, para el formato del primer archivo que sonaba. Salta a un fondo con otra frecuencia y las conexiones ya no coincidían con el archivo. Ahora la app lo comprueba y vuelve a conectar el reproductor cuando cambia el formato.

También saqué del hilo principal el paso que activa la sesión de audio del teléfono. Casi siempre es rápido, pero nada garantiza que lo sea.

## Hacer que lo demuestre

Ninguno de esos cierres me ocurriría a mí en una prueba rápida. Tendrías que saltar de sonido muchas veces, o dejarlo sonando un buen rato.

Así que escribí pruebas que hacen eso. Una reproduce un sonido y salta al siguiente veinte veces. Otra suena durante 100 segundos, lo bastante para pasar el punto, hacia el minuto, en que la app atenúa la pantalla por primera vez. Otra deja que un teléfono real se bloquee solo, cosa que hace al cabo de un minuto más o menos, y comprueba que a los 90 segundos la app sigue viva y sonando. Pasaron en el simulador y en un iPhone 16 Plus.

Esta es una app para dormir. Si se rompe mientras estás despierto, lo ves y la vuelves a abrir. Si se rompe cuando ya te has dormido, nadie lo ve. El sonido simplemente se acaba, antes de tiempo, y la mañana no te dice cuándo. Para ese caso están ahí esas pruebas largas.

## Lo que queda

El 6 de diciembre volví a los informes de bloqueo. Había dos. El de la 4.1.1 es esta historia, y ya estaba arreglado. El de la 4.1.0 no tiene ni rastro del código de la propia app, así que no puedo decir qué fue.

Ahora hay una advertencia encima del código que reproduce un sonido. Dice que no se abran los archivos de sonido enteros, y da el tamaño del más largo para que quede claro. Las capas tienen otra parecida, con los 230 MB escritos. Mi yo de junio tenía todos los datos y eligió esconder la pausa. Un número escrito encima del código es más difícil de rodear.

![Dalbit hoy: la luna que pulsas para reproducir y la pantalla donde pones sonidos en capas]({img}/app.png "La app de hoy.")

[Dalbit se descarga gratis]({app}). Añade City Rain, casi diez minutos de lluvia, y pulsa la luna. Ahora ya no hay nada que abrir antes de que empiece.
