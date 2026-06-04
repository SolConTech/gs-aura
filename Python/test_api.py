# =============================================================================
# AURA - Testes automatizados da integracao com API externa
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Testes de api.py. A rede e SIMULADA com unittest.mock - nenhum
#              teste faz chamada HTTP real, entao a suite roda offline e rapido.
#
# Execucao:
#   cd Python
#   python -m unittest -v test_api
# =============================================================================

import io
import json
import unittest
from unittest import mock

import urllib.error

import api


def _resposta_falsa(payload):
    """Cria um objeto que imita o context manager de urlopen retornando payload."""
    corpo = json.dumps(payload).encode("utf-8")
    falsa = mock.MagicMock()
    falsa.__enter__.return_value = io.BytesIO(corpo)
    falsa.__exit__.return_value = False
    return falsa


class TestBuscarTripulacao(unittest.TestCase):
    def test_resposta_valida_retorna_ok_e_tripulacao(self):
        payload = {"people": [
            {"name": "Oleg", "craft": "ISS"},
            {"name": "Sunita", "craft": "Tiangong"},
        ]}
        with mock.patch("urllib.request.urlopen", return_value=_resposta_falsa(payload)):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "ok")
        self.assertEqual(len(tripulacao), 2)
        # Cada item vem como (id, nome, estacao), com ids em sequencia.
        self.assertEqual(tripulacao[0], (1, "Oleg", "ISS"))
        self.assertEqual(tripulacao[1], (2, "Sunita", "Tiangong"))

    def test_registro_incompleto_usa_padroes(self):
        # Pessoa sem "name"/"craft" -> .get com padrao nao quebra.
        payload = {"people": [{}]}
        with mock.patch("urllib.request.urlopen", return_value=_resposta_falsa(payload)):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "ok")
        self.assertEqual(tripulacao[0], (1, "Desconhecido", "Nave"))

    def test_elemento_nao_dict_e_ignorado(self):
        # Bug corrigido: elementos nao-dict em "people" nao podem quebrar
        # com AttributeError; devem ser pulados.
        payload = {"people": [
            {"name": "Oleg", "craft": "ISS"},
            "isto_nao_e_um_dict",
            12345,
        ]}
        with mock.patch("urllib.request.urlopen", return_value=_resposta_falsa(payload)):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "ok")
        self.assertEqual(len(tripulacao), 1)
        self.assertEqual(tripulacao[0][1], "Oleg")

    def test_people_ausente_retorna_erro(self):
        payload = {"numero": 0}  # sem a chave "people"
        with mock.patch("urllib.request.urlopen", return_value=_resposta_falsa(payload)):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "erro")
        self.assertEqual(tripulacao, [])

    def test_people_vazio_retorna_erro(self):
        payload = {"people": []}
        with mock.patch("urllib.request.urlopen", return_value=_resposta_falsa(payload)):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "erro")

    def test_falha_de_rede_retorna_offline(self):
        with mock.patch("urllib.request.urlopen",
                        side_effect=urllib.error.URLError("sem rede")):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "offline")
        self.assertEqual(tripulacao, [])

    def test_json_invalido_retorna_erro(self):
        # urlopen responde, mas o corpo nao e JSON valido.
        falsa = mock.MagicMock()
        falsa.__enter__.return_value = io.BytesIO(b"<html>nao sou json</html>")
        falsa.__exit__.return_value = False
        with mock.patch("urllib.request.urlopen", return_value=falsa):
            status, tripulacao = api.buscar_tripulacao()
        self.assertEqual(status, "erro")


if __name__ == "__main__":
    unittest.main(verbosity=2)
