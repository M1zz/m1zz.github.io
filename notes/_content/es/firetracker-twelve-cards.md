---
title: El panel me mandó a Ajustes cinco veces
description: Mi app hace una sola pregunta, cuándo puedo dejar el trabajo. Durante tres meses la respuesta fue la duodécima tarjeta del panel, y el lugar para configurarla era la pestaña que nadie abre.
---
Abre mi app entre junio y septiembre y desliza hacia abajo. Pasas el cambio desde la semana pasada, los objetivos por periodo, el ahorro necesario, los ingresos pasivos, el dinero que esos ingresos necesitan, una previsión de fin de año, el dinero que puedes gastar, cuatro recuadros con cifras, una pregunta sobre pagar deudas, la composición de tus activos y un semáforo de tus finanzas. La tarjeta doce, al fondo del todo, es la que dice cuánto te falta para poder renunciar.

Esa es la pregunta que da nombre a la app.

Hago [Toesagak]({app}), una app para calcular cuándo puedes permitirte dejar de trabajar. El nombre es coreano, algo así como «parece que ya es hora de renunciar». Anotas lo que tienes y lo que debes, y te da una fecha. Esto trata de su primera pantalla: cómo se llenó, cómo la respuesta a su propia pregunta se hundió hasta el fondo y qué hizo falta para volver a subirla.

![Recorrer doce tarjetas hasta llegar al avance del objetivo, y después la versión de septiembre con él arriba]({img}/scroll.gif "Orden de las tarjetas según el código. Antes de septiembre había que deslizar hasta el final. Después, era lo primero que veías.")

## Una tarjeta por cada idea

El panel se llenó en la primera semana, una idea tras otra. El 4 de junio recibió un semáforo que calificaba tus ahorros, tus ingresos pasivos y tu deuda en verde, amarillo y rojo. El 7 de junio, un commit convirtió el cambio semanal en un gráfico, añadió objetivos por periodo con una línea hasta la jubilación y separó el avance del objetivo en una tarjeta propia. Esa tarjeta era la segunda desde arriba.

El 11 de junio, un commit sobre algo completamente distinto la movió al fondo. El mensaje habla de hacer más fácil añadir activos: un formulario corto, una colección de tipos de activo, detalles que puedes dividir por inversión. Cerca del final de los cambios, la tarjeta del avance se borra del segundo lugar y se añade de nuevo después del semáforo. El mensaje no lo menciona. Dos días después llegó otra tarjeta, el ahorro necesario, y el avance del objetivo pasó a ser el número doce.

Ahí se quedó tres meses.

![Las tarjetas del panel en orden, en cuatro momentos]({img}/order.png)

Mirando las columnas, no creo que ninguna tarjeta por sí sola fuera una mala idea. Cada una responde a una pregunta razonable sobre el dinero. El problema es que responden a doce preguntas distintas, y la de la app era una de ellas, en último lugar.

## Cinco maneras de decir «ve a Ajustes»

La otra mitad del problema era dónde se fijaba el objetivo.

Para saber cuándo puedes renunciar, la app necesita saber a qué apuntas: cuánto gastarás al mes cuando pares, cuánto ahorras ahora, cuántos ingresos dan tus activos. Todo eso vivía en Ajustes, junto a cosas como el bloqueo de la app y las opciones de visualización.

El commit de septiembre que lo arregló describe la situación sin rodeos. Tu objetivo no es una preferencia, dice. Es el dato central de la app, y estaba en la pestaña que menos visitas, así que el panel tenía que decirte cinco veces que fueras a rellenarlo en Ajustes.

Volví atrás y conté, y es verdad. En el código justo anterior a ese commit, cinco lugares del panel te mandan a Ajustes. Una tarjeta de consejo dice que introduzcas ahí tu edad para ver los objetivos por periodo. Bajo los ingresos pasivos, una línea dice que pongas en Ajustes tus dividendos anuales aproximados. Otra dice que ahí puedes cambiar tu gasto objetivo. La tarjeta de estrategia dice que no puede calcular un rendimiento hasta que introduzcas los dividendos en Ajustes. La previsión de fin de año dice que pongas en Ajustes tu sueldo neto y tus gastos. La primera pantalla vacía, antes de que hayas añadido nada, completa las seis.

Cada una de esas frases es la app explicándole un problema de diseño a la persona que la usa.

## Ordenar por lo que intentas hacer

El 11 de septiembre rehíce las pestañas. El commit tiene un encabezado que resume la idea: no por tipo de pantalla, sino por lo que intentas hacer.

La respuesta a «cuándo puedo renunciar» estaba repartida en tres lugares. El objetivo se introducía en Ajustes. Los objetivos por periodo y el ahorro necesario estaban en el panel. El gráfico de evolución tenía su propia pestaña, y editar registros pasados era un botón en la barra de la pestaña de activos. Todo eso pasó a una sola pestaña, llamada Journey (recorrido): fija tu objetivo, mira el camino hasta él, mira por dónde has pasado, corrige un registro.

El panel pasó de doce tarjetas a ocho. El avance del objetivo subió arriba del todo. La tarjeta de composición de activos desapareció, porque la pestaña de activos muestra el mismo gráfico con las mismas palabras. El comentario que dejé encima de la nueva primera tarjeta lo dice en una línea: la respuesta a la pregunta del nombre de la app va primero, cuando antes era la duodécima y había que deslizar hasta el final.

## Los letreros que dejé atrás

Luego cometí el mismo error de una forma nueva.

Los campos del objetivo salieron ese día de Ajustes. Las frases que apuntaban a ellos, no. Cuatro de las cinco se quedaron en el panel, y seguían diciéndote que fueras a Ajustes para tus dividendos, tu gasto objetivo y tu sueldo neto. La primera pantalla también lo decía todavía. Si les hacías caso, encontrabas el bloqueo de la app, las opciones de visualización y ni un solo campo para el objetivo.

![Las cinco frases, y lo que encontrabas al seguirlas]({img}/settings.png)

Aquello duró cinco semanas. El 16 de octubre, las notas de la versión 1.2.0 tienen una línea que dice que se corrigieron todas las indicaciones de «introdúcelo en Ajustes» y que el objetivo está en Journey, en My goals (mis objetivos). En el código, cuatro de las frases se borraron y una se reescribió para apuntar al lugar correcto.

Es algo pequeño, pero tiene la misma forma que el problema original. Las pantallas cambiaron, y las palabras que explicaban las pantallas, no. Mover los campos llevó un commit. Encontrar todos los lugares que hablaban de los campos llevó otras cinco semanas.

## Cuatro preguntas en lugar de un formulario

El commit del 16 de octubre hizo más que corregir letreros. Cambió lo primero que ves.

Hasta entonces, un panel nuevo y vacío te pedía que añadieras tus activos. Es el comienzo más lento posible: abres una app para saber cuándo puedes renunciar y te entrega un formulario para tu piso, tu pensión y tus acciones. El nuevo comienzo pregunta en su lugar cuatro cosas: cuánto gastarás al mes después de renunciar, tu edad, cuánto tienes ahora más o menos y cuánto ahorras al mes. Después te muestra un mes y un año. La cifra aproximada entra como un único activo, con un nombre que te dice que lo borres cuando hayas introducido las cosas como es debido.

Lo alto del panel pasó a ser una tarjeta llamada When can I quit? (¿cuándo puedo renunciar?), con el mes, los años que faltan y la edad que tendrás. Las tarjetas que la mayoría no necesita cada día, como el dinero necesario para tus ingresos objetivo, los cuatro recuadros con cifras y la pregunta de la deuda, pasaron a estar bajo un botón Show more (ver más). Y si todavía no has fijado un objetivo, la app ya no te muestra el suyo predeterminado como si fuera tuyo.

Plegar las cosas tampoco es una respuesta definitiva. El 15 de octubre llegó una tarjeta del ánimo del mercado con un medidor, dos índices bursátiles y un año de historial de volatilidad. Esa misma noche había quedado reducida al medidor y una línea. Al fusionarse las ramas terminó bajo Show more, y el 23 de noviembre la volví a sacar y la puse justo debajo de las reglas de venta, porque es la tarjeta de cuándo comprar.

## Treinta y seis cosas dichas dos veces

El 29 de noviembre, en tres commits a lo largo de 47 minutos, recorrí la app entera con una sola regla: en cualquier pantalla, di cada cosa una vez.

![Lo que se quitó el 29 de noviembre, por pantalla]({img}/removed.png "Contado a partir de los mensajes de los tres commits, un elemento por línea.")

El panel perdió cuatro recuadros del final que repetían cifras de las tarjetas de arriba. El semáforo dejó de enumerar las señales buenas, que eran los mismos números otra vez en verde, y ahora muestra solo el resumen y lo que necesita atención. La tarjeta del dinero disponible salió del panel, porque la pestaña de activos ya la tiene. Desaparecieron los subtítulos que repetían su título. En la pestaña de activos, tres líneas de cifras de flujo de dinero se fueron del resumen porque la tarjeta de justo debajo muestra los mismos números. Los recuadros de una calculadora dejaron de repetir el titular que tenían encima.

Nada de eso era un error. Cada línea era cierta. La regla era la de los títulos de los commits: en una pantalla, lo mismo se dice una vez.

El 3 de diciembre, las cuatro preguntas se convirtieron en lo primero que muestra una instalación nueva: una breve introducción, dos páginas de preguntas y luego tu fecha, con tus respuestas guardadas como tus primeros datos.

## La primera tarjeta ahora

![La tarjeta When can I quit en lo alto del panel]({img}/app.png "El panel de hoy, con los datos de muestra de la app.")

Hoy el panel se abre con la fecha, cuánto falta para ella y la edad que tendrás entonces, y justo debajo, la cantidad que falta y cuánto de tu objetivo has alcanzado. Toca My Goals y estás en el lugar donde vive el objetivo. Debajo vienen tus reglas de venta, el ánimo del mercado, lo que cambió esta semana, dos maneras de acercar la fecha y tus ingresos pasivos. El resto está bajo Show more, y nada de ello te dice que vayas a Ajustes.

Si instalas [Toesagak]({app}) hoy, recibirás cuatro preguntas antes de ver una sola tarjeta. La primera es cuánto gastarás al mes cuando hayas renunciado. El objetivo con el que se mide la fecha se calcula a partir de ese único número.
