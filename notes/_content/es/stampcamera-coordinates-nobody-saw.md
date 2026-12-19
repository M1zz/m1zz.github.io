---
title: Guardé coordenadas que nadie vio jamás
description: Durante cuatro meses mi app de stickers anotó exactamente dónde ponías cada sello en la página, y luego lo dibujó en otro sitio. Descubrirlo cambió mi forma de hacer limpieza.
---
Entre junio y octubre, si colgabas un sello en una pared de mi app, la app anotaba dónde estaba tu dedo. No más o menos. Guardaba la página y dos números, cuánto a lo ancho y cuánto hacia abajo, y mis pruebas comprobaban esos números hasta el cuarto decimal. Sobrevivían a los reinicios. Se guardaban en el disco todas las veces.

Después la pared dibujaba tu sello en el siguiente cuadro vacío, en el orden en que lo habías añadido, como si nunca hubieras tocado la página.

Hago [Punching]({app}), una cámara que recorta stickers de lo que ve. Disparas, obtienes un sticker y va a un libro de stickers que también sirve como paquete de stickers en Mensajes. Esto trata de los libros y las paredes, y de la semana de junio en que no conseguía decidir qué era una página.

## Cinco palabras para una sola cosa

La primera versión, del 7 de junio, tenía una sola pantalla para todo lo que habías hecho. Su título era "Mi colección". Al día siguiente añadí libros, así que los sellos iban a un libro de sellos. Al otro añadí paredes. Una pared, que la app llamaba exposición, era donde colgabas los sellos que más te gustaban, elegidos de un abanico de cartas que podías pasar como una mano de hwatu, las cartas coreanas de flores.

La pantalla que reunía los libros y las paredes se llamaba la reunión. Son cuatro palabras en tres días, y no había terminado. Entonces la app solo estaba en coreano, así que las palabras de abajo son traducciones mías.

![Cinco palabras para un grupo de sellos, con las fechas en que aparecieron y lo que les pasó]({img}/words.png "Contado a partir de los textos de la propia app, commit a commit. Cuatro de ellas ya no están.")

La más extraña es "colección". El 9 de junio todavía significaba todos tus sellos. Había un botón que decía "volver a la colección", es decir, salir de la pared y regresar a casa. En la madrugada del 10 de junio las exposiciones habían cambiado de nombre, y "colección" quería decir una pared. La misma palabra se había cambiado de bando en menos de un día.

Más tarde esa mañana, un selector en la parte de arriba dividió en dos la pantalla de la reunión, con los libros a un lado y las colecciones al otro. El 12 de junio los libros de sellos pasaron a ser libros de stickers. La palabra coreana significa algo así como una caja para coleccionar, y la versión en inglés de la app lo llama libro. Además, los sellos dejaron de salir del libro cuando los colgabas en una pared, así que una pared se volvió más parecida a una lista de reproducción que a una estantería.

Desde entonces y hasta octubre la app tuvo en pantalla tres palabras para las maneras de agrupar stickers. Los libros de stickers, las colecciones y la pantalla de la reunión, que mostraba ambos.

## Cinco disposiciones en menos de tres días

Las palabras eran la parte que se veía. Por debajo, la pared cambiaba de forma aún más rápido.

![Cinco maneras en que la pared colocó los sellos entre el 9 y el 11 de junio]({img}/layouts.png "Cada una sale de un commit. Las horas son las del commit.")

El 9 de junio una pared era una lista. Arrastrabas los sellos arriba y abajo para cambiar el orden, y eso era todo.

A primera hora del 10 de junio pasó a tener doce huecos por página, tres a lo ancho y cuatro a lo alto. Un hueco podía estar vacío, así que podías dejar espacios. Podías intercambiar dos sellos. Siempre había una página en blanco después de la última, esperando.

Justo pasada la medianoche del 11 de junio los huecos desaparecieron, y la pared se convirtió en una página libre. Elegías un sello del abanico, lo mantenías en la mano y tocabas en cualquier sitio para dejarlo. Cada sello guardaba ahora un número de página, una x y una y. Treinta y seis minutos después añadí un selector en cada pared, para poder elegir entre libre y ordenada.

Esa tarde, a las 17:49, quité la disposición libre. Todas las paredes volvieron a ser de tres por cuatro, en orden. El commit dice "disposición libre eliminada" y nada más. El mismo commit también sustituyó la animación de pasar página por un simple deslizamiento, y pasó el arrastre de los sellos a una pulsación larga porque chocaba con el deslizamiento. No sé si esa fue la razón. El registro no lo dice.

Lo que el registro sí muestra es lo que no quité.

## La parte que dejé atrás

Quitar una disposición libre debería significar quitar las posiciones libres. Quité el código que las dibujaba. Dejé el código que las guardaba.

Así que desde la tarde del 11 de junio la pared funcionaba de este modo. Tomabas un sello y tocabas un punto de la página. La app tomaba ese punto, lo mantenía dentro de los márgenes y lo anotaba. Luego dibujaba todos los sellos en el orden en que habían llegado, doce por página, y tu punto no volvía a leerse nunca.

![Cinco toques a la izquierda, guardados con sus posiciones, y cinco sellos a la derecha, dibujados en orden]({img}/tapped.gif "Los mismos cinco sellos con las reglas reales de la app. El sello 3 se tocó justo en el borde y se guardó un poco más adentro.")

Iba incluso más lejos. Si colgabas un sello desde un menú, sin tocar ningún punto, la app se inventaba uno. Ponía el primero más o menos a un tercio del camino y cada uno de los siguientes un poco más abajo y a la derecha, para que no quedaran exactamente unos encima de otros. Nadie los vio nunca colocados en ninguna parte.

El número de página corrió la misma suerte. Deslizabas hasta la tercera página, tocabas, y el sello quedaba archivado en la página tres. La pared lo dibujaba después del último sello, estuviera donde estuviera.

Nada de esto rompía nada, y por eso duró. Nada se cerraba. El orden era correcto y los sellos estaban ahí. Las pruebas estaban en verde, porque preguntaban si las posiciones se guardaban y se volvían a cargar bien, y así era. Ninguna preguntaba si algo en la pantalla las usaba.

## Encontrarlo en octubre

No lo encontré mirando la pared. Lo encontré intentando hacer la app más pequeña.

El 21 de octubre me senté a escribir una página sobre para qué sirve Punching. Es una cámara para stickers que se mueven, y cada función tiene que ayudar con uno de tres trabajos. Arrancas un sticker, lo guardas y lo usas. Lo que no encajara debía esconderse en los ajustes, volverse automático o eliminarse. La misma página tiene una tabla de palabras. Una columna son las palabras que la gente puede ver, y la otra, las que hay que dejar de usar. "Colección", "exposición", "reunión" y "libro de sellos" están todas en la segunda columna.

Eso significaba que las paredes tenían que entrar en los libros. Antes de mover nada tenía que saber qué guardaba una pared que no guardara un libro. Así que revisé lo que de verdad se almacenaba y lo que de verdad se dibujaba, y escribí la respuesta en el plan en una línea. Las colecciones solo guardan x e y, y la pantalla las dibuja en orden, de tres por cuatro.

Esa única frase decidió el resto. Si las posiciones se hubieran usado, meter las paredes en los libros habría supuesto tirar las composiciones de la gente, y antes habría necesitado una página libre en los libros. Como no se usaban, no había nada que tirar. Lo que una pared te daba de verdad eran dos cosas. Una era el papel detrás de los sellos, que venía en diez estilos. La otra era un orden elegido a mano por ti.

## Pasar las paredes a los libros

La actualización lo hizo una sola vez, la primera vez que se abrió la nueva versión.

![El antiguo archivo de paredes junto al nuevo archivo de libros y la copia renombrada]({img}/files.png "Lo que hace la app con el archivo antiguo. Los nombres de los campos son reales, los valores son un ejemplo.")

Cada pared se convirtió en un libro de stickers con el mismo nombre. Si ya tenías un libro con ese nombre, al nuevo se le añadía la palabra "colección" entre paréntesis. Los stickers de esa pared pasaron a él, porque los habías elegido a mano, y esa era la elección que había que conservar. El papel y el orden se vinieron. Las páginas, las x y las y, no.

Luego el archivo antiguo se renombró, no se borró. Sigue ahí, en cada teléfono que tuvo paredes, con otro nombre, y ninguna parte de la app lo lee. Lo dejé para que la mudanza pudiera deshacerse a mano si me había equivocado en algo.

Lo que puedes hacer ahora está en un solo menú. En cualquier libro, "Decorate Freely" (decorar a tu gusto) te deja elegir el papel y mantener pulsado un sticker para arrastrarlo a otro lugar del orden. "In order taken" (por orden de captura) lo devuelve a como los tomaste. Eso es todo lo que hacía una pared en realidad, en el lugar donde ya estabas. Cambiar el orden forma parte hoy del plan de pago Plus, pero un orden que vino de una pared se queda como estaba, tengas el plan que tengas.

El mismo día desapareció la pantalla de la reunión, junto con la pestaña de colecciones, la pared, el abanico de cartas, la hoja para crear una colección nueva y el botón de cada sticker que lo colgaba en una pared. Los filtros de un libro pasaron de seis a cuatro. Diecinueve pruebas sobre paredes se sustituyeron por once sobre decorar y mover. Al volver desde un libro, ahora llegas a tu lista de libros y no directamente a la cámara, así que siempre sabes dónde estás.

![Un libro de stickers de hoy, de tres por cuatro sobre papel crema]({img}/book.png "Un libro de stickers de hoy. Los stickers están recortados de fotos de ejemplo.")

## Adónde fue la página libre

No fingí que la idea fuera mala. Pegar cosas donde te apetezca, un poco torcidas, es casi toda la gracia de un libro de stickers de papel. Así que entró en la lista de funciones que la app anuncia como próximas, con palabras sencillas: pegar en cualquier parte de una página. Tiene su propio nombre en el código y sigue marcada como planeada.

Cuando vuelva, no volverá como un número que nadie lee. Tiene que empezar por lo que ves, porque la última vez empecé por lo que se guardaba.

Esa es la lección que saqué, y es pequeña. Una prueba que comprueba que algo se guardó no es una prueba de que importara. Durante cuatro meses tuve una función completa por debajo y ausente por arriba, y todo lo que usaba para comprobar mi trabajo decía que estaba bien.

Hacer stickers, guardarlos en libros y enviarlos es gratis en [Punching]({app}). Lo que un libro guarda ahora sobre una página es el papel y el orden, y puedes ver los dos.
