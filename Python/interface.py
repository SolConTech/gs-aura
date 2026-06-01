# =============================================================================
# AURA - Interface (I/O)
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Camada de tela do AURA. Tudo que LE do usuario (input) ou
#              ESCREVE na tela (print) mora aqui. A logica de calculo fica em
#              logica.py - estas funcoes apenas pedem dados, chamam a logica e
#              formatam a saida. Essa separacao mantem cada modulo enxuto.
# =============================================================================

import dados
import logica
import persistencia


# -----------------------------------------------------------------------------
# HELPERS DE INTERFACE
# -----------------------------------------------------------------------------
# Funcoes auxiliares para reduzir repeticao dos cabecalhos, separadores e
# pausas que aparecem em todas as telas. Centralizam o estilo visual num
# unico lugar - se um dia precisarmos mudar a largura ou o caractere de
# separacao, mudamos so aqui.
# -----------------------------------------------------------------------------

LARGURA_MENU   = 60   # telas de formulario e mensagens
LARGURA_TABELA = 78   # telas com colunas (listagem, relatorio, busca)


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
# FUNCAO: ler_inteiro_ou_voltar
# -----------------------------------------------------------------------------
# Le um inteiro do usuario. Se ele digitar 0, devolve None para sinalizar
# "voltar ao menu". Repete enquanto a entrada nao for um inteiro valido.
# Usada nos prompts de ID, onde 0 nunca e um valor valido.
# -----------------------------------------------------------------------------
def ler_inteiro_ou_voltar(prompt):
    while True:
        entrada = input(prompt).strip()
        if entrada == "0":
            return None
        try:
            return int(entrada)
        except ValueError:
            print("Entrada inválida. Digite um número inteiro (ou 0 para voltar).")


# -----------------------------------------------------------------------------
# FUNCAO: ler_texto_ou_voltar
# -----------------------------------------------------------------------------
# Le um texto do usuario. Se ele digitar 0, devolve None ("voltar"). Repete
# enquanto o texto nao tiver pelo menos `minimo` caracteres.
# -----------------------------------------------------------------------------
def ler_texto_ou_voltar(prompt, minimo):
    while True:
        entrada = input(prompt).strip()
        if entrada == "0":
            return None
        if len(entrada) >= minimo:
            return entrada
        print(f"Entrada inválida. Use pelo menos {minimo} caracteres (ou 0 para voltar).")


# -----------------------------------------------------------------------------
# FUNCAO: ler_inteiro
# -----------------------------------------------------------------------------
# Le um inteiro do usuario. A interface valida somente o tipo; as faixas
# clinicas dos campos biometricos ficam concentradas em logica.py.
# -----------------------------------------------------------------------------
def ler_inteiro(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Entrada inválida. Digite apenas números inteiros.")


# -----------------------------------------------------------------------------
# FUNCAO: notificar_carregamento
# -----------------------------------------------------------------------------
# Mostra ao operador, no boot, de onde vieram os dados. Recebe o codigo de
# status devolvido por persistencia.carregar_dados e traduz em mensagem.
# -----------------------------------------------------------------------------
def notificar_carregamento(status):
    match status:
        case "ok":
            print("[AURA] Dados da missão carregados do arquivo local.")
        case "novo":
            print("[AURA] Nenhum dado salvo. Iniciando com a tripulação padrão.")
        case "erro":
            print("[AURA] Arquivo de dados inválido/corrompido. Usando tripulação padrão.")


# -----------------------------------------------------------------------------
# FUNCAO: notificar_api_ok
# -----------------------------------------------------------------------------
# Avisa que a tripulacao veio da API real de astronautas no espaco. Faz a
# concordancia de numero (1 astronauta / N astronautas).
# -----------------------------------------------------------------------------
def notificar_api_ok(quantidade):
    plural = "astronauta" if quantidade == 1 else "astronautas"
    print(f"\n[AURA] Tripulação obtida da API: {quantidade} {plural} no espaço agora.")
    print("[AURA] Função e biometria simuladas para esta missão.")


# -----------------------------------------------------------------------------
# FUNCAO: notificar_api_falhou
# -----------------------------------------------------------------------------
# Avisa que a API nao respondeu e que o sistema vai usar os dados locais.
# -----------------------------------------------------------------------------
def notificar_api_falhou(status):
    if status == "offline":
        print("\n[AURA] Sem conexão com a API (offline?). Usando dados locais.")
    else:
        print("\n[AURA] A API respondeu em formato inesperado. Usando dados locais.")


# -----------------------------------------------------------------------------
# FUNCAO: avisar_falha_ao_salvar
# -----------------------------------------------------------------------------
# Tenta gravar o estado e, se falhar, avisa o operador. Centraliza o aviso
# para nao repeti-lo em cada ponto que altera dados.
# -----------------------------------------------------------------------------
def avisar_falha_ao_salvar():
    if not persistencia.salvar_dados():
        print("Aviso: não foi possível gravar os dados em disco.")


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
    print("[2] Cadastrar leitura biométrica")
    print("[3] Listar status da tripulação")
    print("[4] Analisar tripulante em risco")
    print("[5] Gerar relatório da missão")
    print("[6] Buscar tripulantes por status")
    print("[7] Histórico de alertas da missão")
    print("[8] Gerenciar tripulação")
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
    print("O AURA é um sistema de monitoramento emocional para tripulações")
    print("em missões espaciais extremas - estações orbitais e habitats")
    print("lunares. Coleta dados biométricos (frequência cardíaca, cortisol")
    print("e qualidade do sono), classifica o estado de cada tripulante em")
    print("estável, alerta ou crítico, e gera relatórios da missão.")
    print("=" * 60)
    print("Projeto da disciplina Computational Thinking Using Python")
    print("FIAP - Global Solution 2026/1")
    print("=" * 60)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: listar_tripulantes_disponiveis
# -----------------------------------------------------------------------------
def listar_tripulantes_disponiveis():
    print("Tripulantes disponíveis:")
    for t in logica.obter_tripulantes_ativos():
        print(f"  [{t['id']}] {t['nome']} - {t['funcao']} ({t['estacao']})")


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_cadastro
# -----------------------------------------------------------------------------
def solicitar_cadastro():
    print()
    print("=" * 60)
    print("           CADASTRO DE LEITURA BIOMÉTRICA")
    print("=" * 60)

    listar_tripulantes_disponiveis()
    print("-" * 60)

    # 0 no ID cancela e volta ao menu. Nos campos de valor abaixo nao usamos
    # 0 como "voltar" porque 0 e um valor valido para cortisol e sono.
    id_tripulante = ler_inteiro_ou_voltar("ID do tripulante (ex: 1, ou 0 para voltar): ")
    if id_tripulante is None:
        return

    frequencia_cardiaca = ler_inteiro("Frequência cardíaca (bpm, ex: 72): ")
    cortisol            = ler_inteiro("Cortisol (nmol/L, ex: 18): ")
    sono                = ler_inteiro("Qualidade do sono (0-100, ex: 75): ")

    resultado = logica.cadastrar_leitura(id_tripulante, frequencia_cardiaca, cortisol, sono)

    print()
    match resultado:
        case "ok":
            print("Leitura cadastrada com sucesso.")
            avisar_falha_ao_salvar()
        case "id_invalido":
            print(f"Falha no cadastro: o ID {id_tripulante} não corresponde")
            print("a nenhum tripulante. Confira a lista acima.")
        case "tripulante_inativo":
            print(f"Falha no cadastro: o ID {id_tripulante} pertence a um tripulante inativo.")
            print("O histórico foi preservado, mas novas leituras só entram para tripulantes ativos.")
        case "fc_fora_de_faixa":
            print(f"Falha no cadastro: frequência cardíaca ({frequencia_cardiaca} bpm)")
            print("fora da faixa plausível (30-220 bpm).")
        case "cortisol_fora_de_faixa":
            print(f"Falha no cadastro: cortisol ({cortisol} nmol/L) fora")
            print("da faixa plausível (0-100 nmol/L).")
        case "sono_fora_de_faixa":
            print(f"Falha no cadastro: qualidade do sono ({sono}) fora")
            print("da faixa permitida (0-100).")
        case _:
            print(f"Falha no cadastro: motivo desconhecido ({resultado}).")

    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: listar_tripulacao
# -----------------------------------------------------------------------------
def listar_tripulacao():
    print()
    print("=" * LARGURA_TABELA)
    print("STATUS ATUAL DA TRIPULAÇÃO".center(LARGURA_TABELA))
    print("=" * LARGURA_TABELA)
    print(f"{'ID':<4}{'NOME':<22}{'ESTAÇÃO':<14}{'FUNÇÃO':<25}{'STATUS':<10}")
    print("-" * LARGURA_TABELA)

    for t in logica.obter_tripulantes_ativos():
        id_t    = t["id"]
        nome    = t["nome"]
        funcao  = t["funcao"]
        estacao = t["estacao"]

        leituras = dados.historico.get(id_t, [])
        if len(leituras) == 0:
            status_texto = "sem dados"
            icone = "  "
        else:
            ultima = leituras[-1]
            status = logica.calcular_status(
                ultima["frequencia_cardiaca"],
                ultima["cortisol"],
                ultima["qualidade_sono"],
            )
            status_texto = status.upper()
            icone = dados.ICONES_STATUS[status]

        print(f"{id_t:<4}{nome:<22}{estacao:<14}{funcao:<25}{icone} {status_texto:<10}")

    print("=" * LARGURA_TABELA)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_analise
# -----------------------------------------------------------------------------
def solicitar_analise():
    print()
    print("=" * 60)
    print("           ANÁLISE DE TRIPULANTE EM RISCO")
    print("=" * 60)
    listar_tripulantes_disponiveis()
    print("-" * 60)

    id_tripulante = ler_inteiro_ou_voltar("ID do tripulante a analisar (ou 0 para voltar): ")
    if id_tripulante is None:
        return

    analise = logica.analisar_risco(id_tripulante)

    if not analise["ok"]:
        print(f"\nNão foi possível analisar: {analise['motivo']}.")
        pausar_menu()
        return

    icone = dados.ICONES_STATUS[analise["status_medio"]]
    print()
    print("=" * 60)
    print(f" TRIPULANTE: {analise['nome']}")
    print(f" FUNÇÃO    : {analise['funcao']}")
    print(f" ESTAÇÃO   : {analise['estacao']}")
    print(f" LEITURAS  : {analise['total_leituras']} no histórico")
    ultima_leitura = dados.historico.get(id_tripulante, [{}])[-1]
    quando = ultima_leitura.get("timestamp", "—")
    print(f" Última leitura           : {quando}")
    print("-" * 60)
    print(f" Média de frequência cardíaca : {analise['media_fc']:.1f} bpm")
    print(f" Média de cortisol            : {analise['media_cortisol']:.1f} nmol/L")
    print(f" Média de qualidade do sono   : {analise['media_sono']:.1f} / 100")
    indice = logica.calcular_indice(
        analise["media_fc"],
        analise["media_cortisol"],
        analise["media_sono"],
    )
    print(f" Índice Emocional AURA    : {indice:.1f} / 100")
    print("-" * 60)
    print(f" Status atual (última leitura): {dados.ICONES_STATUS[analise['status_atual']]} {analise['status_atual'].upper()}")
    print(f" Status médio (histórico)     : {icone} {analise['status_medio'].upper()}")
    # Tendencia compara ultima leitura vs media - ajuda o avaliador a
    # entender se o quadro esta evoluindo ou regredindo.
    tendencias_texto = {
        "melhorando": "MELHORANDO (quadro melhor que a média)",
        "piorando":   "PIORANDO (quadro pior que a média)",
        "estavel":    "ESTÁVEL (em linha com a média)",
    }
    print(f" Tendência (atual vs média)   : {tendencias_texto[analise['tendencia']]}")
    print("-" * 60)

    if len(analise["metricas_alteradas"]) == 0:
        print(" Métricas alteradas           : nenhuma")
    else:
        alteradas_str = ", ".join(analise["metricas_alteradas"])
        print(f" Métricas alteradas           : {alteradas_str}")

    print("-" * 60)

    match analise["status_medio"]:
        case "stable":
            recomendacao = "Continuar monitoramento de rotina."
        case "alert":
            recomendacao = "Atenção redobrada - revisar carga de trabalho e sono."
        case "critical":
            recomendacao = "Intervenção imediata - acionar protocolo médico."
        case _:
            recomendacao = "Status desconhecido."
    print(f" Recomendação: {recomendacao}")
    intervencao = logica.recomendar_intervencao(
        analise["status_medio"],
        analise["metricas_alteradas"],
    )
    print()
    print(" INTERVENÇÃO AMBIENTAL RECOMENDADA:")
    print(f"   Protocolo  : {intervencao['protocolo']}")
    print(f"   Tipo       : {intervencao['tipo']}")
    print(f"   Intensidade: {intervencao['intensidade']}")
    print(f"   Ação       : {intervencao['acao']}")
    print("=" * 60)

    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: imprimir_relatorio
# -----------------------------------------------------------------------------
# Funcao de I/O: recebe o dicionario produzido por logica.calcular_relatorio
# e exibe na tela. Nao tem logica de calculo - apenas formatacao e print.
# -----------------------------------------------------------------------------
def imprimir_relatorio(dados_relatorio):
    contagem    = dados_relatorio["contagem"]
    percentuais = dados_relatorio["percentuais"]
    maior_risco = dados_relatorio["maior_risco"]

    print()
    print("=" * 70)
    print("              RELATÓRIO CONSOLIDADO DA MISSÃO")
    print("=" * 70)
    print(f" Tripulantes ativos     : {dados_relatorio['total_tripulantes']}")
    print(f" Tripulantes inativos   : {dados_relatorio['total_inativos']}")
    print(f" Leituras coletadas     : {dados_relatorio['total_leituras']}")
    print(f" Alertas históricos     : {dados_relatorio['total_alertas_historicos']}")
    print(f" Tripulação saudável    : {dados_relatorio['percentual_saudavel']:.1f}%")
    print(f" Diagnóstico da missão  : {dados.ICONES_STATUS[dados_relatorio['diagnostico_status']]} {dados_relatorio['diagnostico']}")
    print(f" Nível geral de risco   : {dados_relatorio['nivel_risco']}")
    print("-" * 70)
    print(" Distribuição por status:")
    print(f"   {dados.ICONES_STATUS['stable']} STABLE   : {contagem['stable']:>2}  ({percentuais['stable']:>5.1f}%)")
    print(f"   {dados.ICONES_STATUS['alert']} ALERT    : {contagem['alert']:>2}  ({percentuais['alert']:>5.1f}%)")
    print(f"   {dados.ICONES_STATUS['critical']} CRITICAL : {contagem['critical']:>2}  ({percentuais['critical']:>5.1f}%)")
    print("-" * 70)
    print(" Status individual (função):")
    for linha in dados_relatorio["linhas"]:
        print(linha)
    print("-" * 70)

    if maior_risco is not None:
        print(" Tripulante de maior risco:")
        print(f"   {dados.ICONES_STATUS[maior_risco['status']]} {maior_risco['nome']} ({maior_risco['funcao']})")
        print(f"   Status médio: {maior_risco['status'].upper()}")
        print(f"   Métricas alteradas: {maior_risco['alteradas']}")
        print(f"   Índice Emocional AURA: {maior_risco['indice']:.1f} / 100")
    else:
        print(" Não há dados suficientes para identificar tripulante de maior risco.")

    print("=" * 70)


# -----------------------------------------------------------------------------
# FUNCAO: gerar_relatorio
# -----------------------------------------------------------------------------
# Orquestrador: junta o calculo (puro, em logica.py) e a impressao (I/O) numa
# unica acao que o menu pode disparar. A pausa final fica aqui porque pertence
# ao fluxo interativo, nao ao relatorio em si.
# -----------------------------------------------------------------------------
def gerar_relatorio():
    dados_relatorio = logica.calcular_relatorio()
    imprimir_relatorio(dados_relatorio)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_busca
# -----------------------------------------------------------------------------
def solicitar_busca():
    print()
    print("=" * LARGURA_TABELA)
    print("BUSCA DE TRIPULANTES POR STATUS".center(LARGURA_TABELA))
    print("=" * LARGURA_TABELA)
    print("[1] 🟢 STABLE   - tripulantes estáveis")
    print("[2] 🟡 ALERT    - tripulantes em alerta")
    print("[3] 🔴 CRITICAL - tripulantes em estado crítico")
    print("[0] Voltar ao menu principal")
    print("-" * LARGURA_TABELA)

    escolha = input("Escolha o status (1-3, ou 0 para voltar): ").strip()

    match escolha:
        case "1":
            status = "stable"
        case "2":
            status = "alert"
        case "3":
            status = "critical"
        case "0":
            return
        case _:
            print("\nOpção inválida. Digite 1, 2 ou 3.")
            pausar_menu()
            return

    resultados = logica.buscar_por_status(status)

    print()
    print("=" * LARGURA_TABELA)
    print(f" RESULTADO DA BUSCA: {dados.ICONES_STATUS[status]} {status.upper()}")
    print("=" * LARGURA_TABELA)

    if len(resultados) == 0:
        print(f" Nenhum tripulante encontrado com status {status.upper()}.")
    else:
        print(f" {len(resultados)} tripulante(s) encontrado(s):")
        print("-" * LARGURA_TABELA)
        print(f" {'ID':<4}{'NOME':<22}{'ESTAÇÃO':<14}{'FUNÇÃO':<25}{'STATUS':<10}")
        print("-" * LARGURA_TABELA)
        for r in resultados:
            icone = dados.ICONES_STATUS[r["status_atual"]]
            print(f" {r['id']:<4}{r['nome']:<22}{r['estacao']:<14}{r['funcao']:<25}{icone} {r['status_atual'].upper()}")

    print("=" * LARGURA_TABELA)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: listar_alertas
# -----------------------------------------------------------------------------
def listar_alertas():
    alertas = logica.obter_alertas()

    print()
    print("=" * 78)
    print("            HISTÓRICO DE ALERTAS DA MISSÃO")
    print("=" * 78)

    if len(alertas) == 0:
        print(" Nenhum alerta registrado na missão até o momento.")
        print(" Todas as leituras coletadas estavam em estado estável.")
    else:
        print(f" Total de alertas registrados: {len(alertas)}")
        print("-" * 78)
        print(f" {'#':<4}{'TRIPULANTE':<24}{'STATUS':<14}{'LEITURA':<10}{'QUANDO':<18}")
        print("-" * 78)
        for i, a in enumerate(alertas, start=1):
            icone = dados.ICONES_STATUS[a["status"]]
            status_texto = f"{icone} {a['status'].upper()}"
            quando = a.get("timestamp", "—")
            leitura = f"#{a['numero_leitura']}"
            print(f" {i:<4}{a['nome']:<24}{status_texto:<14}{leitura:<10}{quando:<18}")

    print("=" * 78)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: solicitar_gerenciar_tripulacao
# -----------------------------------------------------------------------------
def solicitar_gerenciar_tripulacao():
    print()
    print("=" * 60)
    print("              GERENCIAR TRIPULAÇÃO")
    print("=" * 60)
    print("[1] Adicionar tripulante")
    print("[2] Inativar tripulante")
    print("[0] Voltar ao menu principal")
    print("-" * 60)

    escolha = input("Escolha uma opção: ").strip()

    match escolha:
        case "1":
            print()
            imprimir_separador()
            print(" CADASTRO DE NOVO TRIPULANTE")
            imprimir_separador()

            # Cada campo aceita 0 para cancelar e voltar ao menu.
            nome = ler_texto_ou_voltar("Nome do tripulante (ou 0 para voltar): ", 3)
            if nome is None:
                return
            funcao = ler_texto_ou_voltar("Função na missão (ou 0 para voltar): ", 3)
            if funcao is None:
                return
            estacao = ler_texto_ou_voltar("Estação/nave (ou 0 para voltar): ", 2)
            if estacao is None:
                return

            resultado = logica.adicionar_tripulante(nome, funcao, estacao)

            print()
            if resultado["ok"]:
                if resultado.get("reativado"):
                    print(f"Tripulante reativado com sucesso. ID preservado: {resultado['id']}")
                else:
                    print(f"Tripulante cadastrado com sucesso. ID atribuído: {resultado['id']}")
                avisar_falha_ao_salvar()
            else:
                match resultado["motivo"]:
                    case "nome_duplicado":
                        print(f"Falha no cadastro: já existe um tripulante chamado '{nome}'.")
                        print("Use outro nome ou diferencie por sobrenome.")
                    case "nome_curto":
                        print("Falha no cadastro: o nome precisa ter pelo menos 3 caracteres.")
                    case "funcao_curta":
                        print("Falha no cadastro: a função precisa ter pelo menos 3 caracteres.")
                    case "estacao_curta":
                        print("Falha no cadastro: a estação precisa ter pelo menos 2 caracteres.")
                    case _:
                        print(f"Falha no cadastro: motivo desconhecido ({resultado['motivo']}).")

        case "2":
            print()
            imprimir_separador()
            print(" INATIVAÇÃO DE TRIPULANTE")
            imprimir_separador()
            listar_tripulantes_disponiveis()
            imprimir_separador()

            id_tripulante = ler_inteiro_ou_voltar("ID do tripulante a inativar (ou 0 para voltar): ")
            if id_tripulante is None:
                return

            # Procura o tripulante para mostrar a confirmacao - ajuda o
            # operador a perceber se digitou o ID errado.
            tripulante_alvo = logica.obter_tripulante_por_id(id_tripulante)
            nome_alvo = tripulante_alvo["nome"] if tripulante_alvo is not None else None

            print()
            if nome_alvo is None:
                print(f"Falha na inativação: o ID {id_tripulante} não corresponde")
                print("a nenhum tripulante ativo.")
            else:
                # Remocao logica: o tripulante sai das operacoes atuais, mas
                # leituras e alertas permanecem para auditoria da missao.
                confirmacao = input(f"Confirma inativação de '{nome_alvo}' (ID {id_tripulante})? (s/n): ").strip().lower()
                if confirmacao != "s":
                    print("\nInativação cancelada pelo usuário.")
                else:
                    resultado = logica.remover_tripulante(id_tripulante)
                    print()
                    match resultado:
                        case "ok":
                            print(f"Tripulante '{nome_alvo}' (ID {id_tripulante}) inativado com sucesso.")
                            print("Histórico biométrico e alertas foram preservados.")
                            avisar_falha_ao_salvar()
                        case "ja_inativo":
                            print(f"Tripulante '{nome_alvo}' (ID {id_tripulante}) já estava inativo.")
                        case _:
                            print(f"Falha na inativação: motivo desconhecido ({resultado}).")

        case "0":
            return

        case _:
            print("\nOpção inválida. Digite 1, 2 ou 0.")

    pausar_menu()
