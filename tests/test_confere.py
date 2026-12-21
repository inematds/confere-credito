import os, subprocess, sys, tempfile, unittest, json
from datetime import date
from decimal import Decimal as D
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import confere

RAIZ = os.path.join(os.path.dirname(__file__), "..")


def L(i, valor, cred, data="2027-01-05", forn="F-A"):
    return dict(id=i, valor=D(valor), credito=D(cred), data=date.fromisoformat(data), fornecedor=forn)


def classes(c, f, cfg=None):
    return sorted((d["classe"], d["id"]) for d in confere.conferir(c, f, cfg))


class Spec(unittest.TestCase):
    def test_tudo_igual_nao_avisa(self):
        self.assertEqual(classes([L("1", "100", "10")], [L("1", "100", "10")]), [])

    def test_falta_no_fisco(self):
        self.assertEqual(classes([L("1", "100", "10")], []), [("falta_no_fisco", "1")])

    def test_falta_no_cliente(self):
        self.assertEqual(classes([], [L("1", "100", "10")]), [("falta_no_cliente", "1")])

    def test_valor_divergente_respeita_tolerancia(self):
        self.assertEqual(classes([L("1", "100.00", "10")], [L("1", "100.01", "10")]), [])
        self.assertIn(("valor_divergente", "1"), classes([L("1", "100", "10")], [L("1", "105", "10")]))

    def test_data_divergente_so_acima_da_tolerancia(self):
        c, f = [L("1", "100", "10", "2027-01-05")], [L("1", "100", "10", "2027-01-07")]
        self.assertIn(("data_divergente", "1"), classes(c, f))
        self.assertEqual(classes(c, f, {"tolerancia_dias": 2}), [])

    def test_credito_pendente_e_a_mais(self):
        self.assertIn(("credito_pendente", "1"), classes([L("1", "100", "0")], [L("1", "100", "10")]))
        self.assertIn(("credito_a_mais", "1"), classes([L("1", "100", "20")], [L("1", "100", "10")]))

    def test_duplicado_conta_o_credito_extra(self):
        d = confere.conferir([L("1", "100", "10"), L("1", "100", "10")], [L("1", "100", "10")])
        dup = [x for x in d if x["classe"] == "duplicado"]
        self.assertEqual(len(dup), 1)
        self.assertEqual(dup[0]["valor"], D("10"))

    def test_alerta_so_para_dinheiro_ou_limite(self):
        cfg = {"alerta_acima": 100}
        self.assertTrue(confere.alerta(dict(classe="credito_a_mais", valor=D("1")), cfg))
        self.assertTrue(confere.alerta(dict(classe="falta_no_fisco", valor=D("100")), cfg))
        self.assertFalse(confere.alerta(dict(classe="falta_no_fisco", valor=D("99")), cfg))


class Exemplo(unittest.TestCase):
    def test_exemplo_da_pasta_dados(self):
        c = confere.ler(os.path.join(RAIZ, "dados/exemplo/cliente.csv"), "credito_lancado")
        f = confere.ler(os.path.join(RAIZ, "dados/exemplo/fisco.csv"), "credito_disponivel")
        esperado = [("credito_pendente", "N003"), ("credito_pendente", "N004"), ("data_divergente", "N006"),
                    ("duplicado", "N007"), ("falta_no_cliente", "N009"), ("falta_no_fisco", "N005"),
                    ("valor_divergente", "N004")]
        self.assertEqual(classes(c, f), esperado)

    def test_linha_invalida_para_com_mensagem(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as t:
            t.write("id,data,fornecedor,valor,credito_lancado\n1,2027-01-05,F,abc,1\n")
        with self.assertRaises(SystemExit) as e:
            confere.ler(t.name, "credito_lancado")
        self.assertIn("linha 2", str(e.exception))

    def test_cli_sai_1_com_alerta_e_roda_comando(self):
        with tempfile.TemporaryDirectory() as d:
            marca = os.path.join(d, "avisou.txt")
            r = subprocess.run([sys.executable, os.path.join(RAIZ, "confere.py"),
                                os.path.join(RAIZ, "dados/exemplo/cliente.csv"),
                                os.path.join(RAIZ, "dados/exemplo/fisco.csv"), "--saida", d,
                                "--ao-alertar", f'echo "$CLASSE $ID" >> {marca}'], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertEqual(open(marca).read().strip(), "duplicado N007")
            self.assertTrue(os.path.exists(os.path.join(d, "relatorio.md")))
            self.assertEqual(len(json.load(open(os.path.join(d, "divergencias.json")))), 7)


if __name__ == "__main__":
    unittest.main()
