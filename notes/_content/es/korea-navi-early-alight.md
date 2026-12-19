---
title: Para una app de metro, el error peligroso es adelantarse
description: Mi guía del metro cuenta las paradas por ti. Pasé semanas haciendo que la cuenta no se quedara atrás del tren, hasta que vi que el riesgo de verdad era que se adelantara.
---
Una app de metro que te cuenta las paradas puede equivocarse en dos direcciones. Si va una estación por detrás, se abren las puertas, ves en la pared el nombre de tu estación y te bajas mientras el teléfono todavía se está poniendo al día. Si va una estación por delante, el teléfono te dice que es esta, sales, y el tren te deja en un andén del que nunca has oído hablar.

El primer error no te cuesta nada, y el segundo te cuesta un tren. Durante casi un mes trabajé en esta app como si fueran el mismo error.

[Korea Navi]({app}) guía por el metro a quienes visitan Corea. Eliges dos estaciones, te dice qué tren tomar y, una vez dentro, te va siguiendo y te avisa antes de tu parada. Este texto trata de ese seguimiento: cómo cuenta la app, qué pasó cuando me di cuenta de hacia qué lado se inclinaba, y cuántos intentos hicieron falta para decir «puede que me equivoque» en una pantalla pequeña.

## Contar con el reloj

La primera versión de la cuenta, la del 27 de mayo, era aritmética. Tocas un botón al subir. El horario dice cuánto dura el trayecto, así que la app lo divide entre el número de paradas y avanza una estación cada vez que pasa esa cantidad de segundos. Si no hay horario para el trayecto, usa dos minutos por parada.

Funciona en cualquier sitio, y eso importa bajo tierra, donde no hay GPS. También es ciega. No tiene ni idea de si el tren se mueve.

Hasta ahí sí llegaba yo, así que esa misma versión te dejaba tocar la estación actual para corregirla. Nada en la pantalla decía que pudieras hacerlo.

## Contar con el movimiento

Al día siguiente el reloj tuvo compañía. El GPS podía decir la estación en los tramos al aire libre, y el sensor de movimiento del teléfono contaba las paradas bajo tierra. Un tren que arranca y frena es un ritmo que notas con los ojos cerrados, y un teléfono también puede notarlo. El 7 de junio reescribí esa parte. Tomaba muestras del movimiento 25 veces por segundo, en lugar de 5, y seguía dos estados, parado y en marcha. Cada vez que la marcha se convertía en parada durante el tiempo suficiente, contaba una estación.

El 18 de junio conecté una cuarta fuente, los datos de trenes en tiempo real de la ciudad, y mezclé las cuatro. Vale la pena volver a leer ahora la lista de reglas de seguridad de ese día. La cuenta nunca retrocede, y nunca pasa de tu parada. El sensor de movimiento puede ir como mucho dos paradas por delante del reloj, por si cuenta baches como estaciones. Y cuando los datos en tiempo real están conectados, nada puede pasar más de una parada de la última estación que hayan confirmado.

Todas esas reglas tratan de no adelantarse. Escribí cuatro protecciones contra una misma dirección y aún no había dicho en voz alta que esa era la dirección que importaba.

## La pantalla rodeaba la protección

Había un agujero, y no estaba en la cuenta. Estaba en la última línea antes de que el número llegara a la pantalla.

El contador hacía toda su mezcla cuidadosa y entregaba una estación. Entonces la pantalla la comparaba con la estimación del reloj a secas y mostraba la que fuera más adelantada. Esa comparación era del 28 de mayo, cuando el reloj era lo único que seguro estaba en marcha, y estaba ahí para que la cuenta nunca retrocediera. Con las protecciones puestas, significaba que el reloj podía pasar por delante de ellas como si nada.

Tomé las dos versiones de la regla y las apliqué al mismo tren imaginario. Seis paradas, dos minutos cada una según el horario. Después de la segunda parada, el tren se queda detenido cuatro minutos.

![La posición de un tren retrasado a lo largo de dieciséis minutos, con la estación que mostraban la regla del 18 de junio y la del 19 de junio]({img}/rules.png "Las dos reglas están copiadas del código de la app y aplicadas a un trayecto inventado. Se supone que los datos en tiempo real están conectados y que la cuenta por movimiento es perfecta. El gris es el tren real.")

Con la regla del 18 de junio, la pantalla dice «Get off now!» (bájate ahora) en el minuto doce. El tren está en la cuarta parada de seis. Le faltan otros cuatro minutos para llegar a la tuya.

La protección y el camino que la rodeaba convivieron unas doce horas. A las tres de la madrugada del 19 de junio la pantalla dejó de cuestionar al contador, y la nota dice por qué: el reloj ya no cuenta de más un tren retrasado. El mismo cambio hizo que la cuenta reaccionara en el instante en que se notaba una parada. Antes solo miraba cada 30 segundos.

## Una por delante sigue siendo el andén equivocado

Vuelve a mirar la línea azul. Es mejor, y sigue yendo adelantada. La protección permite una parada de margen, así que, en un tren lo bastante retrasado, la versión arreglada anuncia tu estación mientras estás sentado en la anterior.

Nueve horas y media después escribí la frase por la que debería haber empezado. Es la primera línea de la nota de esa tarde: contar de más, que la app vaya por delante del tren, es el modo de fallo peligroso.

No podía hacer que la cuenta fuera segura. Lo que sí podía hacer era ordenar las fuentes según lo que son capaces de saber.

![Las cinco fuentes de posición, tres que pueden confirmarla y dos que solo pueden estimarla]({img}/sources.png "La división que hace el código cuando decide si una posición está confirmada.")

El reloj y el sensor de movimiento funcionan en todas partes, y los dos están adivinando. Las otras tres se pueden contrastar con el mundo. Así que até a ellas la parte ruidosa del aviso. Una parada antes de la tuya, el teléfono daba una vibración de advertencia y sacudía la tarjeta pasara lo que pasara. Desde el 19 de junio lo hace solo si la posición está confirmada. Si la app va a ojo, recibes un toque leve, y la tarjeta lleva una línea más.

![La tarjeta de la última parada con la posición confirmada y con la posición estimada]({img}/cards.png)

«Check the station name before getting off» (comprueba el nombre de la estación antes de bajarte) le pasa el trabajo a algo que nunca se equivoca, el cartel de la pared. Bajo tierra, hasta que se oye un anuncio o responden los datos en tiempo real, la línea naranja es la que muestra la tarjeta. Ahí abajo la app está adivinando, y lo dice.

## Cuatro maneras de decir «corrígeme»

Una cuenta que nunca retrocede tiene un precio. Si se adelanta, se queda adelantada, y lo único que puede traerla de vuelta eres tú. Así que la corrección que desde mayo estaba escondida detrás de un toque pasó de repente a importar.

![Cuatro versiones de la tarjeta de la estación actual, cada una con la corrección mostrada de otra manera]({img}/tries.png "Redibujadas a partir del código de cada uno de los cuatro guardados. El texto es el de la propia app.")

Poco después de la medianoche del 21 de junio le di una línea propia en la tarjeta: no estás aquí, toca para cambiar de estación. Así se podía encontrar. También hacía que en todos los viajes, incluidos aquellos en los que la app estaba segura, la tarjeta llevara una frase que insinuaba que podía estar equivocada.

Quince minutos después volví a quitar la línea. La app ya valoraba su propia confianza, y ya tenía un aviso para cuando era baja. Así que la tarjeta ahora se pone naranja solo cuando la app no tiene más que el reloj para guiarse. Cuando está segura, la tarjeta está limpia.

Eso dejaba otro problema. La confianza puede volver en un instante, cuando la cuenta por movimiento coincide o llega una posición del GPS, y el naranja desaparecía de golpe con ella. El 22 de junio eso cambió, y la nota da la razón: el viajero debería poder ver cómo se va.

![El borde naranja alrededor de la tarjeta de la estación encogiéndose a medida que la posición se afirma]({img}/drain.gif "En la app tarda 1,6 segundos en vaciarse. Dibujado a partir del código.")

Se vacía como una cuenta atrás, así que puedes ver cómo se marcha. Ese mismo día añadí a la tarjeta un botoncito con un pin, para que la corrección esté ahí también en un viaje con confianza.

## La cuenta estaba bien y las palabras estaban mal

Y en diciembre alguien escribió sobre un viaje en el que la cuenta había sido correcta.

Una parada antes de la tuya, la tarjeta se pone roja y da su advertencia. Lo que ponía era «Get off at the next stop» (bájate en la próxima parada). La tarjeta cambia en el momento en que el tren llega a la estación anterior a la tuya. Así que imagínalo: el tren frena, se abren las puertas, el teléfono vibra y una tarjeta roja dice que te bajes. Se leía como una orden de bajarte ahí mismo y en ese instante.

![El mismo momento en la estación anterior a la tuya, con la frase antigua y la nueva]({img}/words.png "Las estaciones son un ejemplo de la línea 2. Las frases son las de la app, antes y después.")

Me había pasado junio asegurándome de que la app no hiciera bajar a nadie una estación antes por contar mal. Esto lo conseguía con una cuenta correcta y seis palabras corrientes.

El 4 de diciembre la frase pasó a ser «One more stop to go» (falta una parada), en los 24 idiomas y en el reloj. Dice lo que hay que hacer en ese momento, que es quedarse en el tren.

Solo he cambiado las palabras. La vibración sigue llegando en ese mismo instante, con las puertas abiertas, y aún no he viajado con ella para ver si todavía se siente como si te mandaran salir. Está en mi lista.

## Lo que hace ahora en un viaje

El código que cuenta es el del 19 de junio. Sigue tomando la mejor de cinco fuentes, sigue negándose a retroceder y sigue sin poder prometer que no va una por delante en un tren lento. Lo que cambió es lo segura que suena la pantalla. Una posición confirmada recibe el aviso completo. Una suposición recibe un toque y la petición de que leas el cartel.

Buscar una ruta y ver qué tren tomar es gratis en [Korea Navi]({app}). Los avisos para bajarte son gratis en tus tres primeros viajes y después son una compra única. Sea cual sea la tarjeta que te salga al final, el nombre de la estación está en coreano, para que puedas ponerlo al lado del de la pared.
