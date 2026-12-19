---
title: Comprobé 45 países con el boletín oficial
description: Creía que los festivos eran reglas que se calculan. Un error de un día en Singapur me llevó a repasar todos los países de mi app, y casi todos los fallos eran anuncios que no había leído.
---
En Singapur, el Deepavali de 2027 cae en jueves 28 de octubre. Hasta el 8 de noviembre, mi app lo tenía en viernes.

Un día no parece mucho. Pero la app existe para encontrar el día libre que une un festivo con un fin de semana, y aquí ese error de un día borra la respuesta. Con el festivo en viernes no hay nada que sugerir, porque el puente ya está hecho. Con el festivo en jueves, el viernes es justo el día que la app está ahí para señalar.

![La última semana de octubre de 2027 con el festivo en viernes, y luego en jueves con el viernes como día libre]({img}/week.gif "La misma semana, como la tenía mi app y como se anunció.")

Hago [Goldweek]({app}), una app para iPhone que lleva la cuenta de tus días libres y muestra dónde uno de ellos alarga más un festivo. Solo puede acertar tanto como acierte su lista de festivos, y durante casi todo este año tuve una idea equivocada de dónde sale una lista así.

## Los festivos parecían aritmética

Muchos festivos se pueden calcular de verdad. Navidad es el 25 de diciembre. La Pascua tiene una fórmula, y el Viernes Santo es dos días antes. El Año Nuevo lunar sigue el calendario chino, que el teléfono ya conoce. Si un festivo cae en domingo, muchos países pasan el día libre al lunes, y esa también es una regla que se puede escribir.

Así que lo construí de ese modo. Cada país era un conjunto de reglas, y cuando una fecha estaba mal, yo buscaba qué regla había escrito mal.

Durante un tiempo el método funcionó. El 29 de septiembre corregí una tanda en cuatro países. Corea había cambiado su ley en 2023 para que una Navidad en sábado diera un día libre de compensación. Dos festivos coreanos pueden caer en la misma fecha, y entonces también hay un sustituto. En Japón, el festivo sustituto se sigue moviendo hasta dar con un día que no sea ya festivo. Todas eran reglas que yo había escrito demasiado simples, y cada arreglo era una regla mejor.

En el mismo commit había algo que no encajaba, y no le di mucha importancia. Los días libres de China los publica cada año el Consejo de Estado, y no hay fórmula que los dé. Copié los avisos de 2024 a 2026 e hice que el calendario dijera, para cualquier año posterior, que las fechas aún no estaban confirmadas.

Cinco días después, China me enseñó por qué. Para formar sus vacaciones largas, el Gobierno declara laborables ciertos sábados y domingos. Mi app los trataba como fines de semana normales, en las sugerencias y en la cuenta de días, cuando la gente tenía que estar en su puesto.

En aquel momento China era el único país que la app trataba así, y ahí lo dejé.

## Un mensaje de Singapur

En noviembre alguien escribió sobre las fechas de Singapur para 2027.

Singapur es otro país que publica una lista. El Ministerio de Trabajo había sacado las fechas de 2027 el 18 de junio. Mi tabla acababa en 2026, así que para 2027 la app recurría al cálculo, y en los festivos que siguen los calendarios islámico e hindú un cálculo es una estimación.

![Tres festivos de Singapur en 2027, con la fecha calculada junto a la anunciada]({img}/singapore.png "Los tres se desvían un día.")

Hari Raya Puasa estaba un día antes y Deepavali un día después. Hari Raya Haji también estaba un día antes. Ese fue el que menos daño hizo, porque la fecha calculada era domingo y la app da libre el lunes a cambio de un domingo.

Las fechas llevaban casi cinco meses publicadas. No había escrito mal ninguna regla. Simplemente no había ido a leer la lista.

Eso cambia la pregunta. Si la lista de Singapur había salido y se me había pasado, ¿qué más estaba ya anunciado y yo seguía adivinando?

## Todos los países, esa misma noche

![Cinco commits desde las 23:47 de la noche del 8 de noviembre hasta las 23:05 de la noche siguiente]({img}/audit.png "Las horas son las de los commits.")

El arreglo de Singapur entró a las 23:47. Catorce minutos después llegó el commit de todo lo demás. Había comparado 2026 y 2027, para los 45 países, con dos conjuntos abiertos de datos de festivos, y donde no coincidían con mi app fui al anuncio del propio Gobierno para ver quién tenía razón.

Los resultados no tienen mucho en común, salvo su origen. China había publicado 2027, incluidos los fines de semana laborables. Corea había hecho festivo el Día del Trabajo a partir de 2026, con un sustituto si cae en fin de semana. Taiwán da libre el 31 de diciembre cuando el 1 de enero siguiente es sábado. Chile y Colombia tenían cada uno una ley que añade o mueve un día libre junto a un fin de semana. Sudáfrica había declarado festivo el 4 de noviembre por las elecciones locales.

Nada de eso se puede calcular. Cada caso era una decisión que alguien tomó, y estaba escrita en un aviso o en una ley que yo podría haber encontrado.

El que más recuerdo iba en la dirección contraria. En Irlanda, cuando un festivo cae en fin de semana, mi app pasaba el día libre al siguiente día laborable, como hacen muchos países. La ley irlandesa no lo hace. Dice que se te debe algo por ese día, como un día libre pagado o un pago extra, y deja la elección a tu empresa. Yo había aplicado una regla muy ordenada a un país que no la tiene, y la app le estaba regalando a la gente un lunes libre que su empresa no tenía ninguna obligación de darle.

## Once de diecinueve

La noche siguiente hice lo mismo con las regiones, 68 en total, y donde dolió fue en España.

Las comunidades autónomas de España eligen cada una algunos de sus festivos, y la lista completa se publica en el boletín oficial del Estado cada octubre. Yo lo sabía. Cuando añadí España en septiembre, mi commit decía que la tabla de 2026 era la del boletín.

![Los diecinueve territorios de España, con los días añadidos y quitados en mi tabla de 2026 para cada uno]({img}/spain.png "Los días verdes eran festivos que no tenía. Los naranjas, festivos que me había inventado.")

Once de los diecinueve territorios no coincidían. Faltaban quince días y había dos en mi tabla que no debían estar. A Madrid le faltaban el 2 de noviembre y el 7 de diciembre, y en 2026 los dos son lunes. Son dos fines de semana de tres días en la capital que la app no conocía. Valencia tenía el Jueves Santo, que ese año no es festivo allí, y no tenía el 19 de marzo, que sí lo es.

No puedo decirte de dónde salió mi primera tabla. El commit dice que del boletín, y la tabla dice que no. Lo que sí puedo decir es que la segunda vez trabajé con el texto del boletín abierto al lado del código, y que la tabla de 2027 entró ese mismo día.

Australia, Escocia y dos estados de Estados Unidos también tenían huecos, aunque más pequeños. Escocia tenía un festivo por el Mundial en junio de 2026.

## Una prueba que lee el calendario

Corregir las tablas fue trabajo de un día. Lo que quería era no volver a ir nunca cinco meses por detrás de una lista sin saberlo.

Por eso ahora hay una prueba que sabe cuándo salen las listas.

![Cinco países con su temporada de anuncios y el mes a partir del cual una tabla ausente hace fallar la prueba]({img}/seasons.png "La línea naranja es el primer mes en que la prueba se queja.")

Cubre los cinco lugares en los que la app depende de un anuncio anual. Para cada uno apunté cuándo termina la temporada de anuncios. Desde ese mes, si la tabla del año siguiente sigue vacía, la prueba falla y dice qué país y qué año.

Normalmente una prueba no debe mirar la fecha de hoy, porque entonces pasa un día y falla al siguiente sin que nadie haya tocado el código. Esta lo hace a propósito. Lo que vigila es justamente que el tiempo pase mientras yo no hago nada.

## Los días que nadie puede anunciar con tiempo

Algunos festivos no tienen temporada. El día de las elecciones locales de Corea en 2026 fue algo excepcional, y un commit mío de mayo lo corrige del 4 de junio al 3 de junio. Un Gobierno puede declarar un día libre con unas semanas de antelación.

Una versión nueva de una app tarda días en llegar a la gente. Así que desde el 2 de noviembre se le puede mandar una corrección a la app sin versión nueva. Puedo añadir un día, quitarlo o cambiarle el nombre en un país o una región. Los teléfonos la recogen al abrir la app, la comprueban como mucho cada doce horas y, si están sin conexión, conservan lo último que recibieron.

Y no tienes por qué esperarme. Desde mayo puedes añadir tus propios festivos y ocultar cualquiera de los míos.

## Qué es la lista ahora

Sigo calculando lo que se puede calcular. La Pascua hace mucho que no necesita anuncio. Pero donde un Gobierno publica las fechas, la app lleva la tabla publicada, y el código que hay al lado dice de qué aviso salió. Para un año que aún no se ha anunciado, el calendario te lo dice.

La revisión encontró errores en las dos direcciones. Unos eran días que no tenía y otros, días que me había inventado. Los inventados son peores, creo, porque alguien podría hacer planes en torno a un lunes libre que no es suyo.

[Goldweek se descarga gratis]({app}), y llevar la cuenta de tus días libres no cuesta nada. Singapur suele publicar en junio la lista del año siguiente. Si para agosto del año que viene no he copiado 2028, una prueba que lleva el nombre de Singapur se pondrá en rojo.
