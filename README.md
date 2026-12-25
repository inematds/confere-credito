# Confere Crédito: o que o escritório lançou bate com o que o Fisco mostra?

[![Confere Crédito](guia/assets/banner.jpg)](https://inematds.github.io/confere-credito/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/confere-credito/guia/**

## O que é

Você vai conseguir conferir, sozinho, se os créditos que lançou para o cliente batem com o que o Fisco mostra, e receber um alerta quando não batem. O kit lê duas planilhas (a do escritório e um extrato do Fisco), aplica sete regras escritas na [SPEC.md](SPEC.md) e gera um relatório. Roda no seu computador, sem IA e sem internet. Precisa de Python 3.12 (testado; versões mais novas devem servir, sem teste).

**Os dados são fictícios e o formato é inventado.** O kit não usa as APIs nem os layouts do Fisco e não calcula tributo. Ele mostra o método: regra escrita, teste, alerta.

A ideia veio do post de Roberto Dias Duarte sobre a arquitetura tecnológica da Reforma Tributária apresentada pelo Serpro ([post no Instagram](https://www.instagram.com/p/DhAOznGn_NV/)), que termina em: escolha um cliente, estude a regra, teste uma conciliação, meça o resultado. Os números do post (110 bilhões de registros por ano, 3.488 por segundo) são do post, citando o Serpro; a conta de 4,4 PB é estimativa do autor. Este kit não é do autor nem do Serpro.

## Começar pedindo à sua IA

```
Baixe https://github.com/inematds/confere-credito, rode os testes e a conferência de exemplo e mostre o relatório. Antes de instalar qualquer coisa, me diga o que vai instalar e espere o meu sim. Depois me ajude a trocar os CSVs de exemplo pelos de um cliente meu (sem dados reais no GitHub) e a ajustar a tolerância e o limite de alerta no config.json.
```

## As regras

| classe | avisa quando | alerta |
|---|---|---|
| `falta_no_fisco` | você lançou e o extrato não tem | acima do limite |
| `falta_no_cliente` | o extrato tem e você não lançou | acima do limite |
| `valor_divergente` | valores diferem além da tolerância | acima do limite |
| `data_divergente` | datas diferem além da tolerância | não |
| `credito_pendente` | o Fisco mostra mais crédito do que você lançou | acima do limite |
| `credito_a_mais` | você lançou mais crédito do que o Fisco mostra | sempre |
| `duplicado` | o mesmo documento foi lançado mais de uma vez | sempre |

## Quanto custa

O guia e o kit são gratuitos. A conferência roda no seu computador, sem IA, sem conta e sem cobrança por uso. Se quiser que uma IA instale, ajuste ou construa o kit, você usa a que já tem, dentro do limite do seu plano. O preço do plano, confira no site oficial.

- **🧠 IA:** Opcional: baixa o kit, roda o exemplo, ajuda a trocar as planilhas e ajustar os limites, ou constrói tudo do zero. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O Python compara as duas planilhas, aplica as sete regras, gera o relatório com alertas e roda os testes. Não gasta IA.

## O que vem no kit

Este kit serve para você conferir se os créditos lançados para o cliente batem com o extrato do Fisco e ver, num relatório, cada ponto que não bate. Para isso, você recebe:

**As peças principais**

- **[Conferência das planilhas](confere.py)**: compara os lançamentos do escritório com o extrato, documento por documento, e aponta sete tipos de divergência.
- **[Relatório com alertas](confere.py)**: mostra as divergências por tipo, com documento, valor e motivo, e põe um sino nas que viram alerta.
- **[Aviso automático](confere.py)**: roda um comando escolhido por você a cada alerta, como anotar o caso numa lista. E-mail e WhatsApp não vêm prontos.
- **[Especificação das regras](SPEC.md)**: explica em uma tabela o que conta como divergência, quando vira alerta e quais colunas a planilha precisa ter.
- **[Ajustes de tolerância e alerta](config.json)**: guarda a diferença de valor e de dias aceita sem registrar divergência e o valor que faz certas divergências virarem alerta.

**O que vem junto**

- **[Playbook para construir do zero](PLAYBOOK.md)**: ensina a montar o kit em nove passos, com pedidos prontos para a sua IA e uma conferência em cada passo.
- **[Planilhas de exemplo](dados/exemplo)**: traz dois arquivos inventados, do escritório e do Fisco, que geram sete divergências e um alerta para você treinar.
- **[Testes das regras](tests/test_confere.py)**: confere com 11 testes se as regras e o exemplo continuam dando o resultado esperado depois de uma mudança.

## O processo, do início ao fim

1. ⚙️ Baixar: `git clone https://github.com/inematds/confere-credito && cd confere-credito`
2. ⚙️ Provar que funciona: `python3 -m unittest discover -s tests` (11 testes)
3. ⚙️ Rodar o exemplo: `python3 confere.py dados/exemplo/cliente.csv dados/exemplo/fisco.csv --config config.json` e abrir `saida/relatorio.md` (7 divergências, 1 alerta)
4. 🧠 Escolher um cliente e exportar duas planilhas com as colunas de [SPEC.md](SPEC.md). Dados reais ficam só no seu computador, fora do Git.
5. 🧠 Ajustar `tolerancia_valor`, `tolerancia_dias` e `alerta_acima` no `config.json`
6. ⚙️ Rodar nos seus arquivos: `python3 confere.py cliente.csv fisco.csv --config config.json`
7. ⚙️ Receber o aviso: `... --ao-alertar 'echo "$CLASSE $ID R$ $VALOR" >> avisos.txt'` (troque o `echo` por e-mail ou WhatsApp)
8. 🧠 Revisar cada alerta com a nota na mão: o kit aponta, quem decide é o contador
9. 🧠 Mudou a regra? Edite a SPEC.md, depois o teste, depois o código

## Limites

- Testado só com os CSVs de exemplo e casos escritos à mão (11 testes). Não foi testado com dados reais nem com o formato real do Fisco, que este kit não conhece.
- Não calcula alíquota nem imposto. O crédito é um número que vem na planilha.
- A conferência é por `id` do documento. Se os dois lados usam ids diferentes, nada casa.
- Não substitui o contador nem dá parecer fiscal. Respeite sigilo e LGPD ao usar dados de cliente.

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md). Foco e fontes: [FOCO.md](FOCO.md).
