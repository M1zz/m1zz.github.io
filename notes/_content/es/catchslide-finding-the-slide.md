---
title: Una diapositiva es solo un rectángulo. Lo difícil fue encontrarlo.
description: Cómo una app de cámara para diapositivas de clases pasó de enderezar fotos torcidas a una pregunta más difícil. ¿Cuál de estos rectángulos es la diapositiva?
---
Estás en un asiento del costado. Cambia la diapositiva, levantas el teléfono y obtienes la foto de un trapecio: la diapositiva, parte de la pared y la nuca de alguien. Semanas después la necesitas, y está en algún lugar entre una selfi y un recibo.

Hago [CatchSlide]({app}), una cámara que hace una sola cosa al respecto. Encuentra la diapositiva, la aplana y la archiva con el resto de la charla.

![CatchSlide convierte una diapositiva fotografiada en ángulo en una plana]({img}/straighten.gif "Toda la idea en cuatro segundos: la foto original y luego la diapositiva enderezada.")

Esa es la parte que cabe en una captura del App Store. Esto trata del resto: cuál creía yo que era el problema, dónde resultó que estaba equivocado y qué cambió en la app cada vez que lo descubrí.

## Cinco meses, sobre todo los dos últimos

El primer commit es del 14 de julio. Aquí están todas las semanas desde entonces.

![Commits por semana, de julio a diciembre]({img}/weeks.png "244 commits. La mayor parte de lo que sigue ocurrió en el lado derecho.")

Las semanas tranquilas de la izquierda son una app que parecía terminada. Encontraba cuatro esquinas, enderezaba la imagen y agrupaba las fotos por charla. A finales de julio ya podías buscar las palabras de tus diapositivas. Tenía un widget para la pantalla de inicio.

Las semanas agitadas de la derecha son lo que pasó cuando empecé a mirar con más atención dónde fallaba.

## El problema con el que empecé

La primera versión trataba esto como un problema de geometría. Encontrar cuatro esquinas, llevarlas a un rectángulo, recortar la sala.

Aplanar una diapositiva cuando ya conoces sus esquinas es la mitad fácil. La mitad difícil es que un aula está llena de rectángulos. Está la pantalla. Hay una ventana abierta en la pantalla. Está el mueble donde va el televisor, y el estante de abajo. Cada uno es un rectángulo perfectamente válido, y solo uno de ellos es la diapositiva.

El resto de la sala tampoco coopera. La cabeza de alguien tapa el borde inferior. Estás demasiado cerca, así que una esquina queda fuera del encuadre. La diapositiva es oscura y el televisor que la rodea también, y el borde que necesitas es una línea negra sobre negro.

Así que la pregunta cambió. Ya no era “¿cómo enderezo esto?”. Era “¿cuál es el rectángulo por el que viniste?”.

## Construir salas donde fallar

Esto no se arregla apuntando el teléfono a tu propio escritorio y viendo si te parece que mejoró. Necesitaba salas en las que ya conociera la respuesta correcta.

Así que hice que la computadora dibujara algunas. Doce aulas, cada una con algo que suele salir mal: cabezas en medio, una esquina fuera de la pantalla, un proyector deslavado, un televisor dentro de un mueble, una sala oscura llena de ruido. Como las salas están dibujadas, se conoce la posición exacta de cada esquina. Cada fotograma recibe ruido de cámara nuevo y un pequeño temblor de mano, y cuento cuántas veces el contorno de la app cae sobre la diapositiva real.

El 16 de diciembre las usé para probar un detector que se esforzaba más. El anterior confiaba en el primer rectángulo decente. El nuevo ajusta una línea recta a cada borde, así que puede calcular una esquina aunque esté escondida detrás de una cabeza o fuera de la imagen. Cuando la primera suposición parece débil, reúne más candidatos y los compara.

La puntuación subió.

## Mejor en promedio, peor en tu mano

Después le pasé dos fotos reales: un televisor dentro de un mueble y un monitor visto en ángulo. Reproduje cada una como treinta fotogramas con ruido y temblor, tal como los vería una cámara.

En las dos, la app encontró la diapositiva. En las dos, nunca tomó la foto.

La captura automática espera a que el contorno se quede quieto antes de disparar. El contorno no se quedaba quieto. El detector encontraba el rectángulo correcto, luego uno apenas distinto, luego otra vez el primero. Aquí se ve lo mismo en una de mis salas dibujadas, donde la esquina inferior izquierda queda fuera del encuadre:

![Tres versiones del detector trabajando sobre los mismos fotogramas temblorosos]({img}/lock.gif "Salida real de tres versiones del código sobre los mismos 30 fotogramas. Verde es correcto, naranja es incorrecto.")

La versión antigua, a la izquierda, es tranquila y se equivoca siempre. La del medio es mi mejora. Acierta unas dos veces de cada tres, y no para de cambiar de opinión. Desde afuera, eso es un contorno verde que parpadea y un obturador que nunca dispara.

Mientras escribía esto volví a ejecutar las tres versiones, con un cuadrado por fotograma:

![Resultados fotograma a fotograma para tres salas de prueba y tres versiones]({img}/strip.png "Tres de las doce salas. En las doce, los fotogramas correctos pasaron de 313 a 340 y a 358, sobre 360.")

Mira el grupo de abajo. La diapositiva oscura en un marco negro funcionaba bien antes de que yo tocara nada. Mi mejora la rompió, y el promedio lo ocultó, porque otras dos salas mejoraron muchísimo. Un detector con más candidatos también tiene más entre qué dudar.

## El arreglo fue ser terco

El problema no era ninguna decisión en particular. El problema era tomar una nueva en cada fotograma.

Una persona en una clase no hace eso. Una vez que viste dónde está la pantalla, no la buscas de nuevo cada vez que alguien tose.

Así que ahora la app se aferra. Si el contorno del fotograma anterior todavía tiene detrás al menos el 85% de la evidencia, se queda. Solo se mueve cuando aparece algo claramente mejor, no apenas mejor. Esa es la versión de la derecha, y las dos fotos reales que empezaron todo esto ahora quedan fijadas al quinto fotograma y siguen fijadas.

## Aferrarse a lo equivocado

Ser terco tiene un problema evidente. La foto del monitor ahora quedaba fijada, rápido y con firmeza, en una ventana brillante cerca de la parte superior de la pantalla.

Así que los cambios del día siguiente preguntan otra cosa. En lugar de “¿esto parece una diapositiva?”, la app pregunta “¿podría una diapositiva real verse así desde donde estoy parado?”.

![Cuatro contornos, dos que una diapositiva real podría producir y dos que no]({img}/shapes.png "Siéntate a un lado o abajo, adelante, y obtienes uno de los dos primeros. Ningún asiento de la sala te da el tercero.")

Un rectángulo plano visto a través de un lente conocido solo puede convertirse en ciertas formas. El teléfono conoce su propio lente. Así que la app toma las cuatro esquinas, hace el cálculo hacia atrás y comprueba si un rectángulo real de proporciones sensatas pudo haberlas producido. Si una lámpara arrastró una esquina fuera de su sitio, las cuentas no cierran, y ese contorno queda descartado, por nítido que sea.

Eso ayudó también con el monitor. Un contorno alrededor de una sola ventana es más ancho y más chato que cualquier pantalla. Cuando la app ve una forma así, desliza el borde tenue hacia afuera hasta que las proporciones tienen sentido, y la foto ahora sale con el monitor completo.

Las mismas cuentas arreglaron un error mucho más antiguo. Las diapositivas fotografiadas desde abajo salían aplastadas. Yo había estado midiendo los lados del trapecio, cuando debía calcular la forma de la que provenía. Ahora una diapositiva 16:9 vuelve como 16:9, incluso desde la primera fila.

## La parte que no tenía que ver con cámaras

Todo eso se refiere a la gente que está apuntando la app a una diapositiva. Dos semanas antes, a comienzos de diciembre, había mirado cuánta gente llega a hacerlo.

![De 100 dispositivos, 34 volvieron a abrir la app y unos 8 tenían una diapositiva]({img}/first-day.gif "De mis propios registros de uso hasta el 1 de diciembre, llevados a escala de 100 dispositivos.")

Cerca de dos tercios de los dispositivos abrieron la app una vez y nunca más. De los que sí volvieron, más o menos uno de cada cinco tenía una diapositiva guardada. Yo había estado trabajando en los casos límite de un paso al que la mayoría nunca llegaba.

Un detector mejor no hace nada por alguien que no tiene una diapositiva delante. Y esa es la mayoría de la gente el día que la instala. Te enteras de la app, la descargas en el sofá, abre una cámara, y no hay nada que fotografiar.

## Cuatro primeras pantallas en un día

Yo ya venía trabajando en esto desde el otro extremo. El 25 de noviembre hice la pantalla de primer uso de la app, y la reemplacé tres veces antes de que terminara el día.

![Las cuatro versiones de la pantalla de primer uso]({img}/tries.png "La cuarta es la que se publicó.")

La primera era un dibujo que ibas pasando con toques. Explicaba la app y no demostraba nada. La segunda usaba la cámara real, lo cual era honesto e inútil en un sofá. La tercera sumaba un álbum de fotos y una diapositiva de muestra como salidas, así que lo primero que encontrabas era una elección.

La cuarta pone a todos en la misma aula. La vista se mece como si tuvieras el teléfono en la mano. El contorno busca, se ajusta y se fija, y atrapas la diapositiva. Lo que ves es la detección y el enderezado de la propia app funcionando sobre esa escena, no una animación que los imita. No necesitas una clase, y no necesitas elegir.

Después los números de uso me mostraron que lo que venía a continuación estaba igual de vacío. Así que en diciembre la diapositiva que atrapas en esa sala se queda en la app como ejemplo, y el último paso ofrece dos puertas: tomar una ahora, o traer fotos de clases que ya tengas. Si tu carrete ya está lleno de diapositivas torcidas, no deberías tener que esperar a la próxima clase para sacarle algo a esto.

## Algo que quité y volví a poner

No todos los desvíos tuvieron que ver con la detección. CatchSlide podía grabar audio mientras fotografiabas, para que más tarde tocaras una diapositiva y oyeras lo que se estaba diciendo en ese momento.

![La función de grabación se añadió, se quitó y volvió en una versión más pequeña]({img}/record.png)

La grabación seguía en segundo plano, y App Review puso objeciones a eso. El 9 de noviembre quité la grabación por completo.

Entonces alguien escribió para preguntar cómo grabar una clase con la app. La había buscado y no la encontraba. Ocho días después de quitarla, la devolví en una forma más pequeña. Graba mientras la app está en pantalla. Si sales, cierra ese archivo, y empieza uno nuevo cuando vuelves.

La regla nunca fue un no a la función. Fue un no a una parte de ella.

## Volver a encontrarla

Hay una cosa que no ha cambiado desde el primer mes, y es la razón para molestarse con todo esto. No necesitas una diapositiva cuando la fotografías. La necesitas tres semanas después, cuando recuerdas una frase y nada más.

![Búsqueda de las palabras user interview (entrevista con usuarios) en todas las diapositivas guardadas]({img}/search.gif "El texto de cada diapositiva se lee en el teléfono, así que basta con una frase recordada.")

Los bordes rectos son agradables a la vista. También vuelven legibles las palabras, y eso es lo que hace que la búsqueda funcione. Acertar con el rectángulo nunca tuvo que ver realmente con el rectángulo.

## Lo que todavía no sé

- **Si el nuevo primer día funciona.** El cambio ya salió. Todavía no tengo suficiente para decir que movió algo.
- **Qué pasa con las diapositivas después de la clase.** Puedo contar cuántas se guardan. No puedo decirte cuántas valía la pena guardar.
- **Cómo le va en salas que no he visto.** Dos fotos reales cambiaron la app más que doce salas dibujadas. Espero que las próximas dos lo hagan de nuevo.

En esa última es donde puedes ayudar. Si tienes una foto de una diapositiva con la que la app se equivoca, es lo más útil que podrías enviarme.

[CatchSlide se descarga gratis]({app}), y las primeras 10 presentaciones no cuestan nada. Pruébala desde el peor asiento de la sala.
