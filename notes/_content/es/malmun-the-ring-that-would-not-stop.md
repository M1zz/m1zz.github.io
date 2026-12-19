---
title: Dieciocho cierres y un anillo que no dejaba de respirar
description: El vigilante del iPhone cerraba una y otra vez una app de idiomas. La causa era un círculo pálido que crece y se encoge mientras alguien habla, y tardé seis semanas en estar seguro.
---
Cuando un iPhone cierra una app por no responder a tiempo, deja un código en el informe de fallos: 0x8BADF00D. Los ingenieros lo leen como «ate bad food» (comió algo en mal estado). Significa que el sistema le pidió algo a la app, la app no respondió en unos segundos y el sistema dejó de esperar.

Dieciocho de los informes de fallos de una versión de mi app tenían ese código. Lo que había comido algo en mal estado era un círculo suave, más o menos del tamaño de una moneda, que inspira y espira mientras alguien habla.

[Malmun]({app}) es una app para iPhone con la que se practican conversaciones triviales en otro idioma. Una forma de practicar es en voz alta. La app reproduce la frase de la otra persona, luego escucha tu respuesta y hace avanzar la conversación según lo que dijiste. En el centro de esa pantalla hay un icono de altavoz, y detrás un anillo pálido que crece y se encoge despacio mientras la otra persona habla y mientras te están grabando. Está ahí para que sepas cuándo habla la app y cuándo escucha.

![El anillo detrás del icono de altavoz, antes y después del arreglo, a lo largo de un turno de conversación]({img}/ring.gif "Un dibujo de la regla, no una grabación de pantalla. A la izquierda, el anillo antes del 15 de noviembre. A la derecha, el de ahora.")

## 29 de octubre: veinte informes, una respuesta

La versión 1.0.4 salió el 23 de octubre. Seis días después me senté con los informes de fallos que habían llegado de ella. Mi nota de ese día dice 20 informes de 14 tipos nuevos. Diecinueve eran del vigilante del sistema. Uno era otra cosa.

Ese uno fue fácil. Si el teléfono no podía abrir el micrófono en ese momento, la app lo pedía de todos modos y se caía. Lo arreglé ese día, y el arreglo salió en la siguiente versión, la 1.0.6.

Los diecinueve no fueron fáciles. Un informe de fallos es una lista de lo que hacía la app en el momento de morir, pero está escrita en direcciones de memoria, no en nombres. Para convertir las direcciones otra vez en nombres de funciones necesitas un archivo que les corresponda, creado al compilar la app. Sin eso, casi toda la lista son números.

El commit de ese día termina así: «Casos del vigilante: causa sin confirmar. Queda en la lista de pendientes». La lista de pendientes dice un poco más. La única pista que señalaba mi propio código era la pantalla de práctica de voz, en pleno redibujado. El siguiente punto era un plan: dejar abierta la pantalla de práctica de voz mucho tiempo en un teléfono real, mandar la app al fondo y traerla de vuelta, y ver si ocurre.

![Qué pasó y cuándo, de octubre a diciembre]({img}/timeline.png "Fechas de los commits y de la nota de pendientes.")

## Cómo un círculo detiene una app

«En pleno redibujado» resultó ser toda la historia. Lo encontré el 15 de noviembre.

SwiftUI, el framework con el que está hecha la pantalla, te permite decir «anima esto y repítelo para siempre». El anillo estaba configurado así. Cuando la fase de la conversación pasaba a alguien hablando, la app ponía el tamaño del anillo en 1.15, con una animación perpetua, y el anillo empezaba a respirar entre el tamaño normal y 1.15.

Para detenerlo, la app devolvía el tamaño a 1.0. Parece que debería funcionar. No funciona. Una animación a la que se le ha dicho que se repita para siempre hace exactamente eso. Restablecer el tamaño no la cancelaba, así que el anillo seguía, y cada paso suyo le pedía a la pantalla que se dibujara otra vez.

![El código del anillo antes y después del arreglo]({img}/code.png "Abreviado del cambio real. Antes, el tamaño vuelve a 1.0. Después, el propio anillo sale de la pantalla.")

Por sí solo eso cuesta un poco de batería. El problema llega cuando el sistema necesita la atención de la app. Dibujar la pantalla y responder al sistema ocurren en la misma línea de trabajo, el hilo principal. Cuando iOS le pide a una app que recoja y cierre, espera unos cinco segundos una respuesta. Mi app estaba ocupada redibujando una y otra vez un anillo que nadie necesitaba, y no respondió a tiempo. Así que iOS la cerró y anotó 0x8BADF00D.

El arreglo fue dejar de intentar apagar la animación. Ahora el anillo que respira solo existe mientras alguien habla o se está grabando. Cuando cambia la fase, se quita de la pantalla, y la animación se va con él, porque ya no queda nada que animar. En las demás fases hay en el mismo sitio un círculo simple y quieto.

La versión con ese arreglo se subió el 19 de noviembre, como 1.0.7.

## 6 de diciembre: leer bien los informes

Creía que el arreglo era correcto. El 15 de noviembre no tenía pruebas de que el anillo estuviera detrás de todos esos informes.

El 6 de diciembre volví con el archivo que convierte direcciones en nombres, el que se creó al compilar la 1.0.4, y leí de nuevo todos los informes. Para entonces eran 21, en 14 grupos, y todos venían de la 1.0.4.

Dieciocho eran del vigilante, y sus listas ahora decían algo legible. En cada una, la parte propia de la app señalaba la pantalla de práctica de voz. Los otros tres eran todos el problema del micrófono del 29 de octubre, ya arreglado en la 1.0.6. Nada en el montón era nuevo.

![Los mismos informes de fallos, contados el 29 de octubre y el 6 de diciembre]({img}/split.png)

Los números no cuadran del todo con los de octubre, y los dejé así. El 29 de octubre conté 19 informes del vigilante y 1 del micrófono, de 20. El 6 de diciembre fueron 18 y 3, de 21. Mis notas no me permiten saber cómo se hizo el primer recuento, solo que el segundo se hizo con nombres en lugar de números.

## Dos más, ya que estaba

Leer los informes con nombres me hizo mirar el código que se ejecuta primero, al abrirse la app, con la misma pregunta: ¿qué de aquí podría ocupar el hilo principal?

Una cosa podía. Al arrancar, la app establecía enseguida su conexión con iCloud, en el hilo principal, antes de que hicieras nada que necesitara iCloud. El mismo punto había causado un cierre del vigilante al arrancar en otra de mis apps. Malmun no tenía informes de eso, pero ahora la conexión solo se establece la primera vez que la app necesita iCloud de verdad.

La segunda era más pequeña. Al borrar una línea de una conversación se tomaba parte de una lista por posición. Si la lista se había acortado entretanto, la posición podía apuntar más allá del final. Ahora solo toma lo que de verdad está ahí.

## Un atasco que no era un cierre

Un cierre del vigilante es el peor caso de una app atascada. Hay también uno más leve: la app deja de responder un momento y luego sigue. Nadie recibe un informe de fallos. Solo notas que la app se engancha.

El 27 de noviembre descubrí que Malmun llevaba haciendo eso durante 24 segundos por cada hora de uso. Otra vez el hilo principal, y otra vez algo que se hacía con demasiada frecuencia.

Para leer una frase en voz alta, la app elige la mejor voz del teléfono para ese idioma. Para elegirla, le pedía al teléfono todas las voces instaladas, una consulta pesada, y hacía una lista completa. Lo hacía cada vez que leía cualquier cosa. En Commute Mode (modo trayecto), la parte de la app que usas en el auto, una frase puede leerse tres o cuatro veces. La pantalla de inicio también lo hacía, cada vez que se dibujaba una de sus tarjetas.

![Cuántas veces pidió la app la lista completa de voces durante una escena de Commute Mode]({img}/voices.png "Contado a partir del código: cada línea leída, más el título de la escena.")

Ahora la app elige una vez por idioma y recuerda la elección. Si descargas o borras una voz, el teléfono lo avisa, y solo entonces vuelve a elegir.

## Lo que queda del anillo

El anillo sigue ahí. Abre una conversación en la práctica de voz y respira mientras la otra persona habla y mientras respondes. Si has activado Reducir movimiento en los ajustes del iPhone, no se mueve en absoluto.

Sigo sin saber cómo provocar el cierre a propósito. Los informes me dijeron dónde estaba, no qué hacía alguien cuando ocurrió. El plan de la lista de pendientes, dejar la pantalla abierta en un teléfono real y entrar y salir de la app, nunca recibió su marca. Lo que lo zanjó, en su lugar, fue la lectura de diciembre.

[Malmun está en el App Store]({app}). Haz una conversación en voz alta y, cuando termines tu frase, el anillo se quedará quieto.
