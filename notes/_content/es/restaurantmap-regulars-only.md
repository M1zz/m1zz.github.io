---
title: Los restaurantes que no estaban
description: Durante casi un año, la pestaña Picks de mi app de restaurantes recomendó sitios que no existían, con puntuaciones sacadas al azar. Esto es lo que la sustituyó.
---
Pongamos que has guardado dos sitios de sushi y les has puesto cinco estrellas a los dos. Hasta el 20 de noviembre, mi app tenía una pestaña llamada Picks (recomendaciones) que te sugería algo nuevo. Sushi Omakase, en Mapo-gu, Seúl. Valoración prevista, 4,6. Coincidencia del 90 %. Recomendado por 23 usuarios con gustos parecidos.

No había ningún Sushi Omakase en Mapo-gu. No había 23 usuarios. Si tocabas para actualizar, volvía el mismo nombre con otro distrito, otra coincidencia y otra multitud de gente que estaba de acuerdo contigo.

Hago [Insaeng Matjip]({app}), un mapa y diario de los restaurantes de tu vida. Guardas sitios, registras tus visitas y, con el tiempo, la app se va haciendo una idea de dónde comes de verdad. Esto trata de la pestaña que fingía saber más que eso, y de lo que puse en su lugar.

## De qué estaba hecha la pestaña Picks

La pestaña estuvo en la app desde la primera versión, en diciembre de 2025. Esperaba hasta que hubieras valorado cinco visitas y dado a un sitio, al menos, cuatro estrellas o más. Entonces tomaba tus tres tipos de comida favoritos y producía hasta diez sugerencias.

Ese código lo borré, así que lo copié en un pequeño script y lo ejecuté tres veces con la misma lista guardada.

![Los números de la antigua pestaña Picks en tres actualizaciones de la misma lista]({img}/picks.gif "Recreado a partir del código eliminado. El diseño es mío, las reglas son de la app. Cada actualización saca números nuevos.")

Todos los números de esa pantalla salían de algún lado, y ninguno de los sitios era real.

![Cada elemento de la pantalla Picks y de dónde salía su valor]({img}/provenance.png "Leído en el código eliminado.")

Los nombres salían de una lista fija de cinco por tipo de comida, así que a todos los que les gustaba el sushi les tocaban los mismos cinco. La dirección era uno de cinco distritos de Seúl, elegido al azar. La valoración prevista era tu propia media para ese tipo de comida, empujada hacia arriba o hacia abajo al azar, hasta media estrella. Si tu media era cinco, podía prometerte un 5,4 sobre 5. El porcentaje de coincidencia mezclaba tres números aleatorios. Los «usuarios parecidos» eran un número al azar entre 8 y 25, y el número de reseñas era otro, entre 15 y 150.

Antes de mostrar nada de eso, la pestaña esperaba tres décimas de segundo. El comentario que hay encima de esa línea dice que la espera está ahí para que parezca un análisis de verdad.

Hasta había un botón para añadir una sugerencia a tu propia lista. Leyendo el código ahora, habría abierto una hoja en blanco, porque la sugerencia se borraba un instante antes que el formulario que la necesitaba. Puede que fuera lo más amable que hacía la pestaña.

## Encontrado de camino a otra cosa

No iba buscando esto. El 12 de noviembre quité Firebase, un conjunto de servicios de Google que la app ponía en marcha en cada arranque y no usaba nunca. Se fueron dieciocho paquetes, junto con otras dos pantallas de recomendaciones que no estaban conectadas a nada. La pestaña Picks no usaba Firebase. No usaba nada.

El 20 de noviembre, justo después de medianoche, quité la pestaña entera. Ese commit borra más de mil líneas de un solo archivo.

Quitarla fue fácil. Lo difícil era para qué debía servir el hueco. La nota de diseño que escribí esa misma noche empieza con una idea. Contar los sitios a los que alguien vuelve, no los que dice que le gustan.

## Contar días en lugar de preguntar

Hasta entonces, quienes tenían el plan de pago podían elegir sus seis mejores restaurantes y numerarlos. Nada impedía que dos sitios fueran los dos el número uno. Diez minutos antes de que se fuera la pestaña Picks, eso también había desaparecido. Ahora la app lo deduce de los días que has ido.

- **Went Back** (volviste): dos días distintos.
- **Regular** (habitual): cuatro días distintos.
- **Lifetime Favorite** (favorito de tu vida): un habitual al que sigues yendo desde hace más de seis meses, y al que has ido en los últimos 90 días.
- **Former Regular** (antiguo habitual): un habitual al que no has ido en más de un año.

Cada día cuenta una vez. Si registras la comida y la cena en el mismo sitio, o registras dos veces la misma visita, sigue siendo un día.

![Siete historiales de visitas inventados y el nivel que la app le da a cada uno]({img}/levels.png "Cada punto es una visita registrada. Los puntos grises son registros de más en un día que ya contaba.")

Anoté de dónde salieron los números, porque no hay un estándar del sector para «habitual». Dos es donde volver pasa a ser una elección, ya que menos de la mitad de los clientes que pisan por primera vez un restaurante con servicio de mesa regresan alguna vez. Cuatro viene de un estudio de fidelidad que encontró que las visitas se afianzan después de la cuarta. Mi nota dice también que el estudio eran datos propios de una empresa y que nunca vi la muestra. Contar un día una sola vez está tomado de una app de registro de visitas que hacía lo mismo.

Los seis mejores siguen existiendo. Ahora se llaman My Michelin, y los rellena la app. Primero el nivel más alto, luego más días, luego mejor media, luego la visita más reciente. Dos sitios no pueden compartir un puesto.

![La página de un restaurante con Lifetime Favorite y el n.º 1 de My Michelin]({img}/app.png "De los datos de muestra de la app. Esa corona no la escribió nadie.")

## Reseñas que solo pueden escribir los habituales

En el antiguo hueco de la pestaña puse Regulars' Reviews (reseñas de habituales). Solo puedes publicar sobre un sitio cuando ya eres habitual, cuatro días distintos. Una reseña muestra el sitio, cuántas veces has ido, durante cuántos meses, tu media de estrellas, una línea y un apodo. No muestra tus fechas, tus fotos ni tus notas.

Como se iban a leer entre desconocidos, vino con lo que necesita un tablón público, casi todo la primera noche y el resto al día siguiente. Puedes denunciar una reseña o bloquear a quien la escribió. Lo que denuncien tres personas distintas desaparece para todos. También hay un interruptor que puedo accionar desde fuera de la app para apagar el tablón entero sin mandar una actualización.

Sobre el papel era lo contrario de la pestaña Picks. Cada reseña vendría de alguien que de verdad había estado allí, al menos cuatro veces.

## Una habitación vacía

Al día siguiente miré la pestaña como quien usa la app por su cuenta.

Si el tablón todavía no estaba abierto, la pantalla entera decía que las reseñas se estaban preparando. Si estaba abierto y nadie había publicado, la pantalla entera decía que aún no había reseñas, y que antes hacían falta cuatro visitas a un sitio. En los dos casos era una pestaña sin nada dentro. Había cambiado contenido inventado por un vacío honesto, y para alguien que come por su cuenta lo segundo no era mucho más útil que lo primero.

A las 13:47 de ese día la pestaña recibió una mitad superior que es tuya. Ahí están tus sitios habituales, con una pregunta debajo de cada uno, «Why do you keep coming back?» (¿por qué sigues volviendo?). Lo que escribas se queda contigo a menos que actives la publicación. Debajo vienen los sitios a los que les falta poco, con dos o tres visitas, y cuántas más hacen falta. Las reseñas de otras personas pasaron a una sección propia más abajo, y sea cual sea su estado, que no haya, que estén cargando o que fallen, se dice dentro de esa sección y no en toda la pantalla.

A las 15:12 de esa misma tarde fui un paso más allá. Si el tablón público no está abierto, la sección de reseñas de otras personas no aparece en absoluto, y tampoco el interruptor para publicar. Una caja de «próximamente» no ayuda a nadie que esté cenando ahora.

![La pestaña de reseñas el 20 de noviembre, dos veces el 21 y con el modo privado activado]({img}/tab.png "Dibujado a partir del código de cada día, no son capturas.")

Ese mismo día, más tarde, reescribí la descripción del App Store en los 24 idiomas. La antigua seguía prometiendo seis favoritos elegidos a mano y un gráfico de radar de tus gustos, que ya no existían. También dejé fuera las reseñas públicas, porque aún no estaban abiertas.

## Un diario, no un sitio de reseñas

Entonces llegó una pregunta. ¿Se podía usar la app como un diario de comidas privado, en lugar de una app pública como Yelp?

El 25 de noviembre añadí un ajuste llamado Private Mode (modo privado). Actívalo y la pestaña de reseñas desaparece de la barra, y el interruptor para publicar desaparece de todo lo que escribes. La línea que guardas para cada sitio habitual se queda donde estaba. La nota al pie del ajuste dice el resto con claridad: tus registros se guardan en el dispositivo de todos modos.

La descripción de la tienda empieza ahora por ese mismo punto, en todos los idiomas. Es un diario que se queda en tu teléfono, y las reseñas solo se hacen públicas cuando tú lo eliges.

## Qué hay ahora

Tus niveles, My Michelin y las reseñas están todos en la versión gratuita. Los dejé abiertos a propósito. Mi nota dice que ahí está el sentido de la app, y que un tablón de reseñas solo tiene algo que leer si mucha gente puede publicar.

Que veas o no las reseñas de otras personas depende de ese interruptor de fuera, y puede apagarse sin actualización si algo sale mal en el tablón. La parte de arriba no depende de nadie. Son tus propios habituales, en el orden en que se los han ganado tus visitas, cada uno con una línea en tus propias palabras.

Nadie volverá a predecirte un 5,4. [Insaeng Matjip es gratis]({app}) para tus primeros 30 restaurantes. Vuelve a uno de ellos tres veces más y mira qué dice.
