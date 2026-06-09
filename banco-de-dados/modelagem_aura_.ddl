-- Gerado por Oracle SQL Developer Data Modeler 24.3.1.351.0831
--   em:        2026-06-09 16:11:45 BRT
--   site:      Oracle Database 21c
--   tipo:      Oracle Database 21c



-- predefined type, no DDL - MDSYS.SDO_GEOMETRY

-- predefined type, no DDL - XMLTYPE

CREATE TABLE T_AUR_ALERTA 
    ( 
     id_alerta             NUMBER (10)  NOT NULL , 
     id_missao             NUMBER (10)  NOT NULL , 
     id_leitura_biometrica NUMBER (10) , 
     id_metrica_ambiental  NUMBER (10) , 
     ds_origem_alerta      VARCHAR2 (20)  NOT NULL , 
     ds_nivel_alerta       VARCHAR2 (20)  NOT NULL , 
     ds_tipo_alerta        VARCHAR2 (100)  NOT NULL , 
     ds_alerta             VARCHAR2 (500)  NOT NULL , 
     dt_alerta             DATE  NOT NULL , 
     st_alerta             VARCHAR2 (20)  NOT NULL , 
     nr_prioridade         NUMBER (2)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_ALERTA IS 'Registra alertas biometricos, ambientais, operacionais ou coletivos detectados pelo AURA.'
;

COMMENT ON COLUMN T_AUR_ALERTA.id_alerta IS 'Identificador unico do alerta.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.id_missao IS 'Chave estrangeira para a missao relacionada ao alerta.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.id_leitura_biometrica IS 'Chave estrangeira opcional para leitura biometrica quando o alerta for biometrico.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.id_metrica_ambiental IS 'Chave estrangeira opcional para metrica ambiental quando o alerta for ambiental.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.ds_origem_alerta IS 'Origem do alerta: biometrica, ambiental, operacional ou coletiva.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.ds_nivel_alerta IS 'Nivel do alerta: ALERT ou CRITICAL.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.ds_tipo_alerta IS 'Tipo ou classificacao do alerta.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.ds_alerta IS 'Descricao do alerta gerado pelo sistema.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.dt_alerta IS 'Data e hora de geracao do alerta.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.st_alerta IS 'Status de tratamento do alerta.' 
;

COMMENT ON COLUMN T_AUR_ALERTA.nr_prioridade IS 'Prioridade operacional do alerta, de 1 a 5.' 
;

ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT CK_AUR_ALERTA_NIVEL 
    CHECK (ds_nivel_alerta IN ('ALERT', 'CRITICAL'))
;


ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT CK_AUR_ALERTA_ORIG 
    CHECK (ds_origem_alerta IN ('BIOMETRICA', 'AMBIENTAL', 'OPERACIONAL', 'COLETIVA'))
;


ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT CK_AUR_ALERTA_PRI 
    CHECK (nr_prioridade BETWEEN 1 AND 5)
;


ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT CK_AUR_ALERTA_REF 
    CHECK ((ds_origem_alerta = 'BIOMETRICA' AND id_leitura_biometrica IS NOT NULL AND id_metrica_ambiental IS NULL) OR (ds_origem_alerta = 'AMBIENTAL' AND id_metrica_ambiental IS NOT NULL AND id_leitura_biometrica IS NULL) OR (ds_origem_alerta IN ('OPERACIONAL', 'COLETIVA') AND id_leitura_biometrica IS NULL AND id_metrica_ambiental IS NULL))
;


ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT CK_AUR_ALERTA_ST 
    CHECK (st_alerta IN ('ABERTO', 'EM_ANALISE', 'RESOLVIDO', 'CANCELADO'))
;
ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT PK_AUR_ALERTA PRIMARY KEY ( id_alerta ) ;

CREATE TABLE T_AUR_ALERTA_INTERVENCAO 
    ( 
     id_alerta_intervencao NUMBER (10)  NOT NULL , 
     id_alerta             NUMBER (10)  NOT NULL , 
     id_intervencao        NUMBER (10)  NOT NULL , 
     id_setor_habitat      NUMBER (10) , 
     dt_recomendacao       DATE  NOT NULL , 
     dt_aplicacao          DATE , 
     st_aplicacao          VARCHAR2 (20)  NOT NULL , 
     ob_resultado          VARCHAR2 (500) 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_ALERTA_INTERVENCAO IS 'Associa alertas e intervencoes recomendadas ou aplicadas.'
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.id_alerta_intervencao IS 'Identificador unico da associacao alerta-intervencao.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.id_alerta IS 'Chave estrangeira para o alerta.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.id_intervencao IS 'Chave estrangeira para a intervencao.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.id_setor_habitat IS 'Setor onde a intervencao foi recomendada ou aplicada, quando houver.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.dt_recomendacao IS 'Data e hora em que a intervencao foi recomendada.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.dt_aplicacao IS 'Data e hora em que a intervencao foi aplicada, quando houver.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.st_aplicacao IS 'Status da recomendacao ou aplicacao da intervencao.' 
;

COMMENT ON COLUMN T_AUR_ALERTA_INTERVENCAO.ob_resultado IS 'Resultado observado apos a intervencao, quando houver.' 
;

ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT CK_AUR_AI_DT 
    CHECK (dt_aplicacao IS NULL OR dt_aplicacao >= dt_recomendacao)
;


ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT CK_AUR_AI_ST 
    CHECK (st_aplicacao IN ('RECOMENDADA', 'APLICADA', 'CANCELADA', 'CONCLUIDA'))
;
ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT PK_AUR_ALERTA_INTERV PRIMARY KEY ( id_alerta_intervencao ) ;

ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT UK_AUR_AI_REC UNIQUE ( id_alerta , id_intervencao , dt_recomendacao ) ;

CREATE TABLE T_AUR_HABITAT 
    ( 
     id_habitat      NUMBER (10)  NOT NULL , 
     nm_habitat      VARCHAR2 (100)  NOT NULL , 
     ds_tipo_habitat VARCHAR2 (50)  NOT NULL , 
     ds_localizacao  VARCHAR2 (150)  NOT NULL , 
     st_habitat      VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_HABITAT IS 'Representa habitats, estacoes, bases lunares ou ambientes extremos monitorados pelo AURA.'
;

COMMENT ON COLUMN T_AUR_HABITAT.id_habitat IS 'Identificador unico do habitat.' 
;

COMMENT ON COLUMN T_AUR_HABITAT.nm_habitat IS 'Nome do habitat.' 
;

COMMENT ON COLUMN T_AUR_HABITAT.ds_tipo_habitat IS 'Tipo do habitat, como estacao espacial, base lunar ou ambiente extremo.' 
;

COMMENT ON COLUMN T_AUR_HABITAT.ds_localizacao IS 'Localizacao ou contexto do habitat.' 
;

COMMENT ON COLUMN T_AUR_HABITAT.st_habitat IS 'Status operacional do habitat.' 
;

ALTER TABLE T_AUR_HABITAT 
    ADD CONSTRAINT CK_AUR_HAB_ST 
    CHECK (st_habitat IN ('ATIVO', 'INATIVO', 'MANUTENCAO'))
;
ALTER TABLE T_AUR_HABITAT 
    ADD CONSTRAINT PK_AUR_HABITAT PRIMARY KEY ( id_habitat ) ;

CREATE TABLE T_AUR_INTERVENCAO 
    ( 
     id_intervencao     NUMBER (10)  NOT NULL , 
     id_protocolo       NUMBER (10)  NOT NULL , 
     nm_intervencao     VARCHAR2 (120)  NOT NULL , 
     ds_intervencao     VARCHAR2 (500)  NOT NULL , 
     ds_camada_resposta VARCHAR2 (50)  NOT NULL , 
     qt_duracao_min     NUMBER (6) , 
     st_intervencao     VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_INTERVENCAO IS 'Representa intervencoes recomendadas ou aplicadas pelo AURA.'
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.id_intervencao IS 'Identificador unico da intervencao.' 
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.id_protocolo IS 'Chave estrangeira para o protocolo da intervencao.' 
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.nm_intervencao IS 'Nome da intervencao.' 
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.ds_intervencao IS 'Descricao da intervencao.' 
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.ds_camada_resposta IS 'Camada de resposta: estimulo, cognitiva, comunicacao ou recuperacao.' 
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.qt_duracao_min IS 'Duracao estimada da intervencao em minutos.' 
;

COMMENT ON COLUMN T_AUR_INTERVENCAO.st_intervencao IS 'Status cadastral da intervencao.' 
;

ALTER TABLE T_AUR_INTERVENCAO 
    ADD CONSTRAINT CK_AUR_INTERV_CAM 
    CHECK (ds_camada_resposta IN ('ESTIMULO', 'COGNITIVA', 'COMUNICACAO', 'RECUPERACAO'))
;


ALTER TABLE T_AUR_INTERVENCAO 
    ADD CONSTRAINT CK_AUR_INTERV_DUR 
    CHECK (qt_duracao_min IS NULL OR qt_duracao_min >= 0)
;


ALTER TABLE T_AUR_INTERVENCAO 
    ADD CONSTRAINT CK_AUR_INTERV_ST 
    CHECK (st_intervencao IN ('ATIVA', 'INATIVA'))
;
ALTER TABLE T_AUR_INTERVENCAO 
    ADD CONSTRAINT PK_AUR_INTERV PRIMARY KEY ( id_intervencao ) ;

CREATE TABLE T_AUR_LEITURA_BIOMETRICA 
    ( 
     id_leitura_biometrica  NUMBER (10)  NOT NULL , 
     id_missao_tripulante   NUMBER (10)  NOT NULL , 
     id_status_emocional    NUMBER (10)  NOT NULL , 
     dt_leitura             DATE  NOT NULL , 
     vl_frequencia_cardiaca NUMBER (6,2)  NOT NULL , 
     vl_cortisol            NUMBER (6,2)  NOT NULL , 
     vl_qualidade_sono      NUMBER (5,2)  NOT NULL , 
     vl_indice_emocional    NUMBER (5,2) , 
     ob_leitura             VARCHAR2 (500) 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_LEITURA_BIOMETRICA IS 'Registra leituras biometricas coletadas de tripulantes em missao.'
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.id_leitura_biometrica IS 'Identificador unico da leitura biometrica.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.id_missao_tripulante IS 'Chave estrangeira para a participacao do tripulante em uma missao.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.id_status_emocional IS 'Status emocional calculado para a leitura.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.dt_leitura IS 'Data e hora da leitura biometrica.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.vl_frequencia_cardiaca IS 'Frequencia cardiaca medida.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.vl_cortisol IS 'Nivel de cortisol registrado.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.vl_qualidade_sono IS 'Percentual ou indice de qualidade do sono.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.vl_indice_emocional IS 'Indice emocional calculado pelo AURA, armazenado como snapshot quando disponivel.' 
;

COMMENT ON COLUMN T_AUR_LEITURA_BIOMETRICA.ob_leitura IS 'Observacoes complementares da leitura.' 
;

ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT CK_AUR_LB_CORT 
    CHECK (vl_cortisol BETWEEN 0 AND 100)
;


ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT CK_AUR_LB_FC 
    CHECK (vl_frequencia_cardiaca BETWEEN 30 AND 220)
;


ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT CK_AUR_LB_INDICE 
    CHECK (vl_indice_emocional IS NULL OR vl_indice_emocional BETWEEN 0 AND 100)
;


ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT CK_AUR_LB_SONO 
    CHECK (vl_qualidade_sono BETWEEN 0 AND 100)
;
ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT PK_AUR_LEIT_BIO PRIMARY KEY ( id_leitura_biometrica ) ;

CREATE TABLE T_AUR_METRICA_AMBIENTAL 
    ( 
     id_metrica_ambiental NUMBER (10)  NOT NULL , 
     id_missao            NUMBER (10)  NOT NULL , 
     id_setor_habitat     NUMBER (10)  NOT NULL , 
     dt_metrica           DATE  NOT NULL , 
     vl_temperatura       NUMBER (6,2) , 
     vl_oxigenio          NUMBER (6,2) , 
     vl_ruido             NUMBER (6,2) , 
     vl_pressao           NUMBER (8,2) , 
     vl_iluminacao        NUMBER (8,2) , 
     vl_radiacao          NUMBER (8,2) , 
     st_ambiente          VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_METRICA_AMBIENTAL IS 'Registra metricas ambientais de setores do habitat durante uma missao.'
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.id_metrica_ambiental IS 'Identificador unico da metrica ambiental.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.id_missao IS 'Chave estrangeira para a missao em que a metrica foi registrada.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.id_setor_habitat IS 'Chave estrangeira para o setor do habitat monitorado.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.dt_metrica IS 'Data e hora da metrica ambiental.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.vl_temperatura IS 'Temperatura medida no setor.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.vl_oxigenio IS 'Percentual ou indicador de oxigenio.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.vl_ruido IS 'Nivel de ruido do setor.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.vl_pressao IS 'Pressao ambiental do setor.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.vl_iluminacao IS 'Nivel de iluminacao do setor.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.vl_radiacao IS 'Indicador de radiacao do setor.' 
;

COMMENT ON COLUMN T_AUR_METRICA_AMBIENTAL.st_ambiente IS 'Status consolidado do ambiente no momento da medicao.' 
;

ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT CK_AUR_MA_ILUM 
    CHECK (vl_iluminacao IS NULL OR vl_iluminacao >= 0)
;


ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT CK_AUR_MA_OXIG 
    CHECK (vl_oxigenio IS NULL OR vl_oxigenio BETWEEN 0 AND 100)
;


ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT CK_AUR_MA_PRESSAO 
    CHECK (vl_pressao IS NULL OR vl_pressao >= 0)
;


ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT CK_AUR_MA_RAD 
    CHECK (vl_radiacao IS NULL OR vl_radiacao >= 0)
;


ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT CK_AUR_MA_RUIDO 
    CHECK (vl_ruido IS NULL OR vl_ruido >= 0)
;


ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT CK_AUR_MA_ST 
    CHECK (st_ambiente IN ('STABLE', 'ALERT', 'CRITICAL'))
;
ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT PK_AUR_MET_AMB PRIMARY KEY ( id_metrica_ambiental ) ;

CREATE TABLE T_AUR_MISSAO 
    ( 
     id_missao   NUMBER (10)  NOT NULL , 
     id_habitat  NUMBER (10)  NOT NULL , 
     nm_missao   VARCHAR2 (100)  NOT NULL , 
     ds_objetivo VARCHAR2 (300)  NOT NULL , 
     dt_inicio   DATE  NOT NULL , 
     dt_fim      DATE , 
     st_missao   VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_MISSAO IS 'Representa uma missao monitorada pelo AURA.'
;

COMMENT ON COLUMN T_AUR_MISSAO.id_missao IS 'Identificador unico da missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO.id_habitat IS 'Chave estrangeira para o habitat onde a missao ocorre.' 
;

COMMENT ON COLUMN T_AUR_MISSAO.nm_missao IS 'Nome da missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO.ds_objetivo IS 'Objetivo da missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO.dt_inicio IS 'Data de inicio da missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO.dt_fim IS 'Data de encerramento da missao, quando houver.' 
;

COMMENT ON COLUMN T_AUR_MISSAO.st_missao IS 'Status operacional da missao.' 
;

ALTER TABLE T_AUR_MISSAO 
    ADD CONSTRAINT CK_AUR_MISSAO_DT 
    CHECK (dt_fim IS NULL OR dt_fim >= dt_inicio)
;


ALTER TABLE T_AUR_MISSAO 
    ADD CONSTRAINT CK_AUR_MISSAO_ST 
    CHECK (st_missao IN ('PLANEJADA', 'EM_ANDAMENTO', 'CONCLUIDA', 'CANCELADA'))
;
ALTER TABLE T_AUR_MISSAO 
    ADD CONSTRAINT PK_AUR_MISSAO PRIMARY KEY ( id_missao ) ;

CREATE TABLE T_AUR_MISSAO_TRIPULANTE 
    ( 
     id_missao_tripulante NUMBER (10)  NOT NULL , 
     id_missao            NUMBER (10)  NOT NULL , 
     id_tripulante        NUMBER (10)  NOT NULL , 
     ds_funcao_missao     VARCHAR2 (100)  NOT NULL , 
     dt_entrada           DATE  NOT NULL , 
     dt_saida             DATE , 
     st_participacao      VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_MISSAO_TRIPULANTE IS 'Associa tripulantes as missoes em que participam.'
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.id_missao_tripulante IS 'Identificador unico da participacao do tripulante em uma missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.id_missao IS 'Chave estrangeira da missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.id_tripulante IS 'Chave estrangeira do tripulante.' 
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.ds_funcao_missao IS 'Funcao exercida pelo tripulante naquela missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.dt_entrada IS 'Data de entrada do tripulante na missao.' 
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.dt_saida IS 'Data de saida do tripulante da missao, quando houver.' 
;

COMMENT ON COLUMN T_AUR_MISSAO_TRIPULANTE.st_participacao IS 'Status da participacao do tripulante na missao.' 
;

ALTER TABLE T_AUR_MISSAO_TRIPULANTE 
    ADD CONSTRAINT CK_AUR_MT_DT 
    CHECK (dt_saida IS NULL OR dt_saida >= dt_entrada)
;


ALTER TABLE T_AUR_MISSAO_TRIPULANTE 
    ADD CONSTRAINT CK_AUR_MT_ST 
    CHECK (st_participacao IN ('ATIVO', 'INATIVO', 'CONCLUIDO', 'AFASTADO'))
;
ALTER TABLE T_AUR_MISSAO_TRIPULANTE 
    ADD CONSTRAINT PK_AUR_MISS_TRIP PRIMARY KEY ( id_missao_tripulante ) ;

ALTER TABLE T_AUR_MISSAO_TRIPULANTE 
    ADD CONSTRAINT UK_AUR_MT_MIS_TRIP UNIQUE ( id_missao , id_tripulante ) ;

CREATE TABLE T_AUR_PROTOCOLO 
    ( 
     id_protocolo   NUMBER (10)  NOT NULL , 
     nm_protocolo   VARCHAR2 (100)  NOT NULL , 
     ds_protocolo   VARCHAR2 (300)  NOT NULL , 
     nr_nivel_risco NUMBER (2)  NOT NULL , 
     st_protocolo   VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_PROTOCOLO IS 'Representa protocolos e categorias de resposta adaptativa do AURA.'
;

COMMENT ON COLUMN T_AUR_PROTOCOLO.id_protocolo IS 'Identificador unico do protocolo.' 
;

COMMENT ON COLUMN T_AUR_PROTOCOLO.nm_protocolo IS 'Nome do protocolo.' 
;

COMMENT ON COLUMN T_AUR_PROTOCOLO.ds_protocolo IS 'Descricao do protocolo.' 
;

COMMENT ON COLUMN T_AUR_PROTOCOLO.nr_nivel_risco IS 'Nivel de risco associado ao protocolo.' 
;

COMMENT ON COLUMN T_AUR_PROTOCOLO.st_protocolo IS 'Status cadastral do protocolo.' 
;

ALTER TABLE T_AUR_PROTOCOLO 
    ADD CONSTRAINT CK_AUR_PROT_RISCO 
    CHECK (nr_nivel_risco BETWEEN 1 AND 5)
;


ALTER TABLE T_AUR_PROTOCOLO 
    ADD CONSTRAINT CK_AUR_PROT_ST 
    CHECK (st_protocolo IN ('ATIVO', 'INATIVO'))
;
ALTER TABLE T_AUR_PROTOCOLO 
    ADD CONSTRAINT PK_AUR_PROTOCOLO PRIMARY KEY ( id_protocolo ) ;

ALTER TABLE T_AUR_PROTOCOLO 
    ADD CONSTRAINT UK_AUR_PROTOCOLO_NM UNIQUE ( nm_protocolo ) ;

CREATE TABLE T_AUR_RELATORIO_MISSAO 
    ( 
     id_relatorio_missao     NUMBER (10)  NOT NULL , 
     id_missao               NUMBER (10)  NOT NULL , 
     dt_inicio_periodo       DATE  NOT NULL , 
     dt_fim_periodo          DATE  NOT NULL , 
     dt_geracao              DATE  NOT NULL , 
     qt_tripulante_analisado NUMBER (5)  NOT NULL , 
     vl_indice_coletivo      NUMBER (5,2) , 
     st_risco_geral          VARCHAR2 (20)  NOT NULL , 
     qt_alertas              NUMBER (6)  NOT NULL , 
     qt_intervencoes         NUMBER (6)  NOT NULL , 
     tx_diagnostico          VARCHAR2 (4000)  NOT NULL , 
     ob_relatorio            VARCHAR2 (500) 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_RELATORIO_MISSAO IS 'Registra snapshots historicos consolidados de uma missao.'
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.id_relatorio_missao IS 'Identificador unico do relatorio de missao.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.id_missao IS 'Chave estrangeira para a missao analisada.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.dt_inicio_periodo IS 'Inicio do periodo analisado no relatorio.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.dt_fim_periodo IS 'Fim do periodo analisado no relatorio.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.dt_geracao IS 'Data de geracao do relatorio.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.qt_tripulante_analisado IS 'Quantidade de tripulantes considerados no relatorio.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.vl_indice_coletivo IS 'Indice coletivo calculado para a missao, armazenado como snapshot quando disponivel.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.st_risco_geral IS 'Status geral de risco da missao no periodo.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.qt_alertas IS 'Quantidade de alertas no periodo do relatorio.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.qt_intervencoes IS 'Quantidade de intervencoes no periodo do relatorio.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.tx_diagnostico IS 'Diagnostico textual consolidado da missao no periodo.' 
;

COMMENT ON COLUMN T_AUR_RELATORIO_MISSAO.ob_relatorio IS 'Observacoes complementares do relatorio.' 
;

ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT CK_AUR_REL_ALERT_QT 
    CHECK (qt_alertas >= 0)
;


ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT CK_AUR_REL_DT 
    CHECK (dt_fim_periodo >= dt_inicio_periodo AND dt_geracao >= dt_inicio_periodo)
;


ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT CK_AUR_REL_IND 
    CHECK (vl_indice_coletivo IS NULL OR vl_indice_coletivo BETWEEN 0 AND 100)
;


ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT CK_AUR_REL_INTER_QT 
    CHECK (qt_intervencoes >= 0)
;


ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT CK_AUR_REL_RISCO 
    CHECK (st_risco_geral IN ('STABLE', 'ALERT', 'CRITICAL'))
;


ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT CK_AUR_REL_TRIP_QT 
    CHECK (qt_tripulante_analisado >= 0)
;
ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT PK_AUR_REL_MISSAO PRIMARY KEY ( id_relatorio_missao ) ;

CREATE TABLE T_AUR_SETOR_HABITAT 
    ( 
     id_setor_habitat NUMBER (10)  NOT NULL , 
     id_habitat       NUMBER (10)  NOT NULL , 
     nm_setor         VARCHAR2 (100)  NOT NULL , 
     ds_funcao_setor  VARCHAR2 (200)  NOT NULL , 
     st_setor         VARCHAR2 (20)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_SETOR_HABITAT IS 'Representa setores, modulos ou areas internas de um habitat.'
;

COMMENT ON COLUMN T_AUR_SETOR_HABITAT.id_setor_habitat IS 'Identificador unico do setor do habitat.' 
;

COMMENT ON COLUMN T_AUR_SETOR_HABITAT.id_habitat IS 'Chave estrangeira para o habitat ao qual o setor pertence.' 
;

COMMENT ON COLUMN T_AUR_SETOR_HABITAT.nm_setor IS 'Nome do setor do habitat.' 
;

COMMENT ON COLUMN T_AUR_SETOR_HABITAT.ds_funcao_setor IS 'Funcao operacional do setor.' 
;

COMMENT ON COLUMN T_AUR_SETOR_HABITAT.st_setor IS 'Status operacional do setor.' 
;

ALTER TABLE T_AUR_SETOR_HABITAT 
    ADD CONSTRAINT CK_AUR_SETOR_ST 
    CHECK (st_setor IN ('ATIVO', 'INATIVO', 'RESTRITO', 'MANUTENCAO'))
;
ALTER TABLE T_AUR_SETOR_HABITAT 
    ADD CONSTRAINT PK_AUR_SETOR_HAB PRIMARY KEY ( id_setor_habitat ) ;

CREATE TABLE T_AUR_STATUS_EMOCIONAL 
    ( 
     id_status_emocional NUMBER (10)  NOT NULL , 
     nm_status           VARCHAR2 (30)  NOT NULL , 
     ds_status           VARCHAR2 (200)  NOT NULL , 
     nr_nivel_risco      NUMBER (2)  NOT NULL , 
     st_ativo            CHAR (1)  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_STATUS_EMOCIONAL IS 'Padroniza os status emocionais calculados pelo AURA.'
;

COMMENT ON COLUMN T_AUR_STATUS_EMOCIONAL.id_status_emocional IS 'Identificador unico do status emocional.' 
;

COMMENT ON COLUMN T_AUR_STATUS_EMOCIONAL.nm_status IS 'Nome do status emocional: STABLE, ALERT ou CRITICAL.' 
;

COMMENT ON COLUMN T_AUR_STATUS_EMOCIONAL.ds_status IS 'Descricao do status emocional.' 
;

COMMENT ON COLUMN T_AUR_STATUS_EMOCIONAL.nr_nivel_risco IS 'Nivel numerico de risco associado ao status.' 
;

COMMENT ON COLUMN T_AUR_STATUS_EMOCIONAL.st_ativo IS 'Indica se o status esta ativo para uso no sistema.' 
;

ALTER TABLE T_AUR_STATUS_EMOCIONAL 
    ADD CONSTRAINT CK_AUR_STATUS_ATV 
    CHECK (st_ativo IN ('S', 'N'))
;


ALTER TABLE T_AUR_STATUS_EMOCIONAL 
    ADD CONSTRAINT CK_AUR_STATUS_NM 
    CHECK (nm_status IN ('STABLE', 'ALERT', 'CRITICAL'))
;


ALTER TABLE T_AUR_STATUS_EMOCIONAL 
    ADD CONSTRAINT CK_AUR_STATUS_RISCO 
    CHECK (nr_nivel_risco BETWEEN 1 AND 3)
;
ALTER TABLE T_AUR_STATUS_EMOCIONAL 
    ADD CONSTRAINT PK_AUR_STATUS PRIMARY KEY ( id_status_emocional ) ;

ALTER TABLE T_AUR_STATUS_EMOCIONAL 
    ADD CONSTRAINT UK_AUR_STATUS_NM UNIQUE ( nm_status ) ;

CREATE TABLE T_AUR_TRIPULANTE 
    ( 
     id_tripulante       NUMBER (10)  NOT NULL , 
     cd_tripulante       VARCHAR2 (30)  NOT NULL , 
     nm_tripulante       VARCHAR2 (120)  NOT NULL , 
     ds_funcao_principal VARCHAR2 (100)  NOT NULL , 
     ds_especialidade    VARCHAR2 (150) , 
     st_tripulante       VARCHAR2 (20)  NOT NULL , 
     dt_cadastro         DATE  NOT NULL 
    ) 
    LOGGING 
;

COMMENT ON TABLE T_AUR_TRIPULANTE IS 'Representa tripulantes monitorados pelo AURA.'
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.id_tripulante IS 'Identificador interno do tripulante.' 
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.cd_tripulante IS 'Codigo operacional unico do tripulante, usado na interface e na missao.' 
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.nm_tripulante IS 'Nome do tripulante.' 
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.ds_funcao_principal IS 'Funcao principal do tripulante.' 
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.ds_especialidade IS 'Especialidade tecnica do tripulante.' 
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.st_tripulante IS 'Status cadastral do tripulante.' 
;

COMMENT ON COLUMN T_AUR_TRIPULANTE.dt_cadastro IS 'Data de cadastro do tripulante no sistema.' 
;

ALTER TABLE T_AUR_TRIPULANTE 
    ADD CONSTRAINT CK_AUR_TRIP_ST 
    CHECK (st_tripulante IN ('ATIVO', 'INATIVO', 'AFASTADO'))
;
ALTER TABLE T_AUR_TRIPULANTE 
    ADD CONSTRAINT PK_AUR_TRIPULANTE PRIMARY KEY ( id_tripulante ) ;

ALTER TABLE T_AUR_TRIPULANTE 
    ADD CONSTRAINT UK_AUR_TRIP_CD UNIQUE ( cd_tripulante ) ;

ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT FK_AUR_AI_ALERTA FOREIGN KEY 
    ( 
     id_alerta
    ) 
    REFERENCES T_AUR_ALERTA 
    ( 
     id_alerta
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT FK_AUR_AI_INTERV FOREIGN KEY 
    ( 
     id_intervencao
    ) 
    REFERENCES T_AUR_INTERVENCAO 
    ( 
     id_intervencao
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_ALERTA_INTERVENCAO 
    ADD CONSTRAINT FK_AUR_AI_SETOR FOREIGN KEY 
    ( 
     id_setor_habitat
    ) 
    REFERENCES T_AUR_SETOR_HABITAT 
    ( 
     id_setor_habitat
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT FK_AUR_ALERTA_LEIT FOREIGN KEY 
    ( 
     id_leitura_biometrica
    ) 
    REFERENCES T_AUR_LEITURA_BIOMETRICA 
    ( 
     id_leitura_biometrica
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT FK_AUR_ALERTA_MET FOREIGN KEY 
    ( 
     id_metrica_ambiental
    ) 
    REFERENCES T_AUR_METRICA_AMBIENTAL 
    ( 
     id_metrica_ambiental
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_ALERTA 
    ADD CONSTRAINT FK_AUR_ALERTA_MISSAO FOREIGN KEY 
    ( 
     id_missao
    ) 
    REFERENCES T_AUR_MISSAO 
    ( 
     id_missao
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_INTERVENCAO 
    ADD CONSTRAINT FK_AUR_INTERV_PROT FOREIGN KEY 
    ( 
     id_protocolo
    ) 
    REFERENCES T_AUR_PROTOCOLO 
    ( 
     id_protocolo
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT FK_AUR_LB_MT FOREIGN KEY 
    ( 
     id_missao_tripulante
    ) 
    REFERENCES T_AUR_MISSAO_TRIPULANTE 
    ( 
     id_missao_tripulante
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_LEITURA_BIOMETRICA 
    ADD CONSTRAINT FK_AUR_LB_STATUS FOREIGN KEY 
    ( 
     id_status_emocional
    ) 
    REFERENCES T_AUR_STATUS_EMOCIONAL 
    ( 
     id_status_emocional
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT FK_AUR_MA_MISSAO FOREIGN KEY 
    ( 
     id_missao
    ) 
    REFERENCES T_AUR_MISSAO 
    ( 
     id_missao
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_METRICA_AMBIENTAL 
    ADD CONSTRAINT FK_AUR_MA_SETOR FOREIGN KEY 
    ( 
     id_setor_habitat
    ) 
    REFERENCES T_AUR_SETOR_HABITAT 
    ( 
     id_setor_habitat
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_MISSAO 
    ADD CONSTRAINT FK_AUR_MISSAO_HAB FOREIGN KEY 
    ( 
     id_habitat
    ) 
    REFERENCES T_AUR_HABITAT 
    ( 
     id_habitat
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_MISSAO_TRIPULANTE 
    ADD CONSTRAINT FK_AUR_MT_MISSAO FOREIGN KEY 
    ( 
     id_missao
    ) 
    REFERENCES T_AUR_MISSAO 
    ( 
     id_missao
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_MISSAO_TRIPULANTE 
    ADD CONSTRAINT FK_AUR_MT_TRIP FOREIGN KEY 
    ( 
     id_tripulante
    ) 
    REFERENCES T_AUR_TRIPULANTE 
    ( 
     id_tripulante
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_RELATORIO_MISSAO 
    ADD CONSTRAINT FK_AUR_REL_MISSAO FOREIGN KEY 
    ( 
     id_missao
    ) 
    REFERENCES T_AUR_MISSAO 
    ( 
     id_missao
    ) 
    NOT DEFERRABLE 
;

ALTER TABLE T_AUR_SETOR_HABITAT 
    ADD CONSTRAINT FK_AUR_SETOR_HAB FOREIGN KEY 
    ( 
     id_habitat
    ) 
    REFERENCES T_AUR_HABITAT 
    ( 
     id_habitat
    ) 
    NOT DEFERRABLE 
;



-- Relatório do Resumo do Oracle SQL Developer Data Modeler: 
-- 
-- CREATE TABLE                            13
-- CREATE INDEX                             0
-- ALTER TABLE                             72
-- CREATE VIEW                              0
-- ALTER VIEW                               0
-- CREATE PACKAGE                           0
-- CREATE PACKAGE BODY                      0
-- CREATE PROCEDURE                         0
-- CREATE FUNCTION                          0
-- CREATE TRIGGER                           0
-- ALTER TRIGGER                            0
-- CREATE COLLECTION TYPE                   0
-- CREATE STRUCTURED TYPE                   0
-- CREATE STRUCTURED TYPE BODY              0
-- CREATE CLUSTER                           0
-- CREATE CONTEXT                           0
-- CREATE DATABASE                          0
-- CREATE DIMENSION                         0
-- CREATE DIRECTORY                         0
-- CREATE DISK GROUP                        0
-- CREATE ROLE                              0
-- CREATE ROLLBACK SEGMENT                  0
-- CREATE SEQUENCE                          0
-- CREATE MATERIALIZED VIEW                 0
-- CREATE MATERIALIZED VIEW LOG             0
-- CREATE SYNONYM                           0
-- CREATE TABLESPACE                        0
-- CREATE USER                              0
-- 
-- DROP TABLESPACE                          0
-- DROP DATABASE                            0
-- 
-- REDACTION POLICY                         0
-- 
-- ORDS DROP SCHEMA                         0
-- ORDS ENABLE SCHEMA                       0
-- ORDS ENABLE OBJECT                       0
-- 
-- ERRORS                                   0
-- WARNINGS                                 0
