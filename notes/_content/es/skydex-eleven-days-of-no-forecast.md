---
title: El cierre que necesitaba un pronóstico para ocurrir
description: El pronóstico del tiempo de mi app falló en cada arranque durante once días, y el código se encogió de hombros cada vez. Inventar un pronóstico destapó dos errores en una tarde.
---
"Nada que decir y nada que mostrar. El tablero ya está dibujando algo razonable".

Es un comentario que escribí en agosto, dentro del fragmento de código que se ejecuta cuando no llega el pronóstico del tiempo. Es una frase perfectamente tranquila. También es la razón por la que, durante once días, mi app no consiguió un pronóstico en ningún arranque y yo no me enteré.

Hago [SkyDex]({app}), una app para coleccionar los colores del cielo. En sus primeras semanas también le preguntaba al servicio meteorológico de Apple por el día de hoy, para poder decir una frase útil encima del obturador: viene lluvia, cuándo se despejará, qué hora será la más clara. Sobre el final de esa función escribí en un artículo anterior. Esta es la parte que dejé fuera, la de lo que un fallo que no ves le hace a todo lo que se construye encima.

## Una forma educada de fallar

El pronóstico era un extra agradable. Si no llegaba, el tablero funcionaba igual, porque sus colores nunca dependieron del tiempo. Así que escribí el camino del fallo para que fuera educado. Había dos peticiones, una para el pronóstico y otra para la línea de atribución de Apple. Si cualquiera fallaba, la app capturaba el error, no decía nada y seguía adelante.

Desde fuera, un teléfono que no podía llegar al servicio meteorológico se veía exactamente igual que un teléfono sin conexión. Y estar sin conexión es normal. Nadie reporta eso como un error.

La primera señal de que algo iba mal vino de App Review, y no era sobre el fallo en absoluto.

## Arreglar la parte que podían ver

La app fue rechazada por no mostrar con claridad la atribución meteorológica de Apple. Tenían razón. La atribución era una línea de texto simple al final de una hoja a la que solo llegabas tocando una bolita vacía. Ni siquiera era la marca de Apple, que el servicio meteorológico te entrega como imagen. Yo solo usaba el enlace a la página legal.

La tarde del 21 de agosto la rehíce. Ahora la atribución se pide primero, como la propia marca de Apple, y si no llega, el pronóstico ni se solicita. Esa regla vive en un solo lugar, así que ninguna pantalla puede mostrar datos de Apple sin el nombre de Apple al lado. La marca aparece solo donde aparece un pronóstico: junto a la frase sobre el obturador y en la hoja de la bolita vacía.

Luego quise ver dónde quedaba la marca en realidad, y no pude. No había ningún pronóstico al lado del cual ponerla. Cuando fui a investigar, el panel de desarrollador mostraba que la app había hecho cero peticiones meteorológicas con éxito. En toda su vida.

## Tomar prestado un cielo que no existía

Así que inventé uno. Solo en las compilaciones de depuración, si la petición real volvía vacía, la app metía uno de relleno: 40% de nubes, todo el día. Un pronóstico real siempre le ganaría. Junto a la marca, un texto rojo decía qué mitad era inventada. La primera línea del commit es una advertencia para mí mismo en negrita: esto hay que revertirlo antes de que la app vaya a la tienda. Aunque fuera inalcanzable desde una compilación para la tienda, no quería dejar por ahí código que algún día pudiera poner el nombre de Apple en un tiempo que Apple nunca pronosticó.

En el mismo commit añadí una línea de registro en los dos lugares donde se tragaban los fallos. La nota del commit lo dice claramente: sin esas líneas, lo de cero peticiones fue un descubrimiento tardío en vez de algo que habría sabido desde el principio.

![La tarde del 21 de agosto, por hora de commit]({img}/evening.png "Dos de los arreglos eran sobre la atribución. Dos eran errores con los que tropezó el pronóstico falso. Una línea era la verdadera razón.")

Con un pronóstico en pantalla, aunque fuera falso, la app empezó a tomar caminos que nunca había tomado. Esa tarde se rompieron dos de ellos.

## Las once de la noche

La frase sobre el obturador miraba las horas que quedaban del día. El código de "las horas que quedan" contaba desde la hora siguiente hasta 23, usando el rango cerrado de Swift, el de los tres puntos.

A las 11 de la noche, la hora siguiente es 24. Un rango de 24 hasta 23 va hacia atrás. En Swift eso no es una lista vacía, es un cierre inesperado. Había un filtro al final de esa línea para descartar todo lo que pasara de 23, y no podía ayudar, porque la app se cierra antes de que exista la lista que el filtro tendría que mirar.

![Las horas que quedan, calculadas con la línea antigua y con la nueva]({img}/hours.png "Ejecuté las dos versiones de verdad. La antigua va bien hasta la última hora del día.")

El arreglo son dos caracteres: contar hasta 24, sin incluirlo. De 24 hasta justo antes de 24 es un rango vacío perfectamente válido, y la línea siguiente ya sabía qué hacer con eso. Si quedan menos de dos horas, no hay nada que valga la pena decir.

Este cierre le habría tocado a cualquiera, a las 11 de la noche, cualquier día en que el pronóstico funcionara. Nunca había ocurrido solo porque el pronóstico nunca había funcionado. Si Apple hubiera empezado a responder una tarde cualquiera, eso habría sido lo primero en romperse.

## Preguntar dos veces

El segundo error estaba en el registro que acababa de activar. Cada arranque pedía el pronóstico dos veces en el mismo segundo, para dos lugares distintos.

Cuando se abría el tablero, preguntaba de inmediato, usando la ubicación que tuviera. En un primer arranque es una provisional, que resulta ser Seúl. Un momento después el teléfono averiguaba dónde estaba de verdad, la ubicación cambiaba y eso disparaba una segunda petición. Cada petición sale de un cupo limitado, y la primera era para la ciudad equivocada, salvo que estuvieras en Seúl por casualidad.

![Un arranque antes del arreglo y después]({img}/requests.png "Ahora la app espera. O llega la ubicación o la persona dice que no, y cualquiera de las dos es una respuesta definitiva.")

El arreglo fue dejar que la ubicación dijera que todavía estaba esperando. Mientras pudiera llegar una respuesta real y no hubiera un lugar guardado que usar en su sitio, el tablero no preguntaba. Los dos finales cuentan. Que llegue una ubicación es una respuesta, y una negativa es igual de definitiva, y en ese momento la provisional deja de ser temporal.

Esa misma tarde también agrandé la marca. Estaba dibujada a 14 puntos, pero la marca de Apple lleva un margen dentro de la imagen, así que las letras salían a unos 8 o 9 puntos, y con una opacidad del 65%. Pasó a 18 puntos, ahora crece cuando agrandas el texto del teléfono, y la opacidad subió al 80%. Me di cuenta de que un tamaño fijo encoge solo para quienes lo necesitan grande, porque todo alrededor crece y la atribución se queda igual.

## La verdadera razón

A las 10:49 de esa noche el propio registro del teléfono dijo por fin por qué nunca había llegado nada. Fallaba la petición de un token de seguridad al servicio meteorológico de Apple. La petición de la atribución funcionaba bien, así que la red y el framework estaban vivos. Solo se rechazaba el token.

Comprobé lo que pude comprobar. El permiso para el servicio meteorológico estaba en la app firmada y en el perfil de aprovisionamiento, y ese perfil se había emitido siete minutos antes del fallo. Todo lo local estaba en orden. Lo que quedaba vivía en mi cuenta de desarrollador, y eso no lo arregla el código. Mis notas enumeran los sospechosos en orden y qué probar con cada uno.

![Lo que hacía cada arranque, paso a paso]({img}/chain.gif "La regla era correcta. También significaba que quien revisaba nunca podría ver aquello por lo que preguntaba.")

Aquí es donde se juntaron las dos mitades de la tarde. La regla que había escrito a las 8:23, sin atribución no hay pronóstico, también iba en el otro sentido: sin pronóstico, no hay atribución. El teléfono de quien revisara toparía con el mismo fallo del token, no mostraría pronóstico y, por lo tanto, no mostraría la marca. Por bien que la colocara y la dimensionara, nadie la vería jamás.

## Quitarlo

Entonces la app fue rechazada otra vez, por la misma norma. Esta vez el mensaje no era "falta la atribución". Era "tu app parece usar el servicio meteorológico y no podemos confirmarlo, envía una grabación o dinos que no lo usa".

No podía enviar una grabación de algo que nunca había aparecido. El 23 de agosto quité el pronóstico: cinco archivos, el permiso y las conexiones que existían solo para servirlo. Comprobé que la app compilada ya no enlazaba el framework meteorológico en absoluto. La hoja de la bolita vacía, que antes describía el pronóstico de hoy, ahora dice simplemente que su color es el que tiene un cielo despejado a esa hora.

El pronóstico falso nunca se revirtió. Se fue con todo lo demás en el mismo borrado, y solo por eso me quedo tranquilo de que ya no está. La versión completa, con la atribución bien hecha, está en una rama, por si algún día se resuelve lo de la cuenta.

## Ahora

Hoy no hay tiempo meteorológico en SkyDex. El tablero está hecho de cuarenta y ocho colores fijos de cielo y nunca lo necesitó.

Lo que conservaría de esa semana es la nota del commit del pronóstico falso. Dejar que la app siguiera después de un fallo estaba bien. Seguir sin una palabra en ningún sitio es lo que convirtió cero peticiones con éxito en una sorpresa el día once.

[SkyDex está en el App Store]({app}), con el tablero gratis. Si quieres saber si vale la pena esperar el atardecer de mañana, tendrás que mirar hacia arriba.
