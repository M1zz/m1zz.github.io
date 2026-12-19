---
title: Los nómadas digitales eran mi motivo, no el de mis usuarios
description: En abril apunté mi app de teclado a los nómadas digitales. Las cuentas bancarias coreanas pasaron a ser teléfonos, las direcciones de Seúl, texto sin más, y hasta septiembre no dejé de preguntarle a la gente quién era.
---
Durante unas dos semanas de esta primavera, el código de mi app decidió que un número de cuenta bancaria coreano era un número de teléfono. Antes lo sabía bien. Lo que cambió no fue el número. Fue para quién había decidido yo que era la app.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez. Guardas tu dirección, tu número de cuenta o una respuesta que envías diez veces por semana, y cada una se convierte en una tecla que puedes pulsar en cualquier app. Cuando guardas algo, la app intenta adivinar qué es, para ponerle un icono y archivarlo junto a cosas parecidas.

Esta es la historia de esa suposición, y de la pregunta que seguí haciéndole a la gente encima de ella.

## Apuntar al extranjero

ClipKeyboard empezó en coreano, y su clasificación sabía cosas coreanas. Reconocía un número de registro de residente, un número de empresa, una matrícula de coche coreana y una dirección coreana.

El 1 de febrero cambié las categorías que solo valían en Corea por 22 que tenían sentido en cualquier parte: número fiscal, número de seguro, número de seguimiento, código de reserva y demás. El commit también quitó parte de la detección específica de Corea.

El 22 de abril fui mucho más lejos. El título del commit lo llama un reequilibrio geográfico del clasificador, de «específico de Corea» a «global primero». La detección de matrículas y direcciones coreanas salió de la secuencia. Arriba del todo entraron detectores nuevos: IBAN, con la suma de control completa, códigos bancarios SWIFT, números de IVA de la UE, monederos de criptomonedas y enlaces de PayPal. Los teléfonos en formato internacional, con signo más, pasaron a ir primero, y los números coreanos quedaron como recurso. Esa misma mañana entraron treinta plantillas en inglés para autónomos: facturas con IBAN, presupuestos, una respuesta que te calcula la diferencia horaria.

El 25 de abril dejé escrito para quién era todo esto. El commit dice que la app se pasaba por completo a un solo objetivo, los «nómadas digitales no nativos», en el readme, la web, el tutorial y los datos iniciales. Cuatro días después, el idioma base de la app cambió de coreano a inglés.

## La cuenta que se convirtió en teléfono

Esto es lo que la reorganización hizo con un puñado de cosas corrientes. Copié en un pequeño script las reglas de detección de tres versiones del código y pasé las mismas diez entradas por cada una.

![Diez entradas clasificadas antes del 22 de abril, el 22 de abril y el 7 de mayo]({img}/classify.png "Las reglas están copiadas del código de cada fecha y ejecutadas con las mismas entradas. Los números son ejemplos, no son de nadie.")

La columna central es el código tal como lo dejé el 22 de abril. Las reglas nuevas eran buenas en aquello a lo que las había apuntado. Un IBAN alemán, un código bancario y un código postal de Londres se reconocían, cuando antes eran texto sin más. Los teléfonos con prefijo de país, que las reglas antiguas leían como cuentas bancarias, pasaron a ser teléfonos.

En casa eran peores. Para llevarse bien con teléfonos de cualquier lugar, la nueva comprobación de teléfonos aceptaba cualquier serie de 10 a 15 dígitos, y yo la había colocado justo delante de la de cuentas bancarias. Un número de cuenta coreano como 1234-56-789012 tiene doce dígitos. Así que nunca llegaba a la comprobación de cuentas. Era un teléfono, con una confianza de 0,55, justo por encima de la línea bajo la cual la app prefiere no decir nada.

El arreglo llegó el 7 de mayo. El commit lo dice claramente: la detección de teléfonos se había estado quedando con todos los números de 10 a 15 dígitos, así que las cuentas de 12 y 13 dígitos nunca llegaban al detector de cuentas. Partí en dos la comprobación de teléfonos. Primero va una estricta, que solo acepta lo que es claramente un teléfono: un signo más y un prefijo de país, o un patrón coreano de móvil o de fijo. Luego les toca a las cuentas. Solo después, una comprobación más laxa recoge los números largos que queden.

La matrícula y la dirección de Seúl de las últimas filas no volvieron. Fueron el precio del cambio de abril, y el detector sigue sin intentar adivinarlas.

## Devolver el país

No esperé al 7 de mayo para empezar a dar marcha atrás. El 30 de abril, ocho días después de quitar la detección coreana, añadí categorías iniciales que dependían de dónde decía tu teléfono que estabas.

![Categorías iniciales de Corea, Indonesia, Estados Unidos, Brasil y el resto]({img}/seeds.png "Del commit del 30 de abril. Catorce regiones tenían su propia lista. Estas son cuatro de ellas y la lista de recurso.")

Un teléfono configurado en Corea recuperó como categorías el número de registro de residente, el número de registro de empresa, el código de aduanas y la matrícula, una semana después de que el detector dejara de buscar matrículas y tres meses después de que las dos primeras se hubieran quitado por ser específicas de Corea. Indonesia recibió sus números fiscal y de identidad. Solo un teléfono para el que la app no tenía lista recibía IBAN e IVA, bajo un comentario que llamaba a ese recurso «nómada global».

El 11 de mayo los ejemplos de uso de la app se reescribieron idioma por idioma. Los coreanos pasaron a ser dividir una cuenta, enviar dinero con apps de pago coreanas, un mensaje de ausencia y una dirección de entrega. Los ingleses se quedaron con los autónomos.

Y el 30 de mayo se fue todo. El commit quitó a la vez las listas por país y las listas por perfil. Las instalaciones nuevas empezaban con la lista de categorías vacía, y tú hacías las tuyas.

## Preguntar quién eres

Entre esas dos fechas hubo otra cosa que probé, y duró más que las demás.

El 6 de mayo el primer uso ganó un segundo paso. Después de configurar el teclado, se te preguntaba qué tipo de usuario eras. Había cuatro respuestas: nómada digital o autónomo, oficinista, estudiante y general. El commit llama al nómada el primer objetivo y la opción por defecto, y así aparecía, ya elegido.

![Cuándo preguntaba la app quién eres, en tres versiones]({img}/ask.gif "La versión de mayo preguntaba justo después de configurar el teclado. La de agosto esperaba. La de septiembre no pregunta.")

El 27 de agosto moví la pregunta y cambié la respuesta que venía elegida. El commit da dos motivos, y los citaré de cerca, porque son el giro de esta historia.

El primero era el momento. En la primera pantalla nadie sabe la respuesta. Todavía no has usado la app, así que no puedes saber qué le hará a tu pantalla elegir «nómada digital» o «estudiante». Y, sobre todo, todavía no sabes qué es la app. Así que la pregunta pasó a esperar a que terminara el tutorial y a que hubieras guardado dos fragmentos o creado una categoría. Llegaba como una hoja que podías apartar deslizando, nunca durante el tutorial, y una sola vez, hicieras lo que hicieras con ella.

El segundo era la opción por defecto, que pasó de nómada a general. El commit dice que el nómada era la situación de quien la hizo, el hecho de que esta app nació de transferencias internacionales y visados, y no la situación de quienes la usan. La mayoría de la gente que la abría por primera vez venía a poner un número de teléfono y una dirección. Si les enseñas IBAN y números de pasaporte, pensarán que la app no es para ellos.

Al día siguiente falló una prueba. Se había escrito para mantener en su sitio la decisión antigua, y todavía esperaba al nómada. Le cambié el nombre y escribí al lado por qué la opción por defecto tiene que ser la amplia.

## No preguntar

La pregunta duró tres semanas más. El 18 de septiembre la borré.

Ahora la app deduce qué tipo de usuario eres a partir de lo que ya has guardado, y solo cambia lo que enseña primero. Un IBAN o un código SWIFT apuntan en una dirección, un número fiscal en otra, una dirección o un número de seguimiento en una tercera. Cuentan las palabras de tus títulos, cuentan los huecos de tus plantillas y también los nombres de las categorías que has creado. Los ejemplos que puso la app no cuentan, y no lee el contenido de los fragmentos seguros. Un tipo tiene que llegar a cuatro puntos y tener al menos una vez y media lo del siguiente para que la app esté segura. Hasta entonces, eres general.

Una instalación nueva empieza siempre como general. Si más adelante la app se equivoca, la página de ajustes que muestra su suposición también enumera los indicios que usó, y te deja elegirlo tú.

La nota de diseño es firme en una cosa más. Decida lo que decida la app, cambia el orden en que se muestran las cosas. No cambia lo que puedes hacer ni lo que cuesta nada.

## Lo que quedó del nómada

El detector de IBAN sigue en lo alto de la lista, con suma de control y todo. Si pegas uno, la app sabe qué es. Simplemente no da por hecho que tengas uno.

![A quién apuntaba la app, de febrero a septiembre]({img}/who.png "Cada línea es un commit. Las azules apuntan a un objetivo. Las verdes vuelven a quien tiene el teléfono en la mano.")

Mirando ahora esa lista, las líneas azules son todas decisiones que tomé sobre la gente antes de que llegara. Las verdes son la app aprendiendo a mirar lo que de verdad tiene delante. El número de cuenta del primer párrafo era un problema de línea verde que yo resolví con un cambio de línea azul.

Si quieres ver qué piensa [ClipKeyboard]({app}) de tus propios números, guarda uno y mira qué icono le pone. Debería ser el aburrido y correcto.
