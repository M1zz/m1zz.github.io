---
title: Igualar la altura del teclado del sistema empeoró el mío
description: En un iPhone, un teclado no puede preguntar cuánto mide el que viene de serie. Encontré la manera de medirlo, lo igualé al punto y aplasté mis propias teclas.
---
En un iPhone 15, el teclado que viene de serie ocupa 336 puntos de una pantalla que mide 852 de alto. Cualquier app puede averiguarlo. Se lo dicen cada vez que aparece el teclado. El único tipo de programa que no puede averiguarlo es otro teclado.

Yo hago [ClipKeyboard]({app}), que es uno de esos. Guardas lo que escribes una y otra vez y se convierte en teclas que puedes pulsar dentro de cualquier app. Cuando cambias a él desde el teclado de serie, los dos deberían parecer del mismo teléfono. Durante mucho tiempo no fue así. El mío tenía otra altura, y al aparecer daba un salto visible.

Tardé desde finales de agosto hasta mediados de noviembre en decidir cuánto debía medir. La parte de la que menos orgulloso estoy son las diez horas en que tuve la respuesta exacta.

## Un número de una barra que ya no estaba

La altura era una constante, 254. El comentario de al lado explicaba la suma: 200 para la zona principal, más 54 para una barra en la parte de abajo. La barra se había quitado un tiempo antes. Lo decía el comentario de la función siguiente. Sus 54 puntos se habían quedado dentro del número.

El salto tenía su propia causa. Yo había pedido los 254 con educación, con una prioridad que iOS puede aplicar más tarde. Así que iOS levantaba primero el teclado a la altura que él elegía, luego se fijaba en mi petición y animaba el paso de una a otra. Cada vez que aparecía, el teclado mostraba por un momento una altura mejor y después se deslizaba hasta la mía.

En el código ya había una línea marcada como la que evitaba esto. Conocía el síntoma. No había encontrado el motivo.

La segunda mitad fue fácil de arreglar: pedirlo con firmeza, y el primer diseño ya es el definitivo. La primera mitad necesitaba el número real, y un teclado no tiene a quién preguntar.

## El libro de cuentas

Un teclado no puede medir el teclado de serie. La app con la que viene, sí. La app es una app corriente y, cuando tocas un campo de texto en ella, aparece el teclado de serie e iOS informa de su tamaño.

Así que el 30 de agosto hice que la app anotara ese tamaño en un pequeño almacén que leen tanto la app como el teclado. Yo lo llamo el libro de cuentas. Guarda una línea por tamaño de pantalla y orientación, porque el mismo teléfono tiene un teclado muy distinto cuando está tumbado.

Rechaza los números en los que no puede confiar: la tira fina que sale cuando hay un teclado físico conectado, el teclado flotante de un iPad, cualquier cosa por debajo de un quinto o por encima de tres quintos de la pantalla. Escribí el motivo encima de esa comprobación. Un valor equivocado en el libro es peor que ningún valor, porque, una vez dentro, nada lo reemplaza.

Para quien todavía no ha abierto la app no hay nada en el libro, así que el teclado lo estima a partir de la altura de la pantalla.

No pude ver funcionar nada de esto. Ese día el simulador no quería sacar un teclado en pantalla, y la nota al final del commit lo dice: todavía sin comprobar en un teléfono real.

## Ochenta y cinco puntos que no podía ver

Esa noche, en un iPhone 17 Pro con iOS 26, mi teclado medía 89 puntos más que el de serie. Estaba más equivocado que antes de empezar.

La causa era algo que hace iOS 26. Antes, los teclados de terceros dibujaban su propia tecla del globo, la que cambia de teclado. Ahora es el sistema quien dibuja una fila con el globo y el micrófono, debajo de la vista del teclado y fuera de ella. A un teclado no se le dice cuánto mide esa fila. La forma habitual de preguntar por esos márgenes devuelve cero en todos los lados.

Así que lo medí desde fuera, fijándome en dónde quedaba la barra de direcciones de Safari. Cuando pedía 314,6 puntos, el teclado entero llegaba a 399,7. Sin pedir nada, iOS le daba a mi vista 268 y el total llegaba a 353,0. La diferencia era 85 las dos veces. Es una constante que se suma a lo que yo pida.

El libro guardaba la altura del teclado de serie entero, y yo la había estado pidiendo toda como parte mía. A la 1:31 de la madrugada del 31 de agosto resté los 85. Volví a medir, y la diferencia había bajado de 89 puntos a 4.

## Diez horas de tener toda la razón

El siguiente commit es de las 11:25 de esa misma mañana. Empieza con una frase entre comillas: el teclado ha quedado demasiado bajo, está aplastado.

![Las tres reglas de dos días de agosto, en tres teléfonos]({img}/rules.png "Las tres versiones de la regla, copiadas en un script. Las columnas central y derecha coinciden con la tabla que escribí esa mañana.")

La línea de debajo es la que recuerdo de toda esta historia. La cuenta estaba bien y la premisa estaba mal.

El teclado de serie gasta toda su altura en teclas. El mío no. Pone arriba una fila de pestañas de categorías, y los fragmentos se quedan con lo que sobra.

![La fila de categorías y las teclas de ClipKeyboard]({img}/rows.png "De la vista previa del teclado en la app.")

Dales a los dos teclados el mismo total, y solo el mío pierde una fila de teclas. Y para quien tenía el teléfono en la mano era peor que una fila, porque el día anterior el teclado medía 89 puntos de más. Acababa de ver desaparecer todo eso.

![En qué gastan su altura cuatro teclados en el mismo teléfono]({img}/spend.png "Una pantalla de 852 puntos. La línea marca el borde superior del teclado de serie.")

Así que la regla cambió de significado. Lo que me da el libro ya no es la altura de mi teclado. Es el espacio que el teclado de serie les da a sus teclas, y las mías reciben lo mismo. La fila de categorías va encima. Mi teclado acaba siendo más alto que el del sistema exactamente en esa fila, y decidí que así está bien, porque dibuja algo que el teclado del sistema no tiene.

Alrededor puse dos vallas: un mínimo, para que en un teléfono pequeño se vean siempre seis fragmentos, y un máximo del 55 por ciento de la pantalla, para que el teclado nunca tape donde estás escribiendo.

La estimación se equivocaba en la misma dirección. Para quien tenía el libro vacío yo había supuesto el 36 por ciento de la pantalla. Cuando puse en fila medidas reales de cuatro iPhone, iban del 37,1 al 41,3 por ciento. Mi cifra era más baja que todas ellas, así que esas personas habían tenido un teclado aplastado desde el primer segundo. Ahora es el 39 por ciento.

## Tres alturas y un control muerto

Dos semanas después dejé de intentar elegir una sola altura para todos. En los ajustes aparecieron tres opciones. Same as system (igual que el sistema) saca la fila de categorías de la parte de las teclas, así que el total coincide al punto con el teclado de serie y no hay nada que animar al cambiar. Standard (estándar) es la regla del 31 de agosto. Roomy (amplio) añade una fila más de teclas.

La coincidencia exacta que había aplastado a todo el mundo volvió como algo que eliges tú. Dos reseñas que había recibido, una que decía que el teclado era demasiado grande y otra sobre un cambio brusco de tamaño, pedían lo mismo.

Mientras lo conectaba descubrí que el ajuste antiguo que había en ese sitio nunca había hecho su trabajo. Era un control deslizante llamado altura de los botones. Su valor solo alimentaba el mínimo, y en cualquier iPhone reciente el mínimo no llega a entrar en juego. Podías arrastrarlo de un extremo a otro y el teclado no se movía ni un punto.

## El teclado que se medía a sí mismo

En agosto, encima del código que rellena el libro, había dejado una advertencia. Nunca ejecutes esto desde dentro del teclado. Se mediría a sí mismo, lo anotaría como la altura del sistema y luego construiría sobre su propia respuesta.

A finales de octubre estaba pasando eso, por un camino en el que no había pensado. La medición se hace en la app. Pero hay gente que no tiene activado ningún otro teclado. Cuando toca un campo de texto en mi app, el teclado que aparece es el mío. La app lo medía fielmente y lo apuntaba en el libro como el teclado del sistema. La vez siguiente, mi teclado tomaba esa cifra y le ponía encima su fila de categorías.

![El teclado creciendo cada vez que aparece, antes y después del arreglo]({img}/ledger.gif "La regla del libro de antes y después del 29 de octubre, ejecutada seis veces en una pantalla de 852 puntos.")

Crecía una fila cada vez que aparecía, hasta topar con el máximo. Por eso el teclado era más alto para quien no tenía un segundo teclado que para quien sí lo tenía. La comprobación del 60 por ciento de agosto no lo detectó, porque un teclado que ocupa el 55 por ciento de la pantalla es una cifra perfectamente creíble.

Ahora la app no anota un teclado que mida lo que mediría el mío. Y cuando lee el libro, ignora todo lo que pase del 45 por ciento de una pantalla en vertical, lo que además repara los libros que ya estaban mal.

## Cuarenta y uno, cuarenta y seis, cuarenta y tres

Ese mismo día me pasé corrigiendo. Con el máximo en la cabeza, lo bajé del 55 por ciento al 41, lo más alto que llega el teclado de serie. Pero en un iPhone el teclado de serie ya está entre el 39 y el 41 por ciento, así que mi teclado quedó pegado a su techo todo el tiempo y las tres opciones ya casi no tenían entre qué elegir.

Eso duró desde las 8:48 de la mañana hasta las 11:21 de la noche. Las teclas eran demasiado bajas. Devolví el máximo al 55 y añadí un mínimo del 46 por ciento.

![Mínimo y máximo de la parte de pantalla que ocupa el teclado, por fecha]({img}/steps.png "Cinco versiones de la valla en diez semanas.")

El 1 de noviembre el mínimo se dividió por idioma, porque para entonces el teclado también servía para escribir letra a letra y, con el 46 por ciento, una distribución inglesa en un Pro Max tenía más altura de la que podían usar sus cuatro filas de letras. Es el 43 por ciento para las distribuciones de cuatro filas, y el 46 para las de cinco y para los teléfonos pequeños. El 11 de noviembre el mínimo dejó de aplicarse a Same as system. La nota de ese cambio es una línea: hasta el ajuste más bajo seguía siendo alto.

Así que esa opción vuelve a hacer lo que dice su nombre. Me llevó todo el otoño regresar a la altura que tenía a la 1:31 de una madrugada de agosto, y esta vez es solo para quien la pide.

[ClipKeyboard está en el App Store]({app}). El ajuste de altura empieza en Standard, una fila más alto que el teclado que ya tienes.
