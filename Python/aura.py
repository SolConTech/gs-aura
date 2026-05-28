# =============================================================================
# AURA - Sistema de Monitoramento Emocional para Tripulacoes Espaciais
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Versao em linha de comando do AURA. Coleta leituras biometricas
#              de tripulantes em missoes espaciais, calcula estado emocional
#              individual e coletivo, e gera relatorios da missao.
# =============================================================================

import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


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


# -----------------------------------------------------------------------------
# HELPERS DE INTERFACE
# -----------------------------------------------------------------------------
# Funcoes auxiliares para reduzir repeticao dos cabecalhos, separadores e
# pausas que aparecem em todas as telas. Centralizam o estilo visual num
# unico lugar - se um dia precisarmos mudar a largura ou o caractere de
# separacao, mudamos so aqui.
# -----------------------------------------------------------------------------

LARGURA_MENU   = 60   # telas de formulario e mensagens
LARGURA_TABELA = 70   # telas com colunas (listagem, relatorio, alertas)


def imprimir_titulo(titulo, largura=LARGURA_MENU):
    print()
    print("=" * largura)
    print(titulo.center(largura))
    print("=" * largura)


def imprimir_separador(largura=LARGURA_MENU, char="-"):
    print(char * largura)


def pausar_menu():
    input("\nPressione Enter para voltar ao menu...")


# -----------------------------------------------------------------------------
# FUNCAO: exibir_menu
# -----------------------------------------------------------------------------
def exibir_menu():
    print()
    print("=" * 44)
    print("         AURA - SISTEMA EMOCIONAL")
    print("         MONITORAMENTO ESPACIAL")
    print("=" * 44)
    print("[1] Sobre o AURA")
    print("[2] Cadastrar leitura biometrica")
    print("[3] Listar status da tripulacao")
    print("[4] Analisar tripulante em risco")
    print("[5] Gerar relatorio da missao")
    print("[6] Buscar tripulantes por status")
    print("[7] Historico de alertas da missao")
    print("[8] Gerenciar tripulacao")
    print("[0] Encerrar sistema")
    print("=" * 44)


# -----------------------------------------------------------------------------
# FUNCAO: sobre_aura
# -----------------------------------------------------------------------------
def sobre_aura():
    print()
    print("=" * 60)
    print("                      SOBRE O AURA")
    print("=" * 60)
    # Descricao em ate 5 linhas, conforme exigencia do documento FIAP.
    print("O AURA e um sistema de monitoramento emocional para tripulacoes")
    print("em missoes espaciais extremas - estacoes orbitais e habitats")
    print("lunares. Coleta dados biometricos (frequencia cardiaca, cortisol")
    print("e qualidade do sono), classifica o estado de cada tripulante em")
    print("estavel, alerta ou critico, e gera relatorios da missao.")
    print("=" * 60)
    print("Projeto da disciplina Computational Thinking Using Python")
    print("FIAP - Global Solution 2026/1")
    print("=" * 60)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: cadastrar_leitura
# -----------------------------------------------------------------------------
# Retorna uma string indicando o resultado:
#   "ok"                    -> leitura cadastrada com sucesso
#   "id_invalido"           -> ID de tripulante nao existe
#   "fc_fora_de_faixa"      -> frequencia cardiaca fora de 30-220 bpm
#   "cortisol_fora_de_faixa"-> cortisol fora de 0-100 nmol/L
#   "sono_fora_de_faixa"    -> qualidade do sono fora de 0-100
#
# Devolver o motivo (em vez de um booleano) permite que a camada de I/O
# mostre mensagens especificas ao usuario sem precisar repetir as regras.
# -----------------------------------------------------------------------------
def cadastrar_leitura(id_tripulante, frequencia_cardiaca, cortisol, sono):
    ids_existentes = [t[0] for t in tripulantes]
    if id_tripulante not in ids_existentes:
        return "id_invalido"

    # Faixas amplas, mas o suficiente para barrar digitacao absurda
    # (numeros negativos, valores impossiveis em humano vivo, etc.).
    if frequencia_cardiaca < 30 or frequencia_cardiaca > 220:
        return "fc_fora_de_faixa"
    if cortisol < 0 or cortisol > 100:
        return "cortisol_fora_de_faixa"
    if sono < 0 or sono > 100:
        return "sono_fora_de_faixa"

    leitura = {
        "frequencia_cardiaca": frequencia_cardiaca,
        "cortisol": cortisol,
        "qualidade_sono": sono,
    }
    historico[id_tripulante].append(leitura)

    # Registro automatico no log da missao: toda leitura que entra em
    # "alert" ou "critical" vira um evento no historico de alertas.
    # numero_leitura usa len(historico[id]) APOS o append, ou seja,
    # a posicao 1-indexada da leitura que acabou de chegar. A insercao
    # propriamente dita (e a dedup) vive em registrar_alerta.
    status_leitura = calcular_status(frequencia_cardiaca, cortisol, sono)
    if status_leitura == "alert" or status_leitura == "critical":
        nome_tripulante = ""
        for t in tripulantes:
            if t[0] == id_tripulante:
                nome_tripulante = t[1]
                break
        registrar_alerta(
            id_tripulante,
            nome_tripulante,
            status_leitura,
            len(historico[id_tripulante]),
        )

    return "ok"


# -----------------------------------------------------------------------------
# FUNCAO: listar_tripulantes_disponiveis
# -----------------------------------------------------------------------------
def listar_tripulantes_disponiveis():
    print("Tripulantes disponiveis:")
    for t in tripulantes:
        print(f"  [{t[0]}] {t[1]} - {t[2]}")


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_cadastro
# -----------------------------------------------------------------------------
def solicitar_cadastro():
    print()
    print("=" * 60)
    print("           CADASTRO DE LEITURA BIOMETRICA")
    print("=" * 60)

    listar_tripulantes_disponiveis()
    print("-" * 60)

    # Loops independentes por campo: um erro no 3o campo nao apaga os
    # dois primeiros - melhora a usabilidade num formulario longo.
    while True:
        try:
            id_tripulante = int(input("ID do tripulante (ex: 1): "))
            break
        except ValueError:
            print("Entrada invalida. Digite apenas numeros inteiros.")

    while True:
        try:
            frequencia_cardiaca = int(input("Frequencia cardiaca (bpm, ex: 72): "))
            break
        except ValueError:
            print("Entrada invalida. Digite apenas numeros inteiros.")

    while True:
        try:
            cortisol = int(input("Cortisol (nmol/L, ex: 18): "))
            break
        except ValueError:
            print("Entrada invalida. Digite apenas numeros inteiros.")

    while True:
        try:
            sono = int(input("Qualidade do sono (0-100, ex: 75): "))
            break
        except ValueError:
            print("Entrada invalida. Digite apenas numeros inteiros.")

    resultado = cadastrar_leitura(id_tripulante, frequencia_cardiaca, cortisol, sono)

    print()
    match resultado:
        case "ok":
            print("Leitura cadastrada com sucesso.")
        case "id_invalido":
            print(f"Falha no cadastro: o ID {id_tripulante} nao corresponde")
            print("a nenhum tripulante. Confira a lista acima.")
        case "fc_fora_de_faixa":
            print(f"Falha no cadastro: frequencia cardiaca ({frequencia_cardiaca} bpm)")
            print("fora da faixa plausivel (30-220 bpm).")
        case "cortisol_fora_de_faixa":
            print(f"Falha no cadastro: cortisol ({cortisol} nmol/L) fora")
            print("da faixa plausivel (0-100 nmol/L).")
        case "sono_fora_de_faixa":
            print(f"Falha no cadastro: qualidade do sono ({sono}) fora")
            print("da faixa permitida (0-100).")
        case _:
            print(f"Falha no cadastro: motivo desconhecido ({resultado}).")

    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: calcular_status
# -----------------------------------------------------------------------------
# Classifica o estado emocional a partir de tres valores biometricos.
# Nucleo logico do AURA - todo o resto do sistema depende desta classificacao.
#
# Faixas (especificacao FIAP):
#   STABLE   -> fc 60-100              E  cortisol <= 20  E  sono >= 70
#   ALERT    -> fc < 60 ou 100-120     OU cortisol 20-30  OU sono 50-70
#   CRITICAL -> fc < 50 ou > 120       OU cortisol > 30   OU sono < 50
#
# Bradicardia (fc baixa) tambem e fator de risco: abaixo de 60 entra em
# alerta, abaixo de 50 em critico. Bordas inclusivas no nivel mais brando.
# O pior dos tres valores manda - por isso checamos critical ANTES de alert:
# 1 metrica critica ja basta para classificar o estado todo como critical.
# -----------------------------------------------------------------------------
def calcular_status(fc, cortisol, sono):
    if fc < 50 or fc > 120 or cortisol > 30 or sono < 50:
        return "critical"
    elif fc < 60 or fc > 100 or cortisol > 20 or sono < 70:
        return "alert"
    else:
        return "stable"


# -----------------------------------------------------------------------------
# FUNCAO: listar_tripulacao
# -----------------------------------------------------------------------------
def listar_tripulacao():
    print()
    print("=" * 70)
    print("              STATUS ATUAL DA TRIPULACAO")
    print("=" * 70)
    print(f"{'ID':<4}{'NOME':<22}{'PAPEL':<26}{'STATUS':<12}")
    print("-" * 70)

    for t in tripulantes:
        id_t   = t[0]
        nome   = t[1]
        papel  = t[2]

        leituras = historico.get(id_t, [])
        if len(leituras) == 0:
            status_texto = "sem dados"
            icone = "  "
        else:
            ultima = leituras[-1]
            status = calcular_status(
                ultima["frequencia_cardiaca"],
                ultima["cortisol"],
                ultima["qualidade_sono"],
            )
            status_texto = status.upper()
            icone = ICONES_STATUS[status]

        print(f"{id_t:<4}{nome:<22}{papel:<26}{icone} {status_texto:<10}")

    print("=" * 70)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: analisar_risco
# -----------------------------------------------------------------------------
def analisar_risco(id_tripulante):
    tripulante_encontrado = None
    for t in tripulantes:
        if t[0] == id_tripulante:
            tripulante_encontrado = t
            break

    if tripulante_encontrado is None:
        return {"ok": False, "motivo": "tripulante inexistente"}

    leituras = historico.get(id_tripulante, [])
    if len(leituras) == 0:
        return {"ok": False, "motivo": "sem leituras no historico"}

    # Medias por acumuladores - puro Python, sem bibliotecas.
    soma_fc       = 0
    soma_cortisol = 0
    soma_sono     = 0
    for leitura in leituras:
        soma_fc       += leitura["frequencia_cardiaca"]
        soma_cortisol += leitura["cortisol"]
        soma_sono     += leitura["qualidade_sono"]

    total = len(leituras)
    media_fc       = soma_fc       / total
    media_cortisol = soma_cortisol / total
    media_sono     = soma_sono     / total

    # Limiares iguais aos do calcular_status para o nivel "stable" -
    # incluindo bradicardia (fc < 60), que tambem conta como alterada.
    metricas_alteradas = []
    if media_fc < 60 or media_fc > 100:
        metricas_alteradas.append("frequencia_cardiaca")
    if media_cortisol > 20:
        metricas_alteradas.append("cortisol")
    if media_sono < 70:
        metricas_alteradas.append("qualidade_sono")

    # status_atual = ultima leitura; status_medio = media do historico.
    # Reusa calcular_status para nao duplicar a logica de classificacao.
    ultima = leituras[-1]
    status_atual = calcular_status(
        ultima["frequencia_cardiaca"],
        ultima["cortisol"],
        ultima["qualidade_sono"],
    )
    status_medio = calcular_status(media_fc, media_cortisol, media_sono)

    # Tendencia: compara a gravidade da ultima leitura com a da media.
    # Score menor = quadro melhor. Se a ultima esta abaixo da media, o
    # tripulante esta melhorando; se acima, piorando; se igual, estavel.
    score_atual = SCORES_STATUS[status_atual]
    score_medio = SCORES_STATUS[status_medio]
    if score_atual < score_medio:
        tendencia = "melhorando"
    elif score_atual > score_medio:
        tendencia = "piorando"
    else:
        tendencia = "estavel"

    return {
        "ok": True,
        "nome": tripulante_encontrado[1],
        "papel": tripulante_encontrado[2],
        "total_leituras": total,
        "media_fc": media_fc,
        "media_cortisol": media_cortisol,
        "media_sono": media_sono,
        "status_atual": status_atual,
        "status_medio": status_medio,
        "metricas_alteradas": metricas_alteradas,
        "tendencia": tendencia,
    }


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_analise
# -----------------------------------------------------------------------------
def solicitar_analise():
    print()
    print("=" * 60)
    print("           ANALISE DE TRIPULANTE EM RISCO")
    print("=" * 60)
    listar_tripulantes_disponiveis()
    print("-" * 60)

    while True:
        try:
            id_tripulante = int(input("ID do tripulante a analisar: "))
            break
        except ValueError:
            print("Entrada invalida. Digite apenas numeros inteiros.")

    analise = analisar_risco(id_tripulante)

    if not analise["ok"]:
        print(f"\nNao foi possivel analisar: {analise['motivo']}.")
        pausar_menu()
        return

    icone = ICONES_STATUS[analise["status_medio"]]
    print()
    print("=" * 60)
    print(f" TRIPULANTE: {analise['nome']}")
    print(f" PAPEL     : {analise['papel']}")
    print(f" LEITURAS  : {analise['total_leituras']} no historico")
    print("-" * 60)
    print(f" Media de frequencia cardiaca : {analise['media_fc']:.1f} bpm")
    print(f" Media de cortisol            : {analise['media_cortisol']:.1f} nmol/L")
    print(f" Media de qualidade do sono   : {analise['media_sono']:.1f} / 100")
    print("-" * 60)
    print(f" Status atual (ultima leitura): {ICONES_STATUS[analise['status_atual']]} {analise['status_atual'].upper()}")
    print(f" Status medio (historico)     : {icone} {analise['status_medio'].upper()}")
    # Tendencia compara ultima leitura vs media - ajuda o avaliador a
    # entender se o quadro esta evoluindo ou regredindo.
    tendencias_texto = {
        "melhorando": "MELHORANDO (quadro melhor que a media)",
        "piorando":   "PIORANDO (quadro pior que a media)",
        "estavel":    "ESTAVEL (em linha com a media)",
    }
    print(f" Tendencia (atual vs media)   : {tendencias_texto[analise['tendencia']]}")
    print("-" * 60)

    if len(analise["metricas_alteradas"]) == 0:
        print(" Metricas alteradas           : nenhuma")
    else:
        alteradas_str = ", ".join(analise["metricas_alteradas"])
        print(f" Metricas alteradas           : {alteradas_str}")

    print("-" * 60)

    match analise["status_medio"]:
        case "stable":
            recomendacao = "Continuar monitoramento de rotina."
        case "alert":
            recomendacao = "Atencao redobrada - revisar carga de trabalho e sono."
        case "critical":
            recomendacao = "Intervencao imediata - acionar protocolo medico."
        case _:
            recomendacao = "Status desconhecido."
    print(f" Recomendacao: {recomendacao}")
    print("=" * 60)

    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: calcular_relatorio
# -----------------------------------------------------------------------------
# Funcao PURA: agrega o estado de toda a tripulacao e devolve um dicionario
# com todos os dados ja calculados. Nao imprime nada. Permite testar a
# logica do relatorio sem depender de I/O.
#
# Estrutura do retorno:
#   {
#     "total_tripulantes": int,
#     "total_leituras":    int,
#     "contagem":          {"stable": int, "alert": int, "critical": int},
#     "percentuais":       {"stable": float, "alert": float, "critical": float},
#     "diagnostico":       "ESTAVEL" | "EM ALERTA" | "CRITICA",
#     "diagnostico_status":"stable" | "alert" | "critical",
#     "linhas":            list[str],   # uma linha formatada por tripulante
#     "maior_risco":       dict | None, # tripulante de maior risco (ou None)
#   }
# -----------------------------------------------------------------------------
def calcular_relatorio():
    # Reusa SCORES_STATUS para nao duplicar a tabela de gravidade.
    contagem = {"stable": 0, "alert": 0, "critical": 0}
    total_leituras = 0
    linhas = []
    maior_risco = None

    for t in tripulantes:
        id_t  = t[0]
        nome  = t[1]
        papel = t[2]

        analise = analisar_risco(id_t)

        # Sem dados entra no relatorio, mas nao conta para estatistica de
        # status (nao da pra classificar quem nao tem dados).
        if not analise["ok"]:
            linhas.append(f"  {nome:<22}{papel:<26}sem dados")
            continue

        status = analise["status_medio"]
        contagem[status] += 1
        total_leituras   += analise["total_leituras"]

        icone = ICONES_STATUS[status]
        linhas.append(
            f"  {nome:<22}{papel:<26}{icone} {status.upper():<9}"
            f"({analise['total_leituras']} leituras)"
        )

        # Criterio de "maior risco" em camadas:
        #   1) maior score (critical > alert > stable);
        #   2) desempate: mais metricas alteradas;
        #   3) desempate final: menor ID (resultado deterministico).
        # IDs sao crescentes na lista, entao manter o primeiro empate
        # ja garante o menor ID - nao precisa de comparacao explicita.
        score     = SCORES_STATUS[status]
        n_altered = len(analise["metricas_alteradas"])
        candidato = {
            "id":        id_t,
            "nome":      nome,
            "papel":     papel,
            "status":    status,
            "score":     score,
            "alteradas": n_altered,
        }
        if maior_risco is None:
            maior_risco = candidato
        elif score > maior_risco["score"]:
            maior_risco = candidato
        elif score == maior_risco["score"] and n_altered > maior_risco["alteradas"]:
            maior_risco = candidato

    # Diagnostico coletivo segue a mesma logica do calcular_status: basta
    # UM tripulante critico para a missao inteira ser "CRITICA".
    if contagem["critical"] > 0:
        diagnostico = "CRITICA"
        diagnostico_status = "critical"
    elif contagem["alert"] > 0:
        diagnostico = "EM ALERTA"
        diagnostico_status = "alert"
    else:
        diagnostico = "ESTAVEL"
        diagnostico_status = "stable"

    total_classificado = contagem["stable"] + contagem["alert"] + contagem["critical"]
    if total_classificado > 0:
        percentuais = {
            "stable":   (contagem["stable"]   / total_classificado) * 100,
            "alert":    (contagem["alert"]    / total_classificado) * 100,
            "critical": (contagem["critical"] / total_classificado) * 100,
        }
    else:
        percentuais = {"stable": 0, "alert": 0, "critical": 0}

    # Nivel geral de risco - diferente do diagnostico, que e binario
    # (basta 1 critico para virar CRITICA). O nivel olha PROPORCOES:
    #   ALTO  -> qualquer critico OU metade ou mais em alerta
    #   MEDIO -> ha alertas mas nenhum critico e menos da metade em alerta
    #   BAIXO -> tripulacao toda estavel
    if contagem["critical"] > 0 or percentuais["alert"] >= 50:
        nivel_risco = "ALTO RISCO"
    elif contagem["alert"] > 0:
        nivel_risco = "MEDIO RISCO"
    else:
        nivel_risco = "BAIXO RISCO"

    return {
        "total_tripulantes":        len(tripulantes),
        "total_leituras":           total_leituras,
        "total_alertas_historicos": len(alertas_missao),
        "contagem":                 contagem,
        "percentuais":              percentuais,
        "percentual_saudavel":      percentuais["stable"],
        "diagnostico":              diagnostico,
        "diagnostico_status":       diagnostico_status,
        "nivel_risco":              nivel_risco,
        "linhas":                   linhas,
        "maior_risco":              maior_risco,
    }


# -----------------------------------------------------------------------------
# FUNCAO: imprimir_relatorio
# -----------------------------------------------------------------------------
# Funcao de I/O: recebe o dicionario produzido por calcular_relatorio e
# exibe na tela. Nao tem logica de calculo - apenas formatacao e print.
# -----------------------------------------------------------------------------
def imprimir_relatorio(dados):
    contagem    = dados["contagem"]
    percentuais = dados["percentuais"]
    maior_risco = dados["maior_risco"]

    print()
    print("=" * 70)
    print("              RELATORIO CONSOLIDADO DA MISSAO")
    print("=" * 70)
    print(f" Tripulantes ativos     : {dados['total_tripulantes']}")
    print(f" Leituras coletadas     : {dados['total_leituras']}")
    print(f" Alertas historicos     : {dados['total_alertas_historicos']}")
    print(f" Tripulacao saudavel    : {dados['percentual_saudavel']:.1f}%")
    print(f" Diagnostico da missao  : {ICONES_STATUS[dados['diagnostico_status']]} {dados['diagnostico']}")
    print(f" Nivel geral de risco   : {dados['nivel_risco']}")
    print("-" * 70)
    print(" Distribuicao por status:")
    print(f"   {ICONES_STATUS['stable']} STABLE   : {contagem['stable']:>2}  ({percentuais['stable']:>5.1f}%)")
    print(f"   {ICONES_STATUS['alert']} ALERT    : {contagem['alert']:>2}  ({percentuais['alert']:>5.1f}%)")
    print(f"   {ICONES_STATUS['critical']} CRITICAL : {contagem['critical']:>2}  ({percentuais['critical']:>5.1f}%)")
    print("-" * 70)
    print(" Status individual:")
    for linha in dados["linhas"]:
        print(linha)
    print("-" * 70)

    if maior_risco is not None:
        print(" Tripulante de maior risco:")
        print(f"   {ICONES_STATUS[maior_risco['status']]} {maior_risco['nome']} ({maior_risco['papel']})")
        print(f"   Status medio: {maior_risco['status'].upper()}")
        print(f"   Metricas alteradas: {maior_risco['alteradas']}")
    else:
        print(" Nao ha dados suficientes para identificar tripulante de maior risco.")

    print("=" * 70)


# -----------------------------------------------------------------------------
# FUNCAO: gerar_relatorio
# -----------------------------------------------------------------------------
# Orquestrador: junta o calculo (puro) e a impressao (I/O) numa unica acao
# que o menu pode disparar. A pausa final fica aqui porque pertence ao
# fluxo interativo, nao ao relatorio em si.
# -----------------------------------------------------------------------------
def gerar_relatorio():
    dados = calcular_relatorio()
    imprimir_relatorio(dados)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: buscar_por_status
# -----------------------------------------------------------------------------
# Funcao PURA: filtra a tripulacao pelo status emocional ATUAL (calculado
# a partir da ultima leitura de cada um). Recebe "stable", "alert" ou
# "critical" e devolve uma lista de dicionarios com id, nome, papel e
# status_atual. Tripulantes sem leituras sao ignorados (nao da pra
# classificar quem nao tem dados). Retorna lista vazia se ninguem bater
# com o filtro.
# -----------------------------------------------------------------------------
def buscar_por_status(status):
    encontrados = []
    for t in tripulantes:
        id_t  = t[0]
        nome  = t[1]
        papel = t[2]

        leituras = historico.get(id_t, [])
        if len(leituras) == 0:
            continue

        ultima = leituras[-1]
        status_atual = calcular_status(
            ultima["frequencia_cardiaca"],
            ultima["cortisol"],
            ultima["qualidade_sono"],
        )

        if status_atual == status:
            encontrados.append({
                "id":           id_t,
                "nome":         nome,
                "papel":        papel,
                "status_atual": status_atual,
            })

    return encontrados


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_busca
# -----------------------------------------------------------------------------
def solicitar_busca():
    print()
    print("=" * 60)
    print("           BUSCA DE TRIPULANTES POR STATUS")
    print("=" * 60)
    print("[1] 🟢 STABLE   - tripulantes estaveis")
    print("[2] 🟡 ALERT    - tripulantes em alerta")
    print("[3] 🔴 CRITICAL - tripulantes em estado critico")
    print("-" * 60)

    escolha = input("Escolha o status (1-3): ").strip()

    match escolha:
        case "1":
            status = "stable"
        case "2":
            status = "alert"
        case "3":
            status = "critical"
        case _:
            print("\nOpcao invalida. Digite 1, 2 ou 3.")
            pausar_menu()
            return

    resultados = buscar_por_status(status)

    print()
    print("=" * 60)
    print(f" RESULTADO DA BUSCA: {ICONES_STATUS[status]} {status.upper()}")
    print("=" * 60)

    if len(resultados) == 0:
        print(f" Nenhum tripulante encontrado com status {status.upper()}.")
    else:
        print(f" {len(resultados)} tripulante(s) encontrado(s):")
        print("-" * 60)
        print(f" {'ID':<4}{'NOME':<22}{'PAPEL':<26}{'STATUS':<10}")
        print("-" * 60)
        for r in resultados:
            icone = ICONES_STATUS[r["status_atual"]]
            print(f" {r['id']:<4}{r['nome']:<22}{r['papel']:<26}{icone} {r['status_atual'].upper()}")

    print("=" * 60)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: registrar_alerta
# -----------------------------------------------------------------------------
# Centraliza a insercao em alertas_missao. Identifica cada alerta pelo par
# (id_tripulante, numero_leitura) - se ja houver um registro para essa
# leitura, devolve False sem duplicar; caso contrario insere e devolve True.
#
# Antes existia logica duplicada em cadastrar_leitura e inicializar_alertas;
# agora os dois passam por aqui, eliminando a chance de divergencia.
# -----------------------------------------------------------------------------
def registrar_alerta(id_tripulante, nome, status, numero_leitura):
    for a in alertas_missao:
        if a["id_tripulante"] == id_tripulante and a["numero_leitura"] == numero_leitura:
            return False
    alertas_missao.append({
        "id_tripulante":  id_tripulante,
        "nome":           nome,
        "status":         status,
        "numero_leitura": numero_leitura,
    })
    return True


# -----------------------------------------------------------------------------
# FUNCAO: obter_alertas
# -----------------------------------------------------------------------------
# Devolve uma COPIA da lista de alertas registrados na missao, em ordem
# cronologica de cadastro. A copia protege o estado global: quem consome
# o retorno nao consegue mutar alertas_missao por acidente. Quem alimenta
# a lista original sao cadastrar_leitura e inicializar_alertas, ambos via
# registrar_alerta.
# -----------------------------------------------------------------------------
def obter_alertas():
    return alertas_missao.copy()


# -----------------------------------------------------------------------------
# FUNCAO: inicializar_alertas
# -----------------------------------------------------------------------------
# Varre o historico inicial e registra em alertas_missao toda leitura
# pre-existente que ja esteja em "alert" ou "critical". Sem isso, a opcao 7
# do menu mostraria a missao "sem alertas" mesmo havendo tripulantes em
# estado de risco desde o boot.
#
# Idempotente por construcao: registrar_alerta cuida da dedup por
# (id_tripulante, numero_leitura), entao chamar varias vezes nao duplica.
# -----------------------------------------------------------------------------
def inicializar_alertas():
    for t in tripulantes:
        id_t = t[0]
        nome = t[1]
        leituras = historico.get(id_t, [])
        for i, leitura in enumerate(leituras, start=1):
            status_leitura = calcular_status(
                leitura["frequencia_cardiaca"],
                leitura["cortisol"],
                leitura["qualidade_sono"],
            )
            if status_leitura == "alert" or status_leitura == "critical":
                registrar_alerta(id_t, nome, status_leitura, i)


# -----------------------------------------------------------------------------
# FUNCAO: listar_alertas
# -----------------------------------------------------------------------------
def listar_alertas():
    alertas = obter_alertas()

    print()
    print("=" * 70)
    print("            HISTORICO DE ALERTAS DA MISSAO")
    print("=" * 70)

    if len(alertas) == 0:
        print(" Nenhum alerta registrado na missao ate o momento.")
        print(" Todas as leituras coletadas estavam em estado estavel.")
    else:
        print(f" Total de alertas registrados: {len(alertas)}")
        print("-" * 70)
        print(f" {'#':<4}{'TRIPULANTE':<24}{'STATUS':<14}{'LEITURA':<10}")
        print("-" * 70)
        for i, a in enumerate(alertas, start=1):
            icone = ICONES_STATUS[a["status"]]
            status_texto = f"{icone} {a['status'].upper()}"
            print(f" {i:<4}{a['nome']:<24}{status_texto:<14}#{a['numero_leitura']}")

    print("=" * 70)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: adicionar_tripulante
# -----------------------------------------------------------------------------
# Altera estado global. Retorna um dicionario:
#   sucesso  -> {"ok": True,  "id": <int>}
#   falha    -> {"ok": False, "motivo": <str>}
#
# Motivos de falha:
#   "nome_curto"      -> nome com menos de 3 caracteres
#   "papel_curto"     -> papel com menos de 3 caracteres
#   "nome_duplicado"  -> ja existe tripulante com o mesmo nome (case-insensitive)
#
# Quando a lista esta vazia (todos foram removidos), max() quebraria por
# nao ter como reduzir uma sequencia vazia - dai o fallback para 1.
# -----------------------------------------------------------------------------
def adicionar_tripulante(nome, papel):
    nome  = nome.strip()
    papel = papel.strip()

    if len(nome) < 3:
        return {"ok": False, "motivo": "nome_curto"}
    if len(papel) < 3:
        return {"ok": False, "motivo": "papel_curto"}

    nome_lower = nome.lower()
    for t in tripulantes:
        if t[1].strip().lower() == nome_lower:
            return {"ok": False, "motivo": "nome_duplicado"}

    ids_existentes = [t[0] for t in tripulantes]
    novo_id = max(ids_existentes) + 1 if ids_existentes else 1
    tripulantes.append((novo_id, nome, papel))
    historico[novo_id] = []
    return {"ok": True, "id": novo_id}


# -----------------------------------------------------------------------------
# FUNCAO: remover_tripulante
# -----------------------------------------------------------------------------
# Altera estado global (tripulantes e historico). Retornos:
#   "ok"          -> tripulante removido com sucesso
#   "id_invalido" -> ID nao corresponde a nenhum tripulante
#
# Nao mexe em alertas_missao - os alertas ja registrados permanecem como
# parte do log historico da missao, mesmo apos o tripulante sair.
# -----------------------------------------------------------------------------
def remover_tripulante(id_tripulante):
    global tripulantes

    ids_existentes = [t[0] for t in tripulantes]
    if id_tripulante not in ids_existentes:
        return "id_invalido"

    tripulantes = [t for t in tripulantes if t[0] != id_tripulante]
    del historico[id_tripulante]
    return "ok"


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_gerenciar_tripulacao
# -----------------------------------------------------------------------------
def solicitar_gerenciar_tripulacao():
    print()
    print("=" * 60)
    print("              GERENCIAR TRIPULACAO")
    print("=" * 60)
    print("[1] Adicionar tripulante")
    print("[2] Remover tripulante")
    print("[0] Voltar ao menu principal")
    print("-" * 60)

    escolha = input("Escolha uma opcao: ").strip()

    match escolha:
        case "1":
            print()
            imprimir_separador()
            print(" CADASTRO DE NOVO TRIPULANTE")
            imprimir_separador()

            # Loops independentes: erro no papel nao apaga o nome ja
            # informado. Minimo de 3 caracteres evita dados degenerados
            # ("a", "x", " ", etc).
            while True:
                nome = input("Nome do tripulante: ").strip()
                if len(nome) >= 3:
                    break
                print("Entrada invalida. O nome precisa ter pelo menos 3 caracteres.")

            while True:
                papel = input("Papel/funcao na missao: ").strip()
                if len(papel) >= 3:
                    break
                print("Entrada invalida. O papel precisa ter pelo menos 3 caracteres.")

            resultado = adicionar_tripulante(nome, papel)

            print()
            if resultado["ok"]:
                print(f"Tripulante cadastrado com sucesso. ID atribuido: {resultado['id']}")
            else:
                match resultado["motivo"]:
                    case "nome_duplicado":
                        print(f"Falha no cadastro: ja existe um tripulante chamado '{nome}'.")
                        print("Use outro nome ou diferencie por sobrenome.")
                    case "nome_curto":
                        print("Falha no cadastro: o nome precisa ter pelo menos 3 caracteres.")
                    case "papel_curto":
                        print("Falha no cadastro: o papel precisa ter pelo menos 3 caracteres.")
                    case _:
                        print(f"Falha no cadastro: motivo desconhecido ({resultado['motivo']}).")

        case "2":
            print()
            imprimir_separador()
            print(" REMOCAO DE TRIPULANTE")
            imprimir_separador()
            listar_tripulantes_disponiveis()
            imprimir_separador()

            while True:
                try:
                    id_tripulante = int(input("ID do tripulante a remover: "))
                    break
                except ValueError:
                    print("Entrada invalida. Digite apenas numeros inteiros.")

            # Procura o nome para mostrar na confirmacao - ajuda o
            # operador a perceber se digitou o ID errado.
            nome_alvo = None
            for t in tripulantes:
                if t[0] == id_tripulante:
                    nome_alvo = t[1]
                    break

            print()
            if nome_alvo is None:
                print(f"Falha na remocao: o ID {id_tripulante} nao corresponde")
                print("a nenhum tripulante.")
            else:
                # Confirmacao explicita: remocao e irreversivel (apaga
                # tambem o historico de leituras), entao exigimos "s"
                # explicito. Qualquer outra resposta cancela.
                confirmacao = input(f"Confirma remocao de '{nome_alvo}' (ID {id_tripulante})? (s/n): ").strip().lower()
                if confirmacao != "s":
                    print("\nRemocao cancelada pelo usuario.")
                else:
                    resultado = remover_tripulante(id_tripulante)
                    print()
                    match resultado:
                        case "ok":
                            print(f"Tripulante '{nome_alvo}' (ID {id_tripulante}) removido com sucesso.")
                        case _:
                            print(f"Falha na remocao: motivo desconhecido ({resultado}).")

        case "0":
            return

        case _:
            print("\nOpcao invalida. Digite 1, 2 ou 0.")

    pausar_menu()


# -----------------------------------------------------------------------------
# LOOP PRINCIPAL
# -----------------------------------------------------------------------------

# Popula alertas_missao a partir do historico inicial: sem esta chamada,
# tripulantes que ja entram em alert/critical no boot ficariam invisiveis
# na opcao 7 do menu ate cadastrarem uma nova leitura.
inicializar_alertas()

while True:
    exibir_menu()
    opcao = input("Escolha uma opcao: ").strip()

    match opcao:
        case "1":
            sobre_aura()
        case "2":
            solicitar_cadastro()
        case "3":
            listar_tripulacao()
        case "4":
            solicitar_analise()
        case "5":
            gerar_relatorio()
        case "6":
            solicitar_busca()
        case "7":
            listar_alertas()
        case "8":
            solicitar_gerenciar_tripulacao()
        case "0":
            print("\nEncerrando o AURA. Boa missao, tripulacao.")
            break
        case _:
            print("\nOpcao invalida. Digite um numero de 0 a 8.")
