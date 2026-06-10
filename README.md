# AURA | Monitoramento Emocional Espacial

<p align="center">
  <img src="FrontEnd/assets/media/logos/aura-readme-banner.svg" alt="AURA - Sentir o invisível antes que vire crise" width="100%">
</p>

<p align="center">
  <a href="#visao-geral">Visão geral</a> |
  <a href="#entregas">Entregas</a> |
  <a href="#frontend">Front-end</a> |
  <a href="#python">Python</a> |
  <a href="#java">Java</a> |
  <a href="#database">Database</a> |
  <a href="#chatbot">IA & Chatbot</a> |
  <a href="#business">Business Model</a> |
  <a href="#documentacao">Documentação</a> |
  <a href="#como-rodar">Como rodar</a> |
  <a href="#time">Autores</a>
</p>

<p align="center">
  <img alt="Global Solution" src="https://img.shields.io/badge/Global%20Solution-2026%2F1-4DE6FF?style=for-the-badge&labelColor=101426">
  <img alt="FIAP" src="https://img.shields.io/badge/FIAP-AURA-FF5C7C?style=for-the-badge&labelColor=101426">
  <img alt="Status" src="https://img.shields.io/badge/status-prototipo%20funcional-2EE59D?style=for-the-badge&labelColor=101426">
</p>

---

## <a id="visao-geral"></a>Visão Geral

**AURA** é um sistema de monitoramento emocional e operacional para tripulações em ambientes espaciais extremos. A proposta é transformar sinais biométricos, comportamentais e ambientais em uma camada preventiva de cuidado, ajudando a detectar tensão, fadiga, isolamento e risco emocional antes que esses fatores comprometam a segurança da missão.

O projeto trata saúde mental como infraestrutura crítica: tão importante quanto oxigênio, energia, comunicação e navegação em uma estação lunar.

### Conceito Central

> **Sentir o invisível antes que vire crise.**

### Problema Atacado

Missões espaciais de longa duração expõem equipes a isolamento, confinamento, privação de sono, estresse operacional e queda de desempenho cognitivo. O AURA organiza esses sinais em indicadores claros para apoiar decisão, intervenção ambiental e acompanhamento da tripulação.

### Público-Alvo

- agências, empresas e organizações aeroespaciais;
- equipes de missão e centros de controle;
- astronautas e tripulações em ambientes isolados, confinados e extremos;
- aplicações futuras em bases polares, submarinos, hospitais, operações remotas e ambientes críticos.

---

## <a id="entregas"></a>Entregas Por Disciplina

O AURA é um projeto integrado que atende às **seis disciplinas** do 1º semestre de Análise e Desenvolvimento de Sistemas da FIAP. Todas as matérias compartilham o mesmo problema, público e proposta de valor descritos em `docs/specs/SPEC.md`, garantindo coerência entre código, modelagem e documentação.

| Disciplina | Estado no Repositório | Arquivos/Pastas |
|---|---|---|
| **Front-End Design Engineering** | Protótipo web navegável e responsivo, com 9 páginas, dashboard interativo e dados JSON locais. | `FrontEnd/` |
| **Computational Thinking Using Python** | CLI modular com menu, API pública, persistência JSON, relatórios, alertas, 69 testes automatizados e fluxogramas. | `Python/` |
| **Domain Driven Design Using Java** | Diagramas Draw.io de classes e regras de negócio e estrutura de projeto IntelliJ. Código Java em desenvolvimento. | `docs/diagrams/`, `java/` |
| **Building Relational Database** | Modelagem Oracle completa: 13 tabelas, 2 entidades associativas (N:N), script DDL, MER lógico/relacional e documentação em PDF. | `banco-de-dados/` |
| **Artificial Intelligence & Chatbot** | AURA Sentinel funcional com Watson Assistant, Telegram e Node-RED, incluindo 23 intenções, 16 entidades, contexto conversacional, STT e TTS. | `ia_&_chatbot/` |
| **Software Engineering & Business Model** | Visão de produto, público-alvo, diferenciais, histórias de usuário e requisitos documentados. | `docs/pdfs/documentacao-sebm.pdf` |

> Os itens ainda em desenvolvimento têm seus requisitos, convenções e regras de negócio formalizados em `docs/specs/`, servindo de base para a implementação seguindo o modelo de Spec-Driven Development do projeto.

Repositório: https://github.com/SolConTech/gs-aura

---

## <a id="frontend"></a>Front-End

Vídeo de apresentação: [Aura - Gestão e Monitoramento | Global Solution FIAP - Space Connect | Video Pitch - Frontend
](https://youtu.be/vQAWAAlwFfM)

O front-end é um site estático em **HTML, CSS e JavaScript puro**, sem frameworks, com foco em apresentação da solução e simulação visual de um centro operacional AURA.

### Páginas

| Página | Função |
|---|---|
| `index.html` | Início, conceito do AURA, quatro camadas de resposta e ciência por trás da proposta. |
| `dashboard.html` | Painel operacional com KPIs, alertas, tripulação, gráficos, simulador e ambiente lunar. |
| `missao.html` | Missão AURA, parâmetros operacionais e funcionamento geral. |
| `relatorios.html` | Consolidação de camadas analisadas e inteligência preventiva. |
| `sobre.html` | Desafio, importância, funcionamento, biometria e ODS. |
| `integrantes.html` | Equipe, RM, fotos e links sociais. |
| `faq.html` | Perguntas frequentes sobre ICE, privacidade, actigrafia e papel clínico. |
| `contato.html` | Formulário validado com JavaScript. |
| `tripulante.html` | Perfil biométrico individual. |

### Dados Simulados

Os dados do dashboard ficam em `FrontEnd/assets/data/`:

| Arquivo | Conteúdo |
|---|---|
| `crew.json` | 6 tripulantes fictícios, papéis, humor, status e vitais. |
| `alerts.json` | Alertas de tensão emocional, fadiga circadiana e isolamento social. |
| `simulator-events.json` | Cenários de sobrecarga ambiental, desalinhamento circadiano e conflito operacional. |
| `suggestions.json` | Sugestões de pausa, ajuste de luz e protocolo de conexão. |
| `timeseries.json` | Séries para gráficos de índice coletivo, frequência cardíaca e estresse. |

### Recursos Implementados

- menu responsivo;
- validação do formulário de contato;
- meteoros e feedback visual com JavaScript;
- dashboard com relógio, estado ao vivo e contador operacional;
- gráficos SVG desenhados no client;
- cards de tripulação com vitais, histórico e interação;
- simulador de eventos com intensidade ajustável;
- modal "Simulação AURA" acionada pelo botão existente "Iniciar simulação", com 4 etapas, feed visual em vídeo, progresso, linha do tempo e encerramento com logo/slogan;
- relatórios interativos com filtros de 24h, 7 dias e 30 dias, cards dinâmicos, gráfico CSS/JS e exportação simulada;
- ciclo interativo "Monitorar, Interpretar, Adaptar, Recuperar" na página Missão;
- seções "Base científica da solução" e "Tecnologias aplicadas no protótipo" na página Sobre;
- botão flutuante de voltar ao topo em todas as páginas;
- playlist de vídeos do ambiente lunar;
- assets próprios em `assets/media/` com logos, avatares, fotos do time e vídeos.

### Arquitetura e Qualidade de Código

- **HTML semântico**: uso de `header`, `nav`, `main`, `section`, `article` e `footer`, com hierarquia de títulos `h1`–`h3` consistente em todas as páginas.
- **CSS sem inline**: estilos 100% externos em `css/`, separados por página, seguindo metodologia **BEM** e abordagem **mobile-first** com `@media queries`.
- **JavaScript sem inline**: scripts externos em `js/`, carregados no `<head>` com `defer`; sem manipuladores `onclick`/`onsubmit` no HTML.
- **Sem frameworks ou bibliotecas externas**: apenas HTML, CSS e JavaScript puro — sem Bootstrap, jQuery, React ou `node_modules`.
- **Acessibilidade**: `lang="pt-BR"`, `alt` nas imagens, `aria-label`/`aria-expanded` no menu, foco visível e feedbacks com `aria-live` nos formulários.
- **Dados resilientes**: o Dashboard usa `mock-data.js` como fonte primária e os JSONs de `assets/data/` como apoio via HTTP, funcionando mesmo ao abrir o HTML direto (`file://`).
- **Interação**: menu hambúrguer responsivo, modal "Simulação AURA" com fechamento por botão, *backdrop* e tecla `Escape`, acordeão de FAQ (`<details>`), validação de formulário e botão flutuante de voltar ao topo.

### Imagens, Ícones e Mídias

| Recurso | Caminho | Uso |
|---|---|---|
| Logo principal | `FrontEnd/assets/media/logos/logo-aura.png` | Identidade visual no cabeçalho das páginas. |
| Ícone AURA | `FrontEnd/assets/media/logos/aura-icon.svg` | Ícone vetorial do projeto. |
| Logo SolCon | `FrontEnd/assets/media/logos/logo-solcon.png` | Identidade da equipe SolCon. |
| Banner do README | `FrontEnd/assets/media/logos/aura-readme-banner.svg` | Imagem de apresentação no GitHub. |
| Fotos do time | `FrontEnd/assets/media/team/` | Cards da página de integrantes. |
| Avatares simulados | `FrontEnd/assets/media/avatars/` | Cards da tripulação no dashboard. |
| Vídeos do ambiente lunar | `FrontEnd/assets/media/videos/` | Playlist visual do painel operacional. |
| Vídeos da simulação | `FrontEnd/assets/media/videos/simulacao1.mp4` a `simulacao4.mp4` | Feed visual da modal: nominal, alerta, resposta/recuperação e encerramento. |

---

## <a id="python"></a>Python

A pasta `Python/` contém a versão CLI do AURA para a disciplina de Computational Thinking Using Python. O projeto está modularizado para separar entrada/saída, lógica de negócio, dados, persistência e integração externa.

### Módulos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Ponto de entrada, boot do sistema e loop do menu. |
| `interface.py` | Menus, prints, leitura de input e mensagens ao operador. |
| `logica.py` | Regras de negócio, status, índice, relatórios, busca, alertas e tripulação. |
| `dados.py` | Seed local, estado em memória e constantes. |
| `persistencia.py` | Leitura/gravação de `aura_dados.json`. |
| `api.py` | Consulta à API pública Open Notify. |
| `test_logica.py` | Testes automatizados das regras de negócio com `unittest`. |
| `test_persistencia.py` | Testes automatizados de leitura/gravação do estado JSON. |
| `test_api.py` | Testes automatizados da integração com a API externa. |
| `fluxograma-python.drawio` | Fluxograma detalhado da CLI Python. |

### Funcionalidades da CLI

- descrição textual do AURA no menu;
- cadastro de leituras biométricas;
- listagem de status da tripulação ativa;
- análise individual de risco;
- relatório consolidado da missão;
- busca por status (`stable`, `alert`, `critical`);
- histórico de alertas;
- gerenciamento de tripulação com remoção lógica.

### Regras e Dados

- `calcular_status()` classifica risco por limiares clínicos.
- `calcular_indice()` gera o Índice Emocional AURA, um score contínuo de bem-estar de 0 a 100.
- Os dois indicadores são complementares: status mostra risco categórico; índice mostra tendência numérica.
- A interface valida apenas se entradas biométricas são números inteiros.
- As faixas clínicas ficam em `logica.cadastrar_leitura()`:
  - frequência cardíaca: 30 a 220 bpm;
  - cortisol: 0 a 100;
  - qualidade do sono: 0 a 100.
- A remoção de tripulantes é lógica (`ativo = false`): o tripulante sai das operações atuais, mas leituras e alertas permanecem preservados para auditoria.
- `aura_dados.json` é arquivo de runtime da persistência e está no `.gitignore`; ele pode ser recriado na primeira execução.

### API Externa

A CLI consulta a API pública [Open Notify](http://api.open-notify.org/astros.json), que retorna astronautas atualmente no espaço. A API fornece nome e nave/estação; função e biometria são simuladas pelo AURA.

Fluxo de boot:

1. tenta buscar a tripulação na API;
2. carrega o estado local salvo;
3. se a API responder, mescla por nome e preserva histórico local;
4. se a API falhar, usa cache JSON ou seed local;
5. inicializa alertas a partir do histórico.

---

## <a id="java"></a>Java — Domain Driven Design

A disciplina de **Domain Driven Design Using Java** modela o domínio da missão AURA com Programação Orientada a Objetos. A pasta `java/` contém a estrutura do projeto (IntelliJ IDEA) e os diagramas de apoio ficam em `docs/diagrams/`.

| Recurso | Caminho | Conteúdo |
|---|---|---|
| Diagrama de classes | `docs/diagrams/classes-java.drawio` | Modelagem com as classes do domínio (tripulante, estação, sensores, eventos, alertas). |
| Diagrama de regras | `docs/diagrams/regras-java.drawio` | Regras de negócio e relações de apoio para a implementação Java. |
| Projeto Java | `java/` | Estrutura do projeto IntelliJ para o backend orientado a objetos. |

**Convenções aplicadas** (ver `docs/specs/CONSTITUTION.md`):

- POO completa: encapsulamento, construtores, getters/setters, sobrecarga e sobrescrita;
- classes em `PascalCase`, métodos em `camelCase`;
- `try-catch` com validação de atributos e valores padrão;
- uso de `LocalDateTime`/`LocalDate` (sem classes depreciadas);
- estruturas de repetição/escolha, `Math`, `String.format`, `JFrame` e `JOptionPane`;
- proibido lógica de negócio dentro da `main`, seguindo DDD.

---

## <a id="database"></a>Database — Modelagem Relacional Oracle

A disciplina de **Building Relational Database** entrega a modelagem Oracle do núcleo operacional do AURA. O modelo persiste habitats, missões, tripulantes, leituras biométricas, condições ambientais, alertas, protocolos, intervenções e relatórios históricos.

### Resumo Técnico

| Item | Quantidade/definição |
|---|---|
| SGBD alvo | Oracle Database 21c |
| Tabelas | 13 |
| Chaves primárias | 13 |
| Chaves estrangeiras | 16 |
| Restrições `CHECK` | 38 |
| Restrições `UNIQUE` | 5 |
| Entidades associativas | 2 |
| Script principal | `banco-de-dados/modelagem_aura_.ddl` |

Todas as tabelas usam o prefixo `T_AUR_`. Os atributos seguem mnemônicos como `id_`, `cd_`, `nm_`, `ds_`, `dt_`, `vl_`, `qt_`, `nr_`, `st_`, `tx_` e `ob_`.

### Entidades

| Grupo | Tabelas | Responsabilidade |
|---|---|---|
| Estrutura da operação | `T_AUR_HABITAT`, `T_AUR_SETOR_HABITAT`, `T_AUR_MISSAO` | Representam o ambiente monitorado, seus setores e as missões realizadas. |
| Tripulação | `T_AUR_TRIPULANTE`, `T_AUR_MISSAO_TRIPULANTE` | Cadastram tripulantes e resolvem a relação N:N entre tripulantes e missões. |
| Monitoramento | `T_AUR_STATUS_EMOCIONAL`, `T_AUR_LEITURA_BIOMETRICA`, `T_AUR_METRICA_AMBIENTAL` | Registram status emocionais, biometria e condições ambientais por data e contexto operacional. |
| Resposta adaptativa | `T_AUR_ALERTA`, `T_AUR_PROTOCOLO`, `T_AUR_INTERVENCAO`, `T_AUR_ALERTA_INTERVENCAO` | Organizam riscos, protocolos e a relação N:N entre alertas e intervenções. |
| Consolidação | `T_AUR_RELATORIO_MISSAO` | Armazena snapshots históricos do estado geral da missão por período. |

### Fluxo dos Dados

1. Um habitat contém setores e recebe missões.
2. Tripulantes são vinculados às missões por `T_AUR_MISSAO_TRIPULANTE`.
3. Cada participação pode produzir várias leituras biométricas, classificadas como `STABLE`, `ALERT` ou `CRITICAL`.
4. Métricas ambientais são registradas por missão e setor.
5. Alertas podem ter origem biométrica, ambiental, operacional ou coletiva.
6. Protocolos agrupam intervenções nas camadas `ESTIMULO`, `COGNITIVA`, `COMUNICACAO` e `RECUPERACAO`.
7. `T_AUR_ALERTA_INTERVENCAO` registra recomendações, aplicações e resultados.
8. Relatórios consolidam indicadores, alertas, intervenções e diagnóstico da missão.

### Integridade e Regras Implementadas

- códigos de tripulante, nomes de protocolo e nomes de status emocional são únicos;
- o mesmo tripulante não pode ser associado duas vezes à mesma missão;
- datas de término ou aplicação não podem anteceder as respectivas datas de início ou recomendação;
- frequência cardíaca aceita valores de 30 a 220, enquanto cortisol, sono e índices ficam entre 0 e 100;
- prioridade de alerta e nível de protocolo ficam entre 1 e 5;
- um alerta biométrico exige uma leitura biométrica, um alerta ambiental exige uma métrica ambiental e alertas operacionais ou coletivos não aceitam essas referências;
- estados e categorias são limitados por `CHECK`, evitando valores fora dos domínios definidos.

### Artefatos do Banco

| Arquivo | Conteúdo |
|---|---|
| `modelagem_aura_.ddl` | DDL Oracle 21c com tabelas, comentários e restrições de integridade. |
| `Logical_AURA.png` / `Logical_AURA_gs.pdf` | Modelo lógico e cardinalidades. |
| `Relational_final.png` / `Relational_AURA_gs.pdf` | Modelo relacional com colunas, tipos, PKs, FKs e UKs. |
| `documentacao_banco_de_dados_gs.pdf` | Requisitos, regras de negócio, entidades, relacionamentos e decisões de modelagem. |
| `AURA_modelagem_final.dmd` | Descritor do projeto do Oracle Data Modeler. |

### Escopo Atual

O DDL cria somente a estrutura: não há dados de exemplo, `INSERT`, sequences, triggers, views ou rotinas PL/SQL. Os identificadores `NUMBER(10)` devem ser informados pela aplicação ou manualmente. O arquivo `.dmd` referencia o diretório de trabalho original do Data Modeler; para consulta portátil no repositório, use os PDFs, imagens e o DDL.

---

## <a id="chatbot"></a>IA & Chatbot

O **AURA Sentinel** é o assistente conversacional da estação AURA. A implementação combina o **IBM Watson Assistant** como núcleo de interpretação com um fluxo do **Node-RED** responsável pela comunicação com Telegram, Speech to Text e Text to Speech.

Todos os dados retornados são simulados para fins acadêmicos. O chatbot não realiza diagnóstico médico, não substitui profissionais de saúde e não controla sistemas reais do habitat.

### Capacidades do Assistente

- consultar o estado coletivo da tripulação e o status de um tripulante;
- apresentar métricas biométricas e ambientais simuladas;
- consultar e explicar alertas ativos;
- recomendar intervenções e protocolos por nível de risco;
- informar setores do habitat, camadas de resposta e integrações técnicas;
- gerar relatórios simulados da missão;
- explicar o AURA, o problema abordado, as ODS e as limitações do protótipo;
- manter o tripulante em contexto para perguntas de acompanhamento;
- tratar saudações, despedidas, agradecimentos, confirmações, fallback e pedidos de ajuda crítica.

### Watson Assistant

O export `ia_&_chatbot/AURA-Sentinel-watson_assistant.json` contém:

| Item | Implementação |
|---|---:|
| Idioma | Português do Brasil (`pt-br`) |
| Intenções | 23 |
| Exemplos de treinamento | 443 |
| Entidades | 16 |
| Nós de diálogo | 181 |

As entidades modelam tripulantes, missões, períodos, métricas biométricas e ambientais, níveis de risco, alertas, protocolos, intervenções, setores, relatórios e camadas de resposta. O diálogo usa contexto para trocar o foco entre tripulantes e responder perguntas subsequentes, como consultas sobre sono, fadiga ou cortisol.

### Integração Node-RED e Telegram

O arquivo `ia_&_chatbot/node-red-inteligencia_artificial_&_chatbot.json` exporta o fluxo completo de integração:

```text
Texto no Telegram -> Node-RED -> Watson Assistant -> resposta em texto
Áudio no Telegram -> Speech to Text -> Watson Assistant -> Text to Speech -> resposta em texto e áudio
```

O fluxo diferencia mensagens de texto e voz, usa polling do Telegram, transcreve áudio em `pt-BR`, prepara a entrada do Watson, formata a resposta para o chat e sintetiza áudio com a voz `pt-BR_IsabelaV3Voice`.

### Artefatos

| Arquivo | Conteúdo |
|---|---|
| `ia_&_chatbot/README.md` | Documentação detalhada, roteiro de demonstração e checklist. |
| `ia_&_chatbot/AURA-Sentinel-watson_assistant.json` | Export da skill de diálogo do Watson Assistant. |
| `ia_&_chatbot/node-red-inteligencia_artificial_&_chatbot.json` | Fluxo importável do Node-RED. |
| `ia_&_chatbot/AURA_Sentinel_Credenciais_Acesso.txt` | Credenciais locais dos serviços; conteúdo sensível que não deve ser compartilhado. |

> **Segurança:** tokens e chaves reais devem permanecer fora de commits e apresentações. Caso alguma credencial tenha sido publicada ou compartilhada, ela deve ser revogada e recriada antes de utilizar o bot.

---

## <a id="business"></a>Software Engineering & Business Model

A disciplina de **Software Engineering & Business Model** consolida a visão de produto do AURA como um **SaaS de gestão humana para ambientes extremos**.

**Entregáveis previstos** (ver `docs/specs/REQUIREMENTS.md` e `docs/specs/SPEC.md`):

- conceito da solução: problema/oportunidade, descrição e proposta de valor;
- público-alvo: agências, empresas e organizações aeroespaciais e suas tripulações;
- diferenciais e tipo de inovação adotado;
- **Business Model Canvas (BMC)**;
- protótipo navegável (atendido pelo front-end, com 5+ telas e fluxo coerente);
- backlog com histórias de usuário (Trello);
- requisitos funcionais e não funcionais.

**Histórias de usuário** (de `docs/specs/SPEC.md`):

- *"Como empresa de viagem planetária, quero monitorar e apoiar meus astronautas contra o estresse para que cumpram a missão com mais eficiência."*
- *"Como astronauta, quero monitorar meu estado físico e psicológico para que as condições do espaço não afetem meu trabalho e minha saúde."*

---

## <a id="documentacao"></a>Documentação

A documentação de apoio fica em `docs/specs/`:

| Arquivo | Função |
|---|---|
| `SPEC.md` | Ideia central, problema, público, funcionalidades e divisão por matéria. |
| `PLAN.md` | Arquitetura planejada, princípios do projeto e fluxo de desenvolvimento. |
| `REQUIREMENTS.md` | Checklist de requisitos por disciplina. |
| `CONSTITUTION.md` | Regras e convenções por disciplina. |

Os diagramas Draw.io ficam em `docs/diagrams/`:

| Arquivo | Função |
|---|---|
| `classes-java.drawio` | Diagrama de classes do domínio Java. |
| `regras-java.drawio` | Diagrama/regras de apoio para Java. |

Os documentos específicos do banco ficam em `banco-de-dados/`, incluindo a documentação completa em PDF, os modelos lógico e relacional e o script DDL executável.

Esses arquivos funcionam como guia de execução e revisão num modelo de **Spec-Driven Development**. Os requisitos do chatbot também possuem implementação exportada em `ia_&_chatbot/`; os demais itens em desenvolvimento continuam apoiados pelas especificações e regras de negócio.

---

## Arquitetura

```text
gs-aura/
├── FrontEnd/
│   ├── index.html
│   ├── dashboard.html
│   ├── missao.html
│   ├── relatorios.html
│   ├── sobre.html
│   ├── integrantes.html
│   ├── faq.html
│   ├── contato.html
│   ├── tripulante.html
│   ├── css/
│   │   ├── base.css
│   │   └── pages/
│   ├── js/
│   │   ├── main.js
│   │   ├── api/
│   │   ├── dashboard/
│   │   └── forms/
│   └── assets/
│       ├── data/
│       └── media/
├── Python/
│   ├── main.py
│   ├── interface.py
│   ├── logica.py
│   ├── dados.py
│   ├── persistencia.py
│   ├── api.py
│   ├── test_logica.py
│   ├── test_persistencia.py
│   ├── test_api.py
│   └── fluxograma-python.drawio
├── java/                      # estrutura do projeto Java (DDD)
├── banco-de-dados/
│   ├── modelagem_aura_.ddl
│   ├── AURA_modelagem_final.dmd
│   ├── Logical_AURA.png
│   ├── Logical_AURA_gs.pdf
│   ├── Relational_final.png
│   ├── Relational_AURA_gs.pdf
│   └── documentacao_banco_de_dados_gs.pdf
├── ia_&_chatbot/
│   ├── README.md
│   ├── AURA-Sentinel-watson_assistant.json
│   ├── node-red-inteligencia_artificial_&_chatbot.json
│   └── AURA_Sentinel_Credenciais_Acesso.txt
├── docs/
│   ├── specs/
│   │   ├── SPEC.md
│   │   ├── PLAN.md
│   │   ├── REQUIREMENTS.md
│   │   └── CONSTITUTION.md
│   └── diagrams/
│       ├── classes-java.drawio
│       └── regras-java.drawio
└── README.md
```

---

## Tecnologias

| Área | Tecnologias |
|---|---|
| Front-End | HTML5, CSS3 (BEM, mobile-first), JavaScript puro, JSON, SVG |
| Python | Python 3, `unittest`, `urllib` (API Open Notify) |
| Java (DDD) | Java (POO), Swing (`JFrame`/`JOptionPane`), IntelliJ IDEA |
| Database | Oracle Database, Oracle Data Modeler, Oracle SQL Developer |
| IA & Chatbot | IBM Watson Assistant, Node-RED, Telegram, STT/TTS |
| Business | Business Model Canvas, Trello |
| Geral | Draw.io, Git/GitHub, Spec-Driven Development |

---

## <a id="como-rodar"></a>Como Rodar

### Front-End

O front-end é estático e funciona abrindo os arquivos HTML diretamente no navegador. O Dashboard usa dados embutidos em `mock-data.js` como fonte primária, então não fica dependente de backend real.

Abrindo direto:

```text
FrontEnd/index.html
FrontEnd/dashboard.html
```

Com servidor local:

```bash
cd FrontEnd
python -m http.server 8000
```

Acesse:

```text
http://localhost:8000/index.html
http://localhost:8000/dashboard.html
```

Alternativas:

```bash
cd FrontEnd
npx serve -p 8000
```

Também é possível usar a extensão **Live Server** no VS Code.

### Banco de Dados Oracle

Pré-requisitos:

- Oracle Database 21c ou ambiente Oracle compatível;
- Oracle SQL Developer, SQLcl ou SQL*Plus;
- usuário com permissão para criar tabelas e restrições.

No Oracle SQL Developer:

1. conecte-se ao schema que receberá o modelo;
2. abra `banco-de-dados/modelagem_aura_.ddl`;
3. execute o arquivo como script com `F5`;
4. confirme no relatório final: 13 tabelas e nenhum erro ou aviso.

Com SQLcl ou SQL*Plus:

```sql
@banco-de-dados/modelagem_aura_.ddl
```

Para validar a criação das tabelas:

```sql
SELECT table_name
FROM user_tables
WHERE table_name LIKE 'T_AUR_%'
ORDER BY table_name;
```

O script não é idempotente: execute-o em um schema sem essas tabelas. Como não existem seeds nem geração automática de chaves, a carga inicial deve respeitar as dependências de FK, começando por cadastros independentes como habitat, tripulante, status emocional e protocolo.

### Como testar o Front-End

- Home: confira as métricas da hero, os CTAs "Ver Dashboard" e "Saiba Mais", as 4 camadas de resposta e o preview do índice coletivo.
- Dashboard: abra `dashboard.html`, clique no botão existente **Iniciar simulação** e acompanhe a modal de 4 etapas sobre o painel, com troca suave entre vídeos e encerramento AURA.
- Modal: teste fechar pelo `X`, pelo fundo e pela tecla `Escape`; o foco volta ao botão de simulação.
- Relatórios: clique em **Últimas 24h**, **Últimos 7 dias** e **Últimos 30 dias** para atualizar cards e gráfico; depois use **Exportar relatório simulado**.
- Missão: clique nas etapas **Monitorar**, **Interpretar**, **Adaptar** e **Recuperar**.
- Contato: tente enviar vazio, com e-mail inválido e com mensagem curta; depois envie uma mensagem com 20+ caracteres.
- Mobile: em larguras pequenas, abra o menu hamburguer, navegue pelos links e confira o botão flutuante de voltar ao topo.
- Responsividade: valide em desktop, tablet e celular; a modal do Dashboard deve permanecer legível e com rolagem interna quando necessário.

### Python CLI

```bash
cd Python
python main.py
```

### Testes Python

```bash
cd Python
python -m unittest -v test_logica
```

Na última verificação local, a suíte Python passou com **69 testes**.

### AURA Sentinel - IA & Chatbot

Pré-requisitos:

- instância do Node-RED;
- nós do Telegram e dos serviços IBM instalados no Node-RED;
- bot criado no Telegram;
- serviços IBM Watson Assistant, Speech to Text e Text to Speech configurados;
- credenciais válidas mantidas apenas no ambiente local.

Execução:

1. importe `ia_&_chatbot/AURA-Sentinel-watson_assistant.json` no IBM Watson Assistant;
2. importe `ia_&_chatbot/node-red-inteligencia_artificial_&_chatbot.json` no Node-RED;
3. configure localmente o token do Telegram e as credenciais dos serviços IBM;
4. confira o Assistant ID e os nós de STT/TTS;
5. clique em **Deploy** no Node-RED;
6. abra o bot no Telegram e envie uma mensagem de texto ou voz.

Perguntas para validação:

```text
O que é o AURA?
Como está a tripulação?
Como está a Sofia?
Existem alertas ativos?
Qual protocolo devo aplicar?
Gere um relatório da missão.
```

Para validar o fluxo de voz, envie um áudio em português dizendo: `Como está a tripulação?`. O resultado esperado é uma resposta textual e outra sintetizada em áudio.

---

## ODS

| ODS | Contribuição |
|---|---|
| **ODS 3 - Saúde e Bem-Estar** | Promoção de saúde mental preventiva e intervenção precoce. |
| **ODS 9 - Indústria, Inovação e Infraestrutura** | Uso de biometria, dados e monitoramento para ambientes extremos. |

---

## <a id="time"></a>Autores e Créditos

| Foto | Integrante | RM | Turma | Papel | GitHub | LinkedIn |
|---|---|---:|---|---|---|---|
| <img src="FrontEnd/assets/media/team/carlos.jpg" alt="Carlos Henrique De Melo Franco" width="72"> | Carlos Henrique De Melo Franco | 569868 | TDSPH | Desenvolvedor Full Stack | [francosdev](https://github.com/francosdev) | [carlos-franco-devs](https://linkedin.com/in/carlos-franco-devs) |
| <img src="FrontEnd/assets/media/team/murilo.jpg" alt="Murilo Almeida Rodrigues de Souza" width="72"> | Murilo Almeida Rodrigues de Souza | 573977 | TDSPH | Desenvolvedor Full Stack | [murilo-a-souza](https://github.com/murilo-a-souza) | [murilo-a-souza](https://linkedin.com/in/murilo-a-souza) |
| <img src="FrontEnd/assets/media/team/henrique.jpg" alt="Henrique Bonachela de Carvalho Carabante" width="72"> | Henrique Bonachela de Carvalho Carabante | 573620 | TDSPH | Desenvolvedor Full Stack | [henriquebonachela](https://github.com/henriquebonachela) | [henrique-bonachela](https://linkedin.com/in/henrique-bonachela) |

---

## Projeto

| Item | Informação |
|---|---|
| Projeto | Global Solution 2026/1 |
| Instituição | FIAP |
| Repositório | https://github.com/SolConTech/gs-aura |
| Contato | solcon.aura@fiap.com.br |
| Status | Protótipo funcional |

---

<p align="center">
  <strong>AURA</strong><br>
  Desenvolvido para proteger o fator mais importante das missões espaciais: <strong>o ser humano</strong>.
</p>
