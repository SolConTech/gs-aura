# =============================================================================
# AURA - Dados e constantes
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Estado em memoria do sistema (tripulantes, historico de leituras
#              e alertas) e as constantes compartilhadas pelos demais modulos.
#              Centralizar aqui evita repetir tabelas de status em cada arquivo.
# =============================================================================

# -----------------------------------------------------------------------------
# ESTADO GLOBAL EM MEMORIA
# -----------------------------------------------------------------------------
# Durante a execucao o AURA opera sobre este estado em memoria. Ele e a base
# (seed) usada quando nao ha cache em disco; persistencia.py carrega/grava o
# arquivo aura_dados.json para que os dados sobrevivam entre execucoes.
#
# 1) tripulantes: lista de DICIONARIOS com id, nome, funcao, estacao e ativo.
#    Dicionario porque os campos ficam nomeados e faceis de expandir.
#
# 2) historico: dicionario id_tripulante -> lista de leituras.
#    Dicionario porque o acesso e por ID (busca direta, sem percorrer tudo).
# -----------------------------------------------------------------------------

# Cada tripulante e um DICIONARIO com campos nomeados.
# - funcao : cargo na missao (Comandante, Medico de Bordo, ...).
# - estacao: nave/estacao onde esta. No seed local usamos a "Estacao Lunar"
#   do AURA; quando os dados vem da API, a estacao e a nave real (ISS, Tiangong).
# - ativo  : True se participa da operacao atual; False preserva historico.
tripulantes = [
    {"id": 1, "nome": "Sofia Nakamura",  "funcao": "Comandante",              "estacao": "Estação Lunar", "ativo": True},
    {"id": 2, "nome": "Lucas Almeida",   "funcao": "Médico de Bordo",         "estacao": "Estação Lunar", "ativo": True},
    {"id": 3, "nome": "Iara Costa",      "funcao": "Engenheira de Sistemas",  "estacao": "Estação Lunar", "ativo": True},
    {"id": 4, "nome": "Marcos Oliveira", "funcao": "Especialista em Robótica", "estacao": "Estação Lunar", "ativo": True},
    {"id": 5, "nome": "Helena Petrov",   "funcao": "Cientista de Missão",      "estacao": "Estação Lunar", "ativo": True},
]

# Historico inicial: cada tripulante ja comeca com uma leitura simulada para
# que as opcoes 3, 4 e 5 do menu tenham dados para mostrar logo de cara.
# Valores escolhidos para representar cenarios diferentes (estaveis, alerta,
# critico) e tornar a demonstracao mais rica.
historico = {
    1: [{"frequencia_cardiaca": 78,  "cortisol": 15, "qualidade_sono": 82}],
    2: [{"frequencia_cardiaca": 95,  "cortisol": 19, "qualidade_sono": 74}],
    3: [{"frequencia_cardiaca": 112, "cortisol": 24, "qualidade_sono": 58}],
    4: [{"frequencia_cardiaca": 88,  "cortisol": 17, "qualidade_sono": 71}],
    5: [{"frequencia_cardiaca": 128, "cortisol": 32, "qualidade_sono": 42}],
}

# Semaforo emocional usado em toda a UI: verde = ok, amarelo = alerta,
# vermelho = critico. Constante global para manter consistencia visual
# entre listagem, analise individual e relatorio consolidado.
ICONES_STATUS = {"stable": "🟢", "alert": "🟡", "critical": "🔴"}

# Scores numericos para comparar estados em ordem de gravidade.
# stable < alert < critical permite usar > para "piorou" e < para "melhorou"
# tanto no calculo de maior_risco do relatorio quanto na analise de
# tendencia individual do tripulante.
SCORES_STATUS = {"stable": 1, "alert": 2, "critical": 3}

# Funcoes de missao usadas para SIMULAR o cargo dos astronautas vindos da API
# (a API so informa nome e nave, nao o cargo). Tupla porque e uma lista fixa
# de configuracao - nao muda em tempo de execucao.
FUNCOES = (
    "Comandante",
    "Piloto",
    "Engenheiro de Voo",
    "Médico de Bordo",
    "Cientista de Missão",
    "Especialista em Robótica",
    "Especialista de Carga",
)

# Historico de alertas da missao: lista cronologica de leituras que entraram
# em "alert" ou "critical". Populada automaticamente em cadastrar_leitura,
# nunca limpada durante a execucao - serve como log da missao inteira.
alertas_missao = []
