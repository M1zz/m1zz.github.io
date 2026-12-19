---
title: Un dedo es más ancho que un renglón impreso
description: Mi app te deja subrayar la foto de una página de un libro y guarda solo esa frase. La primera versión guardaba el doble de palabras de las que tocabas.
---
Tómale una foto a una página de un libro y mírala en tu teléfono. Los renglones impresos ahora están separados por unos 13 puntos, donde un punto es la unidad con la que un teléfono mide su pantalla. Cuando mi app calcula qué está tocando la yema de tu dedo, da un margen de 10 puntos en cada dirección. Eso es una franja de 20 puntos de ancho que se desliza sobre renglones separados por 13.

Así que no puedes tocar un solo renglón. Puedes apuntar a uno, y te llevarás también a sus vecinos.

Hago [Bookmark Shot]({app}) para la gente que prefiere no escribir en sus libros. Fotografías la página, pasas un dedo sobre la frase que te gusta, y la app guarda esa frase como texto, junto con el libro y el número de página. El dedo es toda la idea. Un teléfono ya sabe leer una página. Lo que no puede saber es qué parte de ella te importó.

![La misma frase subrayada en la primera versión y en la versión de dos días después]({img}/swipe.gif "La página es un texto de muestra mío. Ejecuté en una Mac el código de lectura y de selección que la app tenía en julio, con un dedo imaginario que sigue los renglones a la perfección.")

## El doble de lo que tocaste

La primera versión, del 20 de julio, era tan corta como suena. Tomar una foto, dejar que el teléfono encuentre las palabras, deslizar el dedo.

Cuando el teléfono lee una página, te devuelve cada palabra y un rectángulo que dice dónde está. La app vigila tu dedo, y cada vez que el dedo se acerca a menos de 10 puntos de un rectángulo, esa palabra se pone amarilla.

Para este artículo escribí una página de texto de muestra, la incliné como se inclina una página cuando la otra mano sostiene el libro, y la pasé por aquel código de julio. La frase que yo buscaba tiene 22 palabras. La app eligió 44.

Cada trazo había recogido el renglón de arriba y el de abajo. Y eso que era un dedo perfecto. Era un programa que avanzaba por el centro exacto de cada renglón. El tuyo estaría haciendo esto en un tren.

Hubo una goma de borrar desde el primer día, así que podías quitar lo que no habías querido marcar. Pero una goma tiene el mismo ancho que el dedo.

## Cajas que no se inclinan

El tamaño del dedo era la mitad del asunto. La otra mitad era la forma de los rectángulos.

Se mantienen horizontales. Si una palabra va cuesta abajo, su rectángulo no puede inclinarse con ella, así que crece en altura hasta que toda la palabra torcida cabe dentro. En una página inclinada todos los rectángulos crecen así, y empiezan a encimarse con las palabras de arriba y de abajo.

![Las cajas de las palabras se superponen en una foto inclinada, y en una página aplanada no]({img}/boxes.png "Los rectángulos que devolvió el teléfono para mi página de muestra, antes y después de aplanarla.")

A la izquierda se ve por qué un dedo cuidadoso no ayuda gran cosa. En esa página hay lugares que pertenecen a dos renglones a la vez.

## Primero aplanar

El 22 de julio, dos días después de la primera versión, entró un paso entre la foto y el dedo.

La app busca la página en la imagen y pone un punto en cada una de sus cuatro esquinas. Si se equivocó, arrastras los puntos hasta donde corresponde. Luego estira esas cuatro esquinas hasta formar un rectángulo. El escritorio, tu pulgar y la otra página quedan recortados, y los renglones corren derechos.

![Cuatro puntos en las esquinas de una página inclinada, y la página ya aplanada]({img}/corners.png "Aquí las esquinas se encontraron con el mismo tipo de petición que la app le hace a iOS.")

Esto cumple dos funciones. Los rectángulos vuelven a encogerse hasta la altura de sus palabras. Y como la página ahora llena el espacio que antes ocupaba el escritorio, todo es más grande. En mi muestra, los renglones pasaron de estar a 13 puntos a estar a 18.

Solo con eso, las 44 palabras bajaron a 24. Todavía quedaban dos coladas, una en cada extremo de la frase, una palabra del renglón anterior y otra del siguiente.

Debo decir lo que cuatro esquinas no pueden hacer. Describen una hoja plana fotografiada en ángulo. Si la página se curva hacia el lomo, las esquinas no saben nada de esa curva, y la curva se queda en la foto. Ayuda apretar el libro para que quede bien abierto.

## Un dedo más fino

La misma actualización te dejó ampliar pellizcando, hasta seis veces. Suena a lo normal, y por sí solo no habría resuelto el problema.

El detalle está en qué significan los 10 puntos. Si la app los midiera sobre la página, al ampliar las palabras se harían más grandes y el área de toque crecería con ellas, y serías exactamente igual de torpe que antes, solo que más de cerca.

Por eso el margen se divide entre el zoom. Al doble de tamaño, la app da 5 puntos sobre la página, y a cuatro veces, dos y medio. Tu dedo no ha cambiado, pero en relación con la letra impresa se vuelve más fino cuanto más de cerca miras, como un lápiz que se saca punta solo.

Con la página plana y el zoom en dos, la cuenta en mi página de muestra es de 22 palabras de 22, y el texto coincide hasta el último punto.

También probé el zoom sin aplanar. A tres veces el tamaño, sobre la foto inclinada, seguía eligiendo 28 palabras, y estaban en el orden equivocado.

## El orden equivocado

Que haya palabras de más es la parte que notas. Una página inclinada además las barajaba.

Vuelve a mirar el texto que produjo la versión del 20 de julio. “About a kettle or a door” (sobre una tetera o una puerta) aparece antes que “out with one small sentence” (sale con una pequeña frase). La frase quedó cortada en renglones y vuelta a armar mal.

Viene de la regla que pone los renglones en orden de lectura. Dos trozos de texto que están casi a la misma altura se consideran uno al lado del otro, y el que está más a la izquierda va primero. En una página derecha eso es lo que quieres. Pero “casi a la misma altura” se mide contra la altura de los rectángulos, y un renglón entero que va cuesta abajo tiene un rectángulo muy alto. En mi página de muestra, renglones separados por 13 puntos volvieron en rectángulos de 45 puntos de alto. Con esa vara, cada renglón y el siguiente estaban a la misma altura.

Incliné la página de grado en grado para ver cuándo empieza.

![Cuántos renglones se leen fuera de lugar a medida que la página se inclina de 0 a 12 grados]({img}/order.png "El orden de lectura del 20 de julio, aplicado a la página de muestra en trece ángulos.")

Hasta los cuatro grados no falla nada. A los cinco, dos renglones cambian de lugar. A los siete, ni uno solo de los veinte renglones está donde debería. Siete grados no es una mala fotografía. Es una fotografía tomada con una sola mano.

Aplanar primero la página devuelve a cero cada uno de esos ángulos. Las notas de la versión de julio dicen que las letras se ven más nítidas y más grandes. No mencionan que ese paso también mantenía las frases de una sola pieza, que quizá sea la mitad más útil.

## ¿Y si no puedes deslizar?

Todo esto trata de volver más exacto un gesto, y el gesto tiene un defecto mayor. Hay personas que no pueden usarlo en absoluto.

Si usas VoiceOver, el iPhone lee en voz alta lo que haya bajo tu dedo. Deslizar el dedo es la manera de explorar la pantalla, así que no puede ser también la manera de subrayar. Y la foto de una página, leída en voz alta, es solo “imagen”.

El 29 de octubre, cada renglón de la página se convirtió en algo sobre lo que VoiceOver podía posarse. Escuchabas el renglón, dabas dos toques, y quedaba subrayado. Eso abrió la puerta, pero la unidad no era la correcta. Los renglones impresos terminan donde se acaba el papel. Para conseguir mi frase de 22 palabras tendrías que tomar tres renglones, y traerían consigo dos palabras de la frase anterior y seis de la siguiente.

![Elegir por renglón trae palabras de más, elegir por frase no]({img}/sentence.png "La página de muestra dividida de las dos maneras. Las palabras en rosa vinieron sin que nadie las pidiera.")

Así que el 21 de noviembre la página recibió una segunda forma. Junto a Swipe (deslizar) ahora está List (lista). La app une los renglones, parte el texto donde terminan las frases y las muestra una debajo de otra. Tocas la que quieres. Con VoiceOver activado, empiezas directamente ahí.

La había hecho para quienes no podían ver la página, y la nota que dejé en el código dice que también es para cualquiera que no tenga ganas de deslizar. La lista es la única versión de esto en la que tu dedo puede ser todo lo ancho que quiera.

## Dos maneras de decir “esta”

Conservé las dos. La lista solo conoce frases enteras, y lo que quieres de un libro a veces son cuatro palabras del medio de una. El dedo puede con eso, ahora que es lo bastante fino.

En los dos casos la lectura ocurre en el teléfono, y la foto de tu página no se envía a ninguna parte. Te quedas con la frase y el número de página, y el libro vuelve al estante sin nada escrito.

[Bookmark Shot está en el App Store]({app}), y es gratis para tus primeros 10 libros y 100 frases. Los puntos de las esquinas casi siempre caen solos en su sitio. Si no, valen los dos segundos, porque una página derecha es la mayor parte de lo que vuelve preciso a un dedo.
