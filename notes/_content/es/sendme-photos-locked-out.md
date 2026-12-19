---
title: Las fotos llegaron y nadie pudo abrirlas
description: La pantalla del invitado decía Done (listo). La del anfitrión decía None (ninguna). Las dos decían la verdad sobre una foto cerrada con una llave que yo ya había tirado.
---
Aquí hay dos teléfonos, con unos minutos de diferencia. El del invitado dice "Done (sent through iCloud)", es decir, listo, enviado por iCloud, con una marca verde. El anfitrión abre el álbum, la app consulta iCloud y, en la línea de las fotos enviadas a distancia, pone "None" (ninguna).

La foto está ahí. Está en iCloud, entera y sin un rasguño, y el teléfono del anfitrión acaba de mirarla de frente. No puede abrirla, y no podrá nunca.

Hago [SendMe]({app}), una app para reunir las fotos que tomaron los demás. Creas un álbum y muestras un código QR. Tus invitados lo enfocan con el iPhone, eligen sus fotos y las envían, con toda su calidad y con la hora en que se tomó cada una. Lo importante es que el invitado no instala nada. Esa única condición da forma a casi todo lo demás en la app, y por ella se perdió la llave.

## Todo tiene que caber en el cuadrado

Al invitado que no tiene la app le aparece un App Clip. Es un trocito de la app que iOS descarga cuando escaneas el código y que más tarde desaparece. No sabe nada de ti. No tiene cuenta, ni lista de amigos, ni recuerdo de la fiesta anterior. Tampoco se le permite buscar por la sala el teléfono del anfitrión, cosa que una app completa sí puede hacer.

Así que todo lo que necesite saber tiene que ir en el código QR.

![Lo que lleva el código QR]({img}/inside.png "Salvo el nombre del evento, nada de esto está pensado para que lo lea una persona.")

Los tres primeros días del proyecto, en septiembre, se fueron casi enteros en decidir adónde debían ir las fotos después. El primer día puse en medio un pequeño servidor propio. El segundo lo quité y dejé que el teléfono del invitado enviara directamente al del anfitrión por la misma wifi. Es rápido, no cuesta nada y las fotos no se detienen en ningún sitio por el camino.

También exige que los dos teléfonos estén en la misma red y que el anfitrión tenga la pantalla abierta. La gente se va a casa. Las pantallas se cierran. Así que el tercer día añadí una segunda ruta. Si la directa falla, el App Clip deja la foto en iCloud y la app del anfitrión la recoge más tarde.

Ese lugar de iCloud es compartido, así que nada entra sin candado. El App Clip cierra primero cada foto con la llave que viene en el código QR. Solo puede abrirla quien tenga ese código. Parecía limpio. El invitado ya tenía la llave en la mano, y el anfitrión también.

## Una llave de vida corta

Esta es la frase que aparecía en la pantalla del anfitrión, debajo del código:

> Photos arrive only while this screen is on. It won't turn off by itself. The QR code changes each time you reopen the screen.
> (Las fotos solo llegan mientras esta pantalla esté encendida. No se apagará sola. El código QR cambia cada vez que vuelves a abrir la pantalla.)

Era así desde que la ruta directa era la única. Cada vez que el anfitrión abría el álbum, la app creaba una llave nueva. Para enviar de teléfono a teléfono eso no hace daño. Al cerrar la pantalla el envío se acaba de todos modos, y si alguien aparece con un código viejo se le pide que escanee otra vez, con el nuevo ahí mismo delante.

Luego le di a esa misma llave un segundo trabajo. Ahora tenía que abrir cosas cerradas antes, quizá horas atrás, por un teléfono que ya había salido del edificio.

Piensa en cuándo se usa la segunda ruta. Un caso es el de un invitado en otra red mientras la pantalla del anfitrión sigue abierta. Ese funcionaba. El otro es que el anfitrión haya cerrado la pantalla. Ese es el que yo había anotado como motivo para construirla, y es justo el caso en que la llave ya no existe.

![Un invitado envía después de que el anfitrión cierra la pantalla]({img}/two-keys.gif "Un dibujo de la regla antigua, en el orden en que ocurren las cosas. La foto en sí nunca se daña.")

La segunda ruta funcionaba mejor cuando apenas hacía falta.

## Nadie se enteró

Perder la llave fue un error. Callarlo fue otro.

El teléfono del invitado había hecho su trabajo. La foto se había cerrado, enviado y aceptado, así que "Done" era justo. Hasta añadía que las fotos llegarían a Fotos cuando el anfitrión abriera la app.

Del lado del anfitrión, la app traía la lista y probaba su llave con cada elemento. Si uno no se abría, se lo saltaba y seguía. No lo contaba como fallo, aunque la pantalla tenía cómo mostrar cuántos habían fallado. Después de saltárselo todo, en la lista no quedaba nada, y la palabra para eso es "None".

Incluso había escrito un mensaje para esto. "Couldn't unlock this photo. The QR code may belong to a different event." (No se pudo abrir esta foto. Puede que el código QR sea de otro evento.) Estaba en la app, y estaba traducido. Ningún camino del código llevaba a la pantalla donde debía aparecer.

Para asegurarme de que estaba leyendo bien todo esto, tomé las pocas líneas que crean una llave, cierran una foto y la abren, y las ejecuté fuera de la app. Tres aperturas del álbum, tres códigos y una foto cerrada con cada uno.

![Qué fotos se pueden abrir con la regla antigua y con la nueva]({img}/keys.png "El resultado real de ejecutar con las dos reglas el código con que la app cierra las fotos.")

Con la regla antigua, una foto se abre durante la misma visita en que se mostró su código. Una visita después queda cerrada para siempre.

## Una sola llave para todo el evento

El 21 de noviembre lo cambié. La llave se crea una vez, al crear el álbum, y se guarda con él. El código que mostraste a las siete es el que muestras a medianoche, y un enlace que enviaste la semana pasada sigue funcionando.

El teléfono del anfitrión también intenta volver al mismo puerto, para que un código anterior pueda seguir encontrándolo directamente en la misma wifi. Si entretanto algo ocupó el puerto, el código cambia un poco, pero la llave que lleva dentro no.

Y como las fotos cerradas ya podían esperar a salvo, el anfitrión dejó de tener que quedarse ahí con la pantalla abierta. La app las recoge al abrirse y, de vez en cuando, mientras está cerrada, cada vez que iOS decide despertarla, y luego te avisa. No es instantáneo. No me toca a mí elegir cuándo.

El calendario fue amable. La app salió por primera vez en el App Store el 30 de noviembre, nueve días después de este arreglo. Para entonces el error llevaba dos meses dentro.

## Abrirlo sin ningún código

Hubo antes otro problema con la misma raíz, y ese lo encontró otra persona.

En otoño los revisores de Apple rechazaron la app porque se toparon con un error después de escanear. Buscándolo, descubrí que un App Clip puede abrirse sin ningún evento en el enlace. Hay un enlace por defecto y otro que Apple usa para demostraciones, y ninguno sabe nada de tu fiesta. Cuando pasaba eso, el mío decía que no podía abrirse y que aquel no era un enlace de invitación válido. Además, lo decía solo en coreano.

![Lo que dice el App Clip cuando su enlace no trae evento]({img}/no-event.png "Redibujado a partir del texto del código, abreviado. La pantalla antigua solo existía en coreano, así que el inglés que ves aquí es traducción mía.")

Era exacto, y no había nada que hacer con ello. Quien acaba de abrir algo que nunca instaló no tiene ajustes donde mirar ni un botón de volver que le sirva. El único paso útil es escanear el código del anfitrión, así que ahora la pantalla se lo dice, en tres líneas. Ya no hay error, porque desde donde está esa persona todavía no ha salido nada mal.

## Lo que cuesta una llave duradera

Un código que funciona siempre también funciona para gente a la que no pensabas dárselo. Si alguien reenvía el enlace, la siguiente persona también puede enviar a tu álbum.

A finales de noviembre decidí apoyarme en esto. SendMe es ahora un álbum compartido, y quien tiene el enlace es miembro. No hay una lista de personas que añadir una por una. Pero eso significó que las fotos ya no podían ir directas a tu propia fototeca, como antes. Desde el 5 de diciembre esperan en una bandeja hasta que las hayas mirado. Marcas las que no quieres y el resto entra en Fotos de una vez.

![SendMe hoy, con lo que ve un invitado y el álbum del anfitrión]({img}/app.png "La app actual, con fotos y nombres de ejemplo.")

Siguen quedando límites. El invitado tiene que mantener la pantalla encendida hasta que todo se haya enviado. Por iCloud, un archivo no puede superar los 60 MB, así que los videos largos necesitan la misma wifi. Y la app todavía pasa en silencio sobre lo que no puede abrir. Con una llave por álbum no debería haber nada así. La versión de septiembre tampoco les dejó sitio, así que debería decir algo.

La próxima vez que estés en una fiesta, [crea un álbum en SendMe]({app}), que es gratis, y deja que unas cuantas personas escaneen el código. Después cierra la app y ve a comer un poco de pastel. Hasta noviembre, eso era justo lo que no había que hacer.
