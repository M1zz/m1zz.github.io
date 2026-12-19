---
title: Nunca medimos el tiempo que ahorrabas
description: Mi app de teclado le decía a la gente cuánto tiempo le había ahorrado. Reescribí la cuenta cinco veces en cuatro días antes de admitir que era una suposición y quitarla de la primera línea.
---
Guarda tu número de cuenta en mi app y púlsalo una vez. Hasta el 20 de agosto, la app decía que acababas de ahorrar unos segundos. Guarda un saludo de la misma longitud, púlsalo, y habías ahorrado exactamente lo mismo. Para la app, no tener que recordar dónde está tu número de cuenta y no tener que escribir «muchísimas gracias» eran el mismo favor.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez. Guardas una dirección, un correo, un número fiscal, y a partir de ahí cada uno es una tecla. La app lleva la cuenta de cuántas veces las pulsas y, al lado, muestra una segunda cifra: el tiempo que has ahorrado.

De esa segunda cifra trata este artículo. En cuatro días de agosto rehíce cinco veces la cuenta que hay detrás, y el último cambio fue dejar de tratarla como el titular.

![Seis valores guardados con cinco versiones de la fórmula]({img}/formulas.png "El naranja marca los sitios donde dos cosas distintas recibieron la misma respuesta.")

## Una línea de aritmética

La primera fórmula era una línea: el número de caracteres, dividido entre cuatro, menos uno. Cuatro caracteres por segundo era mi suposición prudente de lo rápido que escribe la gente en un teléfono.

Solo contaba el escribir. Y escribir es la parte más pequeña de lo que esta app te evita. Cuando alguien te pide el número de cuenta, los veinte dígitos llevan unos segundos. Lo que lleva tiempo es abrir la app del banco, pasar su bloqueo, encontrar la cuenta, copiarla y volver. Mi nota del 20 de agosto dice que la fórmula antigua contaba el caso más útil de la app como el más pequeño.

Así que esa noche dividí una pulsación en tres partes. Está el tiempo de ir a buscar el valor: nada si lo tienes en la cabeza, 8 segundos si está en otra app, 20 si esa app está bloqueada, 30 si está impreso en algo dentro de un cajón. Está el tiempo de escribirlo, más lento para los dígitos que para las palabras. Y están unos segundos de comprobación para los valores en los que un dígito mal es un problema. Del total se descuenta un segundo por abrir el teclado y pulsar la tecla, o un fragmento de una sola letra contaría como ganancia.

Con eso entraron dos reglas. Todos los números eran supuestos, así que la pantalla tenía que mostrar los supuestos, uno por uno, para que pudieras mirarlos y pensar «eso es generoso». Y allí donde tuviera que equivocarme, me equivocaría por lo bajo.

## Demasiado poco también está mal

Esa segunda regla duró tres días.

El 22 de agosto me di cuenta de que las partes no cubrían lo que pasa después de encontrar el valor. Mantienes pulsado, arrastras los extremos, copias, vuelves, pegas. Añadí 8 segundos por eso y subí los tiempos de búsqueda, que estaban en el extremo corto de mi rango. Ese mismo día descubrí que la pantalla del desglose, la que tenía que justificar el total, mostraba como «0 min» todas las líneas de menos de un minuto.

La tarde del 23 fui más lejos. La nota que encabeza ese commit dice que un número inflado no es la única clase de mentira. Un número demasiado bajo esconde lo que hace la app.

Mi ejemplo era un token de GitHub, la cadena larga y aleatoria que pegan los desarrolladores para demostrar quiénes son. Son 40 caracteres sin nada que la app pudiera reconocer, así que contaba como texto normal: 12 segundos de escritura. Nadie escribe uno. Abren GitHub, rebuscan en los ajustes, crean o encuentran el token, lo copian y vuelven.

Eso no podía verlo desde dentro de la app. Así que añadí un mínimo: cualquier pulsación ahorra al menos 30 segundos, con el razonamiento de que, si te molestaste en guardar algo, no querías ocuparte de ello cada vez. Una hora después subí el mínimo a dos minutos.

![La tarde del 23 de agosto, commit a commit]({img}/afternoon.png "Seis commits en menos de dos horas. Los grises aparecen más abajo.")

## Lo que hicieron los dos minutos

Subir el mínimo destapó cosas que estaban peor que la cuenta.

La primera tenía que ver con los registros antiguos. La app anotaba los segundos en el momento de cada pulsación, con la fórmula que tuviera ese día. Así que una pulsación de la semana pasada conservaba el precio de la semana pasada. Peor aún, el total histórico siempre se había calculado de nuevo. La misma pulsación podía valer 9 segundos en el recibo de esta semana y 30 en el total histórico. Dos cifras para un solo hecho en una misma pantalla significa que al menos una es falsa.

La segunda era un agujero. La app clasifica los valores en tipos, y el tipo decide el tiempo de búsqueda. Pero el tipo solo se rellenaba cuando el valor llegaba desde el portapapeles o la hoja de compartir. Si abrías la app y escribías tú el número de cuenta, no tenía ningún tipo, y la fórmula leía «sin tipo» como «un poco de texto que tienes en la cabeza». Los números de cuenta, de tarjeta y de pasaporte escritos a mano se habían contado siempre como saludos. Había dividido el mundo en cinco tipos y había dejado fuera la mayoría de los fragmentos.

La tercera era algo que me había prometido a mí mismo. Tenía una prueba que decía que un número de cuenta debe ahorrar más del doble que un saludo. Con un mínimo de dos minutos debajo de todo, eso exigiría que la app del banco costara más de cuatro minutos, y ese número no podía defenderlo. Cambié la prueba para que comprobara el orden, no la proporción.

Y con el nuevo mínimo casi todo salía igual. Un correo son dos minutos. Una dirección son dos minutos. El token también. Solo lo superan los valores que vienen de una app bloqueada o de un documento físico. Puse en la pantalla del desglose una línea que dice que el mínimo no está medido, que es un valor que elegí yo, porque para entonces esa línea era la mayor parte del total.

## Lo que no ocurrió

Veinticinco minutos después del mínimo de dos minutos escribí el commit que da título a este artículo.

El «tiempo ahorrado» es cuánto habría durado algo que nunca ocurrió. El mundo en el que lo hacías a mano no existió, así que nunca lo cronometré. Lo único que había contado de verdad era el número de pulsaciones. Y la pantalla mostraba mi suposición en la letra más grande y el único hecho como nota al pie.

![El total del recibo antes y después]({img}/receipt.png "La cuenta pasó arriba. El tiempo se quedó, con la palabra estimación al lado.")

Así que el total del recibo cambió de «27 minutos» a «32 veces». El tiempo sigue impreso, más pequeño, descrito como lo que habrías tardado a mano, con «(estimate)» (estimación) detrás. No lo quité. Una persona siente con «27 minutos» algo que no siente con «32 veces». Pero ahora los tamaños dicen por cuál pondría yo la mano en el fuego, y una línea al final lo deja claro: la cuenta es una cuenta de verdad, el tiempo es una estimación.

![Cinco fórmulas, una cuenta]({img}/press.gif "Las estimaciones de cada versión de la fórmula para las mismas cinco pulsaciones. La cuenta no cambió nunca.")

Resultó que había un sitio donde la suposición se podía sustituir por una medida. Cuando creas un fragmento, escribes su valor en mi editor. Eres tú, escribiendo ese tipo de texto, en ese teléfono. Así que ahora la app lo cronometra, en silencio y solo en el dispositivo. Descarta lo que se haya pegado, ignora las pausas en que te paraste a pensar y, cuando ha visto lo suficiente, usa tu propia velocidad en lugar de mis cuatro caracteres por segundo.

## Presumir de ello

Si este número me importaba tanto es porque quería que la gente se lo enseñara a sus amigos.

El 20 de agosto, la misma noche que la fórmula de tres partes, añadí un vídeo vertical corto para las historias: el número subiendo desde cero y deteniéndose al final. El 23, en mitad de aquella tarde, añadí un botón que lo enviaba directo a Instagram. Desapareció 85 minutos después. Necesitaba un identificador de Facebook que yo no tenía y ataba mi código a las reglas de otra empresa por un solo botón.

El vídeo se quedó y, después de las 6:10, cambió su texto. «Tiempo ahorrado por no volver a escribir» pasó a ser «Si lo hubieras hecho a mano», con la cuenta real al lado y del mismo tamaño. Una imagen que viaja hasta desconocidos es el peor sitio para vestir de hecho una suposición.

Cuatro días después intenté que el tiempo fuera más fácil de imaginar convirtiéndolo en cosas: kilómetros corridos, canciones, tazas de café. La primera versión tenía límites por abajo y ninguno por arriba.

![Las mismas 141 horas en ramen, y después en maratones]({img}/ramen.png "Antes y después de que cada comparación tuviera un límite superior.")

A alguien que llevaba mucho tiempo usando la app le ofrecía 1.218 paquetes de fideos instantáneos. Eso se lee como un chiste, y hace que cueste más creer también la pequeña línea honesta de debajo. Ahora cada comparación tiene un techo, con unidades más grandes por encima que toman el relevo.

## Lo que sostienen las pruebas

El mínimo sigue siendo hoy de dos minutos, y el recibo sigue empezando por la cuenta. Supongo que los dos minutos volverán a moverse.

Lo que yo señalaría son las pruebas. La mayoría no menciona ningún número de segundos. Comprueban que un valor que tienes que ir a buscar vale más que un texto normal de la misma longitud, que las líneas del desglose suman el total y que teclear dígitos nunca se cuenta como más rápido que teclear palabras. De eso sí puedo responder. Los segundos son mi mejor suposición, y ahora la app lo dice.

[ClipKeyboard está en el App Store]({app}). En el recibo que imprime, el número más grande es el que contó.
