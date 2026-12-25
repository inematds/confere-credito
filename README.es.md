# Confere Crédito: ¿lo que registró el despacho coincide con lo que muestra el Fisco?

[![Confere Crédito](guia/assets/banner-es.jpg)](https://inematds.github.io/confere-credito/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso): **https://inematds.github.io/confere-credito/guia/es/**

## Qué es

Podrás comprobar por tu cuenta si los créditos que registraste para tu cliente coinciden con lo que muestra el Fisco y recibir una alerta cuando haya diferencias. El kit lee dos hojas de cálculo (la del despacho y un extracto del Fisco), aplica siete reglas escritas en [SPEC.md](SPEC.md) y genera un informe. Funciona en tu computadora, sin IA y sin internet. Requiere Python 3.12 (la versión probada; las más nuevas deberían servir, sin prueba).

**Los datos son ficticios y el formato es inventado.** El kit no usa las API ni los formatos del Fisco y no calcula tributos. Muestra el método en tres pasos: escribir la regla, probarla y emitir una alerta.

La idea surgió de la publicación de Roberto Dias Duarte sobre la arquitectura tecnológica de la Reforma Tributaria presentada por Serpro ([publicación en Instagram](https://www.instagram.com/p/DhAOznGn_NV/)). La publicación termina con una propuesta: elige un cliente, estudia la regla, prueba una conciliación y mide el resultado. Las cifras de 110 mil millones de registros al año y 3.488 por segundo aparecen en la publicación, que cita a Serpro. El cálculo de 4,4 PB es una estimación del autor. Este kit no es del autor ni de Serpro.

## Empieza pidiéndoselo a tu IA

```
Descarga https://github.com/inematds/confere-credito, ejecuta las pruebas y la comprobación de ejemplo, y muéstrame el informe. Antes de instalar cualquier cosa, dime qué vas a instalar y espera mi aprobación. Después, ayúdame a sustituir los CSV de ejemplo por los de un cliente mío (sin subir datos reales a GitHub) y a ajustar la tolerancia y el umbral de alerta en config.json.
```

## Las reglas

| clase | avisa cuando | alerta |
|---|---|---|
| `falta_no_fisco` | registraste el documento y no aparece en el extracto | por encima del umbral |
| `falta_no_cliente` | el documento aparece en el extracto y no lo registraste | por encima del umbral |
| `valor_divergente` | la diferencia entre los importes supera la tolerancia | por encima del umbral |
| `data_divergente` | la diferencia entre las fechas supera la tolerancia | no |
| `credito_pendente` | el Fisco muestra más crédito del que registraste | por encima del umbral |
| `credito_a_mais` | registraste más crédito del que muestra el Fisco | siempre |
| `duplicado` | el mismo documento se registró más de una vez | siempre |

## Cuánto cuesta

La guía y el kit son gratuitos. La comparación se ejecuta en tu computadora, sin IA, sin cuenta y sin cobro por uso. Si quieres que una IA instale, ajuste o cree el kit, usas la que ya tienes, dentro del límite de tu plan. El precio del plan, consúltalo en el sitio oficial.

- **🧠 IA:** Opcional: descarga el kit, ejecuta el ejemplo, ayuda a cambiar las hojas de cálculo y ajustar los límites, o crea todo desde cero. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Python compara las dos hojas de cálculo, aplica las siete reglas, genera el informe con alertas y ejecuta las pruebas. No gasta IA.

## Qué incluye el kit

Este kit te ayuda a comprobar si los créditos que registraste para tu cliente coinciden con los del extracto del Fisco y a ver cada diferencia en un informe. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Comparación de las hojas de cálculo](confere.py)**: compara los registros del despacho contable con el extracto del Fisco, documento por documento, e identifica siete tipos de diferencias.
- **[Informe con alertas](confere.py)**: muestra las diferencias por tipo, con el documento, el importe y el motivo, y marca con una campana las que generan una alerta.
- **[Aviso automático](confere.py)**: ejecuta un comando que tú eliges cada vez que se genera una alerta, como anotar el caso en una lista. El correo electrónico y WhatsApp requieren configuración.
- **[Especificación de las reglas (en portugués)](SPEC.md)**: explica en una tabla qué cuenta como diferencia, cuándo genera una alerta y qué columnas debe tener la hoja de cálculo.
- **[Ajustes de tolerancia y umbral de alerta](config.json)**: guarda la diferencia de importe y de días que aceptas sin que se registre una diferencia, además del umbral a partir del cual ciertas diferencias generan una alerta.

**Qué más incluye**

- **[Manual para crear el kit desde cero (en portugués)](PLAYBOOK.md)**: te guía para crear el kit en nueve pasos, con instrucciones listas para tu IA y una comprobación en cada paso.
- **[Hojas de cálculo de ejemplo](dados/exemplo)**: incluye dos archivos con datos ficticios, uno del despacho contable y otro del Fisco, que generan siete diferencias y una alerta para que practiques.
- **[Pruebas de las reglas](tests/test_confere.py)**: comprueba con 11 pruebas que las reglas y el ejemplo sigan dando el resultado esperado después de un cambio.

## El proceso de principio a fin

1. ⚙️ Descarga el kit con `git clone https://github.com/inematds/confere-credito && cd confere-credito`
2. ⚙️ Comprueba que funciona con `python3 -m unittest discover -s tests` (11 pruebas)
3. ⚙️ Ejecuta el ejemplo con `python3 confere.py dados/exemplo/cliente.csv dados/exemplo/fisco.csv --config config.json` y abre `saida/relatorio.md` (7 discrepancias, 1 alerta)
4. 🧠 Elige un cliente y exporta dos hojas de cálculo con las columnas de [SPEC.md](SPEC.md). Los datos reales se quedan en tu computadora, fuera de Git.
5. 🧠 Ajusta `tolerancia_valor`, `tolerancia_dias` y `alerta_acima` en `config.json`
6. ⚙️ Ejecuta la comprobación con tus archivos usando `python3 confere.py cliente.csv fisco.csv --config config.json`
7. ⚙️ Recibe el aviso con `... --ao-alertar 'echo "$CLASSE $ID R$ $VALOR" >> avisos.txt'` (sustituye `echo` por un comando que envíe un correo electrónico o un mensaje de WhatsApp)
8. 🧠 Revisa cada alerta con el comprobante a mano. El kit señala las discrepancias y el contador toma la decisión.
9. 🧠 ¿Cambió la regla? Edita primero SPEC.md, luego la prueba y después el código.

## Límites

- Solo se probó con los CSV de ejemplo y con casos escritos a mano (11 pruebas). El kit no conoce el formato real del Fisco y no se ha probado con ese formato ni con datos reales.
- No calcula tasas ni impuestos. El importe del crédito viene en la hoja de cálculo.
- La comprobación se hace por `id` de documento. Si las dos hojas usan identificadores distintos, los documentos no se pueden emparejar.
- No sustituye al contador ni emite dictámenes fiscales. Respeta la confidencialidad y la LGPD al usar datos de clientes.

Cómo construirlo desde cero en [PLAYBOOK.md](PLAYBOOK.md). Enfoque y fuentes en [FOCO.md](FOCO.md).