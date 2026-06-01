# =============================================================================
# AURA - Sistema de Monitoramento Emocional para Tripulacoes Espaciais
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Ponto de entrada do AURA. Coleta leituras biometricas de
#              tripulantes em missoes espaciais, calcula o estado emocional
#              individual e coletivo, e gera relatorios da missao.
#
# Organizacao do projeto (modulos):
#   dados.py     -> estado em memoria e constantes
#   logica.py    -> regras de negocio (calculo, analise, relatorios)
#   interface.py -> menus, prints e leitura de input
#   main.py      -> este arquivo: monta o menu e despacha as opcoes
#
# Execucao: python main.py
# =============================================================================

import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

import api
import logica
import interface
import persistencia


# -----------------------------------------------------------------------------
# FUNCAO: main
# -----------------------------------------------------------------------------
# Funcao principal do sistema. Prepara o estado inicial e roda o loop do menu,
# despachando cada opcao para a funcao de interface correspondente. Toda a
# execucao passa por aqui - nada roda no escopo global do modulo.
# -----------------------------------------------------------------------------
def main():
    # Fonte primaria dos tripulantes: API publica de astronautas no espaco.
    # Se a API responder, ela manda; gravamos o resultado como cache local.
    # Se estiver offline/falhar, caimos para o arquivo salvo ou o seed local -
    # assim o sistema funciona mesmo sem internet. A tela avisa a origem.
    status_api, tripulacao_api = api.buscar_tripulacao()

    # Carrega o estado salvo ANTES de aplicar a API. Mesmo online, o historico
    # ja acumulado em disco vira a base que definir_tripulacao preserva (merge
    # por nome). Sem este load previo, cada boot online descartaria as leituras
    # manuais gravadas na sessao anterior.
    status_local = persistencia.carregar_dados()

    if status_api == "ok":
        logica.definir_tripulacao(tripulacao_api)
        persistencia.salvar_dados()
        interface.notificar_api_ok(len(tripulacao_api))
    else:
        interface.notificar_api_falhou(status_api)
        interface.notificar_carregamento(status_local)

    # Popula alertas_missao a partir do historico carregado: sem esta chamada,
    # tripulantes que ja entram em alert/critical no boot ficariam invisiveis
    # na opcao 7 do menu ate cadastrarem uma nova leitura.
    logica.inicializar_alertas()

    while True:
        interface.exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        match opcao:
            case "1":
                interface.sobre_aura()
            case "2":
                interface.solicitar_cadastro()
            case "3":
                interface.listar_tripulacao()
            case "4":
                interface.solicitar_analise()
            case "5":
                interface.gerar_relatorio()
            case "6":
                interface.solicitar_busca()
            case "7":
                interface.listar_alertas()
            case "8":
                interface.solicitar_gerenciar_tripulacao()
            case "0":
                print("\nEncerrando o AURA. Boa missão, tripulação.")
                break
            case _:
                print("\nOpção inválida. Digite um número de 0 a 8.")


# Executa main() apenas quando este arquivo e rodado diretamente
# (python main.py), e nao quando importado por outro modulo.
if __name__ == "__main__":
    main()
