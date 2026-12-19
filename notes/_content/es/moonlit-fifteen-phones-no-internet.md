---
title: Quince teléfonos y nada de internet
description: Diez iPhone jugando a mi juego de fiesta mantenían vivos 31 enlaces de radio entre ellos. Para que cupieran quince en la sala, tuve que impedir que todos hablaran con todos.
---
Pon diez iPhone en una sala y únelos para una partida. Lo mínimo con lo que puedes hacerlo son nueve enlaces, uno de cada invitado a quien haga de anfitrión. La primera versión de mi juego de fiesta usaba 31.

Eso nadie lo veía. En la pantalla hay una lista de nombres con un punto verde al lado de cada uno, y detrás de ella todos esos teléfonos se aferraban unos a otros por razones que no tenían nada que ver con el juego.

La app es [Moonlit Arcade]({app}). Tiene cuatro juegos de fiesta para gente que está en el mismo lugar: dos consisten en descubrir quién miente, uno en encontrar a la persona que nunca recibió la palabra secreta y otro en el que alguien dibuja y los demás adivinan. Cada quien usa su propio iPhone. Los teléfonos se encuentran entre sí por Wi-Fi o Bluetooth, así que funciona sin nada de internet. Los juegos que había planeado llegaban hasta diez jugadores. Cinco días después del primer commit lo subí a quince, y el número fue la parte más pequeña del trabajo.

## Un solo teléfono lo sabe todo

En un juego así, los teléfonos tienen que estar de acuerdo. Si el tuyo cree que la votación se aprobó y el mío cree que no, se acabó la velada.

Por eso solo a uno se le permite pensar. Quien abre la sala es el anfitrión, y las reglas corren en su teléfono. El tuyo envía hacia arriba lo que hiciste, como un voto o una respuesta. El teléfono del anfitrión decide qué significa y devuelve el estado completo de la partida.

Lo envía todo cada vez, no solo lo que cambió. Suena a desperdicio, y es la razón por la que la app aguanta las malas conexiones. Si un mensaje se pierde, el siguiente trae todo lo que traía el perdido. Si tu teléfono se cae un minuto, no tiene que averiguar qué se perdió.

Dibujado en papel, esto es una estrella. El anfitrión en el centro, los invitados alrededor, una línea para cada uno. Así, como una estrella, lo describí en mis propias notas el 12 de julio.

## La estrella que en realidad era una telaraña

La parte que permite a los iPhone hablar directamente entre sí la proporciona Apple, y funciona por grupos. En un grupo caben ocho teléfonos, contando el tuyo. Para un noveno y un décimo jugador, mi anfitrión simplemente abría un segundo grupo.

Mi estrella tan ordenada dejaba fuera lo que pasa dentro de un grupo. Los teléfonos de un grupo no se conectan solo con el anfitrión. Cada uno mantiene un enlace con todos los demás teléfonos del grupo. Mis mensajes viajaban en estrella, pero las radios, por debajo, sostenían una telaraña.

Una telaraña crece mucho más rápido que una lista de invitados. Ocho teléfonos en un grupo son 28 enlaces. Suma el segundo grupo de tres y vas en 31 para diez personas. Sigue así hasta quince y son 56.

![Enlaces entre teléfonos: diez con la primera versión, quince con la primera versión, quince con la nueva]({img}/links.png "Cada línea es un enlace que los teléfonos mantienen vivo. Pasé las reglas de agrupación de ambas versiones a un pequeño script y conté. El anfitrión es el dorado.")

Las notas de la primera versión dicen que la cosa puede volverse inestable con más de ocho jugadores. Para el 17 de julio, el comentario al principio del archivo de red era más directo. Con seis o más teléfonos en un mismo grupo, dice, la carga sobre la radio lo vuelve todo inestable muy rápido. Seis no es una multitud. Moonlit Order, el más grande de los cuatro juegos, ni siquiera arranca con menos de cinco.

## Que los invitados abran la puerta

La nueva regla es que el anfitrión acepta cinco invitados y luego deja de responder.

Si te unes después de eso, quien te deja entrar es uno de los invitados. Su teléfono ha estado anunciando en silencio la misma sala, y pasa tus mensajes hacia arriba, al anfitrión, y los del anfitrión hacia abajo, a ti. El teléfono de un invitado puede hacer esto para otros dos. Si esos lugares se llenan, los últimos en entrar pueden dejar pasar a dos más cada uno.

En la lista de salas sigues viendo una sola sala con un solo nombre. No sabes por el teléfono de quién entraste, y esa persona tampoco.

![Enlaces necesarios de tres a quince jugadores con ambas reglas]({img}/growth.png "Contados con el mismo script. Hasta seis jugadores, las dos reglas son idénticas.")

Quince teléfonos unidos de esta forma necesitan como máximo 28 enlaces. Son menos de los que antes necesitaban diez. Ningún grupo pasa nunca de seis.

Eso volvió más delicada una cosa. En un juego de roles ocultos, el anfitrión tiene que contarle un secreto a cada persona, y ahora ese secreto puede pasar por el teléfono de alguien más. Así que los mensajes privados viajan en un sobre con el nombre de un jugador. Un teléfono intermedio que recibe uno mira el nombre. Si no es para su dueño, el sobre baja por la rama correcta y en la pantalla no aparece nada. Tu amigo ayudó a entregar la noticia de que eres el asesino, y no tiene ni idea.

## Lo que quince le hace a un juego

Un límite de jugadores parece un número de red, pero los juegos también tienen algo que decir.

En Moonlit Order, unos cuantos jugadores son Shadows (sombras) en secreto. Los demás eligen equipos pequeños para enviarlos a misiones, y un Shadow dentro del equipo puede jugar una carta de fallo y hundirla. Con diez personas hay cuatro Shadows. Si lo dejas en cuatro con quince personas en la sala, se pierden entre la gente, así que a partir de trece jugadores son cinco, lo que los mantiene en más o menos un tercio de la mesa.

Los equipos también tuvieron que crecer, hasta siete personas. Pero elige a siete de quince al azar y 98 veces de cada 100 habrá un Shadow entre ellas. Si bastara una sola carta de fallo, la última misión estaría perdida antes de que nadie se sentara. De once jugadores en adelante, las dos últimas rondas solo fallan si dos personas juegan la carta.

![Shadows y tamaño de los equipos de cinco a quince jugadores]({img}/rules.png "La tabla que la app usa ahora. La primera versión se detenía en diez.")

Nada de eso es ingenioso. Es solo que "hasta quince" en una página de la tienda es una promesa sobre las reglas tanto como sobre la radio.

## Cuando se va la persona de en medio

Con una estrella, un invitado que se va saca a una persona de la partida. Con un árbol, puede que lleve a otras dos a cuestas.

Esto necesitó más reglas que el unirse. Cuando un teléfono intermedio se va, todos los que están detrás quedan marcados como desconectados y se les guarda el asiento. Cada teléfono tiene un ID que guardó la primera vez que se abrió la app, y el asiento pertenece a ese ID. Los teléfonos que quedaron aislados buscan entonces a cualquiera que anuncie la misma sala. No importa quién. El anfitrión es la primera opción, y sirve cualquier invitado con espacio. El siguiente mensaje trae consigo la partida entera, así que siguen con el mismo rol y la misma puntuación.

![Un teléfono intermedio se va y los dos que tenía detrás encuentran otras entradas]({img}/leave.gif "Un dibujo de las reglas de la app, no una grabación. Los cinco de la fila superior también están enlazados entre sí, cosa que dejé fuera.")

Ahí hay una trampa. Cuando el teléfono de un invitado pierde a alguien, se lo comunica al anfitrión. Pero el jugador perdido puede ser rápido, y puede que ya esté de vuelta por otra ruta cuando llegue el aviso. Si lo creyeras, echarías a alguien que está ahí sentado jugando. Así que el anfitrión revisa de quién vino el aviso. Si el jugador ya no entra a través de ese teléfono, la noticia es vieja y se ignora.

Si todo falla durante un minuto, la app deja de intentarlo y te lleva a la primera pantalla. Recuerda la sala, y ahí hay una tarjeta para volver a entrar.

## Colgar demasiado rápido

Así que la app sabía qué hacer cuando se perdía una conexión. Lo que hacía mal era lo más simple, que es cerrar una a propósito.

En noviembre tenía cinco informes de fallos de la versión 1.0.2. Venían de dos teléfonos en la misma partida, con unos minutos de diferencia. Los cinco tenían que ver con conexiones que se cerraban. Algunos ocurrieron mientras la app limpiaba después de un mensaje que decía "esta persona se ha desconectado". Otros ocurrieron muy adentro del código de red del propio sistema.

La causa era un orden de acontecimientos. Cuando salías de una sala, mi código le decía a la conexión que colgara y la tiraba en el mismo gesto. Pero colgar no es instantáneo. El sistema sigue mandando avisos un momento después, del estilo de "esa persona ya se fue", dirigidos a aquello que yo acababa de tirar. Que la app sobreviviera dependía del momento exacto.

![El mismo mensaje tardío, antes y después del arreglo]({img}/hangup.png "Las distancias son ilustrativas. Los dos segundos son reales.")

Y por culpa del árbol, cerrar conexiones no era un hecho raro al final de la noche. Un teléfono lo hace cada vez que busca una nueva entrada, tanto con su propio enlace como con los teléfonos que tiene detrás.

Desde el 27 de noviembre hay un único fragmento de código que termina una conexión, y todo pasa por él. Primero deja de escuchar. Luego cuelga. Luego conserva la conexión muerta durante dos segundos, sin hacer nada con ella, para que cualquier mensaje tardío tenga dónde caer. Después la suelta.

Cuando volví a los informes el 6 de diciembre, no había habido ninguno de ninguna versión posterior. Es alentador, aunque no una prueba, porque algunas versiones salieron antes del arreglo y también estuvieron tranquilas.

## El mismo cerebro a distancia

El 7 de diciembre la sala tuvo una segunda puerta. Si el anfitrión ha iniciado sesión en Game Center, en la sala de espera aparece un código de seis dígitos, y alguien que no pudo venir puede escribirlo desde donde esté. Esa ruta sí necesita internet. No necesita el árbol, porque en medio están los servidores de Apple.

Las reglas de los juegos no cambiaron ni una línea. Sigue habiendo un teléfono que decide y envía todo lo que sabe, y le da igual si la respuesta llega desde el sofá o desde otra ciudad.

![Moonlit Arcade: un rol secreto, una votación y el juego de dibujo]({img}/app.png "La app de hoy, en el modo de práctica en el que unos bots ocupan los demás asientos.")

Unirse a cualquier juego de [Moonlit Arcade]({app}) es gratis, y también lo es ser anfitrión en Liar Game y Moonlit Studio. Los dos juegos de roles ocultos necesitan una sola persona con Pro, el anfitrión. Si tienes que irte temprano, puede que las dos personas que tenías detrás parpadeen un momento. Saben cómo volver a entrar.
