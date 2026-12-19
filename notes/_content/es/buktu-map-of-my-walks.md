---
title: Un mapa que solo sabe por dónde he caminado
description: Cubrí el mundo entero con papel en blanco y dejé que solo se vieran mis pasos. Después tuve que resolver qué debía decir un solo punto.
---
Abre un mapa en tu teléfono y ya está terminado. Todas las calles están ahí, incluidas las que nunca has pisado. Puedes caminar por el mismo barrio durante años y el mapa no se verá distinto por eso.

Hago [Buktu Buktu]({app}), una app para iPhone con un mapa que empieza como una hoja de papel en blanco. Los lugares por los que caminas se van llenando, punto por punto. Se supone que los autos y los trenes no cuentan.

![Los mismos paseos en el mapa, desvaneciéndose en dos años y en tres meses]({img}/fade.gif "Los mismos paseos de muestra con dos de mis reglas, ambas con el cálculo de color de la propia app. Primero elegí la de la izquierda.")

Quitar el mundo del mapa fue la parte rápida. Quedó hecho en una tarde. Lo que llevó más tiempo fue el punto. Cuando no hay nada más en la página, un punto tiene que decírtelo todo, y durante más o menos una semana de agosto el mío no dejaba de decirme lo que no era.

## Antes era un diario

El primer commit es del 8 de julio, y la app era un diario de lugares. Notaba cuándo te habías detenido en algún sitio, ponía una huella sobre un mapa común y preguntaba cómo se llamaba el lugar. Podías escribir sobre el día y añadir fotos.

El 13 de agosto cambié lo que registraba. Hasta entonces guardaba los lugares donde te quedabas. Desde entonces guardó el camino que recorrías entre ellos. Cada día recibía una tarjeta, y la tarjeta no dibujaba la ruta. Mostraba cuánto del paseo de ese día había sido por calles que nunca antes habías caminado.

Seis días después el diario pasó a estar detrás de un botón y el mapa se convirtió en la app. Mi nota de ese día empieza por el motivo: las grandes empresas de mapas ya dibujaron el mundo, así que no tiene sentido dibujar uno más encima. Lo único que este mapa podía ofrecer era que contenía los caminos que habían recorrido tus propios dos pies, y nada más.

Eso decidió también cómo había que medirlo. La app no suma cuánto has caminado. Suma cuánto has dibujado. Camina cien veces por una calle y el total se queda donde está. Para que el mapa crezca, tienes que ir a un lugar nuevo.

## Cubrir el mundo

La primera versión de esa tarde todavía tenía un mapa real debajo, con los colores atenuados y los nombres de lugares apagados. Menos de tres horas después lo cubrí con papel.

Al mismo tiempo dejé de dibujar los paseos como líneas. Una línea se ve igual si pasaste por esa calle una vez o cien. Así que corté el suelo en cuadrados de diez metros, conté cuántos paseos distintos habían cruzado cada uno y dibujé ahí un punto. Más paseos daban un punto más oscuro y un poco más grande.

![Los mismos paseos dibujados como líneas y como puntos]({img}/lines-dots.png "Cincuenta paseos de muestra de los datos que la app usa para sus capturas, dibujados de las dos maneras.")

Ahora se podía ver dónde se amontonan los días de una persona. Las calles alrededor de casa se oscurecían y los desvíos de una sola vez seguían pálidos, sin una etiqueta en ninguna parte.

Todavía podías ver el mapa real si lo necesitabas, con un botón. Al día siguiente cambié ese botón para que solo funcionara mientras lo mantenías presionado. Un ajuste que puedes dejar encendido se vuelve el estado normal, escribí, y entonces esta es solo otra app que dibuja líneas sobre un mapa. Era incómodo a propósito.

## Lo vacío parece roto

Una página en blanco tiene un problema que una llena no tiene. Si algo sale mal, se ve exactamente igual que si todavía no hubiera pasado nada.

Eso ya me había preocupado por quienes llegan por primera vez. Una hoja vacía en el primer inicio podía pasar por un cierre inesperado, así que el 20 de agosto hice que la gente pusiera un sello, justo donde estaba parada, antes de que el mapa se abriera.

Después descubrí que también les pasaba a quienes caminaban. Podías salir todos los días, con la app registrando como debía, y volver a encontrarte con papel blanco.

El GPS a veces lanza un punto muy lejos hacia un lado, así que antes de dibujar, la app quitaba cualquier punto que quedara demasiado lejos de sus vecinos. Comparaba cada punto nuevo con el último que había conservado. Eso funciona hasta que hay un salto real, como un viaje en metro. El primer punto después del viaje parece erróneo, así que se descarta. El siguiente se compara con el mismo sitio viejo, allá donde te subiste, así que también se descarta. Y lo mismo todos los puntos que vienen después.

![Puntos conservados antes y después del arreglo]({img}/lost-day.png "La comprobación antigua y la nueva, ejecutadas de nuevo para este artículo. Cien puntos ayer, cien hoy, y un hueco de 3 km entre ellos.")

De cien puntos del paseo de hoy, sobrevivió uno. Hacen falta al menos dos para dibujar algo.

El 23 de agosto lo arreglé partiendo el registro allí donde se interrumpe, para que un salto nunca se confunda con un punto extraviado. Los puntos guardados jamás se habían tocado, solo el dibujo. Los paseos que le faltaban a cada persona simplemente aparecerían la próxima vez que abriera la app.

Ese día también imprimí ríos y colinas, muy tenues, sobre el papel. Un río no se puede rellenar caminando, y sin uno cuesta saber hacia dónde va la página. El antiguo mapa coreano que tenía en mente, el Daedongyeojido, también trazaba primero sus aguas y sus montañas.

## ¿Cuándo caminé por aquí?

Los puntos ya podían decir “a menudo”. No podían decir “cuándo”. Aparte del paseo de hoy, que era rojo, todo era la misma tinta negra. Una calle que dejaste atrás hace tres años y un callejón de ayer se veían iguales.

Así que más tarde, ese mismo 23 de agosto, le di a cada día su propio color. Todo lo que caminaras un domingo podía ser verde, y el lunes podía ser morado. Si no volvías, el color se iba escurriendo poco a poco hasta que el punto quedaba gris. Nunca se borraba nada. Quería que un lugar que habías dejado de visitar siguiera en el mapa, desteñido, como una fotografía vieja.

Después tuve que decidir cuánto tarda en desteñirse. Elegí dos años y anoté por qué. Con un año, las calles por las que caminabas por estas fechas el año pasado ya se habrían vuelto grises. Con cinco, casi todo seguiría brillante, y el color dejaría de significar algo. Dos años es además, calculé, más o menos cada cuánto se muda una vida entera, con una casa nueva o un trabajo nuevo. El desteñido separaría la vida de antes de la nueva.

Era un argumento prolijo. Duró tres días.

## El punto más tenue era hoy

Lo primero que falló fue hoy.

Vuelves de un callejón por el que nunca habías caminado, abres el mapa para verlo, y cuesta encontrarlo. Hice las cuentas. La intensidad de un punto dependía en parte de cuántas veces habías estado ahí. Una calle que habías caminado diez veces, pero no en medio año, se dibujaba al 91% de intensidad. El callejón de esta mañana recibía un 65%. Lo más nuevo del mapa era lo más pálido, y los puntos más viejos podían pintarse encima.

El 24 de agosto puse los paseos recientes arriba de todo, a plena intensidad, y los hice más grandes. Fue demasiado. Los puntos se juntaban unos con otros y las calles nuevas se convertían en franjas gruesas. Unos minutos después de la medianoche devolví el tamaño a como estaba.

![Un callejón nuevo que cruza una calle vieja, con cuatro versiones de las reglas]({img}/buried.png "Dibujado con los valores de la propia app para tamaño, intensidad y color. En la primera imagen los puntos viejos caen encima por casualidad, algo que la app todavía no impedía.")

Para entonces hoy era visible. Solo que no parecía hoy, porque era un color más entre muchos.

Ese era el verdadero defecto, y estaba ahí desde que repartí los colores. Nadie recuerda que ayer fue morado. El mapa era bonito y no te decía nada. Había solo doce colores de donde sacar, así que algunos días hoy y ayer salían casi iguales.

## Hazle al punto una sola pregunta

El 26 de agosto tiré los colores. Ahora un punto responde primero una pregunta: ¿fue hoy? Si es así, es rojo, el mismo rojo todos los días. Si no, es índigo.

![Los mismos paseos con las reglas del 19, del 23 y del 26 de agosto]({img}/colours.png "Los mismos paseos, el mismo último día. La ruta de hoy va del centro hacia la derecha y luego baja.")

También recorté el desteñido, de dos años a tres meses. El motivo es casi palabra por palabra el que había usado contra los cinco años. Con dos años, casi todo en el mapa conservaba su color, así que el desteñido no decía nada. Una calle por la que no has caminado en toda una estación ya salió de tu vida, y dejar que se ponga gris es lo que hace resaltar las calles que sí usas.

Yo me había estado imaginando a alguien que mira hacia atrás a lo largo de años. La persona que tiene el teléfono en la mano acaba de volver de un paseo.

Gris todavía no es desaparecido. El punto más viejo conserva el 45% de su intensidad por mucho tiempo que pases lejos. Si bajara más, parecería que nunca viviste ahí.

## Dónde está el papel ahora

Las reglas del 26 de agosto son las que la app sigue usando. Rojo para hoy, índigo para lo anterior, gris después de noventa días, y las calles más oscuras son las que más caminas. Un calendario que se añadió esa misma semana dibuja el paseo de cada día como una pequeña forma, y los días que no caminaste quedan vacíos.

![El mapa y el calendario en la app]({img}/app.png "Capturas del App Store del otoño, llenas de paseos de muestra. Algunos botones se movieron desde entonces.")

Cedí en una cosa. El botón que muestra el mapa real ya no es de mantener presionado. Desde octubre lo tocas una vez para mirar y otra vez para volver. El papel sigue siendo lo que encuentras al abrir la app.

También estoy probando una pregunta distinta. En los ajustes hay un interruptor para un diseño nuevo en el que el verde significa una calle por la que caminaste hoy por primera vez, y el azul significa que ya habías estado ahí. Eso se acerca más a lo que yo contaba allá por el 13 de agosto. Está apagado a menos que lo enciendas, y todavía no me decido.

El mapa y el diario de [Buktu Buktu son gratis]({app}). El primer paseo parecerá muy poca cosa, un hilo rojo y corto sobre una gran hoja de papel. Mañana ya será índigo.
