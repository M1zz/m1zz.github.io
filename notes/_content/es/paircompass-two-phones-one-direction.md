---
title: Dos teléfonos, una dirección
description: Rehíce una app para encontrar personas pensando en parejas que viven lejos. Entonces dos personas del mismo barrio le abrieron un agujero.
---
Supón que la persona a la que extrañas está a 1,150 kilómetros. Una flecha en tu teléfono puede apuntar hacia ella y acertar con un margen de una fracción de grado, aunque solo sepa dónde está con una precisión de medio kilómetro.

Ahora pon a esa misma persona a 120 metros, con el mismo desenfoque de medio kilómetro. La flecha puede apuntar a tu espalda.

Yo hago [PairCompass]({app}). Dos personas comparten un código, cada teléfono muestra una flecha hacia la otra persona, y cuando los dos se giran para quedar frente a frente en el mismo momento, ambos teléfonos responden. Empezó como una herramienta para gente que ya estaba casi en el mismo lugar. La rehíce para gente que no lo está, y durante una semana de diciembre no supo qué hacer con nadie que estuviera cerca.

![Alguien camina hacia mí mientras la flecha se aleja cada vez más de la verdad]({img}/approach.gif "Alguien que camina hacia mí desde 3 km, con su posición redondeada como la redondeaba la app. La flecha gris es la verdad. Dibujado con los propios cálculos de la app.")

## Una app para unos grandes almacenes

La primera versión es del 28 de julio, y era para quedar. De dos a cuatro personas comparten un código y se encuentran, hasta los últimos metros.

Se lo tomaba muy en serio. De lejos usaba GPS. Dentro de unos 15 metros cambiaba a la radio de corto alcance de los iPhone más recientes, que mide la distancia en centímetros. Hasta leía la presión del aire para averiguar si tu amigo estaba en otro piso, porque en unos grandes almacenes alguien puede estar a dos metros en el mapa y ser imposible de alcanzar.

También tenía una regla, escrita en el primer commit. Si una dirección no era de fiar, la app no dibujaba una suposición. Decía que no lo sabía. Cuando usas una flecha para encontrar a alguien, una flecha equivocada te manda por el pasillo equivocado.

El 1 de diciembre, a las 23:48, subí todo eso al repositorio, con una nota que decía que ese era el estado previo al rediseño. Dieciséis minutos después, el siguiente commit quitó la radio, la presión del aire y los pisos.

## Girarse hacia alguien, desde lejos

La app nueva tenía otro trabajo. No vas a caminar hasta esa persona. Solo quieres girarte hacia donde está.

La flecha sigue el camino más corto sobre el globo, así que si los dos se giran hacia sus flechas, de verdad quedan frente a frente a lo largo de una misma línea. Cada teléfono decide por sí mismo si está apuntando en la dirección correcta, con un margen de 10 grados, y se lo dice al otro. Cuando los dos dicen que sí a la vez, ese es el momento para el que existe toda la app.

![Tres pantallas: buscando la dirección, la otra persona mirando, y los dos a la vez]({img}/app.png "La versión del 2 de diciembre, con una pareja de ejemplo.")

Una dirección no necesita un domicilio. Por eso el teléfono redondea tu posición a una cuadrícula con pasos de unos 500 metros antes de enviar nada, y tu punto exacto nunca sale de él. A unos pocos kilómetros, eso mueve la flecha unos pocos grados. Con un océano de por medio, no la mueve nada que puedas notar.

Así que renunciar a la precisión no le costó nada a la app, siempre que las dos personas estuvieran lejos.

## Hacer que lata

En esa versión, quedar frente a frente te daba un dial iluminado y un toque suave una vez por segundo. El 7 de diciembre intenté que se sintiera como algo más.

El toque pasó a ser dos, uno fuerte y otro más débil 0.2 segundos después, como un corazón. El dial se hinchaba con él y el fondo se aclaraba y se oscurecía. Si la otra persona ya estaba mirando hacia ti, los últimos 60 grados de tu giro hacían clic bajo tus dedos, cada clic un poco más fuerte que el anterior.

Quería que los dos teléfonos latieran juntos. La manera obvia es que uno le diga al otro "ahora", pero un mensaje por internet tarda lo que tarda, y para cuando llega el "ahora", ya es después.

Así que no se dicen nada. Cada teléfono espera al siguiente segundo en punto de su propio reloj y late entonces. Los relojes ya coinciden lo suficiente, de modo que los corazones también.

![Dos teléfonos empiezan en momentos distintos y caen en el mismo latido]({img}/heartbeat.png "Un dibujo de la regla que hay en el código: esperar al segundo en punto, latir, y latir otra vez 0.2 segundos después.")

Ese latido repetido duró dos días. El 9 de diciembre lo reemplacé por un botón. Mientras los dos están frente a frente, lo pulsas y una luz sale volando hacia la otra persona, y su teléfono da tres golpecitos cuando aterriza. El dial que se hincha sigue ahí, pero ahora se mueve cuando uno de los dos envía algo, no porque haya pasado un segundo.

## La gente a la que dejó fuera

Todo esto dependía de la flecha, y la flecha venía con una condición.

Yo había conservado la regla antigua. Con posiciones redondeadas a 500 metros, una dirección significa poco de cerca, así que por debajo de 1.5 kilómetros la app no dibujaba ninguna. Decía que estaban cerca, y que a esa distancia la dirección no es precisa.

Eso era honesto. También apagaba todo lo demás. Sin flecha no había frente a frente, así que no había latido, y el día no se contaba entre los días en que se habían mirado. Si los dos vivían en la misma zona de la ciudad, o uno por fin había ido de visita, la app no tenía nada que ofrecerles. La versión de julio te habría llevado hasta el piso correcto.

![Error típico de la flecha a seis distancias, para los dos tipos de redondeo]({img}/error.png "Ejecuté el redondeo de la app sobre pares de personas al azar. A 1.5 km la cuadrícula gruesa va bien. A 100 m es casi adivinar.")

Lo arreglé el 9 de diciembre, o eso creí. Cuando alguien de tu grupo está a menos de 2 kilómetros, ambos teléfonos cambian a una cuadrícula más fina, con pasos de unos 25 metros, y le piden al GPS una lectura mejor. Más lejos no cambia nada. Si alguien ya está así de cerca de ti, de todos modos sabe más o menos dónde estás.

El teléfono que recibe necesita saber qué tipo de posición le llegó, y no añadí una etiqueta para eso. Todo punto de la cuadrícula gruesa está también en la fina, pero pocos puntos de la fina están en la gruesa. Así que el teléfono mira si el número cae exactamente en un paso de 500 metros.

El límite bajó de 1.5 kilómetros a 40 metros más el error que el GPS admita tener.

## Tres horas después

Ese arreglo entró a las 16:26. A las 19:29 del mismo día añadí una función nueva: podías pertenecer a más de un grupo y cambiar entre ellos.

La app muestra un grupo a la vez. Los demás siguen necesitando saber dónde estás, así que les envía tu posición una vez por minuto. Esa parte la escribí para que enviara la versión de 500 metros, siempre.

Así que si yo estaba mirando un grupo, y una persona de otro grupo estaba a la vuelta de la esquina intentando encontrarme, su teléfono recibía mi posición gruesa. Su app hacía con eso lo que debía y se negaba a dibujar una flecha. Podía quedarse ahí parada todo el tiempo que quisiera. Lo que estorbaba era qué pantalla tenía yo abierta.

Lo corregí a la tarde siguiente, a las 19:58. Ahora la app también revisa los otros grupos una vez por minuto, y le envía la posición fina a cualquiera de ellos que tenga a alguien cerca. La compilación que incluía los grupos se empaquetó una hora después de eso, así que este agujero nunca se publicó. El que describo a continuación, sí.

## Dejar que la flecha se equivoque

Veintisiete minutos después de eso, quité la regla antigua.

Incluso con la cuadrícula fina seguía habiendo un círculo de 40 metros y algo más en el que la app se rendía. Dentro de un edificio, donde el GPS empeora, el círculo crece. Ahí caben dos personas en la misma casa.

La regla venía de la app de julio, y allí tenía sentido, porque ibas a caminar hacia donde te mandara la flecha. Esta flecha solo te pide que te gires. La nota que dejé en el código dice que, estando cerca, quedar frente a frente debería ser fácil, no imposible.

Ahora la flecha está siempre ahí. Cuando los dos están demasiado cerca para que sea exacta, la app dice que basta con mirar más o menos hacia su lado, y acepta un giro mucho más amplio: 60 grados a cada lado.

![Con cuánta precisión tienes que apuntar, a cuatro distancias, en la primera versión de diciembre y ahora]({img}/aim.png "La cuña azul es cuánto puedes desviarte y seguir contando como frente a frente. A 3 km es más ancha que a 300 m, porque a 3 km todavía se usa la cuadrícula gruesa.")

Tiene un precio. Sesenta grados a cada lado son un tercio del círculo, así que al alcance de la mano dos personas pueden quedar frente a frente por accidente. La otra opción era una app que se queda callada cuando la persona a la que extrañas entra por la puerta.

![Distancias a las que cada versión dibujaba una flecha]({img}/reach.png "Cuatro versiones. La radio de julio necesitaba un iPhone reciente en ambos lados. El límite de diciembre está dibujado para un GPS con 10 m de precisión.")

Al mirar las cuatro versiones lado a lado, la app terminó cubriendo las mismas distancias con las que empezó. Lo que cambió es lo que promete la flecha. En julio significaba "ve por aquí". Ahora significa "está por allá, más o menos", y eso es todo lo que necesitas para darte la vuelta.

Tampoco he terminado de limpiar. Mientras escribo esto, la página de la tienda todavía dice que no se muestra ninguna dirección dentro de unas pocas decenas de metros. Eso fue cierto durante más o menos un día.

[PairCompass está en el App Store]({app}), y la flecha, el frente a frente y las señales son gratis. Si nadie tiene tu código todavía, hay una pareja de mentira a 1,150 kilómetros que mira en tu dirección durante 22 de cada 30 segundos.
