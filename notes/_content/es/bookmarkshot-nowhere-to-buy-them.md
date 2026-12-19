---
title: Diez cosas que comprar y ningún botón para comprarlas
description: Le mandé a App Review una compilación con diez compras dentro de la app. La compilación no tenía ninguna pantalla de compra. Lo que los quince días siguientes cambiaron del propio plan.
---
El 10 de noviembre, App Review me devolvió la app porque no encontraban ninguna de las diez cosas que vendía. Habían buscado bien. No había nada que encontrar. La compilación que tenían delante no contenía ni una sola pantalla donde se pudiera pagar por algo.

La app es [Bookmark Shot]({app}). Fotografías una página de un libro, pasas el dedo por la frase que te gustó, y guarda esa frase con el nombre del libro y el número de página. Hasta noviembre era gratis y sin anuncios, y eso decía la página de la tienda en todos los idiomas.

Esto trata de la noche en que le puse precio, de la compilación que salió unas horas antes de tiempo y de las dos semanas que me regaló el error. Parte de lo que cambié en esas dos semanas habría sido un error publicarlo.

## El plan

El plan estaba escrito en un solo commit de la noche del 6 de noviembre. Hasta 10 libros y 100 frases seguirían siendo gratis. Plus quitaría esos límites. Pro añadiría la sincronización con iCloud y el widget de la pantalla de inicio. Plus y Pro venían cada uno por semana, por mes, por año o de por vida, y había dos productos más para quienes subieran de plan: uno para pasar de Plus de por vida a Pro de por vida, y otro para cambiar una suscripción por una compra de por vida. Diez productos en total.

El commit decidía también quién no vería nunca nada de esto. Quien hubiera descargado la app por primera vez antes de que existiera la pantalla de compra lo conservaría todo, como si tuviera Pro. La app lo comprueba leyendo el número de la primera compilación que recibiste del App Store.

## Diecisiete horas y cincuenta minutos

Este es el orden en que ocurrieron las cosas ese día.

![Una cronología del 6 de noviembre, con la compilación 5 de madrugada y la pantalla de compra ya de noche]({img}/nov6.gif "Las horas son las de los dos commits. La compilación que fue a revisión es la naranja.")

A las 4:47 de la mañana se subió la compilación 5 de la versión 1.0.4. Llevaba las notas de la 1.0.4 y nada del plan. A las 22:37 de esa noche, la pantalla de compra entró en el código. Ese día no se hizo ninguna compilación a partir de ahí.

Los diez productos entraron en el envío junto con la compilación 5. Así que App Review recibió una lista de diez cosas que buscar y una app que no podía mostrarles ninguna.

Lo más raro es que la respuesta la había escrito yo mismo. El commit de esa misma noche tiene una línea que dice cuál fue la última compilación anterior a la pantalla de compra. Dice 5. Diecisiete horas antes, la compilación 5 se había ido a revisión cargando con todo lo que la pantalla de compra debía vender. El código sabía que la compilación estaba vacía. El envío no se lo preguntó.

## Una red de seguridad para el otro problema

A la mañana siguiente, antes de que volviera nada de eso, añadí una regla para un riesgo que sí veía.

Los productos nuevos dentro de una app necesitan su propia aprobación. Si una compilación sale y sus productos aún no están activos, la pantalla de compra no tiene nada que mostrar. A quien llegara a su libro número 11 se le diría que subiera de plan y no se le daría ninguna forma de hacerlo. Así que hice que la app se contuviera. Si un teléfono no ha conseguido cargar ni una sola vez los productos de pago, no aplica ningún límite: ni de libros, ni de frases, ni sincronización bloqueada, ni widget bloqueado. En cuanto un teléfono los ha cargado una vez, lo recuerda. A partir de ahí, un momento sin conexión no levanta los límites.

He copiado esas reglas de la app a un pequeño script y he pasado por ellas cuatro tipos de teléfono.

![Una tabla de cuatro teléfonos y si cada uno puede añadir un libro número 11, usar la sincronización con iCloud y mostrar el widget]({img}/rules.png "Las reglas de la propia app, copiadas en un script. El rojo significa que al teléfono se le pide pagar primero.")

La segunda fila es la que añadí esa mañana. Sigue en la app. Estaba hecha para productos que llegan tarde, y lo que pasó en realidad fue lo contrario: los productos estaban y el botón no. Ninguna regla dentro de una compilación puede darse cuenta de que es la compilación equivocada.

Esa misma mañana corregí la página de la tienda. Veinticuatro idiomas venían diciendo que la app era gratis y sin anuncios. Ahora decían qué era gratis y qué no, listos para cuando el precio entrara en vigor.

## Once días como 1.0.5

El rechazo llegó el día 10. No volví enseguida a la 1.0.4. Tres días después, la siguiente tanda de trabajo, la versión para iPad, entró con un número nuevo, 1.0.5, con sus propias notas en 24 idiomas. Siguieron más funciones en el mismo lugar.

Eso significaba que había dos versiones esperando. Una había sido rechazada y la otra no se había enviado. Quien descargaba la app seguía recibiendo la 1.0.3, sin precio, sin diseño para iPad y sin ninguna de las funciones nuevas.

![Los quince días del 6 al 21 de noviembre, suceso a suceso]({img}/timeline.png "De los commits y del archivo de notas para App Review. El punto rosa es el rechazo.")

El 21 de noviembre, a la una y cuarto de la madrugada, anoté qué había salido mal. Lo puse en un archivo que tengo para App Review: la compilación era anterior a la pantalla de compra, los productos iban adjuntos de todos modos, y así es como no volver a hacerlo. Siete horas después tomé todo lo construido como 1.0.5, lo renumeré como 1.0.4, compilación 6, y fundí dos juegos de notas en uno. La compilación que de verdad fue a revisión esa tarde fue la 7.

## El widget que nunca salió bloqueado

Entre esas dos compilaciones, a las 8:31 de esa mañana, le quité el candado al widget.

![Tres tarjetas: el widget gratis el 6 de noviembre, bloqueado tras Pro en el código hasta el 21 de noviembre, y luego gratis otra vez]({img}/widget.png "La cita de la primera y la última tarjeta es de relleno, no un widget real. El mensaje del medio es el que mostraba el widget bloqueado.")

Durante quince días el código dijo que el widget era una función de Pro. Si no tenías Pro, en el lugar donde aparecería tu frase ponía “Unlock with Pro” (desbloquear con Pro), y al tocarlo se abría la pantalla de compra. Ninguna de las compilaciones que mandé a App Review lo tenía. La 5 era anterior al candado, y la 7 se hizo después de que yo lo quitara.

El motivo está escrito como comentario al principio del archivo que decide quién recibe qué: el widget es la forma en que la gente vuelve a toparse con sus frases, así que queda abierto para todos. Ese es todo el sentido de la app. Uno no subraya una frase para mirarla una vez. Si la única manera de volver a tus frases es acordarte de abrir la app, la mayoría no vuelve nunca. El widget es la parte que te las trae.

Pro se quedó con la sincronización con iCloud. El widget volvió a ser de todos, junto con el resto del trabajo de la 1.0.5: elegir varias páginas a la vez de tus fotos, tres frases al día para releer, etiquetas y una tarjeta con las frases del año.

Si la primera compilación hubiera sido la correcta, el candado habría salido con el primer precio. Quienes la descargaron pronto no habrían tenido problema, porque se los trataba como Pro. Cualquiera que llegara la semana siguiente se habría encontrado con “Unlock with Pro” justo en aquello que lo hace volver.

## Indicaciones para alguien que no puede preguntar

La nota para App Review lleva ahora indicaciones. Les dice dónde están los diez productos, en orden.

![Seis pasos numerados desde el botón del engranaje hasta cada uno de los diez productos]({img}/steps.png "Tomado de la nota enviada con la compilación 7. Los pasos 5 y 6 solo aparecen después de comprar algo, y la nota lo dice.")

Al escribirla vi lo escondidos que estaban dos de los productos. El paso de Plus a Pro solo aparece después de haber comprado Plus de por vida. El cambio de una suscripción a una compra de por vida solo aparece mientras hay una suscripción en marcha. Alguien que revisa desde un teléfono recién estrenado no vería nunca ninguno de los dos tocando aquí y allá. Hay que decírselo.

El archivo tiene además una lista corta para la próxima vez que entren productos en un envío. La compilación debe ser más nueva que la 5. Todos los productos deben estar listos y adjuntos. El contrato de apps de pago debe estar activo. Después, pegar la nota. Son cuatro líneas, y habría atrapado lo del 6 de noviembre en la primera.

## Dónde está ahora

Hoy el plan es un poco más pequeño que el que escribí el 6 de noviembre. Puedes guardar 10 libros y 100 frases sin pagar. Plus quita los límites. Pro añade la sincronización con iCloud. El widget es gratis para todos. Quien la descargó por primera vez antes de la compilación 6 sigue teniendo todo lo que tenía.

La regla para los teléfonos que no pueden cargar los productos también sigue ahí. Se queda porque la próxima vez que algo salga en el orden equivocado, lo más probable es que sean los productos y no los botones, y a nadie se le debería pedir que pague por algo que no puede comprar.

[Bookmark Shot está en el App Store]({app}). Pon el widget en tu pantalla de inicio cuando hayas guardado unas cuantas frases, y empezarán a encontrarte.
