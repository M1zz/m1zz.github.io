---
title: La esquina que crecía más rápido que mi mano
description: Una pequeña ventana de temporizador no dejaba de crecer más rápido que el puntero que la arrastraba. Corregí las cuentas tres veces antes de medirla y descubrir que las cuentas estaban bien.
---
Agarra la esquina inferior derecha de una ventana en un Mac y tira. La esquina se queda bajo el puntero, la ventana crece y nunca piensas en ello. Es una de esas cosas que solo notas cuando dejan de cumplirse.

Durante nueve días de agosto perseguí la esquina de mi temporizador, que no dejaba de escaparse del puntero. Escribí en tres notas de versión distintas que estaba arreglado. Cada vez había encontrado un error de verdad en las cuentas, y cada vez las cuentas no eran el problema principal.

[StickyPresenter]({app}) es una app de Mac para gente que da charlas. Pone notas y una cuenta atrás encima de tus diapositivas, incluso cuando Keynote ocupa toda la pantalla. La cuenta atrás vive en una pequeña ventana cuadrada, de 200 puntos de lado, con un agarre en la esquina para que puedas agrandarla y se vea desde el fondo de la sala. Esto va de ese agarre.

## Un cuadrado que quiere seguir siendo cuadrado

Las ventanas normales pueden tener cualquier forma, así que la esquina puede ir sin más adonde vaya tu puntero. Mi temporizador tiene que seguir siendo cuadrado. Ahí está toda la dificultad. Si arrastras recto hacia abajo, el puntero se ha movido hacia abajo y no de lado, pero un cuadrado que gana altura también tiene que ganar anchura. La esquina no puede estar en los dos sitios.

Así que la app tiene que elegir una regla. Según cuánto hayas movido el ratón de lado y hacia abajo, ¿qué tamaño debe tener el cuadrado?

La primera regla, la que tenía antes del 10 de agosto, tomaba la dirección en la que más te habías movido y usaba esa. El 10 de agosto le encontré dos fallos. Si tirabas sobre todo de lado, el temporizador también se disparaba hacia abajo en la misma medida. Y encoger se sentía torpe, porque un movimiento pequeño hacia arriba podía pesar más que uno grande hacia la izquierda.

La sustituí por una regla que se queda a medio camino. Busca el cuadrado más cercano al lugar donde está tu puntero, que para un cuadrado resulta ser la media de las dos direcciones.

El mismo día encontré una segunda causa. La ventana tenía la zona de cambio de tamaño del sistema además de la mía, y las dos estaban una encima de otra en la misma esquina. La mía mantenía quieto el borde superior. La del sistema mantenía quieta la esquina opuesta. Cuál te tocaba dependía de dónde cayera exactamente tu dedo. Había además una franja de 5 puntos entre mi agarre y el borde de la ventana, y si pulsabas ahí se movía la ventana entera.

Arreglé las tres cosas, publiqué la versión 1.0.3 y escribí en las notas que la esquina seguía ahora al puntero con exactitud.

## La segunda promesa

Dos días después descubrí que pasaba en otra ventana. También puedes abrir un temporizador como una ventana corriente, con barra de título, y al arrastrar su esquina crecía más de lo que se había movido el ratón.

Esta vez había tres causas, y la primera era un error limpio y bonito. Mi agarre calculaba la forma que debía conservar a partir de la ventana entera, barra de título incluida. La barra de título mide 32 puntos de alto, así que la ventana que estaba protegiendo era de 200 por 232, no un cuadrado. Arrastrabas la esquina 100 puntos en diagonal y el temporizador de dentro crecía 92 a lo ancho y 107 a lo alto. Luego, un ajuste del sistema que mantiene cuadrado el contenido volvía a estirarlo para corregirlo, y lo que sobraba se desbordaba de lado. Y la zona de cambio de tamaño del sistema se había vuelto a colar aquí también.

Arreglé las tres cosas, publiqué la 1.0.4 y escribí en las notas que la esquina seguía ahora al puntero.

## Medirlo

El 18 de agosto estaba otra vez delante del mismo problema. El temporizador crecía más rápido que el ratón.

Me había quedado sin culpables, así que añadí un registro temporal y medí un arrastre. El ratón bajó 75.3 puntos. La ventana pasó de 200 a 276. Eso es 1.01 veces el movimiento. La esquina superior izquierda, que se supone que no se mueve, estuvo todo el tiempo exactamente en el mismo punto. Cuando solté, no se movió nada.

Las cuentas estaban bien. Hasta donde podían decir los números, la esquina hacía exactamente lo que debía.

Así que decidí que lo que estaba mal era la sensación. La nota que escribí ese día dice que el temporizador es pequeño, así que 75 puntos son un 38% más grande en un solo movimiento, y que en una pantalla Retina eso son 152 píxeles más. Uno a uno es exacto, y demasiado rápido.

Volví a cambiar la regla. Ahora el tamaño sigue solo lo que te mueves hacia abajo, y la ventana se mantiene perfectamente cuadrada. Después añadí un número para frenarlo. Primero un medio, luego un cuarto. Con un cuarto, arrastrar 100 puntos hacia abajo hace el temporizador 25 puntos más grande.

Estos son todos los valores que probé en esos dos días.

![Todas las velocidades de crecimiento probadas entre el 18 y el 19 de agosto]({img}/gains.png "Solo dos de ellas llegaron a un commit. El resto se probó a mano y se descartó.")

Un cuarto, luego 0.4, luego 0.45, luego 0.6. Con 0.6 seguía pareciendo que la ventana no daba alcance. La tarde del 19 de agosto lo devolví a 1.0, donde había empezado.

La nota de ese commit lo explica otra vez con las pantallas Retina, y así sonaba más técnico de lo que era. La versión sencilla es que el puntero es la única regla de medir que tiene tu ojo. Con cualquier número que no sea uno, la esquina y el puntero se van separando, y cuanto más arrastras, más lejos.

![El mismo arrastre en diagonal a tres velocidades de crecimiento]({img}/follow.gif "El mismo arrastre en diagonal a 0.25, 0.6 y 1. Solo con 1 se queda la esquina bajo el puntero.")

Ninguna de las versiones más lentas llegó a publicarse. La siguiente, la 1.0.5, tiene 1.0.

## Todas las reglas, una al lado de otra

Mientras escribía esto copié cada regla del código antiguo y las ejecuté con los mismos cuatro arrastres de un temporizador de 200 puntos.

![Cuatro reglas en cuatro arrastres]({img}/rules.png "Cada regla está copiada del código de su época. La esquina superior izquierda del temporizador no se mueve en ninguna.")

Dos cosas llaman la atención. En un arrastre en diagonal, todas las reglas menos la del cuarto ponen la esquina exactamente sobre el puntero. Y en estos cuatro arrastres, la regla con la que acabé falla exactamente por lo mismo que la regla con la que empecé, todas las veces. Solo cambia la dirección. La primera crece cuando tiras de lado. La última ignora por completo el movimiento lateral.

No es casualidad. La esquina de un cuadrado solo puede moverse por una línea diagonal. Si el puntero no está en esa línea, ninguna regla puede poner la esquina debajo. Lo mejor que puede hacer una regla es que se pueda prever hacia dónde falla. La actual dice claramente en el código que el movimiento lateral se ignora a propósito. La altura sigue lo que tiras hacia abajo, la anchura sigue a la altura, y puedes adivinar qué va a pasar antes de hacerlo.

También tiene una rareza, y el código la reconoce. Arrastra 100 puntos recto hacia abajo y la esquina recorre 141.

![Arrastrar recto hacia abajo mueve la esquina por la diagonal]({img}/diagonal.png "El puntero baja recto. La esquina tiene que ir hacia abajo y hacia fuera.")

Probé a fijar otra esquina para que esto desapareciera, y lo devolví a como estaba. Una ventana que se extiende hacia la izquierda cuando tiras de su esquina derecha es más extraña que una esquina que se adelanta un poco.

## Cuál fue en realidad el arreglo

Entonces, si las cuentas estaban bien desde el 12 de agosto, ¿por qué daba la sensación de que el temporizador se escapaba?

El commit del 18 de agosto tiene una segunda lista, con el título "defectos corregidos", y es corta.

Una zona transparente en una ventana de Mac es, por defecto, un sitio por donde puedes agarrar la ventana y moverla. Mi agarre era transparente. En una ventana que se puede arrastrar por el fondo, el sistema podía tomar una pulsación en el agarre y tratarla como "mueve la ventana", en lugar de cambiar el tamaño o a la vez. Una línea le dice ahora al sistema que el agarre no es un asa para mover.

El agarre además se hizo más grande. Se dibuja como una marca de 13 puntos, pero la zona que atiende a la pulsación era un cuadrado de 33 puntos. La hice de 48.

![La zona que cambia el tamaño, antes y después]({img}/grip.png "Todo lo que queda fuera del cuadrado mueve la ventana, así que si fallas por poco se mueve el temporizador entero.")

Todo lo que queda fuera de ese cuadrado mueve la ventana. Si apuntas a la esquina redondeada y caes un par de puntos fuera, no es que cambies el tamaño en una cantidad un poco equivocada. Estás arrastrando el temporizador entero, y su esquina superior izquierda, que nunca debería moverse, se viene con tu mano. Desde tu asiento, eso se parece mucho a una ventana que crece más rápido que el ratón.

Aquí quiero ir con cuidado, porque mis notas lo hacen. El commit llama a esto la causa probable, no la demostrada, y mi lista de tareas de esa semana dice que el arreglo aún no se había comprobado a mano. Lo que sí puedo decir es que el registro mostraba que el cambio de tamaño era exacto, y que esta era la única vía que quedaba para que la esquina acabara en un sitio donde las cuentas no la habían puesto.

Las notas de la 1.0.5 dicen que la ventana crece ahora al paso de tu mano. También dicen que el agarre es más fácil de atrapar, y que la ventana entera se arrastra menos veces cuando fallas por poco. Esa segunda frase es la que yo conservaría.

## Un mes después

La esquina volvió a morderme una vez más. El 18 de septiembre, con macOS 27, el temporizador no se podía mover en absoluto. Moverlo dependía de que el sistema decidiera qué partes de la ventana se podían arrastrar, y el sistema nuevo decidía otra cosa.

Así que ahora la app mueve la ventana ella misma. Antes probé a pasarle el arrastre al sistema de otras dos maneras. Con una, si soltabas el ratón demasiado pronto, la ventana seguía al puntero después de haberlo soltado. Con la otra, iba retrasada la distancia que el sistema espera antes de decidir que quieres arrastrar. Un tercer intento, cubrir todo el temporizador con una capa invisible que atrapaba todas las pulsaciones, se tragaba las que iban al agarre, y cambiar el tamaño dejó de funcionar.

La versión que se quedó escucha el arrastre en el propio temporizador y calcula la posición a partir del lugar del puntero en la pantalla, igual que hace el agarre. Ahora los dos usan la misma regla de medir, que es por donde debería haber empezado todo esto.

## Hoy

Tira de la esquina hacia abajo y a la derecha, y se queda bajo el puntero. Tira recto hacia abajo, y se adelanta un poco. Falla la esquina, y se mueve el temporizador entero, porque el resto de la ventana está ahí para moverla.

También puedes saltarte el agarre por completo. Desde la 1.0.5, el temporizador tiene tres tamaños fijos, S, M y L, de 200, 300 y 420 puntos.

[StickyPresenter está en la App Store]({app}), y dos temporizadores son gratis. Si alguna vez la esquina se te escapa, me gustaría saber hacia dónde estabas tirando.
