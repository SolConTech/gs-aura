# AURA — Monitoramento Emocional Espacial

> **Sentir o invisível antes que vire crise.**

Projeto da **Global Solution 2026/1 — FIAP**. AURA é um sistema de monitoramento emocional contínuo para tripulações em ambientes espaciais extremos (estações orbitais e habitats lunares). A partir de dados biométricos (frequência cardíaca, cortisol e qualidade do sono), o sistema classifica o estado de cada tripulante em **estável**, **alerta** ou **crítico** e gera relatórios consolidados da missão.

---

## Estrutura do repositório

```
gs-aura/
├── FrontEnd/            # Site institucional (HTML/CSS/JS)
│   ├── index.html       # Home + 4 Camadas de Resposta
│   ├── sobre.html       # Sobre o projeto
│   ├── missao.html      # Missão
│   ├── tripulante.html  # Perfil de tripulante
│   ├── dashboard.html   # Painel de monitoramento
│   ├── relatorios.html  # Relatórios da missão
│   ├── integrantes.html # Time do projeto
│   ├── faq.html
│   ├── contato.html
│   ├── css/style.css
│   ├── js/script.js
│   └── assets/
├── Python/
│   └── aura.py          # Versão CLI do AURA (Computational Thinking Using Python)
├── docs/
│   └── specs/           # SPEC, PLAN, CONSTITUTION, REQUIRIMENTS
└── README.md
```

---

## Specs

Em [docs/specs/](docs/specs/) estão os documentos que guiam o projeto e os agentes de IA usados no desenvolvimento:

- [SPEC.md](docs/specs/SPEC.md) — visão e escopo do produto
- [PLAN.md](docs/specs/PLAN.md) — plano de execução
- [CONSTITUTION.md](docs/specs/CONSTITUTION.md) — regras e convenções por matéria
- [REQUIRIMENTS.md](docs/specs/REQUIRIMENTS.md) — entregáveis mínimos de cada matéria

---

## Como rodar

### Front-end (site institucional)

Não há build — é HTML estático.

> ⚠ **Importante:** o dashboard consome endpoints JSON locais via `fetch()` (`assets/data/*.json`), e o navegador bloqueia `fetch()` em `file://`. Por isso, para o **Dashboard** funcionar é obrigatório servir a pasta por HTTP — abrir o arquivo direto faz a tela mostrar os cards de "API não disponível". As outras páginas funcionam abrindo o `.html` direto.

**Opções para servir:**

```bash
# Opção 1 — Python 3 (sem instalação extra)
cd FrontEnd
python -m http.server 8000
# acesse http://localhost:8000/dashboard.html
```

```bash
# Opção 2 — Node (npx, sem instalar global)
cd FrontEnd
npx serve -p 8000
```

Ou, no VS Code, instale a extensão **Live Server** e clique em "Go Live" com qualquer `.html` aberto.

### Endpoints locais consumidos pelo Dashboard

Os dados são servidos como JSON estático em `FrontEnd/assets/data/`:

| Endpoint                         | Conteúdo                                                  |
|----------------------------------|-----------------------------------------------------------|
| `assets/data/simulator-events.json` | Cenários do simulador de tensão (título, biometria base, sinais, camadas de resposta) |
| `assets/data/alerts.json`        | Alertas exibidos no painel lateral                        |
| `assets/data/suggestions.json`   | Sugestões da IA Adaptativa                                |
| `assets/data/timeseries.json`    | **Estado inicial** das séries do Índice coletivo e sinais biométricos |
| `assets/data/crew.json`          | Tripulação (6 astronautas) com humor, status e vitais base |

Para alterar o simulador, edite os JSON — o front recarrega tudo a cada acesso.

### Painéis ao vivo (ticks 1 Hz e 5 s)

Os painéis do dashboard **carregam o estado inicial da API** e depois evoluem no client:

**Tick de 1 segundo** — Índice coletivo + Sinais biométricos médios:
- Cada série faz um *random walk* (ruído + leve gravidade ao alvo) e empurra um novo ponto ao final, descartando o mais antigo (sliding window).
- O tooltip do Índice coletivo segue o último ponto e mostra `HH:MM · Índice coletivo : X.X`.
- Os KPIs do topo (Índice, Cardíaca, Estresse) seguem o último valor das séries.

**Tick de 5 segundos** — Estado Circadiano + Ambiente + Tripulação:
- Estado Circadiano: Sono médio, Recuperação, Exposição à luz, Alinhamento circadiano, Índice de fadiga (badge segue o alinhamento).
- Ambiente: Oxigênio, Energia, Temperatura, Pressão, Iluminação, Ruído.
- Tripulação: estresse, qualidade do sono e frequência cardíaca de cada tripulante — cores das barras se recalculam (azul/amarelo/vermelho) conforme as faixas.

**Pausa e simulação**:
- O botão **Pausar** no cabeçalho do painel coletivo congela os dois ticks.
- Enquanto uma **simulação de tensão** está rodando, os dois ticks ficam suspensos para que o cenário possa pintar as métricas sem conflito.

> Por que client-side? Como a API é JSON estático em arquivo, ela não muda sozinha entre requisições. A simulação ao vivo roda no front; se no futuro houver um backend Node/Python expondo telemetria de verdade, basta trocar a função `loadJSON` por `fetch` ao endpoint dinâmico ou um WebSocket — nada mais muda.

### CLI Python (módulo de Computational Thinking)

Requer **Python 3.10+** (usa `match/case`). Não há dependências externas.

```bash
cd Python
python aura.py
```

O menu oferece:

1. Sobre o AURA
2. Cadastrar leitura biométrica
3. Listar status da tripulação
4. Analisar tripulante em risco
5. Gerar relatório da missão
6. Buscar tripulantes por status
7. Histórico de alertas da missão
8. Gerenciar tripulação
0. Encerrar sistema

Todo o estado vive em memória durante a execução — sem arquivos externos.

---

## Lógica de classificação (CLI)

| Status     | Critério                                                                |
|------------|-------------------------------------------------------------------------|
| 🟢 STABLE   | fc 60–100 **e** cortisol ≤ 20 **e** sono ≥ 70                            |
| 🟡 ALERT    | fc < 60 ou 100–120 **ou** cortisol 20–30 **ou** sono 50–70               |
| 🔴 CRITICAL | fc < 50 ou > 120 **ou** cortisol > 30 **ou** sono < 50                   |

A pior métrica manda — basta uma em estado crítico para classificar o tripulante como crítico.

---

## Time

| Integrante                              | RM     |
|-----------------------------------------|--------|
| Carlos Henrique de Melo Franco          | 569868 |
| Murilo Almeida Rodrigues de Souza       | 573977 |
| Henrique Bonachela de Carvalho Carabante| 573620 |

---

## Disciplinas envolvidas

Projeto integrador da **Global Solution 2026/1 — FIAP**, cobrindo as entregas mínimas descritas em [REQUIRIMENTS.md](docs/specs/REQUIRIMENTS.md). A versão CLI atende especificamente à disciplina **Computational Thinking Using Python**.
