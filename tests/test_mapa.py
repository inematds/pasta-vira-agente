import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import mapa

def pasta_boa(raiz: Path):
    (raiz / "docs").mkdir()
    (raiz / "docs" / "contexto.md").write_text("# docs\n", encoding="utf-8")
    (raiz / "AGENTS.md").write_text(
        "# Mapa\n[docs](docs/contexto.md)\n<!-- arvore:inicio -->\n<!-- arvore:fim -->\n", encoding="utf-8")
    (raiz / "CLAUDE.md").write_text("Leia o AGENTS.md\n", encoding="utf-8")

class TestMapa(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.r = Path(self.tmp.name); pasta_boa(self.r)
    def tearDown(self):
        self.tmp.cleanup()
    def test_pasta_boa_aprova(self):
        self.assertEqual(mapa.conferir(self.r), [])
    def test_sem_agents(self):
        (self.r / "AGENTS.md").unlink()
        self.assertIn("falta o AGENTS.md", mapa.conferir(self.r)[0])
    def test_teto(self):
        (self.r / "AGENTS.md").write_text("x\n" * 61, encoding="utf-8")
        self.assertTrue(any("teto" in p for p in mapa.conferir(self.r)))
    def test_subpasta_sem_contexto(self):
        (self.r / "fotos").mkdir()
        self.assertTrue(any("fotos/" in p for p in mapa.conferir(self.r)))
    def test_link_quebrado(self):
        (self.r / "AGENTS.md").write_text("[x](nao-existe.md)\n", encoding="utf-8")
        self.assertTrue(any("link quebrado" in p for p in mapa.conferir(self.r)))
    def test_claude_nao_aponta(self):
        (self.r / "CLAUDE.md").write_text("Você é um assistente.\n", encoding="utf-8")
        self.assertTrue(any("CLAUDE.md" in p for p in mapa.conferir(self.r)))
    def test_atualizar_escreve_arvore(self):
        self.assertTrue(mapa.atualizar(self.r))
        self.assertIn("docs/  (1 arquivos)", (self.r / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertEqual(mapa.conferir(self.r), [])
    def test_exemplos_do_kit_aprovam(self):
        base = Path(__file__).resolve().parents[1]
        for p in ["modelo", "exemplos/marca", "exemplos/turma"]:
            self.assertEqual(mapa.conferir(base / p), [], p)

if __name__ == "__main__":
    unittest.main()
