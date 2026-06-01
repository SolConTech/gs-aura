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
# FUNCAO: notificar_carregamento
# -----------------------------------------------------------------------------
# Mostra ao operador, no boot, de onde vieram os dados. Recebe o codigo de
# status devolvido por persistencia.carregar_dados e traduz em mensagem.
# -----------------------------------------------------------------------------
def notificar_carregamento(status):
    match status:
        case "ok":
            print("\n[AURA] Dados da missao carregados do arquivo.")
        case "novo":
            print("\n[AURA] Nenhum dado salvo. Iniciando com a tripulacao padrao.")
        case "erro":
            print("\n[AURA] Arquivo de dados invalido/corrompido. Usando tripulacao padrao.")


# -----------------------------------------------------------------------------
# FUNCAO: avisar_falha_ao_salvar
# -----------------------------------------------------------------------------
# Tenta gravar o estado e, se falhar, avisa o operador. Centraliza o aviso
# para nao repeti-lo em cada ponto que altera dados.
# -----------------------------------------------------------------------------
def avisar_falha_ao_salvar():
    if not persistencia.salvar_dados():
        print("Aviso: nao foi possivel gravar os dados em disco.")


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
# FUNCAO: listar_tripulantes_disponiveis
# -----------------------------------------------------------------------------
def listar_tripulantes_disponiveis():
    print("Tripulantes disponiveis:")
    for t in dados.tripulantes:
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

    resultado = logica.cadastrar_leitura(id_tripulante, frequencia_cardiaca, cortisol, sono)

    print()
    match resultado:
        case "ok":
            print("Leitura cadastrada com sucesso.")
            avisar_falha_ao_salvar()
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
# FUNCAO: listar_tripulacao
# -----------------------------------------------------------------------------
def listar_tripulacao():
    print()
    print("=" * 70)
    print("              STATUS ATUAL DA TRIPULACAO")
    print("=" * 70)
    print(f"{'ID':<4}{'NOME':<22}{'PAPEL':<26}{'STATUS':<12}")
    print("-" * 70)

    for t in dados.tripulantes:
        id_t   = t[0]
        nome   = t[1]
        papel  = t[2]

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

        print(f"{id_t:<4}{nome:<22}{papel:<26}{icone} {status_texto:<10}")

    print("=" * 70)
    pausar_menu()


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

    analise = logica.analisar_risco(id_tripulante)

    if not analise["ok"]:
        print(f"\nNao foi possivel analisar: {analise['motivo']}.")
        pausar_menu()
        return

    icone = dados.ICONES_STATUS[analise["status_medio"]]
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
    print(f" Status atual (ultima leitura): {dados.ICONES_STATUS[analise['status_atual']]} {analise['status_atual'].upper()}")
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
    print("              RELATORIO CONSOLIDADO DA MISSAO")
    print("=" * 70)
    print(f" Tripulantes ativos     : {dados_relatorio['total_tripulantes']}")
    print(f" Leituras coletadas     : {dados_relatorio['total_leituras']}")
    print(f" Alertas historicos     : {dados_relatorio['total_alertas_historicos']}")
    print(f" Tripulacao saudavel    : {dados_relatorio['percentual_saudavel']:.1f}%")
    print(f" Diagnostico da missao  : {dados.ICONES_STATUS[dados_relatorio['diagnostico_status']]} {dados_relatorio['diagnostico']}")
    print(f" Nivel geral de risco   : {dados_relatorio['nivel_risco']}")
    print("-" * 70)
    print(" Distribuicao por status:")
    print(f"   {dados.ICONES_STATUS['stable']} STABLE   : {contagem['stable']:>2}  ({percentuais['stable']:>5.1f}%)")
    print(f"   {dados.ICONES_STATUS['alert']} ALERT    : {contagem['alert']:>2}  ({percentuais['alert']:>5.1f}%)")
    print(f"   {dados.ICONES_STATUS['critical']} CRITICAL : {contagem['critical']:>2}  ({percentuais['critical']:>5.1f}%)")
    print("-" * 70)
    print(" Status individual:")
    for linha in dados_relatorio["linhas"]:
        print(linha)
    print("-" * 70)

    if maior_risco is not None:
        print(" Tripulante de maior risco:")
        print(f"   {dados.ICONES_STATUS[maior_risco['status']]} {maior_risco['nome']} ({maior_risco['papel']})")
        print(f"   Status medio: {maior_risco['status'].upper()}")
        print(f"   Metricas alteradas: {maior_risco['alteradas']}")
    else:
        print(" Nao ha dados suficientes para identificar tripulante de maior risco.")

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

    resultados = logica.buscar_por_status(status)

    print()
    print("=" * 60)
    print(f" RESULTADO DA BUSCA: {dados.ICONES_STATUS[status]} {status.upper()}")
    print("=" * 60)

    if len(resultados) == 0:
        print(f" Nenhum tripulante encontrado com status {status.upper()}.")
    else:
        print(f" {len(resultados)} tripulante(s) encontrado(s):")
        print("-" * 60)
        print(f" {'ID':<4}{'NOME':<22}{'PAPEL':<26}{'STATUS':<10}")
        print("-" * 60)
        for r in resultados:
            icone = dados.ICONES_STATUS[r["status_atual"]]
            print(f" {r['id']:<4}{r['nome']:<22}{r['papel']:<26}{icone} {r['status_atual'].upper()}")

    print("=" * 60)
    pausar_menu()


# -----------------------------------------------------------------------------
# FUNCAO: listar_alertas
# -----------------------------------------------------------------------------
def listar_alertas():
    alertas = logica.obter_alertas()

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
            icone = dados.ICONES_STATUS[a["status"]]
            status_texto = f"{icone} {a['status'].upper()}"
            print(f" {i:<4}{a['nome']:<24}{status_texto:<14}#{a['numero_leitura']}")

    print("=" * 70)
    pausar_menu()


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

            resultado = logica.adicionar_tripulante(nome, papel)

            print()
            if resultado["ok"]:
                print(f"Tripulante cadastrado com sucesso. ID atribuido: {resultado['id']}")
                avisar_falha_ao_salvar()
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
            for t in dados.tripulantes:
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
                    resultado = logica.remover_tripulante(id_tripulante)
                    print()
                    match resultado:
                        case "ok":
                            print(f"Tripulante '{nome_alvo}' (ID {id_tripulante}) removido com sucesso.")
                            avisar_falha_ao_salvar()
                        case _:
                            print(f"Falha na remocao: motivo desconhecido ({resultado}).")

        case "0":
            return

        case _:
            print("\nOpcao invalida. Digite 1, 2 ou 0.")

    pausar_menu()
