---
title: El enlace de invitación que no abría nada
description: Hice dos veces una manera de compartir el calendario de un niño con un segundo teléfono. Después la invitación siguió fallando, y cada causa que arreglaba tapaba otra.
---
Pegas un enlace en un chat y lo mandas. La otra persona lo toca. Se abre una página web, dice algo sobre el acceso, y ahí se acaba. La app a la que iba dirigido el enlace nunca arranca. Te contesta que no pasó nada, y por tu lado el enlace tiene un aspecto perfecto.

Hago [Kids Schedule]({app}). Tomas una foto del calendario mensual o del aviso que llega a casa de la guardería, y la app lee las fechas y las convierte en una agenda con recordatorios. Normalmente la foto la toma una persona. La excursión la tienen que saber dos o tres. Así que en julio empecé a construir una manera de invitar a alguien más a ver, y a editar, la misma agenda.

Este texto trata de los meses que hay entre "compartir funciona" y "compartir funciona en el teléfono de la otra persona".

![Una invitación que viaja de un chat al otro teléfono y se detiene en cuatro sitios distintos]({img}/flow.gif "Cada parada es una causa que encontré y arreglé. Estaban todas ahí a la vez.")

## La misma función, construida dos veces

La primera versión es del 14 de julio. Usa la función de compartir de iCloud, de Apple. Todos los niños y eventos van a un espacio compartido en el iCloud del propietario, y un motor de sincronización mantiene al día cada teléfono que está en ese espacio. La persona que invitas puede añadir y cambiar eventos, no solo mirar.

No salió enseguida. La app siguió publicándose desde otra línea de trabajo: añadir un evento pegando un mensaje de texto a mediados de julio, y leer calendarios fotografiados de lado en agosto.

En la mañana del 20 de agosto, encima de esa versión de agosto, volví a construir la misma función. Tenía otra forma. Un registro principal con todos los eventos colgando de él, que se sincroniza cuando se abre la app, poco después de guardar o cuando tocas Sincronizar ahora. Sin avisos push, así que no era en tiempo real. Unas novecientas líneas en dos archivos nuevos.

Ochenta minutos después fusioné la versión de agosto en la rama de julio. Veinte minutos más tarde fusioné también la segunda versión, y el commit dice con qué me quedé: "solo documentos, implementación anterior excluida". Dos sistemas de sincronización sobre los mismos datos se habrían peleado entre sí. Se quedó el código de julio.

La versión de agosto sí dejó una cosa, su política de privacidad. La anterior decía que ningún dato salía nunca del teléfono, y eso dejó de ser cierto en el momento en que existió la función de compartir. El texto de agosto era más honesto, así que lo tomé, y lo corregí en esa misma fusión. Decía que las fotos de perfil de los niños no se compartían. En el código de julio, sí.

![Dos líneas de commits, una para cada versión de la función]({img}/branches.png "Todos los commits de cada línea. La segunda versión se fusionó solo como documentos el 20 de agosto, y se volvió a quitar el 25 de octubre.")

Descartada no significaba del todo desaparecida. En octubre, la siguiente tanda de trabajo, con la traducción a 23 idiomas incluida, partió del commit de agosto. Así que la segunda versión viajó dentro de esa rama otras tres semanas. La fusión del 25 de octubre tuvo que quitarla por segunda vez.

## No es ese Family Sharing

En la versión de julio, el ajuste se llamaba Family Sharing. Apple ya tiene una función con ese nombre, para compartir compras entre las cuentas de Apple de una familia. Más o menos una hora después del primer commit, cambié el nombre de la mía. "Family Sharing" pasó a ser "Schedule sharing" (compartir la agenda), "Invite family" pasó a ser "Invite to view together" (invitar a verla juntos), y la nota de debajo decía ahora que no tiene nada que ver con el Family Sharing de Apple, y que puedes invitar a quien quieras: tu pareja, los abuelos, una niñera.

Los nombres de dentro del código no cambiaron. Solo las palabras que lee la gente.

Esa tarde la ventana de invitación, la hoja estándar de Apple para elegir con quién compartir, se abría y desaparecía en el mismo instante. Los ajustes ya son una hoja que sube por encima de la app. Yo había apilado la hoja de Apple encima de una manera que hacía creer al sistema que ya se estaba mostrando algo, así que cancelaba la nueva. El arreglo fue dejar de envolver la ventana de Apple y dársela directamente a la pantalla de arriba del todo.

Eso sí lo podía ver en mi propio teléfono. Lo demás ocurría en el de otra persona.

## La puerta estaba cerrada

![La nota bajo el ajuste de compartir en tres versiones]({img}/note.png "De los textos del código. El consejo sobre KakaoTalk llegó el último.")

Un espacio compartido de iCloud tiene una regla sobre quién puede entrar: solo las personas que el propietario invitó por su nombre, o cualquiera que tenga el enlace. Mi código hacía que todo lo compartido fuera solo para invitados. El cambio de nombre de julio incluso añadió "cualquiera con el enlace" como opción en la ventana de Apple, pero compartir empezaba cerrado, y nada te decía que eso importara.

Lo de solo invitados funciona si eliges a la persona en la hoja de Apple por teléfono o por correo. No funciona si copias el enlace y lo pegas en un chat, que es justo lo que sugería la nota bajo el ajuste. La persona que toca ese enlace no está en la lista. La página web de iCloud la detiene, la app nunca se abre, y el código que acepta una invitación nunca se ejecuta. En la app no había nada que mirar, porque a la app nunca le preguntaron.

La segunda causa estaba en el propio código de aceptación. Empezaba con dos salidas silenciosas. Si el enlace es de otra app, vuelve. Si este teléfono ya es propietario, vuelve. La segunda comprobación estaba pensada para un caso, que tocaras tu propio enlace. Pero tocar "Invite to view together" una sola vez, solo para ver qué hace, convertía tu teléfono en propietario. Así que alguien que había curioseado la pantalla de invitación, y después recibía un enlace de verdad del otro progenitor, lo tocaba y no obtenía nada. Ni mensaje ni error.

La tercera causa era el momento. Justo después de unirte, el espacio compartido no siempre es visible todavía. El código miraba una vez, no encontraba nada y paraba. Podías unirte con éxito y ver cero eventos.

El arreglo de las tres cosas es del 1 de septiembre. Lo que se comparte de nuevo se abre a cualquiera que tenga el enlace, y lo que antes era solo para invitados se abre la próxima vez que se usa. Cada salida silenciosa dice ahora por qué paró: este es tu propio enlace, ya estás compartiendo tu propia agenda, ya estás en esta. Todo lo demás muestra el error del propio sistema, así que una cuenta de iCloud sin sesión iniciada se ve distinta de un problema de permisos. Después de unirte, la app vuelve a mirar cada segundo y medio, hasta cuatro veces más, antes de conformarse con "todavía nada".

![Seis casos de fallo y cómo trató cada uno la versión de julio, la de septiembre y la de octubre]({img}/failures.png "Leído en los mensajes de los commits y en el código de aceptación de cada versión.")

Ese arreglo quedó aparte de la línea desde la que publico. Llegó a ella el 13 de octubre, el mismo día que el siguiente.

## El cuaderno decía que ya estaba

El 13 de octubre compartir falló en un segundo teléfono de verdad. La invitación llegó. El teléfono se unió. No apareció ningún evento.

Para no subir todos los eventos cada vez que guardas, el teléfono del propietario lleva un pequeño cuaderno. Por cada evento anota una huella de lo último que envió. Cuando guardas, compara y envía solo lo que ha cambiado. Es barato y sensato mientras el cuaderno y el servidor estén de acuerdo.

No estaban de acuerdo. iCloud mantiene dos mundos separados para una app, uno para las versiones en desarrollo y otro para la que la gente recibe del App Store. Mi teléfono había estado ejecutando versiones de desarrollo, y esas lo habían subido todo al mundo de desarrollo. Luego ejecutó la app real, que habla con el otro mundo, y ese mundo estaba vacío. El cuaderno decía que todo estaba enviado, así que no había nada que enviar. El teléfono del propietario estaba conforme, el servidor estaba en blanco, y el teléfono invitado descargaba fielmente nada.

![Cinco eventos marcados como enviados en el teléfono, presentes en el servidor de desarrollo y ausentes en el del App Store]({img}/notebook.png "Las marcas del teléfono eran ciertas para un servidor y falsas para el otro.")

Así que, al empezar a compartir, ya no se fía del cuaderno. Borra todas las huellas y lo envía todo otra vez. Conserva la lista de los eventos que ha visto, para que un evento que borraste se siga borrando en el otro lado.

Ese mismo día apareció un pariente de este problema. Los errores de subida se estaban tragando. Eso está bien cuando se cae la red, porque el motor de sincronización lo vuelve a intentar solo. No está bien cuando el servidor rechaza los registros de plano, por ejemplo porque los tipos de registro nunca se publicaron en el mundo del App Store. Mi propia lista de tareas tenía ese paso apuntado como manual, obligatorio y el motivo número uno por el que fallaría compartir. Si se saltaba, la app no decía nada. Ahora ese tipo de error aparece en pantalla, con su código.

El problema del propietario volvió también desde la otra dirección. Dejar de compartir no restablecía el papel del teléfono, y un intento fallido de crear el espacio compartido te dejaba como propietario igualmente. Ahora las dos cosas se restablecen. Y si tienes un espacio compartido al que aún no se ha unido nadie y tocas el enlace de otra persona, la app pliega el tuyo, vacío, y entra en el suyo.

El problema del chat recibió también una línea más. La nota bajo el ajuste dice ahora que un mensaje de texto es la manera más segura de mandar el enlace, y que, si llegó por KakaoTalk, lo mantengas pulsado y lo abras en Safari.

## Las agendas compartidas ahora le llegan a todo el mundo

Esa es la línea que fue a las notas de la versión 1.0.5, en la última semana de octubre. Era la manera más llana que encontré de decir que antes no les llegaban.

Mirando ahora los seis casos, ninguno está en la parte que me había preocupado. Qué pasa cuando dos personas cambian el mismo evento, qué guardado gana, cómo evitar que se dupliquen todos los eventos cuando alguien se une con una agenda propia: todo eso estaba en el código de julio desde la primera mañana. Todos los fallos estaban en los bordes. La ventana, la puerta, el primer paso adentro, la habitación vacía del otro lado. Cada uno me pareció el problema entero cuando lo encontré.

Hoy, empezar una agenda compartida nueva forma parte de Pro. La persona que invitas no paga, y quienes ya compartían antes de ese cambio lo conservaron.

Si lo pruebas con [Kids Schedule]({app}), manda la invitación como mensaje de texto. Un enlace en KakaoTalk ahora también funciona, siempre que se abra en Safari.
