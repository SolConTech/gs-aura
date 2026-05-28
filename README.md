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

1. Abra [FrontEnd/index.html](FrontEnd/index.html) direto no navegador, **ou**
2. Sirva a pasta localmente (recomendado para evitar problemas com paths relativos):

```bash
# Python 3
cd FrontEnd
python -m http.server 8000
# acesse http://localhost:8000
```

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
