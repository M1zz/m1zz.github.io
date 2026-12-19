---
title: La Navidad es solo otro cumpleaños
description: Hice una página que contaba las Navidades, los cumpleaños y los Años Nuevos que te quedan. Tres días después quité la Navidad, porque siempre daba el mismo número que tu cumpleaños.
---
Digamos que naciste en junio de 1990 y vives hasta los 83. Desde hoy te quedan 47 Navidades. También te quedan 47 días de Año Nuevo y 47 primeros días de primavera. Te quedan 46 cumpleaños, uno menos solo por el lugar donde cae el último.

Durante tres días de noviembre mi app te mostraba esos cuatro números, uno debajo del otro, como si fueran cuatro cosas distintas en las que pensar.

[Burning Parchment]({app}) muestra tu tiempo como una hoja de pergamino que arde. Hay páginas para el día, la semana, el mes y el año, cada una con su propia hoja. Este texto trata de una página más, la que no dejaba de cambiar para qué servía.

![La historia de la página, del 14 de octubre al 8 de noviembre]({img}/rebuilds.png "Todos los commits que cambiaron lo que era la página. En naranja, los que tienen que ver con la Navidad.")

## Una página para el tiempo que queda

Empezó el 14 de octubre como algo más estrecho. Le decías a la app qué horas de tu semana eran de verdad tuyas, por ejemplo las noches entre semana y el sábado, y un pergamino ardía solo mientras pasaban esas horas. El resto del tiempo se quedaba quieto y esperaba, sin llama.

El 5 de noviembre, a las 2:18 de la tarde, la amplié. La página pasó a ser “tiempo restante”. Tu tiempo libre era ahora una de las cosas que podía contar, y al lado había otras, calculadas a partir de tu cumpleaños y de cuánto esperas vivir: Navidades, cumpleaños, días de Año Nuevo, el primer día de primavera, fines de semana y lunas llenas. Cada una mostraba cuántas se habían vuelto ya ceniza, cuándo era la próxima y las restantes como una cuadrícula de pequeñas brasas.

Tres horas después cambié el pergamino de esa página por una cuadrícula de puntos que puedes contar tú, y añadí una manera de hacer tus propias cuentas. Podías decir, por ejemplo, que ves a tus padres casi todos los días hasta los veinte y unos cuantos días al año después de eso, y la página lo dibujaba.

Justo antes de medianoche entraron las notas de la siguiente versión. La primera línea en inglés era “Count the Christmases and birthdays left” (cuenta las Navidades y los cumpleaños que quedan). El 6 de noviembre se hizo una compilación con esas notas.

## El mismo número, cuatro veces

Así se veía esa lista para la persona del primer párrafo. Copié el código de la app que hace las cuentas en un pequeño script y lo ejecuté desde hoy.

![Cuántas veces queda cada cosa, según la cuenta de la página del 5 de noviembre]({img}/same.png "La cuenta de la propia app, con una esperanza de vida de 83 años (la predeterminada), desde el 19 de diciembre de 2026.")

La Navidad, el día de Año Nuevo, la primavera y tu cumpleaños llegan todos una vez al año. Por mucho que los adornes, la página decía una sola cosa cuatro veces: te quedan unos cuarenta y siete años. Los fines de semana y las lunas llenas daban números distintos porque son lapsos de distinta duración. Los otros cuatro eran el mismo número con cuatro nombres.

El 8 de noviembre, a las 7:58 de la tarde, quité la Navidad, el Año Nuevo y la primavera. El commit lo dice en una línea: son “una vez al año”, igual que un cumpleaños, así que se van.

Lo que los reemplazó fue otra manera de elegir. En lugar de escoger días que significan algo, la página escoge pulsos de distinta duración. Un día. Una semana. Un mes. Una estación. Un año. Cuatro años. Una vez en la vida.

![Los siete pulsos y lo separados que están entre sí]({img}/beats.png "La distancia entre uno y el siguiente, en escala logarítmica. El cumpleaños es el único que queda de la antigua lista de cuatro.")

Así, la lista pasó a ser mañanas, fines de semana, lunas llenas, cambios de estación, cumpleaños, 29 de febrero y el cometa Halley. Cada uno está ahí porque nada más en la lista se repite a su ritmo. El cumpleaños se quedó como el pulso anual, porque es el único de los cuatro que es tuyo.

El cometa Halley pasó por última vez en febrero de 1986, antes de que naciera la persona del primer párrafo. Le queda uno. La nota de la app dice que el próximo será en el verano de 2061.

## Un pergamino para cada pulso

Siete minutos después, cada pulso tuvo su propio pergamino pequeño. Es la misma idea que las páginas principales de la app, a otra velocidad. Una hoja empieza nueva la última vez que ocurrió la cosa y está completamente quemada la próxima vez. La hoja de la mañana se consume en un día. La del fin de semana tarda una semana, la de la luna llena un mes. La del Halley tarda setenta y seis años.

![Siete pergaminos que arden a su propia velocidad]({img}/burn.gif "Un dibujo, con el cálculo de la propia app sobre dónde está cada pulso. Pasan diez días en cuatro segundos. La mayoría apenas se mueve.")

Una lista de números te dice cuántos. Siete hojas que arden a distinta velocidad muestran el mismo tiempo cortado en largos distintos. En un fotograma del dibujo, la mañana va por la mitad, y también la distancia entre un cometa y el siguiente.

El mismo commit movió la página. Hasta entonces estaba entre las páginas del día, la semana, el mes y el año. Ahora está al final del todo, después del año, y puedes desactivarla en los ajustes.

El pergamino del tiempo libre de octubre no se fue a ninguna parte. Sigue siendo lo primero en la fila de opciones de la parte superior de la página, junto a la lista de todo lo que has contado, tus propias cuentas, los siete pulsos y un botón para empezar una cuenta nueva. Es la única hoja de la página que no arde con un reloj fijo. Arde cuando pasan tus horas y espera cuando no.

A las 10:03 de la noche los pulsos tuvieron sus detalles. Cada uno dice ahora exactamente a qué distancia está el siguiente y qué tan regular es. Las lunas llenas llegan de media cada 29,5 días, entre 29,3 y 29,8. El cometa Halley llega más o menos cada 76 años, entre 74 y 79. El 29 de febrero llega cada cuatro años, salvo que se salta una vez por siglo y vuelve una vez cada cuatrocientos años. Debajo de cada pergaminito hay una cuenta atrás hasta el próximo, en dos unidades, como “15 días 19 horas”. El mismo día dice que es hoy.

La luna llena es el único pulso que la app no puede leer en un calendario. Lo calcula a partir de una luna llena conocida, la del 21 de enero de 2000, y de la duración media de un mes lunar, 29,530588853 días. Cada hoja posterior dura esos días. El cometa Halley es lo contrario. No hay fórmula ninguna, solo una lista corta de fechas en las que pasa más cerca del sol: 1910, 1986, 2061 y 2134.

## Contar en el otro sentido

Hay un cambio más de ese día.

Las cuentas que haces tú se habían ido volviendo más personales a lo largo del día. A las 11:06 de la mañana recibieron plantillas para las personas y las cosas que querrías contar: padres, hijos, amigos, viajes, mascotas. Cada plantilla hace dos o tres preguntas y dibuja una curva de cuánto de ese tiempo tienes cada año. A las 3:19 de la tarde las plantillas de personas se volvieron una sola, donde escribes un nombre y eliges quién es para ti. En el caso de una persona, la página dejó de decir qué parte de su tiempo juntos se había ido y empezó a decir en cuántos cumpleaños suyos más estarás.

A las 6:40 de la tarde añadí la otra dirección. Todas esas cuentas solo iban hacia abajo. Ahora, junto al número que se encoge, hay una línea que crece: los días juntos. Puedes marcar hoy con la fecha y, si quieres, una línea de texto. Cada día cuenta una vez. El título del commit lo dice así: “junto a lo que se encoge, algo que se acumula”.

## Las notas ya habían dicho Navidad

A las 10:21 de esa noche reescribí las notas de la versión 1.2.3 en los 24 idiomas. El commit dice, sin adornos, “la Navidad ya no está”. La lista en inglés empieza ahora por ver cuántas lunas llenas te quedan, y sigue con guardar los días que compartes con la gente que quieres.

La compilación hecha once minutos después, la número 15 de la versión 1.2.3, no tiene ninguna Navidad. En su lugar tiene mañanas y un cometa.

Si quieres ver tus propios siete, [Burning Parchment]({app}) pone la página después del año. Tu cometa es, seguramente, el que tiene una sola brasa encendida.
