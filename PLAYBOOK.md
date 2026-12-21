# Playbook: construir o Confere Crédito do zero

## O que você vai construir

Um programa de uma página que compara duas planilhas (o que o escritório lançou e um extrato fictício do Fisco), aplica sete regras escritas numa especificação e gera um relatório com alertas. Roda no seu computador, sem IA e sem internet. Os dados e o formato são inventados.

```
cliente.csv ─┐
             ├─> confere.py ──> saida/relatorio.md
fisco.csv  ──┘   (regras da SPEC.md)  saida/divergencias.json
                        └─> --ao-alertar "seu comando", uma vez por alerta
```

## Antes de começar

- Python 3.9 ou mais novo e Git. Nenhum pacote extra. Custo: zero.
- Testado em Linux, com Python 3.12, em 21/12/2026. Windows e Mac não foram testados.

## A árvore final

```
confere-credito/
├── SPEC.md                 a especificação: cada linha vira um teste
├── confere.py              o motor de regras
├── config.json             tolerâncias e limite de alerta
├── dados/exemplo/          duas planilhas inventadas
│   ├── cliente.csv
│   └── fisco.csv
├── tests/test_confere.py   11 testes
└── README.md, FOCO.md, LICENSE, guia/
```

## Passos

1. 🧠 **Crie a pasta e o Git.** `mkdir confere-credito && cd confere-credito && git init -b main`. Conferência: `git status` diz "No commits yet".
2. 🧠 **Escreva a especificação primeiro.** Crie `SPEC.md` com uma tabela: situação, classe, alerta. As nove linhas do repositório são o modelo. Conferência: cada linha tem uma situação que você consegue descrever em uma frase.
3. 🤖 **Peça os dados de exemplo.** Prompt para o Claude Code ou o Codex: `Crie dados/exemplo/cliente.csv e fisco.csv com as colunas id,data,fornecedor,valor e credito_lancado (cliente) ou credito_disponivel (fisco). Invente 7 documentos de forma que cada regra da SPEC.md dispare ao menos uma vez. Dados fictícios.` Conferência: `wc -l dados/exemplo/*.csv` mostra 8 e 7 linhas.
4. 🤖 **Peça os testes antes do código.** Prompt: `Leia a SPEC.md e escreva tests/test_confere.py com unittest: um teste por linha da tabela, mais um que roda o exemplo inteiro e confere a lista exata de divergências.` Conferência: `python3 -m unittest discover -s tests` falha, porque o `confere.py` ainda não existe. Isso é esperado.
5. 🤖 **Peça o motor.** Prompt: `Escreva confere.py só com a biblioteca padrão. Funções ler(), conferir(cliente, fisco, cfg), alerta() e relatorio(). Use Decimal para dinheiro. Linha inválida para com a mensagem "linha N". Código de saída 1 se houver alerta; --ao-alertar roda um comando por alerta com $ID, $CLASSE e $VALOR.` O arquivo pronto está em `confere.py` neste repositório. Conferência: `python3 -m unittest discover -s tests` → `Ran 11 tests ... OK`.
6. 🧠 **Crie o config.json.** Três números: `tolerancia_valor` (0.01), `tolerancia_dias` (0) e `alerta_acima` (100.00). Conferência: `python3 confere.py dados/exemplo/cliente.csv dados/exemplo/fisco.csv --config config.json` → `7 divergências, 1 alertas`.
7. 🧠 **Leia o relatório.** `cat saida/relatorio.md`. O documento N007 aparece como duplicado, com sino. Conferência: o relatório tem as seções `duplicado`, `falta_no_fisco`, `falta_no_cliente`, `valor_divergente`, `data_divergente` e `credito_pendente`.
8. ⚙️ **Ligue o aviso.** `python3 confere.py ... --ao-alertar 'echo "$CLASSE $ID" >> avisos.txt'`. Conferência: `cat avisos.txt` → `duplicado N007`.
9. 🧠 **Troque pelos dados do seu cliente.** Fora do Git: ponha as planilhas numa pasta sua e rode com os caminhos delas.

## Agendamento (opcional)

Para conferir toda segunda de manhã, no Linux: `crontab -e` e a linha `0 8 * * 1 cd ~/confere-credito && python3 confere.py ~/dados/cliente.csv ~/dados/fisco.csv --config config.json --ao-alertar 'seu-comando'`. Veja se rodou olhando a data de `saida/relatorio.md`. Para parar, apague a linha.

## Quando der errado

- `linha N: valor, crédito ou data inválidos`: a planilha tem vírgula decimal ou data fora de AAAA-MM-DD. Use ponto nos valores e a data em ano-mês-dia.
- Nada casa: os ids dos dois lados não são o mesmo número de documento.
- O exemplo deu 7 divergências e o seu cliente deu centenas: aumente `tolerancia_valor` e `alerta_acima` antes de concluir que algo está errado.

## Próximos passos

- Mude uma regra: edite a `SPEC.md`, depois o teste, depois o `confere.py`.
- Nova regra, por exemplo "fornecedor diferente": uma linha na especificação, um teste, e três linhas no código.
- Nunca ponha dados reais de cliente no GitHub.
