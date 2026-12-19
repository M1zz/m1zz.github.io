---
title: Dos apps, una base de datos y todos los archivos compartidos copiados a mano
description: Durante cuatro meses, mi app de Mac y mi app de iPhone vivieron en repositorios separados y leyeron los mismos datos de iCloud. El código que los leía se mantenía igual a base de copiar archivos. Después los junté en uno.
---
Los dos repositorios empiezan igual. Su primer commit se llama "commit inicial tras dividir el proyecto", y los dos se hicieron el 23 de julio a las 00:49, con un segundo de diferencia. A partir de ahí, uno guardó la app de iPhone y el otro la de Mac.

Hago [Rainbow of Desire]({app}), una app para iPhone que dibuja qué tan llenas están tus semanas, con una lista de tareas al lado. Su versión para Mac lee y escribe los mismos registros en la misma base de datos de iCloud. Una tarea escrita en el Mac es una tarea en el teléfono. Eso solo funciona si las dos apps coinciden, letra por letra, en qué es una tarea.

Durante cuatro meses coincidieron a base de copias. Cuando un archivo compartido cambiaba en un repositorio, yo lo copiaba al otro. El 18 de noviembre metí el repositorio del Mac en el del iPhone, con todo su historial, y reduje las copias a una sola carpeta. Esto es lo que costó copiar hasta entonces, y lo que descubrió la fusión.

## Diecisiete minutos de diferencia

La primera advertencia escrita está en un commit del iPhone del 25 de agosto. Sus últimas líneas enumeran lo que queda por hacer, y una de ellas dice que cuatro archivos compartidos ya se han desviado del repositorio del Mac.

Tres días después, la desviación fue en los dos sentidos en una misma noche. A las 21:10 del 28 de agosto, la app de Mac alcanzó a la de iPhone. Cada paso de una tarea tenía una "condición de inicio", como "listo ahora" o "necesita una decisión", y el iPhone les había cambiado el nombre y la forma de juzgarlas. El commit del Mac copió los nombres y la lógica, y dice por qué: "las dos apps usan los mismos datos de CloudKit, y llamaban a lo mismo con nombres distintos y daban respuestas distintas a la misma pregunta".

A las 21:27, diecisiete minutos más tarde, el commit del iPhone quitó por completo las condiciones de inicio de la pantalla de detalle. La gente abría esa pantalla para dividir una tarea y ponerle fechas, y las etiquetas estorbaban.

A la mañana siguiente el Mac volvió a seguirlo y quitó su propio menú de condiciones. El commit deja constancia de lo que encontró: la fila del paso todavía tenía un menú sin nada dentro y sin nada en su etiqueta, una cáscara vacía donde había estado el menú.

![Dos repositorios, una noche]({img}/twins.gif "28 y 29 de agosto, con las horas de los commits de cada repositorio. Cada lado intentaba alcanzar una versión que el otro ya había dejado atrás.")

Ninguna de las dos apps estaba rota. Cada una era correcta respecto a una versión de la otra que ya no existía.

## El día que las copias costaron algo

El 30 de agosto, el Mac copió la forma más reciente del iPhone de juzgar los pasos y dejó la regla por escrito: la lógica y su almacenamiento son compartidos, así que se duplican con el mismo contenido, y si solo cambia un lado, las dos apps dicen cosas distintas sobre el mismo paso.

Dos días después, el 1 de septiembre, se vio el precio de esa regla. Estaba averiguando por qué las dos apps no podían pasarse ni una sola tarea, y por el camino descubrí que la copia de los modelos del iPhone iba 27 campos por detrás de la del Mac. El mismo almacén, los mismos registros, formas distintas. El iPhone guardaba tareas todo el tiempo, y cada vez que guardaba podía perder en silencio los campos que no conocía.

Ese commit termina con una advertencia y un plan: "Mientras los dos repositorios copien los modelos a mano, se volverán a desviar. Moverlos a un paquete compartido".

No lo hice, al menos durante otros dos meses y medio. Los campos nuevos se siguieron añadiendo dos veces. El 19 de septiembre, por ejemplo, el iPhone añadió un campo para el que todavía no tenía pantalla, porque el Mac había empezado a escribirlo y "el mismo campo tiene que existir en los dos lados con el mismo nombre y tipo".

## También dos apps en la tienda

La división no estaba solo en el código. En el App Store eran dos apps distintas, con dos identificadores de paquete distintos, así que tenían dos juegos separados de cosas que comprar.

El 17 de octubre anoté los seis planes, tres por app, con los mismos nombres y precios en ambas. Para que una compra en una app contara en la otra, cada una escribía una pequeña marca en la base de datos compartida de iCloud. Esa misma mañana activé En familia para los seis. El cambio entró en los dos repositorios como dos commits con el mismo mensaje, hechos en el mismo segundo.

El 11 de noviembre, la app de Mac pasó a la ficha de la tienda de la app de iPhone. Ahora usa los identificadores de producto del iPhone, así que una sola compra cubre las dos. Sigue leyendo las marcas que dejó la antigua app de Mac, de modo que quien compró allí conserva todo desbloqueado.

## Traer el historial

El 18 de noviembre a las 13:53, el repositorio del Mac entró en el del iPhone, bajo una carpeta `macOS/`, con su historial: 212 commits y 560 archivos. El mensaje del commit dice que el código todavía no se ha tocado.

A las 15:42, las dos apps se convirtieron en targets de un mismo proyecto de Xcode. Entre las 16:18 y las 21:29, ocho commits tomaron cada uno un grupo de archivos que existían por duplicado, conservaron uno y lo movieron a una carpeta `Shared/` que los dos targets compilan.

![Ocho commits el 18 de noviembre]({img}/shared.png "Líneas quitadas y añadidas por cada commit que convirtió dos copias en una. Contadas a partir de los commits.")

Entre todos quitaron 4759 líneas y añadieron 1121. Al final de la noche, `Shared/` tenía 23 archivos.

## Qué significaba "el mismo archivo"

Yo creía que la mayoría de esos archivos eran iguales. El primero de los ocho commits, dedicado a archivos que llevaban las dos apps, enumera cómo resultaron ser en realidad los ocho que tomó. Tres eran iguales. Dos se diferenciaban solo en los comentarios. Uno tenía un icono que solo tenía el Mac. Dos registraban sus mensajes de forma distinta.

Los archivos más grandes tenían diferencias de verdad, y los commits las enumeran:

![Diferencias encontradas al juntar las copias]({img}/differences.png "Cada fila viene de un commit del 18 de noviembre. El lado conservado es el que sigue ahora el archivo fusionado.")

El caso más claro era el comparador de palabras que adivina si un paso es un trabajo de cinco minutos. La versión del Mac comparaba las palabras inglesas enteras. La del iPhone buscaba dentro de las palabras, así que "some" podía aparecer en "handsome". La versión del Mac conocía palabras chinas y japonesas para el sueño al reconocer una rutina de dormir, y la del iPhone no. El Mac leía los pasos de un grupo "en cualquier orden" en un orden distinto al del iPhone, así que la misma tarea, del mismo registro, tenía un siguiente paso diferente según el dispositivo en que la miraras.

Ninguna de ellas vino con un cierre inesperado ni con un mensaje de error. Eran diferencias del tipo lento: dos personas, las dos yo, haciendo cambios razonables en dos copias.

## El cierre que no era culpa de la fusión

Esa misma noche, la app de iPhone se cerraba nada más abrirse.

A las 21:41 había actualizado un paquete de código compartido que uso en todas mis apps y había escrito las notas de la versión. La nueva versión de ese paquete tenía una comprobación que construía una tabla con los idiomas de la app, una entrada por idioma. Sacaba la lista del paquete de la app. El archivo de ajustes de la app de iPhone todavía nombraba dos idiomas a mano, coreano e inglés, y las 24 carpetas de idioma de la app los volvían a nombrar. El coreano aparecía dos veces en la lista, la tabla rechazó una clave duplicada y la app se detuvo.

![De dónde salió el segundo coreano]({img}/crash.png "Dos fuentes para la misma lista. Una se había escrito a mano y nunca se quitó.")

El arreglo de las 22:30 quitó cinco líneas del archivo de ajustes. Ahora son las carpetas de idioma las que dicen qué idiomas tiene la app. A las 23:05, el propio paquete dejó de cerrarse ante un idioma repetido.

Nada de ese cierre venía de los ocho commits de aquella tarde. Venía de una lista escrita a mano, que no hizo daño hasta que un código nuevo la leyó junto con las carpetas.

## Una sola carpeta

La advertencia del 1 de septiembre pedía un paquete compartido. Lo que terminé teniendo es más simple. No hay paquete ni versión que subir. Hay una carpeta que dos targets compilan, y un cambio en un archivo de ahí es un cambio para las dos apps en el mismo commit.

Desde entonces, el Mac y el iPhone salen de un mismo repositorio, con un mismo juego de notas de versión. A aquel tipo de commit que decía "alinear con iOS" ya no le queda nada que alinear.

[Rainbow of Desire está en el App Store]({app}), en iPhone y Mac. Una tarea que escribes en uno es el mismo registro en el otro, leído por el mismo código.
