---
title: Seis caracteres en lugar de un servidor
description: Mi planificador de viajes en grupo no tenía cuentas ni servidor. Durante tres semanas eso significó pasarse archivos. Luego un código de seis caracteres ocupó su lugar, y lo difícil resultó ser llevar el código de un teléfono a otro.
---
La primera versión de mi planificador de viajes venía con instrucciones para mantenerse al día, y eran cuatro pasos. Una persona crea el viaje y publica el archivo en el chat del grupo. Todos lo descargan, se eligen a sí mismos y rellenan su propia fila. Todos publican su archivo de vuelta. Todos abren el archivo de todos los demás, y entonces todos los teléfonos muestran el mismo tablero.

Eso estaba escrito en el README el 20 de noviembre, el día del primer commit. Funcionaba. Con cuatro personas, poner al día a todo el mundo significaba abrir doce archivos, y el siguiente cambio significaba repetirlo.

[Tripmates]({app}) es para que unas cuantas personas planeen juntas un viaje: fechas, lugares, reservas, un horario compartido. No hay registro y no mantengo ningún servidor. El 11 de diciembre los archivos dejaron de ser la forma de unirse a un viaje. Un código de seis caracteres tomó el relevo. El código fue la parte fácil. Llevar seis caracteres de un teléfono a otro resultó necesitar dos arreglos más.

![Tres formas en que un viaje ha pasado de un teléfono a otro]({img}/paths.png "Doce archivos es lo que resulta del método del README de noviembre para cuatro personas, cuando cada una abre los de las otras tres.")

## Un viaje en un archivo

Lo de los archivos no era pereza. Era todo el diseño. Cada teléfono guarda su propia copia completa del viaje, y cada pieza de ella, cada persona, cada lugar y cada respuesta, lleva la hora en que se cambió por última vez. Cuando se encuentran dos copias, gana la versión más reciente de cada pieza. En otro artículo escribí sobre lo que esa mezcla hace mal, así que aquí solo diré que gracias a ella el orden no importa. Puedes abrir los archivos en cualquier orden y todos los teléfonos llegan al mismo viaje.

Así que la app nunca necesitó saber quién tenía razón. Solo necesitaba que las copias se encontraran. Los archivos eran la forma más sencilla de que se encontraran, y la más lenta.

Durante las tres semanas siguientes esa parte de la app no se movió. Los commits del 20 de noviembre al 10 de diciembre tratan de confirmar planes, proponer lugares y horas, el mapa y las traducciones. Compartir seguía siendo un archivo que enviabas al chat del grupo.

## Primero, mis propios dispositivos

La mañana del 11 de diciembre la app aprendió a funcionar en un Mac, y lo primero que eso necesitaba era que mi iPhone y mi Mac estuvieran de acuerdo. Eso pasó por mi iCloud privado. Cada viaje es un registro que contiene exactamente lo que contendría un archivo, y lo que baja se mezcla de la misma manera. El comentario que encabeza ese código todavía termina con una línea que dice que las demás personas se unen con archivos, y que esto solo conecta los dispositivos de un mismo Apple ID.

A las 10:22 de esa noche llegaron los avisos silenciosos, para que un cambio en uno de mis dispositivos llegue a los demás sin esperar. La comprobación de cada minuto se quedó como respaldo.

Eso seguía dejando a todos los demás con los archivos. Una hora y media después, a las 11:58, ya no.

## Seis caracteres

Ahora cada viaje puede tener un código de invitación. El código es el nombre de un único registro en la base de datos pública de iCloud de la app, y ese registro contiene una copia del viaje. Quien escribe el código recibe el viaje, y para leerlo no hace falta iniciar sesión en iCloud. Después, todos los teléfonos que tienen el viaje hacen la misma pequeña tarea: leer lo que hay bajo el código, mezclarlo con su propia copia y devolver la copia mezclada. Si entretanto escribió otra persona, vuelve a leer y a mezclar. Lo hace cuando la app pasa a primer plano, unos segundos después de que cambies algo y una vez por minuto mientras la app está abierta.

La mezcla es la misma que usaban los archivos. Nada del viaje cambió. Solo cambió el lugar de encuentro.

El código en sí son seis caracteres elegidos al azar entre 32. Dejé fuera la I y el 1, y la O y el 0, porque es fácil confundir cada uno con el otro.

![Los caracteres que puede usar un código]({img}/letters.png "Del generador de códigos. En cada una de las seis posiciones puede ir cualquiera de los 32.")

Quedan así algo más de mil millones de códigos. Un viaje es público en el sentido de que cualquiera que tenga el código puede leerlo. El comentario del código fuente dice lo demás: los códigos son aleatorios, y solo quien conoce uno puede encontrar el viaje. Los adjuntos que has marcado como solo para ti no entran en esa copia compartida.

## La imagen sin las palabras

A la mañana siguiente, el 12 de diciembre, la invitación recibió un código QR y cinco diseños de tarjeta: una tarjeta de embarque, un atardecer, una postal, un cielo nocturno y una sencilla. Al escanear el QR se abre una pequeña página, y la página abre la app con el código ya puesto, o te manda a la App Store si no la tienes.

El botón grande era la tarjeta. El mensaje de texto sin más era uno más pequeño, debajo.

![La pantalla de invitación tal como era el 13 de diciembre]({img}/invite.png "De las capturas para la App Store tomadas el 13 de diciembre. La tarjeta es la acción principal, y el texto va después.")

La tarjeta se enviaba como una imagen con el mensaje adjunto. En muchas apps de chat, KakaoTalk entre ellas, solo llega la imagen. Las palabras, y el enlace que va dentro, se pierden. Así que la persona del otro lado recibía una bonita tarjeta de embarque con un código QR, en el mismo teléfono que necesitaría para escanearlo.

El 16 de diciembre se invirtió el orden. «Send Invite Link» (enviar enlace de invitación) es ahora el botón principal, y la tarjeta queda debajo. La línea que hay debajo de ambos lo dice claro: si enviaste la tarjeta a una app que solo manda la imagen, envía también el enlace.

## Las seis primeras letras

El mismo commit arregló el otro extremo.

La pantalla para unirse tenía un campo para el código. Entrara lo que entrara, se quedaba con las letras y los números, los ponía en mayúsculas y tomaba los seis primeros. Eso funciona si escribes el código. También funciona si alguien te lo dicta como «K7Q 2MX», o si lo escribes en minúsculas.

Pero la gente no siempre escribe el código. Copia entero el mensaje que le enviaron y lo pega. Las seis primeras letras de «Come along on “Jeju, 4 days”!» (apúntate a «Jeju, 4 días») son COMEAL. En coreano, la regla antigua recogía los seis primeros caracteres del nombre del viaje y de las palabras siguientes, con su hangul y todo. Si pegabas solo el enlace, salía HTTPSM. Cada uno de ellos se iba a iCloud, no encontraba ningún viaje y fallaba.

![Lo que toman la regla antigua y la nueva del mismo texto pegado]({img}/paste.gif "Un viaje inventado con el código de ejemplo K7Q2MX. La invitación es el mensaje de la propia app.")

Ahora el campo busca el código en lugar de contar. Un enlace para unirse lleva el código con toda seguridad, así que eso se comprueba primero. Si no hay enlace, busca seis caracteres de código que estén solos, y después tres y tres con un espacio o un guion en medio. Solo cuentan las mayúsculas, así que las palabras normales del mensaje no se confunden con un código. Lo que se escribe corto se sigue limpiando como antes, así que teclear funciona como siempre.

## Lo que hace ahora un código

Envías un enlace. La otra persona lo toca y el viaje se abre en su app. Si el enlace se cayó por el camino, pega lo que haya recibido, y la app encuentra ahí los seis caracteres. Si lo está leyendo de tu pantalla, no hay ninguna I ni ninguna O que leer mal. Y a partir de ahí nadie pasa nada a nadie. Cada teléfono se encuentra con el viaje bajo ese código, lo mezcla y deja allí su propia copia.

Doce archivos se convirtieron en un solo lugar. El lugar fue la parte fácil. La mayor parte del trabajo estuvo en el trayecto entre dos teléfonos, a través de apps que solo llevan la imagen y de dedos que pegan el mensaje entero.

Si estás planeando un viaje con unas cuantas personas, [Tripmates está en la App Store]({app}). Crea el viaje, toca invitar y envía el enlace.
