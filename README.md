# AURA | Monitoramento Emocional Espacial

<p align="center">
  <img src="FrontEnd/assets/media/logos/aura-readme-banner.svg" alt="AURA - Sentir o invisível antes que vire crise" width="100%">
</p>

<p align="center">
  <a href="#visao-geral">Visão geral</a> |
  <a href="#experiencia-web">Experiência web</a> |
  <a href="#dashboard">Dashboard</a> |
  <a href="#arquitetura">Arquitetura</a> |
  <a href="#como-rodar">Como rodar</a> |
  <a href="#time">Time</a>
</p>

<p align="center">
  <img alt="Global Solution" src="https://img.shields.io/badge/Global%20Solution-2026%2F1-4DE6FF?style=for-the-badge&labelColor=101426">
  <img alt="FIAP" src="https://img.shields.io/badge/FIAP-Front--End%20Design%20Engineering-FF5C7C?style=for-the-badge&labelColor=101426">
  <img alt="Status" src="https://img.shields.io/badge/status-prototipo%20funcional-2EE59D?style=for-the-badge&labelColor=101426">
</p>

---

## <a id="visao-geral"></a>Visão Geral

**AURA** é um sistema de monitoramento emocional contínuo desenvolvido para tripulações em ambientes espaciais extremos. A proposta é transformar sinais biométricos, comportamentais e ambientais em uma camada preventiva de cuidado para detectar tensão emocional antes que ela afete a segurança da missão.

O projeto trata saúde mental como infraestrutura crítica: tão importante quanto oxigênio, energia, comunicação e navegação em uma estação lunar.

### Conceito central

> **Sentir o invisível antes que vire crise.**

### O que o AURA monitora

| Camada | Indicadores |
|---|---|
| Biometria | frequência cardíaca, cortisol salivar, sono, respiração, temperatura da pele |
| Comportamento | atividade física, repouso, actigrafia, padrões de rotina |
| Ambiente | ruído, iluminação, pressão, temperatura, oxigênio, energia |
| Ritmo biológico | exposição à luz, alinhamento circadiano, fadiga e recuperação fisiológica |

---

## <a id="experiencia-web"></a>Experiência Web

O site foi atualizado para uma direção visual premium inspirada em:

- NASA Artemis
- Lunar Gateway
- Mission Control
- habitats lunares
- Apple Vision Pro
- dashboards biométricos avançados

### Navegação

| Página | Conteúdo |
|---|---|
| **Início** | hero, conceito do AURA, 4 camadas de resposta, ciência por trás do sistema |
| **Dashboard** | painel coletivo, simulador de tensão, tripulação, ambiente e estado circadiano |
| **Missão** | funcionamento do AURA, biometria monitorada e ODS |
| **Relatórios** | leitura consolidada da missão e inteligência preventiva |
| **Sobre** | desafio, importância, funcionamento e dados biométricos |
| **Integrantes** | equipe do projeto |
| **FAQ** | ICE, ciclos circadianos, actigrafia, privacidade e papel clínico do sistema |
| **Contato** | canal da missão com formulário validado no front-end |

### Detalhes visuais implementados

- layout espacial escuro com glassmorphism
- logo AURA aplicado no header
- meteoros orgânicos no background
- vídeo em loop do ambiente lunar
- playlist com dois vídeos alternando automaticamente
- cards biométricos e indicadores futuristas
- dashboard com simulação visual em tempo real
- nova seção de estado circadiano da tripulação

---

## As 4 Camadas de Resposta

| Camada | Objetivo | Ações |
|---|---|---|
| **1. Redução de Estímulos** | reduzir carga mental | ruído, iluminação, notificações e comunicações não essenciais |
| **2. Reorganização Cognitiva** | recuperar equilíbrio mental | mindfulness, respiração, pausas e reorientação cognitiva |
| **3. Intervenção Comunicacional** | estruturar suporte humano | diálogos, mediação de conflitos e suporte psicológico remoto |
| **4. Recuperação** | acompanhar estabilização | monitoramento contínuo, ajuste de protocolos e avaliação |

---

## Dashboard

O Dashboard é o centro operacional do AURA. Ele usa dados JSON locais como uma **API simulada** e anima a interface no client para parecer um painel vivo de missão.

### Recursos principais

- saudação dinâmica e relógio operacional
- índice coletivo da tripulação
- KPIs de estabilidade, alerta e criticidade
- simulador de eventos de tensão
- camadas de resposta acionadas por cenário
- gráficos SVG de séries temporais
- alertas e sugestões adaptativas
- tripulantes com vitais individuais
- ambiente com vídeo lunar em loop
- estado circadiano da tripulação

### Estado circadiano

Métricas adicionadas ao painel:

- sono médio
- recuperação fisiológica
- exposição à luz
- alinhamento circadiano
- índice de fadiga

### API simulada

Os dados ficam em `FrontEnd/assets/data/`.

| Arquivo | Função |
|---|---|
| `alerts.json` | alertas ativos do painel |
| `crew.json` | tripulantes, status, humor e vitais |
| `simulator-events.json` | cenários do simulador de tensão |
| `suggestions.json` | sugestões de resposta adaptativa |
| `timeseries.json` | séries iniciais dos gráficos |

---

## <a id="arquitetura"></a>Arquitetura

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
│   │       ├── dashboard.css
│   │       ├── contact.css
│   │       ├── faq.css
│   │       ├── team.css
│   │       ├── home.css
│   │       ├── about.css
│   │       ├── mission.css
│   │       ├── reports.css
│   │       └── crew-profile.css
│   ├── js/
│   │   ├── main.js
│   │   ├── api/
│   │   │   ├── client.js
│   │   │   ├── alerts.js
│   │   │   ├── crew.js
│   │   │   ├── suggestions.js
│   │   │   ├── simulator.js
│   │   │   └── timeseries.js
│   │   ├── dashboard/
│   │   │   ├── clock.js
│   │   │   ├── simulator.js
│   │   │   ├── crew.js
│   │   │   ├── charts.js
│   │   │   └── ticks.js
│   │   └── forms/
│   │       └── contact.js
│   └── assets/
│       ├── data/
│       └── media/
│           ├── videos/
│           ├── avatars/
│           ├── team/
│           └── logos/
├── Python/
│   ├── main.py        # ponto de entrada (def main + menu)
│   ├── dados.py       # estado em memoria e constantes
│   ├── logica.py      # regras de negocio (calculo, analise, relatorios)
│   └── interface.py   # menus, prints e leitura de input
├── docs/
│   └── specs/
└── README.md
```

### Organização do front-end

| Area | Responsabilidade |
|---|---|
| `css/base.css` | variáveis, reset, header, navegação, footer, animações e componentes compartilhados |
| `css/pages/` | estilos específicos por página |
| `js/main.js` | menu, meteoros e smooth scroll |
| `js/api/` | wrapper de leitura da API simulada |
| `js/dashboard/` | comportamento do painel operacional |
| `js/forms/contact.js` | validação do formulário de contato |
| `assets/media/` | vídeos, logos, avatares e fotos do time |

---

## <a id="como-rodar"></a>Como Rodar

O front-end é estático, mas o Dashboard usa `fetch()` para carregar JSON local. Por isso, rode via servidor HTTP.

### Opção 1: Python

```bash
cd FrontEnd
python -m http.server 8000
```

Acesse:

```text
http://localhost:8000/index.html
http://localhost:8000/dashboard.html
```

### Opção 2: Node

```bash
cd FrontEnd
npx serve -p 8000
```

### Opção 3: VS Code

Use a extensão **Live Server** e abra `FrontEnd/index.html`.

---

## CLI Python

Também existe uma versão CLI do AURA em `Python/aura.py`, desenvolvida para a disciplina de Computational Thinking.

```bash
cd Python
python main.py
```

Funcionalidades:

- cadastrar leituras biométricas
- listar status da tripulação
- analisar tripulante em risco
- gerar relatório da missão
- buscar por status
- consultar histórico de alertas
- gerenciar tripulação

---

## Ciência Por Trás do AURA

O AURA foi pensado para ambientes **ICE**:

| Sigla | Significado |
|---|---|
| **I** | Isolated |
| **C** | Confined |
| **E** | Extreme |

Exemplos de uso:

- estações espaciais
- habitats lunares
- missões para Marte
- submarinos
- bases na Antártica
- expedições remotas

O sistema considera fatores como isolamento social, monotonia sensorial, privacidade reduzida, confinamento prolongado e estresse operacional constante.

---

## ODS

| ODS | Contribuição |
|---|---|
| **ODS 3 - Saúde e Bem-Estar** | promoção de saúde mental preventiva e intervenção precoce |
| **ODS 9 - Indústria, Inovação e Infraestrutura** | uso de IA, biometria e monitoramento para ambientes extremos |

---

## <a id="time"></a>Time

| Integrante | RM | Papel |
|---|---:|---|
| Carlos Henrique De Melo Franco | 569868 | Desenvolvedor Full Stack |
| Murilo Almeida Rodrigues de Souza | 573977 | Integrante |
| Henrique Bonachela de Carvalho Carabante | 573620 | Integrante |

---

## Projeto

| Item | Informação |
|---|---|
| Projeto | Global Solution 2026/1 |
| Disciplina | Front-End Design Engineering |
| Contato | solcon.aura@fiap.com.br |
| Status | Prototipo funcional |

---

<p align="center">
  <strong>AURA</strong><br>
  Desenvolvido para proteger o fator mais importante das missões espaciais: <strong>o ser humano</strong>.
</p>
