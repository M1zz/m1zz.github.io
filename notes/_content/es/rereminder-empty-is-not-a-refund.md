---
title: Una respuesta vacía no es un reembolso
description: Alguien usó un código para el plan de pago de mi temporizador y la app le pidió que pagara de todos modos. Una de las tres causas era una regla que borraba la compra cada vez que la App Store no tenía nada que decir.
---
Cuando una app le pregunta a la App Store qué ha comprado una persona, hay al menos dos maneras de recibir la respuesta "nada". Una es que lo compró y le devolvieron el dinero. La otra es que lo compró y la tienda no puede decírtelo en ese momento, porque ha cerrado la sesión de su cuenta, o el teléfono se acaba de restablecer, o la tienda no ha terminado de despertarse.

Las dos respuestas son idénticas a la vista. Hasta el 5 de septiembre, mi app trataba las dos como un reembolso.

La app es [Rereminder]({app}), un temporizador que suena antes del final además de al final. Tiene un plan de pago que se llama Pro. Esto va de lo peor que puede hacer un plan de pago, que es pedirle a alguien un dinero que ya ha pagado.

![Los mismos cuatro sucesos con la regla antigua y con la nueva]({img}/latch.gif "El paso 2 es todo el error. La tienda no dice nada, la regla antigua lo apunta y alguien que ya pagó ve un precio.")

## El mensaje

El aviso decía que alguien había usado un código promocional y que la app seguía pidiéndole que pagara.

Le seguí la pista y encontré tres causas. Tenían una cosa en común: cada una aparecía solo cuando Pro llegaba desde fuera de la app.

Eso es más frecuente de lo que parece. Si tocas mi botón de compra, la app está ahí mismo cuando la compra se completa, y todo se actualiza. Pero hay otras entradas.

![Cuatro formas en que Pro puede llegar desde fuera de la app]({img}/outside.png)

En todas ellas la compra ocurre en otro sitio, y la app tiene que ir a enterarse. La mía resultó ser mala enterándose, de tres maneras distintas.

## Un registro que guardaba por seguridad

La primera causa fue la que hizo un daño duradero, y yo la había escrito como medida de seguridad.

Preguntarle a la tienda lleva un momento y necesita conexión. Así que la app guarda su propio pequeño registro, que dice "esta persona ha pagado". Lo puse en el Keychain (el llavero), la parte del teléfono que sobrevive cuando borras una app, para que Pro volviera enseguida después de reinstalar, sin esperar a la tienda.

La regla para mantener ese registro al día tenía una línea. Diga lo que diga ahora la tienda, apúntalo. Si la tienda dice Pro, el registro dice pagado. Si la tienda no dice nada, el registro dice no pagado.

Esa segunda mitad es el error. Había creado el registro para cubrir los momentos en que la tienda no puede responder, y luego dejé que la tienda lo borrara justo en esos momentos. Bastaba una respuesta vacía para que desapareciera la nota que debía sobrevivir a una reinstalación.

## Subir es seguro y bajar no

La reparación parte de una observación sobre las pruebas.

Cuando la tienda dice "esta persona tiene Pro", puedes fiarte. Nada hace que lo diga por accidente. Cuando la tienda no dice nada, puede ser un reembolso o puede ser cualquiera de los motivos inocentes del principio de este artículo. El mismo silencio los cubre todos.

Así que el registro no puede ser simétrico. Sube con la palabra de la tienda. Para bajarlo necesito una razón mejor que el silencio. A un interruptor así se le llama cerrojo, "latch" en inglés.

La razón mejor existe, pero está en otro sitio. La lista que yo leía es la de las cosas que tienes en este momento, y una compra reembolsada simplemente no aparece en ella. Por eso desde ahí no podía distinguir los casos. La tienda guarda además un historial completo de compras, y en ese historial una compra reembolsada sigue figurando, marcada con la fecha en que se retiró.

Así que ahora, cuando el registro dice pagado y la lista actual de la tienda vuelve vacía, la app lee el historial antes de hacer nada.

![Los cinco casos del historial de compras y qué le pasa al registro en cada uno]({img}/revoked.png "Son los cinco casos de las pruebas de la app para esta regla.")

La primera fila es la que más importa. Un historial vacío es ausencia de pruebas, y la función responde "no". Ahí dejé un comentario que dice que responder "sí" traería de vuelta el error que este código vino a arreglar. Un solo cierre de sesión borraría la compra de alguien que pagó.

La cuarta fila está para quien pide un reembolso y más tarde vuelve a comprar. Mientras una sola compra del historial siga siendo válida, ha pagado.

## Dos funciones que nadie llamaba

Las otras dos causas tenían que ver con el momento.

Canjear un código siempre va igual. Sales de la app, se abre la App Store, lo canjeas y vuelves. Para que la app se entere, tiene que preguntarle otra vez a la tienda cuando vuelve a primer plano. Yo había escrito una función para eso, y cuando busqué en el proyecto los sitios que la llamaban, no había ninguno.

![Dos funciones a las que nadie llamaba, y desde dónde se llaman ahora]({img}/callers.png)

A una segunda función, la que carga los productos y los precios, tampoco la llamaba nadie. Esa podía dejar la pantalla de pago mostrando un precio que era un texto vacío.

La tercera causa estaba en las pantallas. La comprobación de "¿esta persona es Pro?" era una simple consulta que las vistas leían una vez, al dibujarse. Después de una compra, una restauración o un código, la respuesta cambiaba y a las pantallas no se les avisaba. Un candado seguía puesto en una función que ya era tuya hasta que cerrabas la app y la volvías a abrir. Cinco pantallas leen esa comprobación, y ahora las cinco están atentas al cambio.

Cualquiera de las tres habría bastado para ponerle un botón de "pagar" delante a alguien que acababa de canjear un código. Por el aviso no puedo saber cuál fue.

## El mismo agujero, una promesa más allá

Trece días después llegó otro mensaje. Esta persona había tenido Pro de por vida, y ahora ya no estaba.

No lo había comprado. Cuando añadí las primeras funciones de pago en febrero, le di Pro gratis, para siempre, a todo el que ya usaba la app, porque habían llegado cuando todo era gratis. Esa promesa también necesitaba un registro, y yo lo había guardado en los ajustes corrientes de la app.

![Dónde se guardaban los dos tipos de derecho, antes y después del 18 de septiembre]({img}/kept.png)

Los ajustes corrientes se borran con la app. Si eras uno de esos primeros usuarios, quitabas la app y la volvías a instalar, tu promesa se iba con ella. Las pistas que la app había usado en febrero para reconocer a un usuario anterior estaban guardadas en el mismo sitio, y también se fueron. Así que no quedaba nada a partir de lo cual restaurarla.

Había dedicado el 5 de septiembre a hacer que el registro de compra fuera difícil de perder, y no había mirado el registro de al lado. Los dos son promesas del mismo peso. Uno estaba en el Keychain y el otro estaba en los ajustes.

Ahora el registro de gratis para siempre se guarda en los dos sitios, y con cualquiera de ellos basta. Una segunda marca en el Keychain, que reciben quienes pagaron pronto o a quienes se les prometió Pro, también cuenta como prueba. La app comprueba todo esto al iniciarse y cuando tocas Restore Purchases (restaurar compras). En Ajustes hay además una línea, "Had Pro before but it is gone?" (¿tenías Pro y ha desaparecido?), que hace la misma comprobación cuando la tocas.

## Lo que decidí no automatizar

Había un arreglo más fácil, y no lo elegí.

Podría haber repetido la prueba de reconocimiento de febrero con cualquiera que pareciera haber perdido Pro. Pero esa prueba solo significaba algo el día en que se ejecutó por primera vez, cuando la versión de pago acababa de llegar y un teléfono o tenía historia con la app o no la tenía. Meses después, un usuario recién llegado acumula el mismo tipo de historia en unos días. Repetirla sería repartir Pro de por vida a gente que instaló la app la semana pasada.

Así que la recuperación solo mira los registros del Keychain. Eso deja a algunas personas a las que el código no puede ayudar. Si restableciste el teléfono, o reinstalaste antes de que existiera la copia del Keychain, en el dispositivo no hay nada que encontrar. A ellas la línea de Ajustes se lo dice, y les pide que me escriban con el formulario de comentarios de esa misma pantalla. Yo lo resuelvo a mano.

Es más lento que una suposición automática, y creo que es el coste correcto. Un "no" equivocado a alguien a quien le hice una promesa es malo, y puedo corregirlo cuando me escribe. Un "sí" equivocado a todo el mundo no se puede retirar.

## Cómo está ahora

Los planes han cambiado desde septiembre. Hay suscripciones anuales junto a la compra única, y una suscripción no puede ser un cerrojo, porque se supone que termina. En su lugar recibe una marca con fecha de caducidad. La misma regla de este artículo vale para ella. Una respuesta vacía de la tienda no quita la marca. Se cierra sola cuando pasa la fecha, y solo se quita antes cuando el historial muestra un reembolso.

Doce pruebas vigilan ahora estas reglas. La primera del archivo lleva el nombre de aquello en lo que me equivoqué, y comprueba que una lista vacía no es un reembolso.

[Rereminder]({app}) se descarga gratis. Si alguna vez pagaste por Pro y estás viendo un precio, abre Ajustes y toca "Had Pro before but it is gone?". Si con eso no vuelve, escríbeme desde esa misma pantalla.
