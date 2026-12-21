# SPEC: confere-credito (desenvolvimento guiado por especificação)

Cada linha abaixo vira um teste em `tests/test_confere.py`. Mudou a regra? Mude aqui primeiro, depois o teste, depois o código.

Entradas: dois CSVs com `id, data, fornecedor, valor` + `credito_lancado` (escritório) ou `credito_disponivel` (extrato fictício do Fisco).

| # | Situação | Classe | Alerta |
|---|---|---|---|
| 1 | tudo igual | (nada) | não |
| 2 | id só no escritório | `falta_no_fisco` | se valor ≥ `alerta_acima` |
| 3 | id só no Fisco | `falta_no_cliente` | se valor ≥ `alerta_acima` |
| 4 | valores diferem mais que `tolerancia_valor` | `valor_divergente` | se diferença ≥ `alerta_acima` |
| 5 | datas diferem mais que `tolerancia_dias` | `data_divergente` | não |
| 6 | Fisco mostra crédito maior que o lançado | `credito_pendente` | se valor ≥ `alerta_acima` |
| 7 | escritório lançou crédito maior que o do Fisco | `credito_a_mais` | **sempre** |
| 8 | mesmo id lançado 2 ou mais vezes | `duplicado` | **sempre** |
| 9 | linha com valor, crédito ou data inválidos | para com `linha N` na mensagem | n/a |

Saída: `saida/relatorio.md`, `saida/divergencias.json`. Código de saída 1 se houver alerta. `--ao-alertar "cmd"` roda o comando uma vez por alerta com `$ID`, `$CLASSE`, `$VALOR`.

Fora da spec: cálculo de alíquota, layouts oficiais, assinatura digital, leitura de XML.
