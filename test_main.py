
import unittest
from unittest.mock import patch, mock_open

import main


class TestGerenciadorDeTarefas(unittest.TestCase):

    def setUp(self):
        main.tarefas = []

    @patch("main.salvar_tarefas")
    @patch("builtins.input", return_value="Estudar Python")
    def test_adicionar_tarefa(self, entrada, salvar):
        main.adicionar_tarefa()

        self.assertEqual(len(main.tarefas), 1)
        self.assertEqual(main.tarefas[0]["nome"], "Estudar Python")
        self.assertFalse(main.tarefas[0]["concluida"])
        salvar.assert_called_once()

    @patch("main.salvar_tarefas")
    @patch("builtins.input", return_value="   ")
    def test_impedir_tarefa_vazia(self, entrada, salvar):
        main.adicionar_tarefa()

        self.assertEqual(len(main.tarefas), 0)
        salvar.assert_not_called()

    @patch("main.salvar_tarefas")
    @patch("builtins.input", return_value="1")
    def test_concluir_tarefa(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.concluir_tarefa()

        self.assertTrue(main.tarefas[0]["concluida"])
        salvar.assert_called_once()

    @patch("main.salvar_tarefas")
    @patch("builtins.input", return_value="1")
    def test_impedir_concluir_duas_vezes(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": True
        })

        main.concluir_tarefa()

        self.assertTrue(main.tarefas[0]["concluida"])
        salvar.assert_not_called()

    @patch("main.salvar_tarefas")
    @patch("builtins.input", side_effect=["1", "s"])
    def test_excluir_tarefa(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.excluir_tarefa()

        self.assertEqual(len(main.tarefas), 0)
        salvar.assert_called_once()

    @patch("main.salvar_tarefas")
    @patch("builtins.input", side_effect=["1", "n"])
    def test_cancelar_exclusao(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.excluir_tarefa()

        self.assertEqual(len(main.tarefas), 1)
        self.assertEqual(main.tarefas[0]["nome"], "Estudar Python")
        salvar.assert_not_called()

    @patch("builtins.open", mock_open(read_data="conteúdo inválido"))
    @patch("main.ARQUIVO")
    def test_carregar_arquivo_corrompido(self, arquivo):
        arquivo.exists.return_value = True

        resultado = main.carregar_tarefas()

        self.assertEqual(resultado, [])

    @patch("builtins.open", mock_open(read_data='{"nome": "Estudar Python"}'))
    @patch("main.ARQUIVO")
    def test_carregar_formato_invalido(self, arquivo):
        arquivo.exists.return_value = True

        resultado = main.carregar_tarefas()

        self.assertEqual(resultado, [])

    @patch("main.salvar_tarefas")
    @patch("builtins.input", return_value="abc")
    def test_concluir_com_numero_invalido(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.concluir_tarefa()

        self.assertFalse(main.tarefas[0]["concluida"])
        salvar.assert_not_called()

    @patch("main.salvar_tarefas")
    @patch("builtins.input", return_value="abc")
    def test_excluir_com_numero_invalido(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.excluir_tarefa()

        self.assertEqual(len(main.tarefas), 1)
        salvar.assert_not_called()

    @patch("builtins.open", side_effect=OSError("Falha simulada"))
    def test_falha_ao_salvar_tarefas(self, abrir):
        main.tarefas = [{
            "nome": "Estudar Python",
            "concluida": False
        }]

        resultado = main.salvar_tarefas()

        self.assertFalse(resultado)

    @patch("main.salvar_tarefas", return_value=False)
    @patch("builtins.input", return_value="1")
    def test_restaurar_tarefa_apos_falha_ao_concluir(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.concluir_tarefa()

        self.assertFalse(main.tarefas[0]["concluida"])
        salvar.assert_called_once()

    @patch("main.salvar_tarefas", return_value=False)
    @patch("builtins.input", return_value="Estudar Python")
    def test_remover_tarefa_apos_falha_ao_salvar(self, entrada, salvar):
        main.adicionar_tarefa()

        self.assertEqual(len(main.tarefas), 0)
        salvar.assert_called_once()

    @patch("main.salvar_tarefas", return_value=False)
    @patch("builtins.input", side_effect=["1", "s"])
    def test_restaurar_tarefa_apos_falha_ao_excluir(self, entrada, salvar):
        main.tarefas.append({
            "nome": "Estudar Python",
            "concluida": False
        })

        main.excluir_tarefa()

        self.assertEqual(len(main.tarefas), 1)
        self.assertEqual(main.tarefas[0]["nome"], "Estudar Python")
        salvar.assert_called_once()


if __name__ == "__main__":
    unittest.main()
