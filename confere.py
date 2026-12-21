#!/usr/bin/env python3
"""confere-credito: confronta o que o escritório lançou com o extrato do Fisco.

Motor de regras sem IA. Dados fictícios (dados/exemplo). Veja SPEC.md.
Uso: python3 confere.py dados/exemplo/cliente.csv dados/exemplo/fisco.csv [--config config.json]
     [--saida saida] [--ao-alertar "comando"]
Saída: relatório em saida/relatorio.md e saida/divergencias.json. Código de saída 1 se houver alerta.
"""
import argparse, csv, json, os, subprocess, sys
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal

CLASSES = ["duplicado", "falta_no_fisco", "falta_no_cliente", "valor_divergente",
           "data_divergente", "credito_pendente", "credito_a_mais"]
PADRAO = {"tolerancia_valor": 0.01, "tolerancia_dias": 0, "alerta_acima": 100.0}


def ler(caminho, campo_credito):
    with open(caminho, newline="", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    for n, l in enumerate(linhas, start=2):
        try:
            l["valor"] = Decimal(l["valor"])
            l["credito"] = Decimal(l[campo_credito])
            l["data"] = date.fromisoformat(l["data"])
        except Exception as e:
            raise SystemExit(f"{caminho} linha {n}: valor, crédito ou data inválidos ({e})")
    return linhas


def conferir(cliente, fisco, cfg=None):
    """Devolve lista de divergências: dicts com classe, id, detalhe, valor (diferença em R$)."""
    cfg = {**PADRAO, **(cfg or {})}
    tol_v = Decimal(str(cfg["tolerancia_valor"]))
    tol_d = int(cfg["tolerancia_dias"])
    out = []
    contagem = Counter(l["id"] for l in cliente)
    unicos, vistos = [], set()
    for l in cliente:
        if l["id"] in vistos:
            continue
        vistos.add(l["id"])
        unicos.append(l)
    for i, n in contagem.items():
        if n > 1:
            l = next(x for x in cliente if x["id"] == i)
            out.append(dict(classe="duplicado", id=i, valor=l["credito"] * (n - 1),
                            detalhe=f"lançada {n} vezes no escritório; o crédito soma {n}x"))
    f_por_id = {l["id"]: l for l in fisco}
    c_por_id = {l["id"]: l for l in unicos}
    for i, c in c_por_id.items():
        f = f_por_id.get(i)
        if f is None:
            out.append(dict(classe="falta_no_fisco", id=i, valor=c["credito"],
                            detalhe="o escritório lançou e o extrato do Fisco não tem"))
            continue
        if abs(c["valor"] - f["valor"]) > tol_v:
            out.append(dict(classe="valor_divergente", id=i, valor=abs(c["valor"] - f["valor"]),
                            detalhe=f"escritório {c['valor']} × Fisco {f['valor']}"))
        if abs((c["data"] - f["data"]).days) > tol_d:
            out.append(dict(classe="data_divergente", id=i, valor=Decimal("0"),
                            detalhe=f"escritório {c['data']} × Fisco {f['data']}"))
        if c["credito"] + tol_v < f["credito"]:
            out.append(dict(classe="credito_pendente", id=i, valor=f["credito"] - c["credito"],
                            detalhe=f"o Fisco mostra {f['credito']} disponível e o escritório lançou {c['credito']}"))
        elif c["credito"] > f["credito"] + tol_v:
            out.append(dict(classe="credito_a_mais", id=i, valor=c["credito"] - f["credito"],
                            detalhe=f"o escritório lançou {c['credito']} e o Fisco mostra {f['credito']}"))
    for i, f in f_por_id.items():
        if i not in c_por_id:
            out.append(dict(classe="falta_no_cliente", id=i, valor=f["credito"],
                            detalhe="o Fisco tem e o escritório não lançou"))
    return out


def alerta(d, cfg):
    """Regra de alerta: vale dinheiro (credito_a_mais, duplicado) ou passa do limite configurado."""
    limite = Decimal(str(cfg.get("alerta_acima", PADRAO["alerta_acima"])))
    return d["classe"] in ("credito_a_mais", "duplicado") or d["valor"] >= limite


def relatorio(divs, cfg):
    por = defaultdict(list)
    for d in divs:
        por[d["classe"]].append(d)
    t = ["# Conferência de créditos", "", f"> {cfg.get('aviso', 'Dados fictícios.')}", ""]
    t.append(f"Divergências: **{len(divs)}** · alertas: **{sum(alerta(d, cfg) for d in divs)}**\n")
    for c in CLASSES:
        if c not in por:
            continue
        t.append(f"## {c} ({len(por[c])})")
        for d in por[c]:
            marca = " 🔔" if alerta(d, cfg) else ""
            t.append(f"- `{d['id']}` R$ {d['valor']:.2f}: {d['detalhe']}{marca}")
        t.append("")
    if not divs:
        t.append("Nenhuma divergência.")
    return "\n".join(t) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cliente"); p.add_argument("fisco")
    p.add_argument("--config", default=None)
    p.add_argument("--saida", default="saida")
    p.add_argument("--ao-alertar", default=None, help="comando shell rodado uma vez por alerta (usa $ID, $CLASSE, $VALOR)")
    a = p.parse_args(argv)
    cfg = dict(PADRAO)
    if a.config:
        cfg.update(json.load(open(a.config, encoding="utf-8")))
    divs = conferir(ler(a.cliente, "credito_lancado"), ler(a.fisco, "credito_disponivel"), cfg)
    os.makedirs(a.saida, exist_ok=True)
    open(os.path.join(a.saida, "relatorio.md"), "w", encoding="utf-8").write(relatorio(divs, cfg))
    json.dump([{**d, "valor": str(d["valor"]), "alerta": alerta(d, cfg)} for d in divs],
              open(os.path.join(a.saida, "divergencias.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    alertas = [d for d in divs if alerta(d, cfg)]
    if a.ao_alertar:
        for d in alertas:
            env = dict(os.environ, ID=d["id"], CLASSE=d["classe"], VALOR=str(d["valor"]))
            subprocess.run(a.ao_alertar, shell=True, env=env)
    print(f"{len(divs)} divergências, {len(alertas)} alertas. Relatório em {a.saida}/relatorio.md")
    return 1 if alertas else 0


if __name__ == "__main__":
    sys.exit(main())
