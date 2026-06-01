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
# Tudo do AURA vive em memoria durante a execucao (sem arquivos externos).
#
# 1) tripulantes: lista de TUPLAS (id, nome, papel).
#    Tupla porque a identidade do tripulante e FIXA (nao muda na missao).
#
# 2) historico: dicionario id_tripulante -> lista de leituras.
#    Dicionario porque o acesso e por ID (busca direta, sem percorrer tudo).
# -----------------------------------------------------------------------------

tripulantes = [
    (1, "Sofia Nakamura",   "Comandante"),
    (2, "Lucas Almeida",    "Medico de Bordo"),
    (3, "Iara Costa",       "Engenheira de Sistemas"),
    (4, "Marcos Oliveira",  "Especialista em Robotica"),
    (5, "Helena Petrov",    "Cientista de Missao"),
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

# Historico de alertas da missao: lista cronologica de leituras que entraram
# em "alert" ou "critical". Populada automaticamente em cadastrar_leitura,
# nunca limpada durante a execucao - serve como log da missao inteira.
alertas_missao = []
