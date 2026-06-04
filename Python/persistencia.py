# =============================================================================
# AURA - Persistencia em JSON
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Le e grava o estado da missao em um arquivo JSON real, para que
#              os dados sobrevivam entre execucoes. Toda a conversao entre o
#              formato em memoria e o formato em disco fica ISOLADA aqui (um
#              unico modulo com essa responsabilidade).
#
# Modelagem de proposito (licoes da sprint anterior):
#   * Salvamos apenas DADO BRUTO (tripulantes + leituras). Status e alertas
#     sao DERIVADOS e recalculados em runtime - nao misturamos dado computado
#     na coleao persistida.
#   * O historico em memoria e um dicionario com chave INT ({1: [...]}). Como
#     JSON so aceita chave string, gravamos as leituras como uma LISTA PLANA
#     RELACIONAL ([{"id_tripulante": 1, ...}]). Assim os ids continuam inteiros
#     e evitamos conversoes int->str->int espalhadas pelo codigo.
# =============================================================================

import os
import json

import dados

# Caminho do arquivo montado a partir da pasta DESTE modulo, e nao do diretorio
# de onde o python foi chamado - assim o JSON e sempre encontrado, rodando de
# qualquer lugar (python main.py, IDE, etc.).
ARQUIVO_DADOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "aura_dados.json",
)


# -----------------------------------------------------------------------------
# FUNCAO: _serializar
# -----------------------------------------------------------------------------
# Converte o estado em memoria para um dicionario pronto para virar JSON.
# Faz a "ida": dicionarios de tripulantes e historico {id: [...]} -> lista plana.
# -----------------------------------------------------------------------------
def _serializar():
    tripulantes_json = [
        {
            "id":      t["id"],
            "nome":    t["nome"],
            "funcao":  t["funcao"],
            "estacao": t["estacao"],
            "ativo":   t.get("ativo", True),
        }
        for t in dados.tripulantes
    ]

    leituras_json = []
    for id_t, leituras in dados.historico.items():
        for leitura in leituras:
            leituras_json.append({
                "id_tripulante":       id_t,
                "frequencia_cardiaca": leitura["frequencia_cardiaca"],
                "cortisol":            leitura["cortisol"],
                "qualidade_sono":      leitura["qualidade_sono"],
                "timestamp":           leitura.get("timestamp", ""),
            })

    return {"tripulantes": tripulantes_json, "leituras": leituras_json}


# -----------------------------------------------------------------------------
# FUNCAO: _aplicar
# -----------------------------------------------------------------------------
# Reconstroi o estado em memoria a partir do dicionario lido do JSON.
# Faz a "volta": dicts de tripulantes e lista plana -> historico {id: [...]}.
# -----------------------------------------------------------------------------
def _aplicar(conteudo):
    # tripulantes volta a ser lista de DICIONARIOS.
    # .get com padrao mantem compatibilidade com caches antigos sem esses campos.
    dados.tripulantes = [
        {
            "id":      t["id"],
            "nome":    t["nome"],
            "funcao":  t.get("funcao", "Tripulante"),
            "estacao": t.get("estacao", "—"),
            "ativo":   t.get("ativo", True),
        }
        for t in conteudo["tripulantes"]
    ]

    # historico: cria uma lista vazia por tripulante e distribui as leituras.
    dados.historico = {t["id"]: [] for t in dados.tripulantes}
    for leitura in conteudo["leituras"]:
        id_t = leitura["id_tripulante"]
        # Ignora leitura orfa (id que nao existe mais na tripulacao).
        if id_t in dados.historico:
            dados.historico[id_t].append({
                "frequencia_cardiaca": leitura["frequencia_cardiaca"],
                "cortisol":            leitura["cortisol"],
                "qualidade_sono":      leitura["qualidade_sono"],
                "timestamp":           leitura.get("timestamp", ""),
            })


# -----------------------------------------------------------------------------
# FUNCAO: salvar_dados
# -----------------------------------------------------------------------------
# Grava o estado atual no arquivo JSON. Retorna True em sucesso e False se
# houver erro de escrita (permissao, disco cheio, etc.) - assim a camada de
# tela pode avisar o operador sem que o programa quebre.
# -----------------------------------------------------------------------------
def salvar_dados():
    # Guarda defensiva: nunca sobrescreve o arquivo com estado vazio. No fluxo
    # normal a lista nunca esvazia (remocao e logica, via ativo=False), entao
    # tripulantes==[] indica estado inconsistente - preservamos o JSON em disco
    # em vez de apagar a missao inteira por engano.
    if not dados.tripulantes:
        return False
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
            json.dump(_serializar(), arquivo, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


# -----------------------------------------------------------------------------
# FUNCAO: carregar_dados
# -----------------------------------------------------------------------------
# Carrega o estado do arquivo JSON para a memoria. Devolve um codigo de status
# para a camada de tela decidir a mensagem:
#   "ok"   -> dados carregados de um arquivo valido
#   "novo" -> arquivo nao existia; mantem a tripulacao inicial (seed de
#             dados.py) e ja grava o arquivo com ela
#   "erro" -> arquivo existe mas esta corrompido/fora do formato; mantem o seed
# -----------------------------------------------------------------------------
def carregar_dados():
    if not os.path.exists(ARQUIVO_DADOS):
        # Primeira execucao: persiste o seed de dados.py para criar o arquivo.
        salvar_dados()
        return "novo"

    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            conteudo = json.load(arquivo)

        # Validacao minima de estrutura antes de confiar no conteudo.
        if "tripulantes" not in conteudo or "leituras" not in conteudo:
            return "erro"

        _aplicar(conteudo)
        return "ok"
    except (json.JSONDecodeError, OSError, KeyError, TypeError):
        # Arquivo ilegivel ou fora do formato esperado: nao quebra o programa,
        # segue com o seed que ja esta em memoria.
        return "erro"
