---
title: El ruido hace nubes, no una luna
description: Dibujé con código, y no con una imagen, la luna de mi app para dormir. Hizo falta una noche larga para que pareciera una luna, y tres meses más para notar que tenía nubes.
---
Mira la luna en una noche despejada y verás manchas oscuras. En la pantalla de un teléfono, pintadas sobre una bola, esas mismas manchas parecen nubes que pasan por delante. Lo descubrí en las capturas de mi propia app, unos tres meses después de haber dibujado la luna.

Hago [Dalbit]({app}), una app para dormirse con sonido. Armas una mezcla de lluvia, pájaros, gotas de agua y demás, y la reproduces tocando una luna en el centro de la pantalla. El 20 de agosto esa luna pasó de ser un dibujo plano a una bola en 3D de verdad, que recibe la luz desde un lado. Su superficie no es una foto ni un archivo de imagen. La app la pinta con código al arrancar, así que cada cráter sale de una fórmula.

Aquella noche fue una serie de lunas que parecían otra cosa. Esta es la lista, en el orden en que las fui encontrando.

![Cuatro etapas de la superficie de la luna en la noche del 20 de agosto]({img}/stages.png "Generadas con una copia en Python del código de superficie de la app en cada etapa, con una iluminación sencilla. La luz no es la de la app, y la posición de los cráteres puede variar un poco.")

## Nubes

La primera versión, a las 18:02, usaba ruido. El ruido es la herramienta habitual para crear con código superficies de aspecto natural. Superpones relieves aleatorios de distintos tamaños y obtienes algo que parece terreno, o mármol, o humo.

Lo que no parecía era la luna. Escribí el motivo en el siguiente commit, un par de horas después: el ruido es una mancha de nubes, no una superficie lunar. La luna parece la luna por tres cosas que el ruido no produce. Cráteres redondos, que son cuencos con un borde elevado. Mares, que son llanuras anchas, lisas y oscuras. Y rayos, las estelas brillantes que salen despedidas de los cráteres más grandes.

Así que dibujé esas tres cosas a propósito. Hay 110 cráteres. Cada uno es un cuenco excavado con una cresta alrededor. La mayoría son pequeños y unos pocos son grandes, y los grandes se dibujan primero para que los pequeños caigan encima, como se superponen los cráteres de verdad. Repartirlos de manera uniforme sobre una bola pide un pequeño truco: si eliges de manera uniforme la altura en la bola en lugar del ángulo, no se amontonan en los polos. Los mares salen de un ruido muy lento, y sobre ellos sobreviven menos cráteres, porque en la luna real la lava cubrió los antiguos.

## Demasiado brillante

La primera imagen de aquello, a las 20:25, salió blanca. El lado iluminado brillaba tanto que sus cráteres desaparecieron. Todo lo que acababa de añadir solo se veía en el borde donde la luz se apagaba.

Bajé la luz de 6200 a 3900 y reduje un poco la diferencia entre las tierras altas, claras, y los mares oscuros. Son los paneles dos y tres de arriba. La misma superficie, y solo cambió la luz.

## Demasiado borrosa

A las 23:20 la luna tenía la forma correcta y estaba demasiado borrosa. La razón es aritmética.

La textura medía 768 píxeles de ancho y daba la vuelta completa a la bola. Siempre ves solo la mitad de una bola, así que 384 de esos píxeles quedaban frente a ti. En pantalla, la luna medía 220 puntos de ancho, que son 660 píxeles reales en un teléfono de densidad 3x. El teléfono estiraba 384 píxeles hasta 660. Eso es borrosidad, por buenos que sean los cráteres.

![Píxeles de textura frente a ti con 768 y 1536 de ancho, comparados con los 660 píxeles de la pantalla]({img}/texels.png "Los números del commit. Con 1536 quedan frente a ti 768 píxeles, un poco más de lo que necesita la pantalla.")

Duplicar a 1536 arregla los números, y tuvo un costo. El código comprobaba todos los cráteres para cada píxel de la textura. Con 1536 por 768 son más de 100 millones de comprobaciones cada vez que arranca la app. Así que los cráteres se ordenaron en 96 franjas por latitud, y cada fila de píxeles solo comprueba los cráteres que pueden alcanzarla. Para que no hubiera una bola gris ahí quieta mientras todo eso se ejecuta, la app pone primero una versión pequeña de 384 de ancho y luego la cambia por la nítida cuando está lista.

El borde necesitó su propio arreglo. Cerca del contorno de una bola miras la superficie muy de lado, y la textura se comprime. Sin un ajuste llamado filtrado anisotrópico, que toma las muestras con más cuidado a lo largo de esa compresión, los cráteres del borde quedaban emborronados. El commit lo llama el lugar donde la diferencia de nitidez fue mayor.

## Arañazos y sellos

Con más nitidez aparecieron otros dos problemas.

Los rayos parecían arañazos. Unas estelas rectas y brillantes sobre una bola gris y limpia se leen como un daño. Bajé su intensidad de 0.20 a 0.075 y el número de estelas de 11 a 6, hasta que fueron un rastro tenue.

Los bordes de los cráteres parecían dibujados encima, como si alguien hubiera usado un sello. El fondo de cada cráter era algo más oscuro y su borde algo más claro, y el código pasaba de uno a otro en un solo escalón. Un escalón brusco hace una línea dura, y un círculo perfecto con una línea dura alrededor se lee como tinta. Esa línea se convirtió en una transición suave.

## Al revés

Esa misma noche descubrí que la luna giraba al revés. Arrastrabas el dedo a la derecha y la cara de la luna iba a la izquierda.

La versión plana de la luna, la de antes del 20 de agosto, lo hacía bien. Al pasar a 3D, yo había puesto un signo menos delante del ángulo de giro. El sistema 3D no lo necesitaba. Un ángulo positivo ya mueve el frente de la bola hacia la derecha, igual que el dibujo antiguo. El signo menos se fue.

## Nubes, otra vez

Esa fue la noche. La luna llegó a la gente con unos mares oscuros y de bordes marcados.

El 21 de noviembre la volví a mirar y vi nubes. Los mares tenían la mitad de brillo que la tierra que los rodeaba, y sus bordes eran nítidos. En una bola que además recibía la luz desde un lado, una forma oscura de borde nítido no se lee como suelo. Se lee como una sombra proyectada desde arriba por algo que flota sobre la superficie.

![La misma luna con los mares de agosto y los de noviembre]({img}/seas.png "Generada con una copia del código de superficie de la app, antes y después del 21 de noviembre, vista desde el mismo lado.")

Esta es una captura de la propia carpeta de la app, guardada el 9 de octubre. Las imágenes de la tienda se hacen a partir de ella. Esa mancha grande que cruza el centro es un mar.

![La app el 9 de octubre, con un mar oscuro cruzando la luna]({img}/app.png "De la propia carpeta de capturas de la app.")

Así que hice con los mares lo que había hecho con los rayos. Pasaron de cerca de la mitad del brillo de la tierra a ser casi igual de claros, de 0.38 a 0.68, y sus bordes se ensancharon mucho para que no haya una línea que atrape la mirada. El comentario que está encima de ese código dice ahora por qué. La sombra de la luna viene de la dirección de la luz, y un mar debe ser solo un dibujo tenue en el suelo.

Ese mismo día, la luna en 3D recibió esa sombra hecha de luz. Hasta entonces siempre estaba llena. Ahora, mientras escuchas, la luz gira lentamente hacia un lado, como lo hace entre la luna llena y la media luna, y cuando paras, vuelve.

Los mares se habían hecho con ruido desde el principio. La primera nota que escribí aquella noche de agosto ya decía a qué se parece el ruido sobre una bola.

## Una luna que empujas

Hubo una cosa más esa noche, y esta se siente más de lo que se ve. Al girar, la luna se atascaba.

La parte de la pantalla le dice a la parte 3D hacia dónde debe mirar la luna. Yo pedía esos cambios con una animación, y la vista 3D no los anima. Salta. Así que cuando soltabas, o deslizabas hacia el siguiente sonido, la luna pasaba a su nuevo ángulo en un solo fotograma.

![Tres maneras en que la luna ha dado una vuelta completa con un deslizamiento]({img}/spin.gif "Ejecutado con los ajustes de muelle de la app, a la mitad de velocidad.")

Ahora la parte de la pantalla solo nombra el ángulo que quiere, y la parte 3D lo persigue un poco en cada fotograma, como un peso en un muelle. Está ajustado para que nunca se pase. Mi primer ajuste era el que mantiene la luna pegada a tu dedo, y para una vuelta completa hasta el siguiente sonido no servía. Salía disparada, terminaba casi al instante y parecía un papirotazo. Esa misma noche recibió un segundo ajuste, más suave, para las distancias largas. Lejos del objetivo, la luna arranca despacio. Cerca, se queda justo en tu dedo. Una vuelta completa se asienta en unos 0.8 segundos.

## Lo que todavía no sé

Todo esto se comprobó en un simulador. El 20 de agosto anoté que no se habían medido la batería ni el calor en un teléfono real, y que, tratándose de una app para dormir, alguien debería dejarla encendida unas horas para verlo. Dejé un interruptor para que la antigua luna plana pudiera volver si había un problema. Esa nota sigue sin marcar.

[Dalbit se descarga gratis]({app}). La próxima vez que el cielo esté despejado, compara su luna con la de verdad. Los mares de la mía son más discretos que los de allá arriba, a propósito.
