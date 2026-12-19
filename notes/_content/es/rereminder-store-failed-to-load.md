---
title: Durante seis semanas no se guardó nada, y nada lo dijo
description: Una persona escribió que las plantillas no se guardaban en mi app de temporizador. La causa era un permiso que había añadido para otra función, 45 días antes.
---
Das una clase de cuarenta minutos todos los martes. Configuras el temporizador una vez, con una campana diez minutos antes del final y otra a los cinco, y tocas Save (guardar) para no tener que hacerlo nunca más. La app dice "Saved" (guardado). El martes siguiente la abres y el dial ha vuelto a su valor por defecto, sin nada en la lista.

Así era mi app entre el 19 de julio y el 2 de septiembre. No es que perdiera algunas cosas guardadas. Según mis propias notas del arreglo, no conservaba ninguna.

La app es [Rereminder]({app}), un temporizador que suena antes del final además de al final. Sus plantillas son configuraciones guardadas, y su historial es una lista de los temporizadores que has usado. Durante 45 días ninguna de las dos cosas llegó al disco, y la app no dio ninguna señal.

![Guardar una configuración antes y después del arreglo]({img}/saved.gif "Dibujado a partir de las notas del arreglo: la app decía Saved en los dos casos, y solo uno de ellos guardaba algo.")

## Un aviso

El 2 de septiembre le seguí la pista a un mensaje que decía que las plantillas no se guardaban.

El aviso señalaba el botón de guardar, y había algo mal cerca de él, de lo que hablaré más adelante. Pero el botón no era el problema principal. El lugar donde guardaba no se estaba abriendo en absoluto.

Una app como esta conserva sus registros en una pequeña base de datos en el teléfono, que llamaré el almacén. Abrir el almacén es lo primero que hace la app. Si eso falla, todo lo construido encima sigue funcionando y nada de lo que escribe llega a ninguna parte. La única reacción de mi app a ese fallo era una línea de texto en la consola de desarrollo, una ventana que existe en mi Mac y en el teléfono de nadie. La línea era "Store failed to load" (no se pudo cargar el almacén).

## Un permiso para otra cosa

La causa tenía seis semanas y no tenía nada que ver con las plantillas.

El 19 de julio añadí un formulario de comentarios, para que la gente pudiera escribirme desde dentro de la app sin abrir Mail. El formulario envía a través de iCloud, y para eso la app necesita permiso de iCloud. Añadí el permiso, y el formulario se publicó.

El almacén está construido sobre el framework de almacenamiento de Apple, y yo lo había abierto de la forma corta, con todas las opciones en su valor por defecto. Uno de esos valores se llama "automático". Sin permiso de iCloud, automático significa que los registros se quedan en el dispositivo. Con él, automático significa que el framework se prepara para sincronizar esos registros con iCloud.

La sincronización tiene requisitos sobre cómo se describen los registros, y los míos no cumplían ninguno. Así que el framework se negó por completo a abrir el almacén.

![La cadena que va de un permiso a un almacén que no se abre]({img}/path.png)

Yo no había pedido sincronización ni había tocado el código de almacenamiento. Una línea en un archivo de permisos, añadida por un formulario, cambió lo que significaba un valor por defecto en otra parte de la app.

![Las tres reglas para los registros sincronizados, comparadas con mis registros]({img}/rules.png "La columna de la derecha es el cambio que hice en noviembre.")

## Nueve números de versión

El almacén estuvo cerrado seis semanas, y yo seguí trabajando todo ese tiempo.

![Los 45 días en que el almacén estuvo cerrado, con los números de versión puestos en ese tiempo]({img}/dead.png "Entre las dos líneas verticales caben 115 commits.")

Por ese tramo pasaron nueve números de versión. Parte del trabajo fue en las mismas funciones que estaban muertas. El 22 de agosto construí una función con la que la app nota que usas la misma configuración en días distintos y te ofrece guardarla. El 30 de agosto rehíce el plan de pago alrededor de una frase y la puse en lo alto de la pantalla de pago: "The app remembers your setups" (la app recuerda tus configuraciones).

Según los registros, cuando escribí ese titular la app llevaba seis semanas sin poder recordar ninguna configuración.

No sé cómo se me pasó. Solo puedo contarte cuáles eran las condiciones. El temporizador en sí no usa el almacén. Descuenta, suena y vibra sin él, así que lo principal que hace la app estaba bien. Y el botón de guardar daba su respuesta de siempre. Mostraba "Saved" en cuanto lo había intentado, y no comprobaba si se había escrito algo.

## La segunda causa tenía tres días

Lo que encontré cerca del botón de guardar también era real, y era mucho más reciente.

Cuando convertí guardar en una función de pago, el 30 de agosto, tuve que impedir que los usuarios gratuitos guardaran. La app ya tenía un tope de plantillas, con un bucle que borraba las más antiguas cuando se pasaba del tope. Así que puse el tope de los usuarios gratuitos en cero.

Fíjate en lo que hace ese bucle con un tope de cero. Una app recién instalada trae cinco plantillas de inicio: una presentación, una sesión de mentoría, un bloque de estudio, ejercicio y una reunión. Iniciar cualquier temporizador llama a la función de guardar. La función añade la nueva configuración y luego recorta la lista hasta el tope. Para un usuario gratuito eso significaba borrarlo todo, incluidas las de inicio.

![La función de guardar antes y después, ejecutada con las cinco plantillas de inicio de un usuario gratuito]({img}/sweep.png)

Yo había querido decir "no puedes añadir a esta lista". Lo que escribí fue "no puedes tener una lista". Los usuarios gratuitos debían ver sus plantillas con un candado encima, y durante tres días, en el código, iniciar un temporizador las borraba todas.

El arreglo llevó la comprobación a la primera línea de la función. Ahora un usuario gratuito sale antes de que se añada o se quite nada. El tope es 100 para todo el mundo, y ya no tiene nada que ver con pagar.

## Hacer que diga algo

El arreglo del almacén en sí es corto. Dejé de usar el valor por defecto y se lo dije claro al framework: este almacén se queda en el dispositivo, no lo sincronices.

Después fui a por el silencio, que había costado más que el error.

La función de guardar informa ahora de si la configuración está de verdad ahí, y "Saved" aparece solo si lo está. También escribí una prueba que abre el mismo almacén que abre la app real y comprueba que es un archivo en disco. Tiene que comprobar eso en concreto. Si el almacén no se puede abrir, la app recurre a mantener los registros en memoria durante esa ejecución, para no cerrarse de golpe y que el temporizador siga funcionando. Un almacén en memoria acepta todo lo que guardas y parece sano hasta que sales. Una prueba que solo preguntara "¿se guardó bien?" habría pasado los 45 días.

En ese arreglo hay un hueco, y tardé dos meses más en verlo. El recurso de emergencia que añadí el 2 de septiembre imprimía un aviso en esa misma consola que nadie puede leer. Si alguna vez entraba en acción, el usuario estaría otra vez escribiendo en una app que lo iba a olvidar. El 2 de noviembre le di voz. Si la app se abre con el almacén temporal, te dice una vez, en todos los idiomas que tiene la app, que tus registros guardados están intactos y que lo que añadas ahora no se conservará.

## Hacer lo que quería el valor por defecto

En septiembre me escribí una advertencia para no activar nunca la sincronización en este almacén. En noviembre la activé.

La advertencia tenía razón en cuanto al orden. Lo que había que cambiar nunca fue el permiso, sino los registros. Así que el 11 de noviembre los cambié para que siguieran las tres reglas. Quité la marca de único de los identificadores. Nueve campos recibieron valores iniciales, y el enlace de una plantilla a sus usos pasó a poder estar vacío. Luego abrí el almacén contra el iCloud privado del propio usuario, indicándolo por su nombre. Las plantillas y el historial te siguen ahora a un teléfono nuevo.

![Los tres lugares que prueba la app, en orden, cuando abre su almacén]({img}/order.png "El texto entre comillas es el aviso que muestra la app.")

Aun así no se fía de ese paso. Si no se puede usar iCloud, la app abre el mismo archivo en local, y si eso también falla, usa la memoria y lo dice.

Hubo una mudanza más. A principios de diciembre repasé los informes de cierres inesperados que envían los teléfonos, y en uno de ellos el sistema había cerrado la app por tener bloqueado un archivo de base de datos mientras el teléfono entraba en reposo. El archivo estaba en una carpeta compartida con los widgets, y la sincronización de iCloud había estado escribiendo en él en segundo plano. El 8 de diciembre moví el archivo a la carpeta propia de la app. La app lo copia una vez, en el primer arranque, y deja el antiguo donde estaba como copia de seguridad.

## Lo que compruebo ahora

Con esto acabé arreglando tres silencios distintos. Había un valor por defecto que cambió de significado cuando se añadió algo sin relación, un botón que anunciaba éxito sin mirar y una red de seguridad que paró la caída y no se lo contó a nadie.

Un formulario para escuchar a los usuarios es la razón por la que se rompió el almacén, y un mensaje de un usuario es como me enteré. Sigo sin saber si alguien más lo notó en esas seis semanas y simplemente dejó de guardar.

[Rereminder]({app}) se descarga gratis. Si guardas una configuración, cierra la app del todo y vuelve a abrirla. Debería seguir ahí, y ahora hay una prueba que hace lo mismo cada vez que cambio el código.
