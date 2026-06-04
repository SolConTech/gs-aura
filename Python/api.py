# =============================================================================
# AURA - Integracao com API externa
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Busca a tripulacao em uma API publica real - a Open Notify, que
#              lista os astronautas que estao NESTE MOMENTO no espaco (nome e
#              nave). Deixa o projeto mais proximo de um sistema real, puxando
#              dados ao vivo em vez de uma lista fixa no codigo.
#
# Usa apenas urllib (biblioteca padrao do Python) - nao precisa de pip install.
# A API nao fornece biometria; esses valores sao simulados em logica.py.
# =============================================================================

import json
import urllib.request
import urllib.error

# Endpoint publico, gratuito e sem autenticacao.
API_URL = "http://api.open-notify.org/astros.json"

# Tempo maximo de espera (segundos). Sem isso, um boot offline travaria
# esperando a rede indefinidamente.
TIMEOUT_SEGUNDOS = 8


# -----------------------------------------------------------------------------
# FUNCAO: buscar_tripulacao
# -----------------------------------------------------------------------------
# Consulta a API e devolve uma tupla (status, tripulacao):
#   ("ok",      [(id, nome, estacao), ...]) -> dados recebidos com sucesso
#   ("offline", [])                         -> sem internet / API fora / timeout
#   ("erro",    [])                         -> respondeu, mas em formato inesperado
#
# Cada item traz (id, nome, estacao). A FUNCAO/cargo nao vem da API - quem a
# simula e logica.definir_tripulacao. Os ids sao gerados em sequencia (1..N)
# na ordem retornada pela API.
# -----------------------------------------------------------------------------
def buscar_tripulacao():
    try:
        with urllib.request.urlopen(API_URL, timeout=TIMEOUT_SEGUNDOS) as resposta:
            conteudo = json.loads(resposta.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError):
        # Falha de rede: sem conexao, DNS, timeout, API fora do ar, etc.
        return ("offline", [])
    except (json.JSONDecodeError, ValueError):
        # Veio resposta, mas nao era um JSON valido.
        return ("erro", [])

    # A API valida traz a chave "people" com uma lista de astronautas.
    pessoas = conteudo.get("people")
    if not isinstance(pessoas, list) or len(pessoas) == 0:
        return ("erro", [])

    tripulacao = []
    for i, pessoa in enumerate(pessoas, start=1):
        # A API deveria trazer dicionarios; um elemento de outro tipo
        # (string, numero) quebraria o .get com AttributeError. Ignora.
        if not isinstance(pessoa, dict):
            continue
        # .get com padrao protege contra registros incompletos da API.
        nome = pessoa.get("name", "Desconhecido")
        # "craft" e a nave/estacao onde a pessoa esta (ISS, Tiangong, ...).
        # Vira a ESTACAO do tripulante. A funcao/cargo e simulada depois.
        estacao = pessoa.get("craft", "Nave")
        tripulacao.append((i, nome, estacao))

    return ("ok", tripulacao)
