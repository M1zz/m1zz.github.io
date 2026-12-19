---
title: El código que comprobaba el wifi era el que lo cortaba
description: Añadí un paso para asegurarme de que mi app se había unido de verdad a la red. Se rendía a los cinco segundos y deshacía conexiones que estaban funcionando.
---
Escribes el nombre del wifi de la cafetería y su contraseña, los dos correctos. Tu teléfono empieza a conectarse. La app que usaste está vigilando, para asegurarse de que funcionó. Pasados cinco segundos no ha visto ninguna prueba, así que decide que debes de haberte equivocado en algo. Elimina la red, tu teléfono se desconecta y un mensaje dice que no se pudo encontrar el wifi.

Esa era mi app, durante cuatro días de este verano, y la parte que la rompió fue la que yo había añadido para hacerla más cuidadosa.

Yo hago [MyFi]({app}). Le tomas una foto al cartel del wifi que hay en la pared, la app lee el nombre y la contraseña, y conecta tu teléfono a la red. También convierte una red que conoces en un código QR, para que la siguiente persona no tenga que escribir nada. Conectarse es toda su razón de ser, así que es un lugar vergonzoso para tener un error. Así fue como llegué ahí, un paso razonable tras otro.

## Sí no significa sí

Una app de iPhone no puede unirse a una red por su cuenta. Le entrega a iOS un nombre y una contraseña, iOS te pide permiso a ti, y luego iOS le responde a la app.

La primera versión, del 20 de julio, se tomaba esa respuesta al pie de la letra. Si iOS volvía sin un error, la app decía "conectado" y seguía adelante.

El problema es qué abarca esa respuesta. Significa que iOS ha aceptado la configuración. No significa que el teléfono esté en la red. Puedes entregarle el nombre de una red que no existe y aun así no recibes ningún error. El teléfono, en silencio, no hace nada.

Para una app que lee nombres en fotos, esto es terreno habitual. La cámara lee mal una letra, la app pide una red que nadie tiene, iOS no pone ninguna objeción y la app guarda el nombre equivocado como un éxito.

## Así que añadí una comprobación

El 30 de julio lo arreglé. Después de que iOS dijera que sí, la app haría una segunda pregunta: ¿en qué red está este teléfono ahora mismo? Si el nombre coincidía, bien. Si no, esperaba un segundo y volvía a preguntar, durante cinco segundos.

Cuando se acababa el tiempo, limpiaba. Una red que no existe no debería quedarse para siempre en tus ajustes, así que la app borraba lo que acababa de añadir y te decía que no había podido encontrar ese wifi.

Leído como un plan, es difícil de discutir. Los nombres inventados dejaron de guardarse como éxitos. También había cerrado la otra puerta, de modo que nada leído en una foto se conservaba hasta que una conexión se hubiera completado de verdad.

En lo que no había pensado era en el significado del silencio.

## Cinco segundos de silencio

Unirse a una red lleva un rato. El teléfono tiene que encontrar el router, ponerse de acuerdo sobre la contraseña y luego recibir de él una dirección. Eso suele tardar más de cinco segundos. Mientras ocurre, la pregunta "¿en qué red estás?" no tiene respuesta. iOS no devuelve nada.

Mi comprobación trataba la nada como un no.

![La misma conexión con la regla antigua y con la nueva, lado a lado]({img}/race.gif "Una ilustración hecha con los dos límites de tiempo reales de la app. La conexión es idéntica. Lo único distinto es la paciencia.")

Así que una conexión lenta pero perfectamente buena iba así. iOS acepta la configuración. La app pregunta, no oye nada y vuelve a preguntar. A los cinco segundos se rinde y borra la configuración, y borrar la configuración es también lo que desconecta el teléfono. Luego le echa la culpa al nombre que escribiste.

De las dos versiones, esta era la peor. La primera te mentía, pero dejaba tu wifi en paz.

## Tres respuestas donde antes había dos

El arreglo entró tarde el 3 de agosto. Una parte es aburrida: esperar diez segundos y preguntar un poco más seguido.

La parte que importaba fue dejar que la comprobación dijera una tercera cosa. Hasta entonces tenía dos respuestas, conectado y no conectado, y todo lo incierto se vertía en la segunda. Ahora existe también "no lo sé". Cuando la app no lo sabe, deja tu configuración donde está.

Suena a caso raro. No lo es, por una regla del iPhone. Para leer el nombre de la red en la que estás, una app necesita permiso para usar tu ubicación. Mucha gente tiene buenas razones para negarlo. Sin ese permiso, mi segunda pregunta no puede responderse nunca.

La versión de julio tenía un atajo para esas personas. Se saltaba la comprobación y anunciaba "conectado" todas las veces, así que la vieja mentira seguía ahí dentro. La versión de agosto usa lo único que se le permite ver, que es si el teléfono tiene algún wifi funcionando. Si a los diez segundos no hay ninguno, falló. Si hay alguno, puede ser la red nueva o la de antes. Así que la app dice lo que sabe: la conexión está configurada, y haría falta acceso a la ubicación para confirmarla.

![Seis situaciones y lo que dijo cada una de las tres versiones]({img}/answers.png "Reescribí las tres versiones de la regla como un pequeño script y las ejecuté en seis situaciones. El verde es una respuesta verdadera.")

Fíjate en la tercera fila, porque no está resuelta. Si has dado acceso a la ubicación y tu router tarda más de diez segundos, la app de hoy todavía se rinde y todavía elimina la red. Moví la línea a un lugar mejor. No me deshice de ella.

## El nombre correcto, mal escrito

Con la comprobación reparada, algunas conexiones seguían fallando por un motivo honesto. El nombre estaba mal, aunque nadie que lo leyera lo diría.

Los nombres de red distinguen mayúsculas de minúsculas. `SK_WiFiGIGA1A2B` y `SK_WIFIGIGA1A2B` te parecen el mismo cartel, y para un teléfono son dos redes sin relación. Las mayúsculas son además lo que una cámara confunde más a menudo, porque muchas letras tienen la misma forma en los dos tamaños.

iOS no le da a una app la lista de redes cercanas, así que no podía consultar la grafía correcta. Lo que sí podía hacer era adivinar. Los routers coreanos vienen con unos cuantos nombres estándar, así que escribí una pequeña lista de cómo los escriben realmente las marcas. Si el primer intento falla, la app prueba una vez más con la grafía de la marca. Solo una vez, porque cada intento hace aparecer de nuevo el cuadro de permiso del sistema.

![Dos nombres tomados de carteles y las grafías que la app prueba después]({img}/spelling.png "Resultado real del código de agosto y del código de hoy, con nombres inventados.")

La lista misma estaba mal en un punto. Había escrito la palabra "giga" como GIGA para todos. KT, una de las grandes operadoras, la emite como GiGA, mientras que sus carteles a menudo imprimen GIGA. Si le dabas a la versión de agosto un cartel de KT, no encontraba nada que corregir, así que gastaba su único segundo intento en un nombre todo en minúsculas. Eso quedó resuelto el 3 de noviembre.

La misma actualización admite lo que la app no sabe. Cuando una conexión falla, iOS no dice si la culpa fue del nombre o de la contraseña. Así que la app te muestra las dos cosas: otras grafías para tocar, y letras de la contraseña que pudieron leerse mal, como un cero por una O.

## Limpiar lo que ya estaba limpio

El arreglo del 3 de agosto trajo su propia copia del error, y necesité una semana para verla.

El texto copiado de otro lado puede traer cosas que no se ven, como un espacio sin ancho. También puede traer caracteres parecidos, como comillas curvas en lugar de rectas. Un nombre así se ve bien en pantalla y falla sin decir palabra. Así que hice que la app limpiara cada nombre y cada contraseña antes de usarlos.

Después trabajé en compartir tu propio punto de acceso. El punto de acceso de un iPhone suele llamarse algo como Leeo’s iPhone, y el apóstrofo que lleva es el curvo. Mi limpieza lo convertía en uno recto.

![El nombre del punto de acceso antes y después de la limpieza, con los bytes que compara un teléfono]({img}/apostrophe.png "Las casillas pequeñas son lo que compara un teléfono. Basta un carácter para que sea otra red.")

El código QR hecho con ese nombre se veía bien y apuntaba a una red que no existe.

Con las contraseñas pasaba lo mismo. La nota que había dejado en el código decía que de las contraseñas solo se quitaban los caracteres invisibles, porque todos los demás cuentan. El código de abajo hacía la limpieza completa de todos modos. Si tu contraseña tenía una comilla curva y la escribías exactamente bien, la app la cambiaba y luego fallaba por una razón que nadie habría podido deducir.

Desde el 10 de agosto, solo se quitan los caracteres invisibles de cualquier cosa que hayas escrito para un código QR, y de cualquier contraseña. Si lo escribiste tú, la app da por hecho que así lo querías.

## Una red a la que tu teléfono nunca puede unirse

El punto de acceso sacó a la luz otra cosa. En julio había decidido que nada se guarda hasta que se haya conectado. Parecía una manera decente de dejar fuera la basura.

Pero tu teléfono no puede unirse a su propio punto de acceso, porque él es el punto de acceso. Así que la red que más probablemente te van a pedir era justo aquella para la que la app nunca podía hacer un código QR. Lo mismo pasaba con el alojamiento que reservaste para la semana que viene, o con una tienda al otro lado de la ciudad. Conoces el nombre y la contraseña. Simplemente no estás ahí.

El 9 de agosto añadí una forma de hacer el código sin conectarse. Al día siguiente, los puntos de acceso recibieron su propio trato. Cuando el nombre parece el de un teléfono, el botón grande es el que hace un QR, y el botón de conectar pasa a segundo plano, porque pulsarlo solo podía fallar. Ahí la app está adivinando a partir del nombre, así que hay un interruptor para corregirla.

![MyFi hoy: leyendo un cartel, mostrando un código QR y la lista guardada]({img}/app.png "La app de hoy, con redes de ejemplo. El punto de acceso de la lista lleva su propia etiqueta.")

## En qué me fijo ahora

Cada una de estas cosas era una salvaguarda. La comprobación, la limpieza y la regla sobre guardar estaban ahí para protegerte de un nombre malo o de una contraseña mala. Y cada una de ellas, cuando no estaba segura, actuaba como si quien se había equivocado fueras tú.

Ahora hay una nota al principio de ese archivo. Dice que el hecho de que iOS acepte la configuración no significa que el teléfono esté conectado, y que si la app se apresura a llamar fallo a un resultado poco claro, cortará una conexión que estaba bien. Nada en la versión de los cinco segundos parecía mal al leerla, así que la advertencia tiene que quedar por escrito.

[MyFi se puede descargar gratis]({app}), y leer un cartel, conectarse y hacer un código QR no cuestan nada para tus primeras 20 redes. Si la pruebas con un router lento, cuenta hasta diez.
