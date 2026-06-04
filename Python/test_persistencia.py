# =============================================================================
# AURA - Testes automatizados da camada de persistencia
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Testes de persistencia.py. Para nao mexer no aura_dados.json
#              real, cada teste aponta persistencia.ARQUIVO_DADOS para um
#              arquivo temporario, restaurado no tearDown.
#
# Execucao:
#   cd Python
#   python -m unittest -v test_persistencia
# =============================================================================

import os
import json
import tempfile
import unittest

import dados
import persistencia


class BasePersistenciaTest(unittest.TestCase):
    """Isola o estado global e redireciona o arquivo de dados para um temporario."""

    def setUp(self):
        dados.tripulantes = []
        dados.historico = {}
        dados.alertas_missao = []

        # Redireciona o caminho do arquivo para um temporario unico por teste.
        self._arquivo_original = persistencia.ARQUIVO_DADOS
        descritor, self._caminho_tmp = tempfile.mkstemp(suffix=".json")
        os.close(descritor)
        os.remove(self._caminho_tmp)  # comeca SEM arquivo (simula 1a execucao)
        persistencia.ARQUIVO_DADOS = self._caminho_tmp

    def tearDown(self):
        persistencia.ARQUIVO_DADOS = self._arquivo_original
        if os.path.exists(self._caminho_tmp):
            os.remove(self._caminho_tmp)


# -----------------------------------------------------------------------------
# _serializar / _aplicar - conversao memoria <-> formato de disco
# -----------------------------------------------------------------------------
class TestSerializacao(BasePersistenciaTest):
    def test_serializar_gera_lista_plana_de_leituras(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "ISS", "ativo": True}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 78, "cortisol": 15, "qualidade_sono": 82},
            {"frequencia_cardiaca": 80, "cortisol": 14, "qualidade_sono": 85},
        ]}
        conteudo = persistencia._serializar()
        self.assertEqual(len(conteudo["tripulantes"]), 1)
        self.assertEqual(len(conteudo["leituras"]), 2)
        # Cada leitura plana carrega o id_tripulante para reconstruir depois.
        self.assertTrue(all(l["id_tripulante"] == 1 for l in conteudo["leituras"]))

    def test_round_trip_preserva_dados(self):
        # serializar -> aplicar deve devolver o mesmo estado logico.
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "ISS", "ativo": True}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 78, "cortisol": 15, "qualidade_sono": 82,
             "timestamp": "2026-06-01 09:00"},
        ]}
        conteudo = persistencia._serializar()
        dados.tripulantes = []
        dados.historico = {}
        persistencia._aplicar(conteudo)
        self.assertEqual(dados.tripulantes[0]["nome"], "Sofia")
        self.assertEqual(len(dados.historico[1]), 1)
        self.assertEqual(dados.historico[1][0]["timestamp"], "2026-06-01 09:00")

    def test_aplicar_com_tripulantes_vazio_nao_quebra(self):
        persistencia._aplicar({"tripulantes": [], "leituras": []})
        self.assertEqual(dados.tripulantes, [])
        self.assertEqual(dados.historico, {})

    def test_aplicar_com_leituras_vazio_nao_quebra(self):
        persistencia._aplicar({
            "tripulantes": [{"id": 1, "nome": "Sofia", "funcao": "Comandante",
                             "estacao": "ISS", "ativo": True}],
            "leituras": [],
        })
        self.assertEqual(dados.historico[1], [])

    def test_aplicar_ignora_leitura_orfa(self):
        # Leitura aponta para id 99 que nao existe na tripulacao -> descartada.
        persistencia._aplicar({
            "tripulantes": [{"id": 1, "nome": "Sofia", "funcao": "Comandante",
                             "estacao": "ISS", "ativo": True}],
            "leituras": [
                {"id_tripulante": 1, "frequencia_cardiaca": 78,
                 "cortisol": 15, "qualidade_sono": 82},
                {"id_tripulante": 99, "frequencia_cardiaca": 70,
                 "cortisol": 10, "qualidade_sono": 90},
            ],
        })
        self.assertEqual(len(dados.historico[1]), 1)
        self.assertNotIn(99, dados.historico)


# -----------------------------------------------------------------------------
# salvar_dados / carregar_dados - ciclo completo com arquivo real (temporario)
# -----------------------------------------------------------------------------
class TestSalvarCarregar(BasePersistenciaTest):
    def test_salvar_e_carregar_round_trip(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "ISS", "ativo": True}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 78, "cortisol": 15, "qualidade_sono": 82},
        ]}
        self.assertTrue(persistencia.salvar_dados())

        # Zera memoria e recarrega do disco.
        dados.tripulantes = []
        dados.historico = {}
        status = persistencia.carregar_dados()
        self.assertEqual(status, "ok")
        self.assertEqual(dados.tripulantes[0]["nome"], "Sofia")
        self.assertEqual(len(dados.historico[1]), 1)

    def test_carregar_sem_arquivo_retorna_novo(self):
        # Arquivo nao existe (removido no setUp); seed nao-vazio em memoria.
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "ISS", "ativo": True}
        ]
        dados.historico = {1: []}
        self.assertEqual(persistencia.carregar_dados(), "novo")

    def test_carregar_json_sem_chaves_obrigatorias_retorna_erro(self):
        with open(self._caminho_tmp, "w", encoding="utf-8") as f:
            json.dump({"foo": "bar"}, f)
        self.assertEqual(persistencia.carregar_dados(), "erro")

    def test_carregar_estrutura_inesperada_retorna_erro(self):
        # "tripulantes" como int faz _aplicar lancar TypeError no for - precisa
        # ser capturado e virar "erro", nao derrubar o programa.
        with open(self._caminho_tmp, "w", encoding="utf-8") as f:
            json.dump({"tripulantes": 5, "leituras": []}, f)
        self.assertEqual(persistencia.carregar_dados(), "erro")

    def test_carregar_json_corrompido_retorna_erro(self):
        with open(self._caminho_tmp, "w", encoding="utf-8") as f:
            f.write("{ isto nao e json valido ]")
        self.assertEqual(persistencia.carregar_dados(), "erro")

    def test_salvar_com_tripulantes_vazio_nao_sobrescreve(self):
        # Guarda defensiva: estado vazio nao deve apagar o arquivo em disco.
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "ISS", "ativo": True}
        ]
        dados.historico = {1: []}
        self.assertTrue(persistencia.salvar_dados())  # grava conteudo valido

        dados.tripulantes = []  # estado inconsistente
        self.assertFalse(persistencia.salvar_dados())  # recusa gravar

        # O arquivo em disco continua com o tripulante original.
        with open(self._caminho_tmp, "r", encoding="utf-8") as f:
            conteudo = json.load(f)
        self.assertEqual(len(conteudo["tripulantes"]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
