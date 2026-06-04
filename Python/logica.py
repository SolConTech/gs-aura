# =============================================================================
# AURA - Logica e regras de negocio
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Nucleo do sistema. Funcoes que CALCULAM e RETORNAM dados
#              (classificacao, analise, relatorio, busca e gerenciamento da
#              tripulacao), sem imprimir nada na tela. Toda a impressao fica
#              em interface.py - assim a logica pode ser testada isolada do I/O.
#
# O estado (tripulantes, historico, alertas) vive em dados.py. Remocoes sao
# logicas: marcamos ativo=False e preservamos historico para auditoria.
# =============================================================================

import random
from datetime import datetime

import dados


# -----------------------------------------------------------------------------
# FUNCAO: gerar_leitura_simulada
# -----------------------------------------------------------------------------
# Cria uma leitura biometrica simulada e plausivel. A API de astronautas traz
# apenas nome e nave - nao ha biometria publica real. Geramos valores dentro
# de faixas que vao do saudavel ao critico para que o painel pareca uma missao
# viva e exercite a classificacao de status (verde/amarelo/vermelho).
# -----------------------------------------------------------------------------
def gerar_leitura_simulada() -> dict:
    """Gera uma leitura biometrica simulada e plausivel (fc, cortisol, sono, timestamp)."""
    return {
        "frequencia_cardiaca": random.randint(58, 130),
        "cortisol":            random.randint(10, 35),
        "qualidade_sono":      random.randint(40, 95),
        "timestamp":           datetime.now().strftime("%Y-%m-%d %H:%M"),
    }


# -----------------------------------------------------------------------------
# FUNCAO: gerar_funcao_simulada
# -----------------------------------------------------------------------------
# Sorteia um cargo de missao da lista dados.FUNCOES. A API de astronautas so
# informa nome e nave - nao o cargo -, entao simulamos a funcao de cada um.
# -----------------------------------------------------------------------------
def gerar_funcao_simulada() -> str:
    """Sorteia um cargo de missao da lista dados.FUNCOES."""
    return random.choice(dados.FUNCOES)


# -----------------------------------------------------------------------------
# FUNCAO: definir_tripulacao
# -----------------------------------------------------------------------------
# Substitui a tripulacao em memoria pela lista (id, nome, estacao) recebida da
# API, PRESERVANDO o que o operador ja acumulou. Antes de trocar o roster,
# indexamos o estado atual por nome (case-insensitive) para reaproveitar:
#   * o historico de leituras ja salvo em disco (carregado no boot); e
#   * a funcao/cargo definida antes.
# So quem e inedito (nome que ainda nao existia) recebe funcao simulada e uma
# leitura biometrica inicial - assim as telas de analise/relatorio ja tem dados.
# Sem este merge, todo boot online descartava o historico local e cada
# tripulante voltava a ter uma unica leitura. O estado final guarda dicionarios
# com id, nome, funcao e estacao.
# -----------------------------------------------------------------------------
def definir_tripulacao(tripulacao: list) -> None:
    """Aplica o roster da API preservando, por nome, historico e funcao ja conhecidos."""
    funcao_por_nome = {}
    historico_por_nome = {}
    ativo_por_nome = {}
    inativos_preservados = []
    for t in dados.tripulantes:
        nome_lower = t["nome"].strip().lower()
        funcao_por_nome[nome_lower] = t["funcao"]
        historico_por_nome[nome_lower] = dados.historico.get(t["id"], [])
        ativo_por_nome[nome_lower] = t.get("ativo", True)
        if not t.get("ativo", True):
            inativos_preservados.append(t.copy())

    dados.tripulantes = []
    dados.historico = {}
    nomes_api = set()
    for id_t, nome, estacao in tripulacao:
        nome_lower = nome.strip().lower()
        nomes_api.add(nome_lower)
        # Reaproveita a funcao ja conhecida; so simula para nome inedito.
        funcao = funcao_por_nome.get(nome_lower) or gerar_funcao_simulada()
        dados.tripulantes.append({
            "id":      id_t,
            "nome":    nome,
            "funcao":  funcao,
            "estacao": estacao,
            "ativo":   ativo_por_nome.get(nome_lower, True),
        })
        # Reaproveita o historico salvo; tripulante novo entra com 1 leitura.
        leituras_antigas = historico_por_nome.get(nome_lower)
        if leituras_antigas:
            dados.historico[id_t] = list(leituras_antigas)
        else:
            dados.historico[id_t] = [gerar_leitura_simulada()]

    ids_usados = [t["id"] for t in dados.tripulantes]
    proximo_id = max(ids_usados) + 1 if ids_usados else 1
    for t in inativos_preservados:
        nome_lower = t["nome"].strip().lower()
        if nome_lower in nomes_api:
            continue
        id_antigo = t["id"]
        if id_antigo in ids_usados:
            while proximo_id in ids_usados:
                proximo_id += 1
            id_final = proximo_id
            proximo_id += 1
        else:
            id_final = id_antigo
        t["id"] = id_final
        t["ativo"] = False
        dados.tripulantes.append(t)
        dados.historico[id_final] = list(historico_por_nome.get(nome_lower, []))
        ids_usados.append(id_final)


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
def calcular_status(fc: float, cortisol: float, sono: float) -> str:
    """Classifica o estado em 'stable', 'alert' ou 'critical' a partir das tres metricas."""
    if fc < 50 or fc > 120 or cortisol > 30 or sono < 50:
        return "critical"
    elif fc < 60 or fc > 100 or cortisol > 20 or sono < 70:
        return "alert"
    else:
        return "stable"


# -----------------------------------------------------------------------------
# FUNCAO: calcular_indice
# -----------------------------------------------------------------------------
# Calcula o Indice Emocional AURA (IEA) - score de 0 a 100 que representa
# a saude emocional do tripulante com base nas tres metricas biometricas.
#
# Pesos definidos por relevancia no contexto espacial:
#   Frequencia cardiaca : 35% - proxy direto de estresse agudo
#   Cortisol            : 40% - hormonio do estresse, mais indicativo cronico
#   Qualidade do sono   : 25% - fator de recuperacao e resiliencia
#
# O indice e SIMULADO para fins academicos. Os pesos sao razoaveis para o
# prototipo, mas nao sao baseados em estudo clinico validado.
#
# Importante: calcular_status() e calcular_indice() nao medem a mesma coisa.
# calcular_status() classifica risco por limiares clinicos (stable/alert/
# critical); calcular_indice() gera um score continuo de bem-estar. Eles sao
# indicadores complementares, nao equivalentes.
# -----------------------------------------------------------------------------
def calcular_indice(fc: float, cortisol: float, sono: float) -> float:
    """Calcula o Indice Emocional AURA (0-100) ponderando fc, cortisol e sono."""
    # FC: score maximo em 80 bpm, cai linearmente ate 0 nos extremos.
    fc_ideal = 80
    if fc <= fc_ideal:
        score_fc = max(0, (fc - 30) / (fc_ideal - 30)) * 100
    else:
        score_fc = max(0, (220 - fc) / (220 - fc_ideal)) * 100

    # Se a FC ja seria critical nos limiares clinicos, o score continuo
    # recebe penalidade extra para nao parecer saudavel demais no relatorio.
    # Penalidade em cascata, alinhada com calcular_status: a faixa critica
    # (severa) tem prioridade sobre a faixa de alerta (leve) - o elif garante
    # que uma FC critica nao leve as duas penalidades empilhadas.
    if fc < 50 or fc > 120:
        score_fc *= 0.45
    elif fc < 60 or fc > 100:
        score_fc *= 0.75

    # Cortisol: 0 nmol/L = 100 pontos; 100 nmol/L = 0 pontos.
    score_cortisol = max(0, (100 - cortisol) / 100) * 100

    # Sono: 0 = 0 pontos; 100 = 100 pontos.
    score_sono = float(sono)

    indice = (score_fc * 0.35) + (score_cortisol * 0.40) + (score_sono * 0.25)
    indice = max(0, min(100, indice))
    return round(indice, 1)


# -----------------------------------------------------------------------------
# FUNCAO: obter_tripulante_por_id
# -----------------------------------------------------------------------------
# Busca e devolve o dicionario do tripulante pelo ID. Retorna None se o ID
# nao existir. Centraliza a busca por ID evitando loops repetidos nos modulos.
# -----------------------------------------------------------------------------
def obter_tripulante_por_id(id_tripulante: int) -> dict | None:
    """Devolve o dicionario do tripulante com o ID dado, ou None se nao existir."""
    for t in dados.tripulantes:
        if t["id"] == id_tripulante:
            return t
    return None


# -----------------------------------------------------------------------------
# FUNCAO: tripulante_esta_ativo
# -----------------------------------------------------------------------------
# Retorna True quando o tripulante participa da operacao atual. Caches antigos
# podem nao ter o campo "ativo"; nesses casos o padrao e considerar ativo.
# -----------------------------------------------------------------------------
def tripulante_esta_ativo(tripulante: dict) -> bool:
    """Retorna True se o tripulante participa da operacao atual (campo ativo)."""
    return tripulante.get("ativo", True)


# -----------------------------------------------------------------------------
# FUNCAO: obter_tripulantes_ativos
# -----------------------------------------------------------------------------
# Devolve somente tripulantes ativos. Usada por telas operacionais para que
# tripulantes removidos logicamente nao recebam novas leituras nem entrem nos
# indicadores atuais da missao.
# -----------------------------------------------------------------------------
def obter_tripulantes_ativos() -> list:
    """Devolve apenas os tripulantes ativos."""
    return [t for t in dados.tripulantes if tripulante_esta_ativo(t)]


# -----------------------------------------------------------------------------
# FUNCAO: recomendar_intervencao
# -----------------------------------------------------------------------------
# Dado o status emocional e as metricas alteradas, retorna um dicionario com
# a intervencao ambiental recomendada pelo AURA. As intervencoes seguem as
# 4 camadas do protocolo AURA: reducao de estimulos, reorganizacao cognitiva,
# intervencao de comunicacao e recuperacao.
#
# Retorno: {"tipo": str, "intensidade": str, "acao": str, "protocolo": str}
# -----------------------------------------------------------------------------
def recomendar_intervencao(status: str, metricas_alteradas: list) -> dict:
    """Devolve a intervencao ambiental recomendada para o status e metricas dados."""
    if status == "stable":
        return {
            "tipo":        "Monitoramento padrão",
            "intensidade": "BAIXA",
            "acao":        "Manter rotina. Nenhuma intervenção necessária.",
            "protocolo":   "Camada 0 - Baseline",
        }

    tem_fc       = "frequencia_cardiaca" in metricas_alteradas
    tem_cortisol = "cortisol" in metricas_alteradas
    tem_sono     = "qualidade_sono" in metricas_alteradas

    if status == "critical":
        if tem_cortisol or tem_fc:
            return {
                "tipo":        "Intervenção de comunicação",
                "intensidade": "CRÍTICA",
                "acao":        "Acionar médico de bordo. Reduzir carga de trabalho imediatamente. Iluminação para modo calmo (2700K, 30%).",
                "protocolo":   "Camada 3 - Intervenção de Comunicação",
            }

        return {
            "tipo":        "Recuperação acelerada",
            "intensidade": "CRÍTICA",
            "acao":        "Iniciar protocolo de sono forçado. Temperatura do módulo para 18°C. Silêncio obrigatório no setor.",
            "protocolo":   "Camada 4 - Recuperação",
        }

    if tem_sono and not tem_fc and not tem_cortisol:
        return {
            "tipo":        "Reorganização cognitiva",
            "intensidade": "MÉDIA",
            "acao":        "Ajustar turno de trabalho. Ativar ciclo de luz circadiana. Recomendar módulo de relaxamento guiado.",
            "protocolo":   "Camada 2 - Reorganização Cognitiva",
        }

    return {
        "tipo":        "Redução de estímulos",
        "intensidade": "MÉDIA",
        "acao":        "Reduzir notificações no setor. Iluminação para modo foco (4000K, 60%). Limitar comunicações não urgentes.",
        "protocolo":   "Camada 1 - Redução de Estímulos",
    }


# -----------------------------------------------------------------------------
# FUNCAO: registrar_alerta
# -----------------------------------------------------------------------------
# Centraliza a insercao em dados.alertas_missao. Identifica cada alerta pelo
# par (id_tripulante, numero_leitura) - se ja houver um registro para essa
# leitura, devolve False sem duplicar; caso contrario insere e devolve True.
#
# Tanto cadastrar_leitura quanto inicializar_alertas passam por aqui,
# eliminando a chance de divergencia.
# -----------------------------------------------------------------------------
def registrar_alerta(id_tripulante: int, nome: str, status: str,
                     numero_leitura: int, timestamp: str | None = None) -> bool:
    """Insere um alerta unico por (id, numero_leitura); retorna False se ja existir."""
    for a in dados.alertas_missao:
        if a["id_tripulante"] == id_tripulante and a["numero_leitura"] == numero_leitura:
            return False
    if timestamp is None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    dados.alertas_missao.append({
        "id_tripulante":  id_tripulante,
        "nome":           nome,
        "status":         status,
        "numero_leitura": numero_leitura,
        "timestamp":      timestamp,
    })
    return True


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
def cadastrar_leitura(id_tripulante: int, frequencia_cardiaca: int,
                      cortisol: int, sono: int) -> str:
    """Valida e anexa uma leitura ao historico; retorna 'ok' ou o motivo da recusa."""
    tripulante = obter_tripulante_por_id(id_tripulante)
    if tripulante is None:
        return "id_invalido"
    if not tripulante_esta_ativo(tripulante):
        return "tripulante_inativo"

    # Garante que a entrada existe no historico mesmo em estado inconsistente.
    dados.historico.setdefault(id_tripulante, [])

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
        "cortisol":            cortisol,
        "qualidade_sono":      sono,
        "timestamp":           datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    dados.historico[id_tripulante].append(leitura)

    # Registro automatico no log da missao: toda leitura que entra em
    # "alert" ou "critical" vira um evento no historico de alertas.
    # numero_leitura usa len(historico[id]) APOS o append, ou seja,
    # a posicao 1-indexada da leitura que acabou de chegar. A insercao
    # propriamente dita (e a dedup) vive em registrar_alerta.
    status_leitura = calcular_status(frequencia_cardiaca, cortisol, sono)
    if status_leitura == "alert" or status_leitura == "critical":
        registrar_alerta(
            id_tripulante,
            tripulante["nome"],
            status_leitura,
            len(dados.historico[id_tripulante]),
        )

    return "ok"


# -----------------------------------------------------------------------------
# FUNCAO: analisar_risco
# -----------------------------------------------------------------------------
# Funcao PURA: dado um ID, devolve um dicionario com medias, status atual,
# status medio, metricas alteradas e tendencia. Nao imprime nada.
# -----------------------------------------------------------------------------
def analisar_risco(id_tripulante: int) -> dict:
    """Calcula medias, status atual/medio, metricas alteradas e tendencia de um tripulante."""
    tripulante_encontrado = obter_tripulante_por_id(id_tripulante)
    if tripulante_encontrado is None:
        return {"ok": False, "motivo": "tripulante inexistente"}

    leituras = dados.historico.get(id_tripulante, [])
    if len(leituras) == 0:
        return {"ok": False, "motivo": "sem leituras no histórico"}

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
    score_atual = dados.SCORES_STATUS[status_atual]
    score_medio = dados.SCORES_STATUS[status_medio]
    if score_atual < score_medio:
        tendencia = "melhorando"
    elif score_atual > score_medio:
        tendencia = "piorando"
    else:
        tendencia = "estavel"

    return {
        "ok": True,
        "nome": tripulante_encontrado["nome"],
        "funcao": tripulante_encontrado["funcao"],
        "estacao": tripulante_encontrado["estacao"],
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
def calcular_relatorio() -> dict:
    """Agrega o estado de toda a tripulacao ativa num dicionario pronto para exibir."""
    # Reusa SCORES_STATUS para nao duplicar a tabela de gravidade.
    contagem = {"stable": 0, "alert": 0, "critical": 0}
    total_leituras = 0
    linhas = []
    maior_risco = None

    tripulantes_ativos = obter_tripulantes_ativos()
    for t in tripulantes_ativos:
        id_t   = t["id"]
        nome   = t["nome"]
        funcao = t["funcao"]

        analise = analisar_risco(id_t)

        # Sem dados entra no relatorio, mas nao conta para estatistica de
        # status (nao da pra classificar quem nao tem dados).
        if not analise["ok"]:
            linhas.append(f"  {nome:<22}{funcao:<26}sem dados")
            continue

        status = analise["status_medio"]
        contagem[status] += 1
        total_leituras   += analise["total_leituras"]

        icone = dados.ICONES_STATUS[status]
        # Concordancia de numero: "1 leitura" no singular, "N leituras" no plural.
        n_leituras = analise["total_leituras"]
        unidade = "leitura" if n_leituras == 1 else "leituras"
        indice = calcular_indice(
            analise["media_fc"],
            analise["media_cortisol"],
            analise["media_sono"],
        )
        linhas.append(
            f"  {nome:<22}{funcao:<26}{icone} {status.upper():<9}"
            f"({n_leituras} {unidade})  IEA: {indice:.0f}"
        )

        # Criterio de "maior risco" em camadas:
        #   1) maior score (critical > alert > stable);
        #   2) desempate: mais metricas alteradas;
        #   3) desempate final: menor ID (resultado deterministico).
        # IDs sao crescentes na lista, entao manter o primeiro empate
        # ja garante o menor ID - nao precisa de comparacao explicita.
        score     = dados.SCORES_STATUS[status]
        n_altered = len(analise["metricas_alteradas"])
        candidato = {
            "id":        id_t,
            "nome":      nome,
            "funcao":    funcao,
            "status":    status,
            "score":     score,
            "alteradas": n_altered,
            "indice":    indice,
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
        diagnostico = "CRÍTICA"
        diagnostico_status = "critical"
    elif contagem["alert"] > 0:
        diagnostico = "EM ALERTA"
        diagnostico_status = "alert"
    else:
        diagnostico = "ESTÁVEL"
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
        nivel_risco = "MÉDIO RISCO"
    else:
        nivel_risco = "BAIXO RISCO"

    return {
        "total_tripulantes":        len(tripulantes_ativos),
        "total_inativos":           len(dados.tripulantes) - len(tripulantes_ativos),
        "total_leituras":           total_leituras,
        "total_alertas_historicos": len(dados.alertas_missao),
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
# FUNCAO: buscar_por_status
# -----------------------------------------------------------------------------
# Funcao PURA: filtra a tripulacao pelo status emocional ATUAL (calculado
# a partir da ultima leitura de cada um). Recebe "stable", "alert" ou
# "critical" e devolve uma lista de dicionarios com id, nome, papel e
# status_atual. Tripulantes sem leituras sao ignorados (nao da pra
# classificar quem nao tem dados). Retorna lista vazia se ninguem bater
# com o filtro.
# -----------------------------------------------------------------------------
def buscar_por_status(status: str) -> list:
    """Filtra os tripulantes cujo status ATUAL (ultima leitura) bate com o pedido."""
    encontrados = []
    for t in obter_tripulantes_ativos():
        id_t    = t["id"]
        nome    = t["nome"]
        funcao  = t["funcao"]
        estacao = t["estacao"]

        leituras = dados.historico.get(id_t, [])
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
                "funcao":       funcao,
                "estacao":      estacao,
                "status_atual": status_atual,
            })

    return encontrados


# -----------------------------------------------------------------------------
# FUNCAO: obter_alertas
# -----------------------------------------------------------------------------
# Devolve uma COPIA da lista de alertas registrados na missao, em ordem
# cronologica de cadastro. A copia protege o estado global: quem consome
# o retorno nao consegue mutar dados.alertas_missao por acidente. Quem
# alimenta a lista original sao cadastrar_leitura e inicializar_alertas,
# ambos via registrar_alerta.
# -----------------------------------------------------------------------------
def obter_alertas() -> list:
    """Devolve uma copia da lista de alertas da missao, em ordem de cadastro."""
    return dados.alertas_missao.copy()


# -----------------------------------------------------------------------------
# FUNCAO: inicializar_alertas
# -----------------------------------------------------------------------------
# Varre o historico inicial e registra em dados.alertas_missao toda leitura
# pre-existente que ja esteja em "alert" ou "critical". Sem isso, a opcao 7
# do menu mostraria a missao "sem alertas" mesmo havendo tripulantes em
# estado de risco desde o boot.
#
# Idempotente por construcao: registrar_alerta cuida da dedup por
# (id_tripulante, numero_leitura), entao chamar varias vezes nao duplica.
# -----------------------------------------------------------------------------
def inicializar_alertas() -> None:
    """Registra em alertas_missao toda leitura pre-existente em alert/critical (idempotente)."""
    for t in dados.tripulantes:
        id_t = t["id"]
        nome = t["nome"]
        leituras = dados.historico.get(id_t, [])
        for i, leitura in enumerate(leituras, start=1):
            status_leitura = calcular_status(
                leitura["frequencia_cardiaca"],
                leitura["cortisol"],
                leitura["qualidade_sono"],
            )
            if status_leitura == "alert" or status_leitura == "critical":
                ts = leitura.get("timestamp", "—")
                registrar_alerta(id_t, nome, status_leitura, i, timestamp=ts)


# -----------------------------------------------------------------------------
# FUNCAO: adicionar_tripulante
# -----------------------------------------------------------------------------
# Altera estado global. Retorna um dicionario:
#   sucesso  -> {"ok": True,  "id": <int>}
#   falha    -> {"ok": False, "motivo": <str>}
#
# Motivos de falha:
#   "nome_curto"      -> nome com menos de 3 caracteres
#   "funcao_curta"    -> funcao com menos de 3 caracteres
#   "estacao_curta"   -> estacao com menos de 2 caracteres
#   "nome_duplicado"  -> ja existe tripulante com o mesmo nome (case-insensitive)
#
# Quando a lista esta vazia (todos foram removidos), max() quebraria por
# nao ter como reduzir uma sequencia vazia - dai o fallback para 1.
# -----------------------------------------------------------------------------
def adicionar_tripulante(nome: str, funcao: str, estacao: str) -> dict:
    """Cadastra (ou reativa) um tripulante; retorna {'ok': bool, ...}."""
    nome    = nome.strip()
    funcao  = funcao.strip()
    estacao = estacao.strip()

    if len(nome) < 3:
        return {"ok": False, "motivo": "nome_curto"}
    if len(funcao) < 3:
        return {"ok": False, "motivo": "funcao_curta"}
    if len(estacao) < 2:
        return {"ok": False, "motivo": "estacao_curta"}

    nome_lower = nome.lower()
    for t in dados.tripulantes:
        if t["nome"].strip().lower() == nome_lower:
            if tripulante_esta_ativo(t):
                return {"ok": False, "motivo": "nome_duplicado"}
            t["funcao"] = funcao
            t["estacao"] = estacao
            t["ativo"] = True
            dados.historico.setdefault(t["id"], [])
            return {"ok": True, "id": t["id"], "reativado": True}

    ids_existentes = [t["id"] for t in dados.tripulantes]
    novo_id = max(ids_existentes) + 1 if ids_existentes else 1
    dados.tripulantes.append({
        "id":      novo_id,
        "nome":    nome,
        "funcao":  funcao,
        "estacao": estacao,
        "ativo":   True,
    })
    dados.historico[novo_id] = []
    return {"ok": True, "id": novo_id, "reativado": False}


# -----------------------------------------------------------------------------
# FUNCAO: remover_tripulante
# -----------------------------------------------------------------------------
# Marca o tripulante como inativo sem apagar dados. Retornos:
#   "ok"          -> tripulante removido com sucesso
#   "id_invalido" -> ID nao corresponde a nenhum tripulante
#   "ja_inativo"  -> tripulante ja estava removido logicamente
#
# O historico de leituras e os alertas permanecem preservados para auditoria.
# -----------------------------------------------------------------------------
def remover_tripulante(id_tripulante: int) -> str:
    """Inativa o tripulante (remocao logica); retorna 'ok', 'id_invalido' ou 'ja_inativo'."""
    tripulante = obter_tripulante_por_id(id_tripulante)
    if tripulante is None:
        return "id_invalido"
    if not tripulante_esta_ativo(tripulante):
        return "ja_inativo"

    tripulante["ativo"] = False
    return "ok"
