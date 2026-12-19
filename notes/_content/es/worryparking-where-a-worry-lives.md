---
title: El día en que «solo en este iPhone» dejó de ser verdad
description: Mi app de preocupaciones prometía que lo que escribes nunca sale de tu teléfono. En noviembre lo pasé a tu iCloud y cambié un solo tipo de documento. Volver a hacer cierta la frase exigió 157 archivos.
---
Configura un iPhone nuevo, inicia sesión, abre Worry Parking, y las preocupaciones que estacionaste en el teléfono viejo te están esperando. Desde la versión que salió el 23 de noviembre, eso es lo que pasa. Hasta el 18 de diciembre, la pantalla de ajustes de la app decía: «Todo lo que escribes se queda en este dispositivo».

Las dos cosas estuvieron en la misma app durante casi cuatro semanas. Así es como ocurrió, y esto es lo que hizo falta para que las palabras se pusieran al día.

Hago [Worry Parking]({app}). Cuando una preocupación no deja de dar vueltas, la escribes y la estacionas en una plaza numerada hasta una hora fijada más tarde ese mismo día, tu Worry Time (la hora de preocuparte). Entonces vuelve, le dedicas quince minutos de atención y decides qué hacer con ella. Lo que escribes ahí puede ser lo que menos te gustaría que leyera nadie.

## Una promesa sobre la que se construyó la app

La app ha dicho lo mismo de varias maneras desde sus primeros días. La pantalla de ajustes, desde el primer commit, decía que todo se queda en este dispositivo y que las notificaciones nunca incluyen tu preocupación. La nota que sale tras la prueba en las pantallas de bienvenida, añadida un día después, decía que tus respuestas se quedan en este iPhone. La descripción del App Store, escrita en octubre, decía: sin cuenta, sin servidores, sin anuncios, sin analítica.

El código tomó forma alrededor de esa promesa, y una parte está por escrito. Cuando añadí la compatibilidad con Siri el 4 de noviembre, el commit dice que la app no deja que el sistema indexe las preocupaciones para Spotlight ni para las sugerencias, porque todo el sentido de la app es esconderlas hasta la hora de recogerlas. Aun así puedes pedirle a Siri que estacione algo. Simplemente no se puede encontrar buscando.

La app del Apple Watch llegó diez días después, para la preocupación que aparece justo antes de dormir. Se la dices una vez a tu muñeca y la sueltas. El commit es explícito: el reloj no guarda ningún texto. Le pasa tus palabras al iPhone, que estaciona la preocupación y responde con el número de plaza y la hora a la que vuelve. La complicación de la esfera del reloj tampoco muestra ninguna preocupación. Y el recordatorio de la Worry Time solo nombra la plaza: «P3 is ready for pickup» (P3 está lista para recoger).

![Una preocupación escrita que viaja a los lugares a los que llega y a los que no]({img}/where.gif "La preocupación es un ejemplo. Cada destino sigue un commit o el código actual.")

## Mudarse a tu iCloud

El 10 de noviembre, ya tarde, los registros se mudaron a iCloud. Las preocupaciones de cada persona van a una base de datos privada dentro de su propia cuenta de iCloud, que solo ella puede leer. La app tiene ahora ahí su propio contenedor, con su nombre en el código, para que los registros no puedan ir a parar a ninguna otra cosa. Si en un teléfono no se puede abrir iCloud, la app abre el mismo archivo solo en el dispositivo y no pierde nada.

Veinte minutos después de que entrara el contenedor, pasada la medianoche del 11 de noviembre, actualicé la política de privacidad en los 24 idiomas. La frase antigua decía que las preocupaciones y los registros se guardan solo en el dispositivo del usuario, que el operador no puede acceder a ellos y que no se envían a ninguna parte. La nueva decía que se guardan en el dispositivo y, si has iniciado sesión, en tu propio iCloud, privado para ti.

Esa fue toda la actualización de las palabras. Veinticuatro archivos, todos ellos políticas de privacidad.

![Archivos tocados el 11 de noviembre y el 18 de diciembre]({img}/files.png "Contados a partir de los dos commits de cada día.")

## La frase vivía también en otros lugares

La política de privacidad es el documento que señalaría un abogado. No es el que lee la gente. La gente lee la línea que hay bajo la sección de privacidad en los ajustes. Lee la notita con el icono de un candado que sale después de probar a estacionar una preocupación por primera vez. Lee la descripción de la tienda antes de instalar. Si tiene una duda, lee la página de soporte, que a «¿Puedo pasar mi historial a un iPhone nuevo?» respondía: «Todo se guarda solo en tu iPhone, sin cuenta ni sincronización». Y seguía diciendo que, al restaurar una copia de seguridad, el historial vendría con ella.

Todos esos textos seguían diciendo «solo». La página de soporte era la más concreta, y ahora la más equivocada, porque la respuesta honesta había pasado a ser simplemente que sí.

![La misma promesa en tres lugares, antes y después]({img}/sentences.png "Los textos de los ajustes y de la prueba son del código de la app. La frase de la tienda es de la descripción en inglés y en coreano.")

Nada de esto cambió lo que pasaba con las preocupaciones de nadie. Antes nadie más podía leerlas, y ahora tampoco. Pero una persona que está decidiendo si escribe lo peor que tiene en la cabeza lee esas frases para decidirlo, y durante cuatro semanas dos de ellas describieron una app que ya no existía.

## «Sin analítica»

El segundo desajuste fue más corto y tuvo una cronología más limpia.

A la 1:09 de la madrugada del 9 de diciembre añadí el manifiesto de privacidad de Apple, el archivo en el que una app declara qué recoge. El commit anota que las estadísticas de uso y los diagnósticos no figuran, porque no había código que los activara. Once minutos después, otro commit los activó. Una vez al día la app envía ahora un registro de uso anónimo, y diagnósticos de fallos cuando algo sale mal. El manifiesto se actualizó en ese mismo commit.

La política de privacidad, no. Seguía diciendo que la app no recoge información personal y que no hay ningún servidor gestionado por el operador. La descripción de la tienda seguía diciendo que sin analítica. La compilación con ese cambio salió el 10 de diciembre.

![Lo que decía la app y lo que hacía la versión publicada, de septiembre a diciembre]({img}/said-did.png "Las fechas de publicación son de las etiquetas de despliegue de la app. Los recuadros marcan cuándo se daban las dos cosas a la vez.")

Lo que contiene ese registro está ahora enumerado en todos los idiomas: el día en que se abrió la app, su versión, el tipo de dispositivo, el idioma y la región, cuántas veces se inició, hasta qué paso de la pantalla de pago se llegó, y los informes de errores, todo ligado a un identificador aleatorio creado al instalar. Nada de lo que escribes está en esa lista. Se guarda en la base de datos en la nube que Apple ofrece para la app, no en un servidor mío. «No recoge nada» no era cierto, y tampoco «ningún servidor gestionado por el operador», así que salieron las dos líneas.

## 18 de diciembre

Dos commits, con tres minutos de diferencia, a las 8:26 y a las 8:28 de la mañana.

El primero reescribió la frase en todos los lugares donde la gente se la encuentra. La nota de los ajustes dice ahora que lo que escribes se guarda en este dispositivo y en tu propio iCloud, donde solo tú puedes leerlo. La nota de después de la prueba dice lo mismo de tus respuestas. La descripción de la tienda en 25 idiomas, el README, la página de presentación y las preguntas frecuentes de soporte dicen ahora: sin cuenta, sin anuncios, sin rastreo, y nadie más puede leer lo que escribes, ni siquiera el desarrollador. El resumen de privacidad ganó la lista de lo que contiene el registro de uso.

El segundo corrigió la propia política de privacidad en 25 idiomas. Nombra las compras reales (suscripciones semanales, mensuales y anuales, una compra de por vida, regalos y propinas) y dice que del pago se ocupa Apple y que la app solo comprueba si compraste algo. «No recogemos información personal» pasó a ser: no se recoge nada que te identifique, solo el registro de uso anónimo. La línea que decía que no había servidor se borró.

Ciento cincuenta y siete archivos, frente a los veinticuatro de noviembre.

«Sin analítica» pasó a ser «sin rastreo» porque lo primero ya no era cierto y lo segundo lo sigue siendo. La app no sigue a nadie por otras apps o sitios web, ni tiene anuncios para los que seguirlo. «Solo en tu iPhone» pasó a ser «tu iPhone y tu propio iCloud» porque ahí es donde están las palabras.

Las páginas web y la política cambiaron esa mañana. Las dos frases que están dentro de la app cambian cuando salga la próxima actualización.

## Lo que dice ahora la línea de los ajustes

En noviembre, el commit que mudó los registros estaba etiquetado como un cambio de almacenamiento, y las únicas palabras que lo siguieron fueron a la política de privacidad. Lo que se me había pasado es que «se queda en este dispositivo» nunca había sido solo una afirmación técnica. Era una razón para escribir en la app siquiera, y se había repetido en cada lugar donde alguien pudiera detenerse a dudar.

El texto nuevo es más largo, y tiene que seguir siendo cierto en más lugares a la vez. Todos ellos están ahora enumerados en el commit, que es lo más útil que noviembre no dejó.

[Worry Parking]({app}) está en el App Store. La notificación sigue diciendo solo qué plaza está lista.
