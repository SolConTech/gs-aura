# AURA | Monitoramento Emocional Espacial

<p align="center">
  <img src="FrontEnd/assets/media/logos/aura-readme-banner.svg" alt="AURA - Sentir o invisível antes que vire crise" width="100%">
</p>

<p align="center">
  <a href="#visao-geral">Visão geral</a> |
  <a href="#entregas">Entregas</a> |
  <a href="#frontend">Front-end</a> |
  <a href="#python">Python</a> |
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

| Disciplina | Estado no Repositório | Arquivos/Pastas |
|---|---|---|
| **Front-End Design Engineering** | Protótipo web navegável e responsivo, com dashboard interativo e dados JSON locais. | `FrontEnd/` |
| **Computational Thinking Using Python** | CLI modular com menu, API pública, persistência JSON, relatórios, alertas, testes e fluxograma. | `Python/` |
| **Domain Driven Design Using Java** | Documentação de apoio e diagramas Draw.io para classes/regras Java. Não há código Java versionado nesta pasta. | `docs/specs/diagrams/` |
| **Building Relational Database** | Requisitos e convenções documentados para modelagem Oracle. Não há script SQL versionado nesta pasta. | `docs/specs/REQUIREMENTS.md`, `docs/specs/CONSTITUTION.md` |
| **Artificial Intelligence & Chatbot** | Requisitos documentados para Watson Assistant, Telegram e Node-RED. Não há fluxo de chatbot versionado nesta pasta. | `docs/specs/REQUIREMENTS.md` |
| **Software Engineering & Business Model** | Visão de produto, público, diferenciais e requisitos documentados. | `docs/specs/SPEC.md`, `docs/specs/PLAN.md` |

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
- modal "Simulação AURA" acionada pelo botão existente "Iniciar simulação", com 4 etapas, progresso e linha do tempo;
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
- Os dados do Dashboard usam `mock-data.js` como fonte primária e os JSONs em `assets/data/` como apoio quando servido por HTTP, evitando aparência de API quebrada ao abrir localmente.
- A página de integrantes foi conferida com a turma **TDSPH** para Carlos Henrique De Melo Franco, Murilo Almeida Rodrigues de Souza e Henrique Bonachela de Carvalho Carabante.
- Metadados, `title`, `lang="pt-BR"`, `alt` da logo, foco visível e feedbacks com `aria-live` foram revisados.

### Imagens, Ícones e Mídias

| Recurso | Caminho | Uso |
|---|---|---|
| Logo principal | `FrontEnd/assets/media/logos/logo-aura.png` | Identidade visual no cabeçalho das páginas. |
| Ícone AURA | `FrontEnd/assets/media/logos/aura-icon.svg` | Ícone vetorial do projeto. |
| Banner do README | `FrontEnd/assets/media/logos/aura-readme-banner.svg` | Imagem de apresentação no GitHub. |
| Fotos do time | `FrontEnd/assets/media/team/` | Cards da página de integrantes. |
| Avatares simulados | `FrontEnd/assets/media/avatars/` | Cards da tripulação no dashboard. |
| Vídeos do ambiente lunar | `FrontEnd/assets/media/videos/` | Playlist visual do painel operacional. |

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
| `test_logica.py` | Testes automatizados com `unittest`. |
| `fluxograma-aura.drawio` | Fluxograma atualizado da CLI Python. |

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

## <a id="documentacao"></a>Documentação

A documentação de apoio fica em `docs/specs/`:

| Arquivo | Função |
|---|---|
| `SPEC.md` | Ideia central, problema, público, funcionalidades e divisão por matéria. |
| `PLAN.md` | Arquitetura planejada, princípios do projeto e fluxo de desenvolvimento. |
| `REQUIREMENTS.md` | Checklist de requisitos por disciplina. |
| `CONSTITUTION.md` | Regras e convenções por disciplina. |
| `diagrams/classes-java.drawio` | Diagrama de classes Java. |
| `diagrams/regras-java.drawio` | Diagrama/regras de apoio para Java. |

Esses arquivos funcionam como guia de execução e revisão. Alguns itens de disciplinas como Database, Chatbot e Business estão documentados como requisitos, mas não possuem implementação própria versionada nesta estrutura atual.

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
│   └── fluxograma-aura.drawio
├── docs/
│   └── specs/
│       ├── SPEC.md
│       ├── PLAN.md
│       ├── REQUIREMENTS.md
│       ├── CONSTITUTION.md
│       └── diagrams/
└── README.md
```

---

## Tecnologias

- HTML5
- CSS3
- JavaScript
- JSON
- Python 3
- `unittest`
- `urllib`
- Draw.io
- Git/GitHub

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
- Dashboard: abra `dashboard.html`, clique no botão existente **Iniciar simulação** e acompanhe a modal de 4 etapas sobre o painel.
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

Na última verificação local, a suíte Python passou com **42 testes**.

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
