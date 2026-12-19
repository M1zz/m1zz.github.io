---
title: Un banco central en la mesa de la cocina
description: Mi app de pagas le da a cada familia su propia moneda. Este otoño, durante cinco semanas, los padres no fueron los únicos que podían emitirla.
---
¿Por qué la arena no puede ser dinero? Porque hay montones por todas partes. Una vaca vale lo suficiente, pero pesa demasiado para llevarla a la tienda. Y las monedas de una familia valen algo solo porque los padres no las fabrican cada vez que les apetece.

Esa es la segunda de las diez lecciones de una app que hago, escrita para que un padre o una madre pueda leérsela en voz alta a su hijo. Este otoño, durante cinco semanas, fue la propia app la que rompió esa última regla. El teléfono de un niño podía pedir monedas y recibirlas.

La app es [SukSuk Allowance]({app}). Una familia se inventa su propia moneda, la llama frijoles, estrellas o como quiera, y los padres llevan el banco. Los niños cobran en ella, la gastan en una tienda que monta la familia, la ahorran y prueban a invertirla. Aquí cuento qué hace falta para que un dinero inventado se comporte como dinero, y hablo de la puerta que dejé abierta.

![El teléfono de un niño pidiendo monedas con la regla antigua y con la nueva]({img}/ask.gif "Es un dibujo, no una grabación de pantalla. Los saldos salen de ejecutar las dos versiones de la regla. El texto de las respuestas está abreviado.")

## De dónde sale una moneda

La mayoría de las apps de pagas podrían ser una libreta. Hay un número por cada niño, y sube y baja. La primera versión de esta, del 12 de julio, ya quería ser otra cosa. El comentario que hay encima de la función que paga la paga dice, entre paréntesis, «padres = banco central».

Se ve en lo que hace la función. Suma la cantidad a la cartera del niño y escribe una línea en el libro de cuentas. No se la quita a nadie. No hay ningún padre con un saldo que baje el día de pago. Hace un momento esas monedas no existían, y ahora existen.

Gastar es distinto. Cuando un niño compra treinta minutos de videojuegos en la tienda de la familia, las monedas salen de una cartera y llegan a otra. No se crea nada y no se pierde nada. Meter dinero en la cuenta de ahorro funciona igual, de un bolsillo al otro. Los intereses vuelven a ser dinero nuevo.

![Qué acciones crean monedas, cuáles las mueven y cuáles las eliminan]({img}/supply.png "Sacado del motor de dinero de la app. Las ganancias y pérdidas de las inversiones de práctica también cambian el total.")

Esa primera noche ya había una pestaña Market (mercado) que lo sumaba todo: cada cartera, todos los ahorros, todo lo invertido. Lleva la etiqueta money supply, la masa monetaria, lo mismo que vigila un banco central de verdad. Si este mes has sido generoso, ahí es donde se nota.

## Un año es demasiado

El banco fija los intereses, y en esto tuve que dejar atrás a los bancos de verdad.

Mete 1.000 monedas en una cuenta de ahorro al 5 % anual y vuelve al cabo de una semana. Has ganado más o menos una moneda. Es correcto, y no hay nada que mirar.

En esta app los tipos son semanales. Empieza en un 5 % a la semana, y los padres pueden moverlo a cualquier valor entre 0 y 20. Las 1.000 monedas son 1.050 al cabo de una semana y 1.216 al cabo de cuatro. La guía para padres propone meter la mitad de la cartera del niño en ahorros y mirar juntos los intereses una semana después. Eso solo funciona si hay algo que ver.

![1.000 monedas al 5 % semanal y al 5 % anual]({img}/week.png "La línea semanal usa el cálculo de la propia app, redondeado a monedas enteras cada semana.")

La curva se empina. Al cabo de medio año son 3.557. Quien lleve este banco debería saberlo antes de prometer un 20 %, y por eso junto a las lecciones hay una calculadora en la que puedes arrastrar el tipo y ver qué pasa de aquí a la semana 52.

## Debilitar el dinero

La primera versión también dejaba que subieran los precios. Hay un índice de precios que arranca en 100 y una tasa semanal que empieza en el 2 %. Mil monedas que se quedan en una cartera siguen siendo mil monedas, pero al cabo de 26 semanas tienen el poder de compra de 598. Ahorradas al 5 %, salen ganando, con 2.125.

![Lo que pueden comprar 1.000 monedas a lo largo de 26 semanas, en la cartera y en ahorros]({img}/power.png "La misma fórmula del experimento de inflación de la pestaña Learn, con sus ajustes iniciales.")

Es mucho que explicar en una frase a alguien que acaba de aprender a contar el cambio. La lección recurre a un globo que pierde aire poco a poco.

Eso sí, el índice es un termómetro. No se mete en la tienda a cambiar las etiquetas. La tienda tiene su propia regla: una golosina tiene un precio real en wones coreanos, y un solo número, el tipo de cambio, lo convierte en monedas. La nota que hay debajo del control de la inflación les pide a los padres que suban un poco los precios de las golosinas y los juguetes a medida que sube el índice. El banco anuncia la inflación, y una persona tiene que ir a hacerla realidad.

## Doce horas hablándole a quien no era

El primer commit es de las 9:38 de la mañana. Ya tenía lecciones, y estaban dirigidas al niño. Eran pequeños ensayos muy pulcros sobre el trueque y la escasez, con palabras como «durabilidad» entre paréntesis.

A las 9:44 de esa misma noche estaban todas reescritas. Ahora quien leía era el padre o la madre. Cada lección pasó a ser algo que decir, algo que preguntar, algo que hacer juntos en la app y una frase para recordar. «¿Pasaría una pieza de Lego las cinco pruebas?» es una de las preguntas.

La app había intentado enseñar. Un banco en casa ya tiene a alguien que se encarga de eso, así que lo que le toca a la app es darle un guion de diez minutos.

Esa noche llegó también el teléfono del niño. Los padres pueden convertir un dispositivo en la pantalla de un solo niño, con su cartera, sus inversiones y su historial. Para salir de esa pantalla hace falta el PIN de los padres. Dar la paga había estado detrás del PIN desde la primera mañana, y ahora lo estaba el teléfono entero. La pantalla de configuración lo dice sin rodeos: solo quien conozca este PIN puede dar la paga o cambiar el tipo de interés.

## La otra entrada

El 3 de noviembre le enseñé a la app a hacerle caso a Siri. Podías decir el nombre de la app y pedirle que le diera la paga a un niño, sin abrir nada. Pasaba exactamente por la misma función que el botón, así que cada moneda quedaba con su línea en el libro de cuentas.

Era la misma función. No era la misma puerta. El botón está detrás del PIN, y la función no sabe nada de ningún PIN. Solo fabrica monedas. El PIN siempre se había comprobado de camino al botón, y Siri no va por ese camino.

Así que en un teléfono configurado como el de un niño, las pantallas estaban cerradas y la voz no. Podías pedir mil monedas y recibirlas. Podías pedirlas otra vez. Lo máximo que daba de una sola vez eran diez millones.

El libro de cuentas habría mostrado cada moneda. Algo consuela, pero un banco central que se entera por sus propios registros de que otro ha estado emitiendo no está en una buena posición.

## Cerrarla

El arreglo entró el 8 de diciembre, y son solo unas pocas líneas. Antes de crear nada, la petición mira ahora en el teléfono de quién está. En el de un niño se detiene y dice que hay que usar el dispositivo de uno de los padres. Preguntar por un saldo sigue funcionando ahí, pero solo por el del propio niño. Y en cualquier teléfono, las dos peticiones exigen ahora que esté desbloqueado.

Una semana y media antes había escrito las primeras pruebas de la app, 33 en total. Hasta entonces, una app cuyo único trabajo es manejar dinero no tenía nada que avisara si las cuentas cambiaban. Algunas de esas pruebas se leen como las normas de un país pequeño. Pagar mueve dinero sin crear nada. El primer ingreso en una cuenta vacía no cobra intereses por las diez semanas anteriores.

Pasaban todas, y la puerta de Siri estuvo abierta todo ese tiempo. Las pruebas preguntaban si el banco sabía contar. Ninguna preguntaba quién tenía permiso para entrar en la cámara acorazada.

![Las acciones de los padres, el mercado y la cuenta de un niño en la app de hoy]({img}/app.png "La app hoy, con una familia inventada.")

## Lo que queda en manos de los padres

Para llevar este banco hay que decidir pocas cosas. Eliges el nombre, cuánto vale una moneda, qué interés paga y cada cuánto cedes y fabricas más. Las cuentas las hace la app todas las semanas, y nunca son lo difícil.

La moneda, la paga, la tienda, los intereses semanales, tres fondos de práctica y las diez lecciones son [gratis en SukSuk Allowance]({app}), para un máximo de dos niños y diez cosas en el estante. La subida de precios, los pagos con código de barras y la sincronización entre dispositivos están en el plan Pro. Por ahora los precios se introducen en wones, vivas donde vivas.

La segunda lección sigue terminando igual. Tus monedas valen algo porque cumples lo que prometiste sobre fabricarlas. Es la única parte del banco para la que no puedo escribir código, pero al menos el teléfono que tu hijo tiene en la mano ya no las fabrica.
