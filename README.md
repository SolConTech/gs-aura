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
| **Building Relational Database** | Requisitos, entidades e convenções de modelagem Oracle documentados. Script SQL e MER em desenvolvimento. | `docs/specs/REQUIREMENTS.md`, `docs/specs/CONSTITUTION.md` |
| **Artificial Intelligence & Chatbot** | Requisitos documentados para Watson Assistant, Telegram e Node-RED (intenções, entidades, STT/TTS). Fluxo em desenvolvimento. | `docs/specs/REQUIREMENTS.md` |
| **Software Engineering & Business Model** | Visão de produto, público-alvo, diferenciais, histórias de usuário e requisitos documentados. | `docs/specs/SPEC.md`, `docs/specs/PLAN.md` |

> Os itens em desenvolvimento (Java, Database, Chatbot) têm seus requisitos, convenções e regras de negócio formalizados nos arquivos de `docs/specs/`, servindo de base para a implementação seguindo o modelo de Spec-Driven Development do projeto.

Repositório: https://github.com/SolConTech/gs-aura

---

## <a id="frontend"></a>Front-End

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

### Melhorias recentes do Front-End

- O Dashboard atual foi preservado e recebeu comportamento adicional sem recriar a tela.
- O botão existente **Iniciar simulação** foi reaproveitado; não há botão duplicado nem "Modo Demonstração".
- A simulação abre em janela/modal sobre o Dashboard, mantendo a tela visível ao fundo, com fechamento por botão, backdrop e tecla `Escape`.
- O feed visual da simulação usa `simulacao1.mp4`, `simulacao2.mp4`, `simulacao3.mp4` e `simulacao4.mp4` para representar estado nominal, alerta, resposta/recuperação e encerramento AURA.
- Os dados do Dashboard usam `mock-data.js` como fonte primária e os JSONs em `assets/data/` como apoio quando servido por HTTP, evitando aparência de API quebrada ao abrir localmente.
- A página de integrantes foi conferida com a turma **TDSPH** para Carlos Henrique De Melo Franco, Murilo Almeida Rodrigues de Souza e Henrique Bonachela de Carvalho Carabante.
- Metadados, `title`, `lang="pt-BR"`, `alt` da logo, foco visível e feedbacks com `aria-live` foram revisados.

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
| `fluxograma-aura.drawio` | Fluxograma da solução AURA. |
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

A disciplina de **Building Relational Database** cobre a modelagem dos dados que sustentam o AURA: tripulação, sensores, métricas, eventos, riscos e diagnósticos.

**Entregáveis previstos** (ver `docs/specs/REQUIREMENTS.md`):

- levantamento de requisitos, contexto do problema e principais entidades;
- mínimo de 5 regras de negócio;
- Modelo Conceitual (MER/DER) com 5+ entidades e relacionamentos com cardinalidade;
- entidade associativa resolvendo um relacionamento N:N;
- Modelo Lógico Relacional (tabelas, tipos, PK, FK);
- Script SQL Oracle com `CREATE TABLE`, `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL` e `UNIQUE`.

**Convenções de modelagem** (ver `docs/specs/CONSTITUTION.md`):

- modelagem no **Oracle Data Modeler** e scripts no **Oracle SQL Developer**;
- entidades em MAIÚSCULAS, sem acentos, usando `_` como separador;
- mnemônicos em português, `dt` para datas e PK no padrão `id_`;
- notação Engenharia da Informação (Crow's Foot) e aplicação mínima da 1FN.

---

## <a id="chatbot"></a>IA & Chatbot

A disciplina de **Artificial Intelligence & Chatbot** define o assistente operacional da estação AURA, capaz de responder perguntas como *"Qual o estado da equipe?"* ou *"Existe risco operacional?"*.

**Entregáveis previstos** (ver `docs/specs/REQUIREMENTS.md`):

- 5 intenções com no mínimo 12 exemplos cada;
- 5 entidades com sinônimos;
- uso de variável de contexto/memória;
- fluxo conversacional funcional com tratamento de erros;
- integração via Webchat e via **Telegram**;
- uso de **STT** (Speech-to-Text) e **TTS** (Text-to-Speech).

**Stack definida** (ver `docs/specs/CONSTITUTION.md`):

- chatbot construído no **IBM Watson Assistant** (IBM Cloud);
- integração com o Telegram orquestrada por **Node-RED**.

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

Esses arquivos funcionam como guia de execução e revisão num modelo de **Spec-Driven Development**. Itens de disciplinas como Database, Chatbot e Java estão documentados como requisitos, convenções e regras de negócio, servindo de base para a implementação.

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
│   ├── fluxograma-aura.drawio
│   └── fluxograma-python.drawio
├── java/                      # estrutura do projeto Java (DDD)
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

### Como testar o Front-End

- Home: confira as métricas da hero, os CTAs "Ver Dashboard" e "Saiba Mais", as 4 camadas de resposta e o preview do índice coletivo.
- Dashboard: abra `dashboard.html`, clique no botão existente **Iniciar simulação** e acompanhe a modal de 4 etapas sobre o painel, com troca suave entre vídeos e encerramento AURA.
- Modal: teste fechar pelo `X`, pelo fundo e pela tecla `Escape`; o foco volta ao botão de simulação.
- Relatórios: clique em **Últimas 24h**, **Últimos 7 dias** e **Últimos 30 dias** para atualizar cards e gráfico; depois use **Exportar relatório simulado**.
- Missão: clique nas etapas **Monitorar**, **Interpretar**, **Adaptar** e **Recuperar**.
- Contato: tente enviar vazio, com e-mail inválido e com mensagem curta; depois envie uma mensagem com 20+ caracteres.
- Mobile: em larguras pequenas, abra o menu hamburguer, navegue pelos links e confira o botão flutuante de voltar ao topo.
- Responsividade: valide em desktop, tablet e celular; a modal do Dashboard deve permanecer legível e com rolagem interna quando necessário.

Verificação local mais recente:

- `node --check FrontEnd/js/main.js`
- `node --check FrontEnd/js/dashboard/simulator.js`
- `node --check FrontEnd/js/forms/contact.js`
- `node --check FrontEnd/js/reports.js`
- servidor estático local em `http://127.0.0.1:5177/` respondendo `200` para Home e Dashboard.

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
