# Confere Crédito: do the credits your firm recorded match the tax authority’s records?

[![Confere Crédito](guia/assets/banner-en.jpg)](https://inematds.github.io/confere-credito/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## 📖 User guide

Full guide (landing page and walkthrough) at **https://inematds.github.io/confere-credito/guia/en/**

## What it is

You can check for yourself whether the credits you recorded for a client match the tax authority’s records and get an alert when they differ. The kit reads two spreadsheets (your firm’s records and a statement from the tax authority), applies seven rules defined in [SPEC.md](SPEC.md), and generates a report. It runs on your computer without AI or an internet connection. It requires Python 3.12 (the version it was tested with; later versions should work but were not tested).

**The data is fictional and the format is made up.** The kit runs independently of the tax authority’s APIs and file formats. It illustrates the method with written rules, tests, and alerts. It leaves tax calculations to your existing workflow.

The idea came from Roberto Dias Duarte’s [Instagram post](https://www.instagram.com/p/DhAOznGn_NV/) about the technology architecture Serpro presented for Brazil’s tax reform. The post ends with four steps. Choose a client, study the rule, test a reconciliation, and measure the result. The post cites Serpro for the figures of 110 billion records per year and 3,488 per second. The 4.4 PB figure is Duarte’s estimate. This is an independent kit.

## Get started by asking your AI assistant

```
Download https://github.com/inematds/confere-credito, run the tests and the sample reconciliation, and show me the report. Before installing anything, tell me what you plan to install and wait for my approval. Then help me replace the sample CSVs with files from one of my clients (keep real data off GitHub) and adjust the tolerance and alert threshold in config.json.
```

## The rules

| Class | Flagged when | Alert |
|---|---|---|
| `falta_no_fisco` | You recorded an entry that is missing from the statement | Above the threshold |
| `falta_no_cliente` | The statement contains an entry you did not record | Above the threshold |
| `valor_divergente` | Amounts differ by more than the tolerance | Above the threshold |
| `data_divergente` | Dates differ by more than the tolerance | No |
| `credito_pendente` | The tax authority shows more credit than you recorded | Above the threshold |
| `credito_a_mais` | You recorded more credit than the tax authority shows | Always |
| `duplicado` | The same document was recorded more than once | Always |

## How much it costs

The guide and the kit are free. The check runs on your computer, with no AI, no account, and no usage fees. If you want an AI to install, adjust, or build the kit, you use the one you already have, within your plan's limit. For the plan's price, check the official site.

- **🧠 AI:** Optional: downloads the kit, runs the example, helps you swap in your spreadsheets and adjust the thresholds, or builds everything from scratch. Uses your plan's limit.
- **⚙️ Software, no AI:** Python compares the two spreadsheets, applies the seven rules, generates the report with alerts, and runs the tests. Doesn't use AI.

## What’s in the kit

This kit helps you check whether the tax credits you recorded for a client match the tax authority’s statement and see every discrepancy in a report. Here’s what you get:

**Main components**

- **[Spreadsheet check](confere.py)**: compares the accounting firm’s entries with the tax authority’s statement, one document at a time, and flags seven types of discrepancies.
- **[Report with alerts](confere.py)**: groups discrepancies by type, shows the document number, amount, and reason for each one, and marks any that trigger an alert with a bell icon.
- **[Automatic notifications](confere.py)**: runs a command you choose whenever an alert is triggered, such as adding the issue to a list. Email and WhatsApp require separate setup.
- **[Rule specification (in Portuguese)](SPEC.md)**: uses a table to explain what counts as a discrepancy, when it triggers an alert, and which columns the spreadsheets must include.
- **[Tolerance and alert settings](config.json)**: stores how much the amounts and dates can differ without being flagged, along with the alert threshold for certain discrepancies.

**What’s included**

- **[Playbook for building the kit from scratch (in Portuguese)](PLAYBOOK.md)**: walks you through building the kit in nine steps, with ready-to-use prompts for your AI assistant and a check at each step.
- **[Sample spreadsheets](dados/exemplo)**: includes two made-up spreadsheets, one from the accounting firm and one from the tax authority, that produce seven discrepancies and one alert for you to practice with.
- **[Rule tests](tests/test_confere.py)**: uses 11 tests to verify that the rules and the sample still produce the expected results after a change.

## The process, from start to finish

1. ⚙️ Download with `git clone https://github.com/inematds/confere-credito && cd confere-credito`
2. ⚙️ Verify that it works with `python3 -m unittest discover -s tests` (11 tests)
3. ⚙️ Run the example with `python3 confere.py dados/exemplo/cliente.csv dados/exemplo/fisco.csv --config config.json` and open `saida/relatorio.md` (7 discrepancies, 1 alert)
4. 🧠 Choose a client and export two spreadsheets with the columns listed in [SPEC.md](SPEC.md). Keep real data on your computer and out of Git.
5. 🧠 Adjust `tolerancia_valor`, `tolerancia_dias`, and `alerta_acima` in `config.json`
6. ⚙️ Run the check on your files with `python3 confere.py cliente.csv fisco.csv --config config.json`
7. ⚙️ Get notified with `... --ao-alertar 'echo "$CLASSE $ID R$ $VALOR" >> avisos.txt'` (replace `echo` with an email or WhatsApp command)
8. 🧠 Review each alert against the invoice. The kit flags discrepancies, and the accountant decides what to do.
9. 🧠 If a rule changes, edit SPEC.md first, then the test, then the code.

## Limitations

- Testing covered only the sample CSVs and hand-written cases (11 tests). The kit has never been tested with real data and does not support the tax authority’s actual format.
- The kit reads the credit amount directly from the spreadsheet. It does not calculate tax rates or tax amounts.
- The check matches records by document `id`. If the two sides use different IDs, the records will not match.
- An accountant remains responsible for tax advice and judgment. Respect client confidentiality and Brazil’s General Data Protection Law (LGPD) when using client data.

Build from scratch with [PLAYBOOK.md](PLAYBOOK.md). For the project’s focus and sources, see [FOCO.md](FOCO.md).