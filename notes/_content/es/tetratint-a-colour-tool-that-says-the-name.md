---
title: Una herramienta de color que puede usar una persona daltónica
description: Mi app para Mac podía enseñarle a un diseñador cómo ven las personas daltónicas. Tardé hasta octubre en conseguir que le dijera a un diseñador daltónico cuál de las muestras era la roja.
---
Hay dos muestras de color una al lado de la otra. Una es de un rojo intenso, la otra de un verde intenso, y nadie las confundiría. Quita la parte del ojo que responde al verde, y las dos se vuelven del mismo oliva apagado. Según la medida que usa mi app, todo lo que queda por debajo de 6 es en la práctica un solo color. Estas dos acaban a 1,9 de distancia.

Ahora imagina que quien ve oliva eres tú, y que has abierto una herramienta para elegir colores.

![Una muestra roja y otra verde que se funden en el mismo oliva y luego aparecen con sus nombres]({img}/fade.gif "Calculado con el código de visión del color de la propia app. Los nombres del final también salen de la app.")

Hago [TetraTint]({app}), una app para Mac pensada para quienes crean apps. Le das un color de marca. Ella calcula las versiones que necesitas para el modo oscuro y para quienes suben el contraste, comprueba que el texto se pueda leer y te enseña cómo ven tus colores las personas con distintos tipos de visión del color. Todo va de hacer que las apps de otros se vean mejor. Que la herramienta misma se viera bien llevó bastante más tiempo.

## A los cincuenta minutos de la primera noche

El primer commit es de la una y tres de la madrugada del 10 de julio. Ya tenía la pantalla de visión del color. Podías meter tu paleta y verla como alguien que no ve el rojo, o el verde, o el azul, o ningún color, con un aviso por cada par que se confundía.

Lo que le ofrecía a una persona daltónica impresionaba menos. Un rectángulo de color con un código como `#11AA00` al lado. Si sabes leer esos códigos de cabeza, sabes que eso es un verde. Si no, tienes un rectángulo.

A las dos menos siete entró un commit llamado «Make the app usable for color-blind users» (hacer que la app la puedan usar personas daltónicas). Hacía dos cosas.

La primera eran los nombres. Cada muestra recibió uno, calculado a partir de su color: rojo, naranja, amarillo, lima, verde, verde azulado y así dando la vuelta a una rueda de doce, con palabras como «dark» o «pale» delante cuando hacen falta. Los grises se nombran según lo claros que son. Dejé los nombres toscos a propósito. «Dark blue» (azul oscuro) no es poesía, pero es difícil equivocarse con él, y es justo lo que no puedes deducir de una muestra que ves oliva.

![Cinco pares de colores, cómo se ven sin conos verdes y los nombres que les da la app]({img}/pairs.png "Cinco pares que casi desaparecen sin conos verdes. Les apliqué las reglas de la app con un pequeño script. Las palabras siguen siendo distintas.")

La segunda era una vista previa de toda la ventana. Elige un tipo de visión del color en la barra de herramientas, y todo lo que hay en la app se vuelve a dibujar a través de él: los botones, la barra lateral, los selectores de color. Un aviso dice que esos colores son simulados y no los reales, porque lo último que debería hacer una herramienta de color es dejarte copiar un color que no está ahí.

## Nada funcionaba en la barra lateral

A las ocho y media de esa mañana estaba arreglando otra cosa. Podías hacer clic en Dynamic Type, System colors o Palette en la barra lateral, y no pasaba nada. La app se quedaba en su primera pantalla.

El fallo principal era de lo más corriente. Había conectado la lista de una forma que parecía correcta y que nunca llegaba a relacionar lo que pulsabas con una pantalla.

Pero la nueva vista previa también estaba bajo sospecha. Para recolorear una ventana entera hay que pedirle al sistema que la dibuje de una manera especial, y mi código lo pedía todo el tiempo, incluso cuando no había ninguna vista previa activa. Eso puede impedir que los clics lleguen a la barra lateral. Así que la barra lateral pasó a ser un grupo de botones corrientes, y el filtro aprendió a no tocar la ventana para nada hasta que alguien lo quiere.

Una función para quienes ven de otra manera no debería costarle a nadie el uso del ratón.

## Los nombres estaban, y no se veían

Para esta parte no hay una buena excusa.

Cuando añadí los nombres en julio, los puse en las etiquetas que lee VoiceOver. VoiceOver es el lector de pantalla del Mac. Dice en voz alta lo que hay en la pantalla para quienes no pueden verla, y es justo lo que necesita una persona ciega.

Pero alguien que no distingue el rojo del verde normalmente ve la pantalla perfectamente. No tiene ningún motivo para que se la lean en voz alta. El commit decía «usable for color-blind users», y lo único que les daba sobre una muestra era una palabra que solo oirían si activaban una herramienta pensada para otra persona.

Se quedó así tres meses y medio. El 29 de octubre el nombre llegó por fin a la tarjeta, en texto normal, debajo del código. La nota que dejé junto a esa línea dice para qué sirve: para que quien no distingue el color sepa por lo escrito cuál es.

## La insignia que suspendió su propio examen

Ese mismo día miré las insignias de contraste, y estaban peor.

Cada tarjeta tiene una. Compara tu color con el fondo y te dice si tiene fuerza suficiente para usarlo en texto. La línea para aprobar es una relación de 4,5 a 1. Por encima te salían las palabras «AA text» en verde. Por debajo la insignia se volvía naranja, o roja.

![Dos tarjetas de la versión de octubre, con insignias pálidas en la esquina]({img}/before.png "La app el 9 de octubre. La insignia de la derecha te está diciendo que este azul se lee bien.")

Letras verdes, sobre una capa muy suave del mismo verde, sobre una tarjeta blanca. Pasa esos dos colores por el cálculo para el que existe la insignia, y te sale 1,9 a 1.

![Las tres insignias antes y después, con sus relaciones de contraste]({img}/badge.png "Las dos versiones redibujadas a partir del código, con las relaciones calculadas con la fórmula de la app sobre una tarjeta blanca.")

El sello de aprobado ni se acercaba a merecérselo él mismo. La frase que te felicita cuando todos tus colores se pueden distinguir estaba en el mismo verde sobre blanco, con 2,2. Hasta la letra pequeña gris de las tarjetas claras, la que explica la relación, se quedaba justo por debajo de 4 y necesitaba 4,5.

Me había apoyado en el color justo donde menos dice. Si no puedes separar el verde del naranja, la única pista que queda en esa insignia son las letras, y las letras eran lo más tenue de la tarjeta.

Ahora las palabras son negras en las tarjetas claras y blancas en las oscuras. Cada nivel lleva al lado su propia forma, una marca de verificación, un triángulo o una cruz. El color sigue ahí. Solo que ya no carga con nada él solo.

## Faltaban los ojos más comunes

Había un hueco más, y estaba en la propia simulación.

La pantalla de aquella primera noche cubría a las personas a las que les falta por completo un tipo de cono. Las notas de la app lo sitúan en torno al 1 % de los hombres para el rojo, y lo mismo para el verde. Las personas que tienen los conos verdes pero débiles no aparecían por ningún lado, y son cerca del 5 % de los hombres.

![Los mismos ocho colores vistos con visión normal, con verde débil y sin verde]({img}/eyes.png "Los ocho colores predefinidos de la app, pasados por su propio cálculo. La fila del medio no existió hasta noviembre.")

El 13 de noviembre entraron las formas más débiles, para los tres tipos. Se calculan como un paso a medio camino entre la visión normal y la versión sin cono, en 0,6 sobre una escala de 0 a 1.

Con ellas llegó una pequeña pantalla de app de mentira. Lleva tu color en un botón, una etiqueta y un interruptor, con tu paleta guardada en forma de gráfico de barras, y lo muestra tal como es y otra vez debajo como lo ve otra persona. Se abre en verde débil, porque esa es la persona que con más probabilidad está mirando tu app.

## Lo que no está en venta

TetraTint tiene planes de pago, y la tabla detallada de visión del color está en uno de ellos. Cuando repartí las cosas en noviembre, escribí una lista corta de lo que nunca debe quedar bloqueado. La vista previa de toda la ventana está en ella, junto con todo lo que la app hace para VoiceOver. No puedes cobrarle a alguien por poder usar la herramienta.

Desde diciembre, quien llega por primera vez empieza eligiendo un color. La muestra es grande, y la palabra más grande que tiene al lado es el nombre del color. Así que, si una roja te parece oliva, lo primero que te dice la app es que es roja.

Crear las cuatro versiones de un color, comprobar su contraste y verlo con otros ojos es [gratis en TetraTint]({app}), y también lo es una paleta de seis colores. Funciona en Mac.
