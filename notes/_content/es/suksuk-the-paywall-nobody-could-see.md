---
title: Quién creía la app que eras
description: El primer precio de una app de pagas vino con dos reglas para proteger a las familias que ya la usaban. App Review vio las páginas de la tienda, y las reglas, desde un lugar que yo no había imaginado.
---
El subtítulo en inglés de mi app de pagas empezaba antes por «Learn» (aprende). Desde el 21 de noviembre empieza por «Teach» (enseña). Es una palabra en una línea que la mayoría pasa de largo, y cambiarla requirió un rechazo que me hiciera ver a quién le hablaba esa línea.

La app es [SukSuk Allowance]({app}). Una familia se inventa su propio dinero, los padres llevan el banco, y los niños cobran, compran, ahorran para ganar intereses y prueban a invertir. El 6 de noviembre recibió su primer precio. Esto trata de las suposiciones que metí en ese precio sobre quién lo estaría mirando, y de lo que me enseñó el lado de la pantalla de App Review.

## El plan, y la gente a la que debía proteger

La versión gratuita conservaba casi todo: la moneda, la paga, la tienda, los intereses semanales, tres fondos de práctica y las lecciones. Los límites eran dos niños y diez cosas en el estante de la tienda familiar. Plus quitaba los límites y te dejaba inventar tus propias inversiones. Pro añadía los pagos con código de barras, un ajuste que hace subir los precios con el tiempo y la sincronización entre dispositivos.

Dos tipos de personas no debían encontrarse nunca con nada de esto.

El primero eran los niños. La pantalla de compra solo se abre dentro del modo de padres, detrás del PIN de los padres. En el teléfono de un niño, configurado en modo infantil, no aparece jamás.

El segundo eran las familias que ya estaban ahí. Habían montado un banco gratis, y sus hijos tenían saldos en él. La app las trata como Pro de por vida, y tiene dos maneras de reconocerlas. Si el App Store dice que esta cuenta de Apple descargó por primera vez la app en una de las versiones gratuitas, esa es una. Si el teléfono ya tenía el banco de una familia la primera vez que se abrió la versión nueva, esa es la otra. Con cualquiera de las dos basta.

A la mañana siguiente añadí una tercera regla, para la propia tienda. Si un teléfono nunca ha logrado cargar los productos de pago, no aplica ningún límite. Un producto que tarda en aprobarse no debería dejar a un padre o una madre atascado en el tercer hijo sin nada que comprar.

Cada regla era una suposición sobre quién tenía el teléfono en la mano: un niño, un viejo amigo de la app, alguien a quien la tienda había fallado. Las tres suposiciones eran generosas.

## Lo que volvió

El rechazo citaba dos directrices. Una era la 2.1(b), que significa que la revisión no pudo encontrar las compras dentro de la app. La otra era la 2.3.8, que trata de lo que dicen las páginas de la tienda.

El primer motivo tenía una respuesta sencilla. La compilación que fue a revisión, la 6, se subió a las 7:24 de la mañana del 6 de noviembre. La pantalla de compra entró en el código a las 10:36 de esa noche. A App Review le había llegado una versión de la app con diez cosas que comprar y ningún sitio donde comprarlas.

Pero cuando me puse a buscar, encontré una segunda manera en que podía pasar lo mismo, y esta estaba en una de las reglas generosas.

## Un teléfono de pruebas con una familia dentro

App Review instala las apps en sus propios teléfonos. Esos teléfonos no están recién sacados de la caja. Si uno se usó para mirar una versión anterior, quizá ya tenga dentro el banco de una familia. Instala encima la versión nueva, y la app ve un teléfono que tenía una familia antes del precio. Esa es mi segunda regla. Quien revisa se convierte en un cliente fiel de toda la vida y recibe Pro para siempre. Y alguien que lo tiene todo no ve ni un solo botón de compra.

No sé si eso fue lo que le pasó a quien revisó. La compilación 6 no tenía pantalla de compra, así que aquella vez no pudo ser el motivo. Pero la compilación correcta en el teléfono equivocado habría fallado exactamente igual, y yo no habría tenido ni idea de por qué.

Copié la regla de la app tal como era antes del 21 de noviembre y tal como es ahora, y ejecuté las dos en seis tipos de teléfono.

![Seis tipos de teléfono, y si cada uno cuenta como familia existente con la regla antigua y con la nueva]({img}/families.png "Las dos versiones de la regla, copiadas de la app. Solo cambia la última fila.")

El arreglo es estrecho. En los teléfonos de prueba, tanto de TestFlight como de revisión, ninguna de las dos señales cuenta ya. A las familias reales del App Store se las reconoce exactamente igual que antes. Si la app no puede leer su recibo en absoluto, se sigue poniendo del lado de la familia. Solo el teléfono que es claramente de pruebas pierde la bienvenida.

La regla estaba escrita para un padre o una madre que llevaba usando la app desde el verano. Nunca se me había ocurrido que la persona con más probabilidades de activarla el primer día fuera alguien desconocido que comprobaba si había algo que comprar.

## A quién le hablaba el nombre

El segundo motivo tardó más en arreglarse, porque estaba en 24 idiomas.

Catorce de los nombres en la tienda llevaban una palabra para niños. En inglés la app se llamaba «SukSuk Allowance: Kids Money». En alemán terminaba en «Kinder», en portugués en «Para crianças», en finlandés en «Lapset». Varios de los doce subtítulos que cambiaron le hablaban directamente al niño, como lo hace un libro de texto. Aprende sobre el ahorro y la inversión. Aprende a ahorrar.

![Seis de los nombres en la tienda antes y después del 21 de noviembre]({img}/names.png "Del archivo de textos de la tienda en el repositorio de la app. La última fila es la línea pequeña de encima de una imagen de resultados de búsqueda.")

El arreglo del commit es lo que entendí que significaba el rechazo: las palabras dirigidas a los niños tenían que salir de los nombres, los subtítulos y las imágenes. Los niños usan esta app, pero quien la descarga, la configura, tiene el PIN y paga por ella es el padre o la madre. Todo lo relativo al precio se había construido alrededor de eso, y el nombre decía lo contrario.

Así que los nombres pasaron a hablar de la familia y de la casa. «Kids Money» pasó a ser «Family Bank» (banco familiar). «Kinder» pasó a ser «Familie». Los subtítulos se dieron la vuelta para mirar a los padres.

![El subtítulo de la tienda en cuatro idiomas, pasando de aprender a enseñar]({img}/subtitle.gif "Antes y después en cuatro de los doce subtítulos que cambiaron. La palabra que cambió es el verbo.")

Ese es el «Teach» de la primera línea. El resto de la frase quedó igual. En inglés, español, portugués y vietnamita, la única palabra que se movió fue el verbo, del que le dices a un niño al que le dices a un padre o una madre.

Los pequeños titulares de las imágenes de resultados de búsqueda siguieron el mismo camino en 20 idiomas. En neerlandés, la línea que decía «dinero de bolsillo para niños» ahora decía «dinero de bolsillo en casa».

## El icono

Esa misma mañana cambió también el icono.

![El icono antiguo con un signo de won en una moneda, y el nuevo con una línea que sube]({img}/icons.png "Los dos sacados del historial de la app. El nuevo se dibujó el 21 de noviembre.")

El commit nombra dos cosas que quitó, el signo del won y las hojas que quedaban cortadas en el borde, y una cosa que no añadiría, con el número de la directriz al lado: ningún niño y ningún personaje. La moneda y el brote se quedaron. Lo que hay ahora en la moneda es una línea que sube.

## Lo que pasaron por alto las suposiciones

Mis tres reglas trataban de quién era probable que tuviera el teléfono en la mano. Ninguna imaginó a la única persona que con toda seguridad lo tendría antes que nadie: alguien con un teléfono de pruebas, comprobando si la app hace lo que dice su página de la tienda.

Desde ahí, la app se veía así. Un nombre que decía que era para niños. Un subtítulo que le decía a un niño que aprendiera. Y, si la compilación hubiera sido la correcta, un teléfono recibido como un viejo amigo al que nunca se le mostraba un precio.

La compilación que volvió a revisión el 21 de noviembre fue la 7. Tenía la pantalla de compra. Tenía la regla más estrecha para los teléfonos de prueba. Sus páginas les hablaban a los padres.

Las partes gratuitas no han cambiado desde que llegó el precio: la moneda familiar, la paga, la tienda, los intereses semanales, tres fondos de práctica y todas las lecciones, para dos niños y diez cosas en el estante. [SukSuk Allowance está en el App Store]({app}), y la pantalla de compra sigue estando solo detrás del PIN de los padres.
