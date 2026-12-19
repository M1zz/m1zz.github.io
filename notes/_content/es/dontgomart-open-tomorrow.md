---
title: ¿Abre el súper mañana?
description: Reduje mi app a una sola respuesta y la hice gratuita. Entonces descubrí de cuántas maneras puede estar mal una sola respuesta.
---
En la mayor parte de Corea, los grandes supermercados cierran el segundo y el cuarto domingo de cada mes. En algunas zonas de Gyeonggi son los miércoles. En Ulsan es uno de cada, y en Jeju son un viernes y un sábado. Nadie se lo sabe de memoria, así que te enteras en el estacionamiento.

Hago [DontGoMart]({app}). Eliges tu tienda y te dice cuándo no ir. Eso es un sí o un no, que suena a lo más fácil que se le puede pedir a una app.

En junio de este año la app decía además un montón de cosas más.

## Todo lo que rodeaba a la respuesta

Podías llevar en ella una lista de compras. Podías marcar con una estrella tus tiendas favoritas y cambiar la lista de días de cierre entre una semana y un mes. Cerca de la parte inferior de la pantalla principal había un banner que te pedía desbloquear Pro.

El banner estaba ahí porque en febrero yo les había puesto candados a las cosas. Un usuario gratuito podía seguir una sola tienda, y en la lista cabían cinco artículos. Los recordatorios antes de un día de cierre estaban bloqueados por completo. Piensa un segundo en esto último. La app existe para que no conduzcas hasta una tienda cerrada, y la parte que podía impedirlo era la parte por la que había que pagar.

El 24 de junio quité la mayor parte. Se fue la lista de compras, y también las estrellas, el cambio entre semana y mes y un segundo juego de pantallas que llevaba tiempo en el proyecto sin usarse. Ese único commit añadió 819 líneas y eliminó 2228. Al día siguiente abrí todos los candados. Cualquier número de tiendas, tus propias tiendas, los recordatorios, todo gratis.

![Las secciones de la pantalla principal antes y después del recorte]({img}/home.png "Un diagrama, con las secciones en el orden en que las tenía el código en cada fecha.")

Lo que quedó se llevó el espacio. Cada día de cierre pasó a ser una hoja de calendario, con el número en grande y los domingos en rojo. Al lado añadí palabras, porque «D-17» (faltan 17 días) te obliga a hacer cuentas y «tomorrow» (mañana) no.

Ese era el plan, al menos. Sin nada más en la pantalla, una respuesta mala no tenía dónde esconderse, y yo tenía varias.

## «Sunday»

Las palabras iban así. Hoy, mañana, pasado mañana. Luego, esta semana y la semana que viene. Todo lo que quedara más lejos recibía solo el nombre del día.

Para una tienda que cierra los domingos, eso suponía una columna de tarjetas que decían Sunday (domingo), Sunday, Sunday.

![Cuatro días de cierre tal como los describían la redacción de junio y la de julio]({img}/sunday.png "Las dos versiones de la regla, ejecutadas para el mismo jueves. En naranja, donde la versión de junio solo decía el día.")

Cada tarjeta sí llevaba la fecha. Pero la línea en negrita, la que yo había añadido para que no hiciera falta leer la fecha, decía «Sunday» de un día para el que faltaban más de dos semanas. Cualquiera que le echara un vistazo entendería que era el domingo siguiente, y se quedaría en casa para nada.

Lo arreglé el 9 de julio contando las semanas: «in 3 weeks, Sunday» (dentro de 3 semanas, domingo). Es una frase torpe. También es la primera versión que te decía qué domingo.

## El widget que se quedó atascado en una fecha

Buena parte del valor de una app así está en no abrirla nunca. Miras el widget y te vas.

En febrero el widget tenía un fallo sencillo. La app le escribía una frase, como «mañana cierra», y la frase se quedaba ahí hasta que volvías a abrir la app. Al día siguiente seguía diciendo mañana. Lo cambié para que la app le entregara una fecha y el widget hiciera su propia cuenta.

Pero una sola fecha. Pasado ese día, el widget no tenía nada más hacia lo que contar. Volvía a su línea más sosa, que en inglés es «Mart Closed» (súper cerrado). Si no abrías la app, seguía diciéndolo todos los días, también los días en que la tienda estaba abierta de par en par.

![Diecisiete días de mensajes del widget sin abrir la app, con las dos versiones]({img}/widget.png "Las dos reglas reproducidas para una tienda que cierra el segundo y el cuarto domingo.")

Desde el 25 de junio la app le deja al widget una lista de los próximos 24 días de cierre, y el widget elige el más cercano que aún no ha pasado. Puedes olvidarte de la app durante meses y él sigue avanzando.

Fíjate, eso sí, en la fila de abajo. Sigue habiendo un tramo rosa en el medio, y volveré a él.

## Las nueve

Luego estaban los recordatorios, la parte que acababa de liberar.

Por defecto la app te avisa con tres días de antelación y otra vez el día anterior. El 9 de julio estaba ordenando eso. Había dos recordatorios distintos el día anterior, que decían casi lo mismo, y había un interruptor para uno de ellos que no hacía absolutamente nada. Podías apagarlo y el recordatorio llegaba igual.

Así que quité el duplicado y conecté el interruptor. Era una limpieza sensata, y rompió el recordatorio para cualquiera que nunca hubiera tocado los ajustes.

Cuando una app le pide a un iPhone un ajuste guardado que nunca se guardó, el teléfono no dice «no hay ninguno». Responde «apagado» si es un interruptor y cero si es un número. Mi pantalla de ajustes lo sabía y rellenaba los valores por defecto, así que mostraba el interruptor encendido y la hora como 09:00. El código que programaba los recordatorios también tenía escrito un valor por defecto, pero de una forma que nunca podía llegar a aplicarse. Leía «apagado» y cero.

Mientras el interruptor no hacía nada, el «apagado» no importaba. En cuanto lo conecté, la app se lo creyó.

![Qué recordatorios se programaban, comparado con lo que mostraba la pantalla de ajustes]({img}/alerts.png "Para una tienda que cierra el domingo, si activabas los recordatorios y no cambiabas nada más. Las fechas son las del cambio en el código, así que la actualización llegó a tu teléfono un poco después.")

Durante dos meses, el recordatorio del día anterior aparecía como activado y no se envió nunca. Es el que dice que la tienda cierra mañana y que hoy es buen día para comprar. El cero era más antiguo. Desde noviembre de 2025, una pantalla que prometía las nueve de la mañana había estado enviando sus recordatorios a medianoche.

Arreglé las dos cosas el 9 de septiembre. Ahora el código pregunta si alguna vez se guardó algo antes de creerse la respuesta. Ya que estaba, encontré un límite más. Un iPhone conserva como máximo 64 recordatorios en espera por app y descarta el resto sin avisar, así que ahora la app programa los 60 más cercanos y deja el futuro lejano para más adelante.

Nada de esto llegó a verse en pantalla. La pantalla decía 09:00, con un interruptor que estaba encendido.

## Este domingo, el domingo que viene

Mientras escribía esto, ejecuté la redacción actual para cada uno de los días previos al 13 de diciembre, un domingo de cierre, y encontré algo en lo que no había reparado.

La app no sabe decir «this Sunday» (este domingo). En un iPhone configurado para Corea o Estados Unidos, la semana empieza en domingo. Así que de lunes a jueves el domingo que viene pertenece a la semana siguiente, y la tarjeta lo llama «next Sunday» (el domingo de la semana que viene). El sábado de ocho días antes, es «in 2 weeks» (dentro de 2 semanas).

![El mismo día de cierre acercándose, con los dos nombres que le da la app]({img}/countdown.gif "Las reglas de hoy, reproducidas día a día. La tarjeta y el widget aciertan los dos con la fecha.")

Mientras tanto, la app tiene un widget solo para los domingos, y ese llama al mismo día «This Sunday». Lo mismo hace la respuesta que te da Siri. Se refieren al próximo domingo que llegue, que es también lo que quiere decir la gente. La otra versión puedes verla en mis propias capturas del App Store, donde la tarjeta que envías a tus amigos dice D-8 e «in 2 weeks» a unos milímetros de distancia.

El tramo rosa del widget es un problema del mismo tipo. Cuando falta una semana o más para el siguiente día de cierre, el widget pequeño sigue diciendo «Mart Closed», sin ninguna pista de cuándo. Arreglé qué día miraba y nunca volví a leer la frase.

No he reparado ninguna de las dos cosas en el momento de escribir esto. Las dos vienen de una frase que para mí tenía sentido porque yo ya sabía la fecha.

## La versión corta es más difícil

La app no se quedó tan desnuda como en junio. En octubre aprendió los días de descanso de los restaurantes a los que vas. En noviembre volvieron los planes de pago, para cosas como widgets adicionales y tiendas personalizadas sin límite. Los días de cierre, la respuesta de hoy, el calendario y los recordatorios quedan fuera de eso y siguen siendo gratis, y quienes tenían la app cuando todo era gratis lo conservaron todo.

También hay una pantalla principal nueva que puedes activar en los ajustes, donde la fecha ocupa casi toda la parte de arriba y se pone roja en un día de cierre. Debajo, el siguiente día de cierre aparece escrito como una fecha y un número de días restantes. No contiene semanas. No lo planeé como un arreglo, pero una línea así no puede equivocarse con el domingo.

![DontGoMart ahora: la respuesta de hoy, el mes y la tarjeta para enviar]({img}/app.png "La app de hoy, fotografiada el sábado 5 de diciembre. Faltan ocho días para el 13 de diciembre.")

Recortar la app llevó dos días. Averiguar si lo único que quedaba era verdad me ha llevado desde junio, y voy por mi tercer significado de la palabra Sunday.

[DontGoMart se descarga gratis]({app}). Si tu tienda no está en la lista, puedes añadirla con su propio patrón de días. Fíate del número de la tarjeta y, por ahora, lee dos veces las palabras que tiene al lado.
