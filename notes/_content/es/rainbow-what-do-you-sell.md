---
title: Le puse un candado a lo único para lo que sirve la app
description: En tres semanas, la línea de pago de mi app de tareas se movió siete veces. Una vez cayó sobre el propio acto de escribir, y la primera pantalla de quien llegaba le pedía tocar un botón que no estaba.
---
Instalas una app de tareas, la abres y lo primero que lees es "Este dispositivo es de solo lectura". Debajo, en letras grises más pequeñas: "Toca + arriba a la derecha para escribir una tarea para esta semana". Arriba a la derecha no hay ningún +.

Eso mostraba mi app recién instalada la noche en que activé su nuevo candado. Las dos frases eran mías. Las había escrito en momentos distintos, cada una por una buena razón, y nunca las había leído en la misma pantalla.

Hago [Rainbow of Desire]({app}), una app para iPhone que dibuja qué tan llenas están tus semanas y lleva una lista de tareas junto al dibujo. En aquel momento tenía además una hermana para Mac que era una app aparte. Esto trata de las tres semanas que pasé decidiendo por qué debía cobrar la app, y de la noche en que cobré por lo que no debía.

## Cinco extras

El 30 de agosto, el archivo de ajustes de la app de Mac todavía la describía como una app sin ningún tipo de pago.

La tarde siguiente añadí una compra a la app de iPhone, un único desbloqueo, y tuve cuidado con lo que desbloqueaba. Cinco cosas: los widgets de la pantalla de inicio, importar desde el calendario, compartir un horario, las estadísticas del horario y un balance semanal. El arcoíris en sí, dividir tareas en pasos y el resto de la lista siguieron siendo gratis. Escribí el motivo en el commit:

> Si le pones un candado al núcleo para cobrar, cuesta saber qué es la app.

Hasta entonces esas cinco cosas habían sido gratis. Así que quien ya tuviera algo escrito en la app al abrir por primera vez la versión nueva las conservaría abiertas para siempre. Quitarle a la gente algo que usaba no es cobrar por ello. Es quitárselo.

Quiero quedarme con esa frase, porque en los tres días siguientes la incumplí dos veces.

## Un motor de sincronización que no sabe ir en un solo sentido

Dos días después quise vender algo más grande: usar el iPhone y el Mac juntos. La idea era de un solo sentido. Si pagabas en un dispositivo, lo que escribieras ahí aparecería en el otro.

El problema era que el motor de sincronización de iCloud que uso no tiene dirección. No puedes dejar de recibir y seguir enviando. Está encendido para las dos cosas o apagado para las dos. Así que pasé el candado del motor a la persona. Un dispositivo bloqueado podía seguir recibiendo y leyendo, pero no podía escribir. Si no puede escribir, no tiene nada que enviar, y el resultado es de un solo sentido.

A la 1:01 de la madrugada del 2 de septiembre tracé la línea de pago sobre la escritura. Tuve el mismo cuidado que antes. Lo que ya habías escrito seguía a la vista. Podías leerlo, y lo marcado como hecho seguía marcado. Un dispositivo bloqueado decía por qué en lo alto de la lista, porque un botón + que no hace nada parece roto.

![Dónde estuvo la línea de pago, del 30 de agosto hasta ahora]({img}/boundary.png "Cada columna es un día en que la línea se movió. Escribir es la fila que nunca debió ponerse naranja.")

## Ocho maneras de esquivar el candado

Esa tarde lo activé de verdad y descubrí que el candado tenía fugas en ocho lugares. Solo lo comprobaban el + y un gesto de deslizar. Todo lo que había al lado pasaba de largo: tocar una fila para marcarla como hecha, el menú de la pulsación larga, la pantalla de pasos, la lista de tareas terminadas, las listas compartidas, una fila del arcoíris que al tocarla creaba en silencio una tarea nueva, el texto que llegaba desde el botón de compartir de otra app y un botón del Centro de control que, con el candado puesto, no hacía nada en absoluto.

Taparlas una a una habría dejado una novena. Así que escribí una sola regla e hice que todos los caminos la siguieran:

> Ver y marcharse siempre está permitido. Escribir, cambiar y ampliar, no.

Esa regla hizo algún bien. Podías dejar de compartir una lista incluso con el candado puesto, porque que te retengan dentro de algo a lo que ya te habías unido no es una compra. El texto compartido desde otra app no desaparecía. Esperaba en una caja, y el aviso del candado decía cuántos había esperando, para que no pareciera que la app se los había tragado.

![Ocho caminos que se saltaban el candado, ordenados según la regla]({img}/leaks.png "Todo lo de la derecha había estado abierto mientras el + estaba cerrado.")

Era una regla cuidadosa. Era una regla cuidadosa sobre lo que no debía. A las 4:35 de esa tarde numeré la versión y la llamé, en el commit, la versión que empieza a vender.

## La primera pantalla

Antes de que terminara la noche, la miré recién instalada.

![La primera pantalla de una instalación nueva, noche del 2 de septiembre]({img}/first-screen.png "Un dibujo hecho a partir de los dos textos que había ese día en el código. No es una captura de pantalla.")

Una persona nueva no tenía nada que leer, así que "solo lectura" quería decir "nada". No podía escribir ni una línea para averiguar qué hacía la app. Y la indicación de la lista vacía, escrita para una lista donde el + siempre estaba ahí, seguía pidiéndole que lo tocara.

El commit de la 1:09 de la madrugada lo dice con claridad. Escribir es el cuerpo de esta app. Cobrar por ello no es vender un extra. Es cerrar la app con candado. A quien llega se le pediría pagar antes de saber para qué.

Así que moví la línea al cruce. Escribir pasó a ser gratis para siempre. Lo que pagabas era el momento en que algo que escribías aquí aparecía en el otro dispositivo. El aviso dejó de ser un muro. Pasó de un candado a dos flechas, y solo aparecía cuando algo que habías escrito de verdad no había cruzado. El valor que decidía si podías escribir quedó fijado siempre en verdadero, con una nota al lado: no vuelvas a hacer que esto sea falso.

El Mac recibió el mismo cambio tres segundos después.

## Quién estaba aquí antes

Quedaba la promesa del 31 de agosto. Quienes ya usaban la app seguirían teniéndola desbloqueada. Yo la había cumplido con una suposición. La app buscaba tareas en el dispositivo y, si había alguna, te consideraba de los de antes.

La suposición fallaba de dos maneras. Las tareas llegan por iCloud, así que en el momento de abrir la app quizá aún no habían bajado, y la cuenta daba cero. Y la app ponía el sello de "comprobado" antes de mirar los datos, de modo que una respuesta equivocada ya nunca se podía corregir. La misma persona, en el mismo teléfono, podía recibir una respuesta distinta según la conexión de esa mañana.

A las 11:28 del 3 de septiembre la quité. Bloqueado o abierto se redujo a una pregunta: ¿lo compraste? El commit dice lo que cuesta eso:

> A quienes se les desbloqueó automáticamente en la 1.1.0 se les bloqueará con esta actualización. Lo elimino a sabiendas.

Lo puse también en las notas del App Store de la versión siguiente, en palabras sencillas: "Si la 1.1.0 te desbloqueó automáticamente, esta versión vuelve a bloquear". Decirlo me pareció mejor que cambiarlo en silencio.

Ocho minutos antes, el Mac había arreglado un pariente del mismo error. La respuesta guardada a "¿lo compró?" decía que no tanto cuando la respuesta era no como cuando nadie le había preguntado todavía a Apple, así que en la primera apertura les decía a quienes habían pagado que tenían la versión gratuita. Ahora "no lo sé" era una respuesta por sí misma, y la pantalla decía "Comprobando…" en lugar de suponer.

## Un interruptor que solo giraba hacia un lado

Lo peor del 3 de septiembre fue en el Mac, y lo arreglé a las 3:38 de la tarde.

Había activado el interruptor de venta del Mac en la versión que yo usaba todos los días. El producto todavía no existía en App Store Connect, así que nadie podía comprarlo. Así que nadie lo había comprado. Así que el Mac decidió que nada debía cruzar, marcó como privado todo lo nuevo y cerró lo que ya había compartido. En el iPhone desapareció todo lo que venía del Mac.

Luego, al deshacerlo, encontré algo peor. Volver a apagar el interruptor no reabría nada. El código que cerraba cosas solo se ejecutaba mientras la venta estaba activada. Con la venta apagada no hacía nada, así que lo que había cerrado seguía cerrado.

![El interruptor antes y después del arreglo]({img}/switch.gif "Arriba, la regla antigua, en la que lo cerrado se quedaba atascado. Abajo, la regla desde las 3:38 de esa tarde.")

El arreglo fue que un solo valor decidiera en los dos sentidos. Sin vender: abrir. Vendiendo y comprado: abrir. Vendiendo y sin comprar: cerrar. Al reiniciar la app, todo lo que se había cerrado se abrió de nuevo y volvió al iPhone.

El archivo que contenía el interruptor tenía arriba una advertencia justo sobre este accidente. El interruptor tenía que estar encendido en las versiones de revisión. Encendido cuando envías la versión a revisión, quiero decir. No en la versión en la que vives.

## Vender lo que se acumula

![Commits sobre la línea de pago, 2 y 3 de septiembre]({img}/two-days.png "Solo los commits sobre el pago. El resto de esos dos días fue otro trabajo.")

Dos semanas después, el 16 de septiembre, el Mac volvió a hacer gratis el cruce. Lo que vendía en su lugar era otro tipo de cosa: lo que solo puedes ver cuando tus semanas se han acumulado. Las tendencias de las últimas ocho semanas de reseñas. Copiar el plan de otra semana en esta. Y la versión de lanzamiento mantuvo ocultas las funciones de pago hasta que los productos existieran en la tienda, porque abrir algo gratis y luego ponerle un candado es el mismo quitar del que había escrito el 31 de agosto.

Dos días después de eso, comprar en cualquiera de los dos dispositivos empezó a abrir los dos. Las dos apps estaban separadas en la tienda, así que un recibo en una no significaba nada para la otra. La que compraba dejaba una pequeña nota de "pagado" en el mismo espacio de iCloud, y la otra la leía.

El 19 de septiembre quité lo que quedaba de la venta del cruce en el iPhone. La nota que dejé en su lugar explica por qué sigue siendo gratis. La pantalla de pago del Mac ya mencionaba "sincronizar con el iPhone" como gratuito. Si el iPhone lo vendía, a quien usara las dos apps se le dirían dos cosas distintas. Y sería bloquear algo que antes funcionaba, lo cual se lee como quitar, no como vender.

## La línea ahora

La app escribe la línea en una frase: lo que necesitas para vivir el día de hoy es gratis, y lo que solo se ve cuando se acumula, o sale de la app, es de pago. El arcoíris, la lista de tareas, dividir en pasos, el orden de los pasos, el temporizador y la sincronización con el Mac son gratis. Mirar más atrás de las últimas dos semanas es de pago. También lo son los widgets, traer tu calendario y compartir tu horario.

Esa frase salió de la noche en que la línea estuvo sobre la escritura. Su primera mitad es una promesa a la persona que acaba de instalar la app y todavía no ha decidido nada. La segunda mitad es lo que puedo pedirle a alguien cuyas semanas ya están en la app.

[Rainbow of Desire está en el App Store]({app}). El + está en la parte superior de la pantalla principal, y es gratis el primer día y todos los que vienen después.
