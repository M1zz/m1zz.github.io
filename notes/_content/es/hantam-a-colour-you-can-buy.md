---
title: Un píxel puede ser de cualquier color. Una cuenta, no.
description: Mi app de pixel art sabía dibujar, animar y usar capas. Luego les pedí a sus cuadrados que se convirtieran en cuentas que se pueden comprar, y casi todo lo que sabía sobre el color dejó de servir.
---
Toma una foto de un perro y córtala en 29 por 29 cuadrados. Dale a cada cuadrado el color medio de lo que tenía debajo. Te queda un dibujo pequeño, hecho de bloques y perfectamente válido de un perro. Lo hice con un beagle, y sus 841 cuadrados salieron en 829 colores distintos.

Ahora ve a una tienda de manualidades y pídelos.

Hago [Hantam]({app}), que convierte una foto en un patrón para cuentas para planchar o para punto de cruz. Las cuentas para planchar son esos tubitos de plástico que colocas en una base con pivotes y fundes entre sí con una plancha. La app antes se llamaba Pixel MeMe y era un editor de pixel art. Esto va de lo que le pasó cuando sus cuadrados tuvieron que convertirse en cosas.

![Una foto de un beagle que pasa a tener 829 colores, luego 26, luego 12, y luego se vuelve un esquema de símbolos]({img}/beads.gif "Los pasos de la propia app, ejecutados sobre su foto de muestra. Reescribí las reglas en un pequeño script, así que alguna cuenta puede no coincidir con lo que verías en la app.")

## La app que podía hacerlo todo

Pixel MeMe empezó en junio de 2023 con un único botón que decía Pixelize. Hacía lo que dice.

Para esta primavera tenía un editor en condiciones: siete herramientas de dibujo, capas, deshacer, simetría, una rueda de color. Podías montar una animación fotograma a fotograma, con el fotograma anterior asomando tenue por debajo. Podía abrir y guardar los archivos que usan los artistas profesionales del pixel art. Tenía 110 dibujitos para calcar.

Con tanto dentro, las puertas no paraban de moverse. Entre la medianoche y las dos de la madrugada del 3 de marzo cambié cinco veces la misma parte de la pantalla de inicio. Siete mosaicos pasaron a ser cinco. Dos de ellos abrían el editor nuevo, luego el antiguo, luego otra vez el nuevo, todo en quince minutos. Más tarde, ese mismo día, borré casi diez mil líneas, buena parte de ellas pantallas enteras que ya ni se compilaban dentro de la app.

Todo ese trabajo trataba de cómo entrar en el editor. En ninguno de esos commits dejé escrito quién iba a entrar, ni qué tendría en las manos al salir.

## Los mismos cuadrados, otra pregunta

El 18 de octubre la app recibió un nombre nuevo y una primera pantalla nueva. Hantam significa en coreano una sola puntada.

Un patrón de cuentas se parece mucho al pixel art. Es una cuadrícula, y cada cuadrado tiene un color. Ya tenía código que convertía fotos en cuadrículas. De lejos, tenía hecha la mayor parte del trabajo.

De cerca, la parte que importaba había que escribirla de nuevo, porque la pregunta había cambiado. El pixel art pregunta qué color queda bien aquí. Un patrón pregunta qué color queda bien aquí, tiene un número en el paquete, y cuántas vas a necesitar.

Así que metí la tienda en la app. Tiene las cartas de colores de tres fabricantes de cuentas y de uno de hilos: 103 colores de Perler, 92 de Hama, 199 de Artkal y 456 de hilo de bordar DMC. Primero eliges el material. A partir de ahí, cada cuadrado tiene que ser algo de esa lista.

Para cada cuadrado, la app busca el color más cercano de la carta. Lo de «más cercano» pide cierto cuidado. Una pantalla describe un color como cantidades de rojo, verde y azul, y dos colores que están cerca en esos números pueden parecerle bastante distintos a una persona. Por eso la distancia se mide en una escala construida en torno a cómo vemos, en la que un cambio de luminosidad pesa más que un pequeño desplazamiento en un color que ya es intenso.

Ahí es donde el beagle pasa de 829 colores a 26.

![Los colores del dibujo como píxeles, como cuentas y con un límite de doce]({img}/colours.png "Los 841 cuadrados, ordenados de oscuro a claro. Cada bloque es un color.")

## Una cuenta gris

Veintiséis colores suena a un patrón que podrías hacer. Pero mira las cantidades. Doce de los veintiséis se usan menos de diez veces. Tres de ellos se usan una sola vez. Hay una cuenta de Grey, una de Rose y una de Twilight Plum.

En una pantalla, un color que se usa una vez no cuesta nada. En una mesa es un paquete entero, abierto para una cuenta.

Por eso la app tiene un límite, doce colores para las cuentas salvo que lo cambies. Mientras haya demasiados, toma el color con menos cuadrados, lo quita y le da cada uno de esos cuadrados al color más cercano de los que siguen dentro. Después vuelve a contar y hace lo mismo con el siguiente.

Va de uno en uno porque cada eliminación cambia las cantidades. Un color con seis cuentas puede recibir cuatro más de un vecino que acaba de irse, y entonces merece la pena conservarlo.

Es una regla tosca, y se ve dónde es tosca en la lengua del beagle. El rosa son apenas un puñado de cuentas, así que es de los primeros en irse. Con doce colores el perro tiene la lengua gris. Déjale dieciséis y el rosa vuelve.

![La misma parte del patrón con doce colores y con dieciséis]({img}/tongue.png "La regla cuenta cuadrados. No sabe cuáles de ellos son la lengua.")

Ningún recuento de cuadrados puede decirte que ocho cuentas son las que importan. Por eso el límite es un deslizador con la vista previa al lado. También puedes tocar cualquier cuadrado y cambiarlo, o sustituir un color por otro en todo el patrón. La app hace las cuentas, y eres tú quien sabe que es una lengua.

## Cosas que necesita el papel

El resto del trabajo nuevo tenía que ver con el momento en que dejas el teléfono.

A un editor de píxeles nunca le importa lo grande que es el dibujo. Una base tiene 29 pivotes por lado, así que los tamaños rápidos son una base, dos, tres o cuatro a lo ancho, y unas líneas gruesas marcan dónde acaba una base y empieza la siguiente. Una cuenta mide cinco milímetros, así que la app puede decirte que tu perro medirá 14,5 centímetros de ancho. Para el punto de cruz calcula el tamaño a partir de la tela que tengas.

Un esquema impreso no puede apoyarse en el color. Dos marrones se ven iguales bajo una lámpara, y una impresora en blanco y negro lo deja todo igual. Así que a cada color le toca un símbolo. Dejé fuera los que se confunden entre sí, como la letra O y el número 0, o la I y el 1. Los colores que más usas se llevan las formas más sencillas, porque esas las vas a leer cientos de veces.

![Los símbolos en el teléfono, el esquema para imprimir y una versión de punto de cruz]({img}/make.png "Las pantallas de la propia app con la foto de muestra, de octubre.")

Y hay una lista de la compra. Trae el número del fabricante, el nombre y la cantidad de cada color, más un diez por ciento de sobra si usas cuentas.

## Lo que tiré y lo que no

Sería un final redondo decir que borré el editor de píxeles. No lo hice. Las cuatro herramientas siguen ahí, más abajo en la pantalla de inicio, bajo su propio título.

Lo que se fue es todo lo que había a su alrededor y ya no llevaba a ninguna parte. Al día siguiente del nombre nuevo quité 1868 líneas: una pantalla de compra antigua, una función a la que no se podía entrar, una regla de tres intentos gratis al día que nada comprobaba. Las herramientas de píxeles siguen funcionando para quienes vinieron por ellas. Solo que ya no son lo primero que se te pregunta.

![La pantalla de inicio antes y después del cambio]({img}/homes.png "Las dos pantallas tal como eran en octubre. Cuatro puertas a la izquierda. A la derecha, una pregunta, con las cuatro puertas más abajo.")

A la izquierda tienes que saber lo que quieres antes de poder pulsar nada. A la derecha hay una foto que elegir.

## El letrero sobre la puerta

La app había cambiado, y su nombre también. Su página del App Store no se había puesto al día, y no la repasé línea por línea hasta el 25 de noviembre. En dieciocho idiomas, la línea que va bajo el nombre seguía diciendo que convertía fotos en pixel art. Incluso en inglés decía «Turn Photos into DIY Patterns» (convierte fotos en patrones para hacer tú), que podría ser el patrón de un vestido.

La primera imagen tenía otro problema. Mostraba la base de cuentas terminada, de 29 por 29, dentro de un teléfono. Si habías visto la foto de la que salía, era evidentemente un beagle. Si no, era un montón de puntos marrones.

![La primera imagen del App Store, antes y después]({img}/store.png "La única diferencia real es la foto.")

Así que le puse la foto al lado, con una flecha. La nota que dejé con ese cambio lo dice sin rodeos: sin la foto original no se sabe que es un perro.

Es la misma lección que la de las cuentas, vista desde el otro lado. Un cuadrado por sí solo no dice para qué sirve. Tienes que ver de dónde viene, o en qué se va a convertir.

## Si quieres hacer uno

Los patrones de hasta una base, o de 40 puntadas, son gratis en [Hantam]({app}), y también lo son los números de color, las cantidades y la lista de la compra. Los más grandes y el esquema para imprimir están en los planes de pago. Elige una foto en la que la cara llene el encuadre, y mira la lengua antes de comprar nada.
