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