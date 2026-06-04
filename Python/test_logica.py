# =============================================================================
# AURA - Testes automatizados da camada de logica
# -----------------------------------------------------------------------------
# Disciplina : Computational Thinking Using Python
# Instituicao: FIAP - Global Solution 2026/1
# Descricao  : Testes da logica de negocio (logica.py). Como essas funcoes sao
#              PURAS (calculam e retornam, sem I/O), conseguimos exercita-las
#              isoladamente, montando o estado de dados.py direto em cada teste.
#
# Usa apenas unittest (biblioteca padrao) - nao precisa de pip install.
# Execucao:
#   cd Python
#   python -m unittest test_logica            (silencioso)
#   python -m unittest -v test_logica         (lista cada teste)
# =============================================================================

import unittest

import dados
import logica


class BaseAURATest(unittest.TestCase):
    """Reseta o estado global antes de CADA teste para que um teste nunca
    contamine o outro. Cada caso monta a tripulacao/historico que precisa."""

    def setUp(self):
        dados.tripulantes = []
        dados.historico = {}
        dados.alertas_missao = []


# -----------------------------------------------------------------------------
# calcular_status - o nucleo da classificacao
# -----------------------------------------------------------------------------
class TestCalcularStatus(BaseAURATest):
    def test_stable_dentro_de_todas_as_faixas(self):
        self.assertEqual(logica.calcular_status(78, 15, 82), "stable")

    def test_bordas_inclusivas_continuam_stable(self):
        # fc 60-100, cortisol <= 20, sono >= 70 ainda e estavel.
        self.assertEqual(logica.calcular_status(60, 20, 70), "stable")
        self.assertEqual(logica.calcular_status(100, 20, 70), "stable")

    def test_bradicardia_e_taquicardia_entram_em_alerta(self):
        self.assertEqual(logica.calcular_status(58, 15, 82), "alert")   # fc < 60
        self.assertEqual(logica.calcular_status(110, 15, 82), "alert")  # fc > 100

    def test_alerta_por_cortisol_ou_sono(self):
        self.assertEqual(logica.calcular_status(78, 25, 82), "alert")  # cortisol 20-30
        self.assertEqual(logica.calcular_status(78, 15, 60), "alert")  # sono 50-70

    def test_critical_por_qualquer_metrica(self):
        self.assertEqual(logica.calcular_status(45, 15, 82), "critical")   # fc < 50
        self.assertEqual(logica.calcular_status(130, 15, 82), "critical")  # fc > 120
        self.assertEqual(logica.calcular_status(78, 31, 82), "critical")   # cortisol > 30
        self.assertEqual(logica.calcular_status(78, 15, 49), "critical")   # sono < 50

    def test_pior_metrica_manda(self):
        # fc estavel, mas cortisol critico -> o conjunto e critical.
        self.assertEqual(logica.calcular_status(78, 35, 82), "critical")


# -----------------------------------------------------------------------------
# calcular_indice / recomendar_intervencao - score e acao ambiental
# -----------------------------------------------------------------------------
class TestIndiceEIntervencao(BaseAURATest):
    def test_indice_ideal_deve_ser_alto(self):
        indice = logica.calcular_indice(80, 0, 100)
        self.assertGreaterEqual(indice, 95)

    def test_indice_ruim_deve_ser_baixo(self):
        indice = logica.calcular_indice(130, 100, 0)
        self.assertLessEqual(indice, 25)

    def test_indice_com_valores_criticos_nao_parece_saudavel(self):
        indice = logica.calcular_indice(35, 80, 30)
        self.assertLessEqual(indice, 35)

    def test_indice_fica_na_escala_0_100(self):
        casos = [
            (80, 0, 100),
            (130, 100, 0),
            (35, 80, 30),
        ]
        for fc, cortisol, sono in casos:
            with self.subTest(fc=fc, cortisol=cortisol, sono=sono):
                indice = logica.calcular_indice(fc, cortisol, sono)
                self.assertGreaterEqual(indice, 0)
                self.assertLessEqual(indice, 100)

    def test_intervencao_stable_usa_monitoramento_padrao(self):
        intervencao = logica.recomendar_intervencao("stable", [])
        self.assertEqual(intervencao["intensidade"], "BAIXA")
        self.assertIn("Baseline", intervencao["protocolo"])

    def test_intervencao_critica_por_fc_aciona_comunicacao(self):
        intervencao = logica.recomendar_intervencao("critical", ["frequencia_cardiaca"])
        self.assertEqual(intervencao["intensidade"], "CRÍTICA")
        self.assertIn("Comunicação", intervencao["protocolo"])

    # --- Limiares exatos da penalidade em cascata da FC ---
    # Os testes abaixo fixam os pontos onde calcular_indice muda de
    # comportamento (FC 50, 60, 100 e 120), garantindo coerencia com o
    # semaforo de calcular_status.
    def test_fc_60_tem_penalidade_leve(self):
        # FC 60 entra na faixa de alerta -> penalidade leve (0.75).
        self.assertLess(
            logica.calcular_indice(60, 15, 80),
            logica.calcular_indice(80, 15, 80),
        )

    def test_fc_100_tem_penalidade_leve(self):
        # FC 100 entra na faixa de alerta -> penalidade leve (0.75).
        self.assertLess(
            logica.calcular_indice(100, 15, 80),
            logica.calcular_indice(80, 15, 80),
        )

    def test_fc_50_tem_penalidade_severa(self):
        # FC 50 e critica -> penalidade severa (0.45), indice menor que a leve.
        self.assertLess(
            logica.calcular_indice(50, 15, 80),
            logica.calcular_indice(60, 15, 80),
        )

    def test_fc_120_tem_penalidade_severa(self):
        # FC 120 e critica -> penalidade severa (0.45), indice menor que a leve.
        self.assertLess(
            logica.calcular_indice(120, 15, 80),
            logica.calcular_indice(100, 15, 80),
        )

    def test_penalidade_critica_nao_acumula_com_leve(self):
        # Duas FC criticas: a severa nao pode ser aplicada duas vezes em
        # cascata, entao a FC mais alta (45) nao fica abaixo da mais baixa (35).
        self.assertGreaterEqual(
            logica.calcular_indice(45, 15, 80),
            logica.calcular_indice(35, 15, 80),
        )


# -----------------------------------------------------------------------------
# cadastrar_leitura - validacao de entrada e registro automatico de alerta
# -----------------------------------------------------------------------------
class TestCadastrarLeitura(BaseAURATest):
    def setUp(self):
        super().setUp()
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: []}

    def test_leitura_valida_e_anexada(self):
        resultado = logica.cadastrar_leitura(1, 78, 15, 82)
        self.assertEqual(resultado, "ok")
        self.assertEqual(len(dados.historico[1]), 1)
        self.assertEqual(dados.historico[1][0]["frequencia_cardiaca"], 78)
        self.assertIn("timestamp", dados.historico[1][0])

    def test_id_inexistente(self):
        self.assertEqual(logica.cadastrar_leitura(99, 78, 15, 82), "id_invalido")

    def test_faixas_invalidas(self):
        self.assertEqual(logica.cadastrar_leitura(1, 29, 15, 82), "fc_fora_de_faixa")
        self.assertEqual(logica.cadastrar_leitura(1, 221, 15, 82), "fc_fora_de_faixa")
        self.assertEqual(logica.cadastrar_leitura(1, 78, -1, 82), "cortisol_fora_de_faixa")
        self.assertEqual(logica.cadastrar_leitura(1, 78, 101, 82), "cortisol_fora_de_faixa")
        self.assertEqual(logica.cadastrar_leitura(1, 78, 15, -1), "sono_fora_de_faixa")
        self.assertEqual(logica.cadastrar_leitura(1, 78, 15, 101), "sono_fora_de_faixa")

    def test_leitura_estavel_nao_gera_alerta(self):
        logica.cadastrar_leitura(1, 78, 15, 82)
        self.assertEqual(len(dados.alertas_missao), 0)

    def test_leitura_critica_gera_alerta_automatico(self):
        logica.cadastrar_leitura(1, 130, 32, 42)
        self.assertEqual(len(dados.alertas_missao), 1)
        self.assertEqual(dados.alertas_missao[0]["status"], "critical")
        self.assertEqual(dados.alertas_missao[0]["numero_leitura"], 1)
        self.assertIn("timestamp", dados.alertas_missao[0])


# -----------------------------------------------------------------------------
# registrar_alerta - deduplicacao por (id, numero_leitura)
# -----------------------------------------------------------------------------
class TestRegistrarAlerta(BaseAURATest):
    def test_nao_duplica_mesma_leitura(self):
        primeiro = logica.registrar_alerta(1, "Sofia", "alert", 1)
        segundo = logica.registrar_alerta(1, "Sofia", "alert", 1)
        self.assertTrue(primeiro)
        self.assertFalse(segundo)
        self.assertEqual(len(dados.alertas_missao), 1)

    def test_leituras_diferentes_sao_registros_distintos(self):
        logica.registrar_alerta(1, "Sofia", "alert", 1)
        logica.registrar_alerta(1, "Sofia", "critical", 2)
        self.assertEqual(len(dados.alertas_missao), 2)


# -----------------------------------------------------------------------------
# analisar_risco - medias, status e tendencia
# -----------------------------------------------------------------------------
class TestAnalisarRisco(BaseAURATest):
    def test_tripulante_inexistente(self):
        analise = logica.analisar_risco(99)
        self.assertFalse(analise["ok"])

    def test_sem_leituras(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: []}
        analise = logica.analisar_risco(1)
        self.assertFalse(analise["ok"])

    def test_medias_e_metricas_alteradas(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 110, "cortisol": 25, "qualidade_sono": 60},
            {"frequencia_cardiaca": 90,  "cortisol": 15, "qualidade_sono": 80},
        ]}
        analise = logica.analisar_risco(1)
        self.assertTrue(analise["ok"])
        self.assertEqual(analise["total_leituras"], 2)
        self.assertAlmostEqual(analise["media_fc"], 100.0)
        self.assertAlmostEqual(analise["media_cortisol"], 20.0)
        self.assertAlmostEqual(analise["media_sono"], 70.0)
        # media fc=100, cortisol=20, sono=70 -> nenhuma metrica alterada.
        self.assertEqual(analise["metricas_alteradas"], [])

    def test_tendencia_melhorando(self):
        # Primeira leitura critica, ultima estavel -> quadro melhor que a media.
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 130, "cortisol": 35, "qualidade_sono": 40},
            {"frequencia_cardiaca": 78,  "cortisol": 15, "qualidade_sono": 82},
        ]}
        analise = logica.analisar_risco(1)
        self.assertEqual(analise["status_atual"], "stable")
        self.assertEqual(analise["tendencia"], "melhorando")

    def test_fc_acima_do_limite_entra_em_metricas_alteradas(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 101, "cortisol": 15,
             "qualidade_sono": 80},
        ]}
        analise = logica.analisar_risco(1)
        self.assertIn("frequencia_cardiaca", analise["metricas_alteradas"])


# -----------------------------------------------------------------------------
# calcular_relatorio - agregacao da missao
# -----------------------------------------------------------------------------
class TestCalcularRelatorio(BaseAURATest):
    def test_diagnostico_critico_com_um_critico(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"},
            {"id": 2, "nome": "Lucas", "funcao": "Médico", "estacao": "Estação Lunar"},
        ]
        dados.historico = {
            1: [{"frequencia_cardiaca": 78,  "cortisol": 15, "qualidade_sono": 82}],
            2: [{"frequencia_cardiaca": 130, "cortisol": 32, "qualidade_sono": 42}],
        }
        rel = logica.calcular_relatorio()
        self.assertEqual(rel["total_tripulantes"], 2)
        self.assertEqual(rel["total_leituras"], 2)
        self.assertEqual(rel["contagem"]["critical"], 1)
        self.assertEqual(rel["diagnostico_status"], "critical")
        # O critico (Lucas) deve ser o tripulante de maior risco.
        self.assertEqual(rel["maior_risco"]["nome"], "Lucas")
        self.assertIn("indice", rel["maior_risco"])

    def test_maior_risco_desempate_por_metricas_alteradas(self):
        # Dois tripulantes com status "alert".
        # Lucas tem 2 metricas alteradas, Sofia tem 1.
        # Lucas deve vencer o desempate e ser o maior_risco.
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante",
             "estacao": "Estação Lunar"},
            {"id": 2, "nome": "Lucas", "funcao": "Médico",
             "estacao": "Estação Lunar"},
        ]
        dados.historico = {
            # FC=105 (alert por fc), cortisol e sono ok -> 1 metrica alterada
            1: [{"frequencia_cardiaca": 105, "cortisol": 15,
                 "qualidade_sono": 80}],
            # FC=105 (alert por fc) + sono=60 (alert por sono) -> 2 metricas
            2: [{"frequencia_cardiaca": 105, "cortisol": 15,
                 "qualidade_sono": 60}],
        }
        rel = logica.calcular_relatorio()
        self.assertEqual(rel["maior_risco"]["nome"], "Lucas")
        self.assertEqual(rel["contagem"]["alert"], 2)
        self.assertEqual(rel["contagem"]["critical"], 0)

    def test_diagnostico_estavel_sem_alertas(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 78, "cortisol": 15, "qualidade_sono": 82},
        ]}
        rel = logica.calcular_relatorio()
        self.assertEqual(rel["diagnostico_status"], "stable")
        self.assertEqual(rel["nivel_risco"], "BAIXO RISCO")
        self.assertAlmostEqual(rel["percentual_saudavel"], 100.0)

    def test_sem_tripulantes_nao_quebra(self):
        rel = logica.calcular_relatorio()
        self.assertEqual(rel["total_tripulantes"], 0)
        self.assertIsNone(rel["maior_risco"])

    def test_tripulante_inativo_fica_fora_do_relatorio_atual(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar", "ativo": True},
            {"id": 2, "nome": "Lucas", "funcao": "Médico", "estacao": "Estação Lunar", "ativo": False},
        ]
        dados.historico = {
            1: [{"frequencia_cardiaca": 78,  "cortisol": 15, "qualidade_sono": 82}],
            2: [{"frequencia_cardiaca": 130, "cortisol": 32, "qualidade_sono": 42}],
        }
        rel = logica.calcular_relatorio()
        self.assertEqual(rel["total_tripulantes"], 1)
        self.assertEqual(rel["total_inativos"], 1)
        self.assertEqual(rel["contagem"]["critical"], 0)


# -----------------------------------------------------------------------------
# buscar_por_status - filtro pela ultima leitura
# -----------------------------------------------------------------------------
class TestBuscarPorStatus(BaseAURATest):
    def setUp(self):
        super().setUp()
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"},
            {"id": 2, "nome": "Lucas", "funcao": "Médico", "estacao": "Estação Lunar"},
            {"id": 3, "nome": "Iara",  "funcao": "Engenheira", "estacao": "Estação Lunar"},
        ]
        dados.historico = {
            1: [{"frequencia_cardiaca": 78,  "cortisol": 15, "qualidade_sono": 82}],
            2: [{"frequencia_cardiaca": 130, "cortisol": 32, "qualidade_sono": 42}],
            3: [],  # sem leituras: deve ser ignorado
        }

    def test_filtra_estaveis(self):
        encontrados = logica.buscar_por_status("stable")
        self.assertEqual(len(encontrados), 1)
        self.assertEqual(encontrados[0]["nome"], "Sofia")

    def test_filtra_criticos(self):
        encontrados = logica.buscar_por_status("critical")
        self.assertEqual(len(encontrados), 1)
        self.assertEqual(encontrados[0]["nome"], "Lucas")

    def test_ignora_quem_nao_tem_leituras(self):
        # Iara (id 3) nunca aparece, em nenhum status.
        ids = [r["id"] for s in ("stable", "alert", "critical")
               for r in logica.buscar_por_status(s)]
        self.assertNotIn(3, ids)

    def test_ignora_tripulante_inativo(self):
        dados.tripulantes[0]["ativo"] = False
        encontrados = logica.buscar_por_status("stable")
        self.assertEqual(encontrados, [])


# -----------------------------------------------------------------------------
# inicializar_alertas - varredura do historico inicial (idempotente)
# -----------------------------------------------------------------------------
class TestInicializarAlertas(BaseAURATest):
    def test_idempotente(self):
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: [
            {"frequencia_cardiaca": 130, "cortisol": 32, "qualidade_sono": 42},
            {"frequencia_cardiaca": 78,  "cortisol": 15, "qualidade_sono": 82},
        ]}
        logica.inicializar_alertas()
        primeira_contagem = len(dados.alertas_missao)
        logica.inicializar_alertas()  # chamar de novo nao pode duplicar
        self.assertEqual(len(dados.alertas_missao), primeira_contagem)
        self.assertEqual(primeira_contagem, 1)  # so a 1a leitura (critica)


# -----------------------------------------------------------------------------
# adicionar_tripulante / remover_tripulante
# -----------------------------------------------------------------------------
class TestGerenciarTripulacao(BaseAURATest):
    def setUp(self):
        super().setUp()
        dados.tripulantes = [
            {"id": 1, "nome": "Sofia Nakamura", "funcao": "Comandante", "estacao": "Estação Lunar"}
        ]
        dados.historico = {1: [{"frequencia_cardiaca": 78, "cortisol": 15, "qualidade_sono": 82}]}

    def test_adicionar_com_sucesso_gera_proximo_id(self):
        resultado = logica.adicionar_tripulante("Novo Tripulante", "Piloto", "ISS")
        self.assertTrue(resultado["ok"])
        self.assertEqual(resultado["id"], 2)
        self.assertIn(2, dados.historico)
        self.assertEqual(dados.historico[2], [])

    def test_validacoes_de_tamanho(self):
        self.assertEqual(logica.adicionar_tripulante("ab", "Piloto", "ISS")["motivo"], "nome_curto")
        self.assertEqual(logica.adicionar_tripulante("Valido", "pi", "ISS")["motivo"], "funcao_curta")
        self.assertEqual(logica.adicionar_tripulante("Valido", "Piloto", "a")["motivo"], "estacao_curta")

    def test_nome_duplicado_case_insensitive(self):
        resultado = logica.adicionar_tripulante("sofia nakamura", "Piloto", "ISS")
        self.assertEqual(resultado["motivo"], "nome_duplicado")

    def test_remover_com_sucesso_inativa_e_preserva_historico(self):
        self.assertEqual(logica.remover_tripulante(1), "ok")
        self.assertIn(1, [t["id"] for t in dados.tripulantes])
        self.assertFalse(dados.tripulantes[0]["ativo"])
        self.assertIn(1, dados.historico)
        self.assertEqual(len(dados.historico[1]), 1)

    def test_remover_duas_vezes_nao_apaga_historico(self):
        self.assertEqual(logica.remover_tripulante(1), "ok")
        self.assertEqual(logica.remover_tripulante(1), "ja_inativo")
        self.assertIn(1, dados.historico)

    def test_remover_id_invalido(self):
        self.assertEqual(logica.remover_tripulante(99), "id_invalido")

    def test_tripulante_inativo_nao_recebe_leitura(self):
        logica.remover_tripulante(1)
        self.assertEqual(logica.cadastrar_leitura(1, 78, 15, 82), "tripulante_inativo")
        self.assertEqual(len(dados.historico[1]), 1)

    def test_adicionar_nome_inativo_reativa_mesmo_id(self):
        logica.remover_tripulante(1)
        resultado = logica.adicionar_tripulante("Sofia Nakamura", "Piloto", "ISS")
        self.assertTrue(resultado["ok"])
        self.assertTrue(resultado["reativado"])
        self.assertEqual(resultado["id"], 1)
        self.assertTrue(dados.tripulantes[0]["ativo"])


# -----------------------------------------------------------------------------
# definir_tripulacao - aplica roster da API PRESERVANDO historico por nome
# -----------------------------------------------------------------------------
class TestDefinirTripulacao(BaseAURATest):
    def test_preserva_historico_de_quem_ja_existia(self):
        # Estado anterior: "Alpha" com 3 leituras manuais e funcao definida.
        dados.tripulantes = [
            {"id": 7, "nome": "Alpha", "funcao": "Engenheiro de Voo", "estacao": "ISS"}
        ]
        dados.historico = {7: [
            {"frequencia_cardiaca": 70, "cortisol": 12, "qualidade_sono": 90},
            {"frequencia_cardiaca": 80, "cortisol": 14, "qualidade_sono": 85},
            {"frequencia_cardiaca": 78, "cortisol": 15, "qualidade_sono": 82},
        ]}
        # A API devolve o mesmo astronauta, mas com novo id e sem cargo.
        logica.definir_tripulacao([(1, "Alpha", "ISS")])
        self.assertEqual(len(dados.historico[1]), 3)          # historico mantido
        self.assertEqual(dados.tripulantes[0]["funcao"], "Engenheiro de Voo")  # funcao mantida

    def test_nome_inedito_entra_com_uma_leitura(self):
        dados.tripulantes = []
        dados.historico = {}
        logica.definir_tripulacao([(1, "Novato", "Tiangong")])
        self.assertEqual(len(dados.historico[1]), 1)

    def test_inativo_fora_do_roster_e_preservado(self):
        # Beta esta inativo e NAO volta no roster da API -> deve continuar
        # na lista (inativo) com o historico intacto.
        dados.tripulantes = [
            {"id": 1, "nome": "Alpha", "funcao": "Piloto", "estacao": "ISS",
             "ativo": True},
            {"id": 2, "nome": "Beta", "funcao": "Médico", "estacao": "ISS",
             "ativo": False},
        ]
        dados.historico = {
            1: [{"frequencia_cardiaca": 80, "cortisol": 15, "qualidade_sono": 80}],
            2: [{"frequencia_cardiaca": 70, "cortisol": 12, "qualidade_sono": 90}],
        }
        logica.definir_tripulacao([(1, "Alpha", "ISS")])
        nomes = {t["nome"]: t for t in dados.tripulantes}
        self.assertIn("Beta", nomes)
        self.assertFalse(nomes["Beta"]["ativo"])
        self.assertEqual(len(dados.historico[nomes["Beta"]["id"]]), 1)

    def test_reindexacao_de_inativo_nao_gera_id_duplicado(self):
        # A API reusa o id 1 para "Alpha"; "Beta" (inativo, id 1 antigo)
        # precisa ser reindexado para um id livre - nunca pode colidir.
        dados.tripulantes = [
            {"id": 1, "nome": "Beta", "funcao": "Médico", "estacao": "ISS",
             "ativo": False},
        ]
        dados.historico = {
            1: [{"frequencia_cardiaca": 70, "cortisol": 12, "qualidade_sono": 90}],
        }
        logica.definir_tripulacao([(1, "Alpha", "ISS")])
        ids = [t["id"] for t in dados.tripulantes]
        self.assertEqual(len(ids), len(set(ids)))  # todos os ids unicos
        # historico nao perde nem mistura chaves: uma chave por tripulante.
        self.assertEqual(sorted(dados.historico.keys()), sorted(ids))


if __name__ == "__main__":
    unittest.main(verbosity=2)
