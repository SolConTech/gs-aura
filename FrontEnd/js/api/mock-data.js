/* ============================================================
   AURA — Dados simulados embutidos (mock data)
   ------------------------------------------------------------
   Espelha o conteúdo de assets/data/*.json diretamente em JS.
   Permite que o dashboard funcione mesmo abrindo o HTML direto
   (file://), onde fetch() é bloqueado pelo navegador (CORS).
   O client.js usa estes dados como fonte primária.
   ============================================================ */
window.AuraData = {
    crew: {
        version: "1.0.0",
        generatedAt: "2026-05-29T08:49:00-03:00",
        members: [
            {
                id: "SC-2041",
                name: "Elena Volkov",
                role: "Comandante",
                avatar: "elena.png",
                mood: { label: "Estável", level: "stable" },
                status: { label: "Operacional", level: "stable" },
                vitals: { stressPct: 42, sleepHours: "7h12", sleepScore: 100, heartBpm: 62 }
            },
            {
                id: "SC-2042",
                name: "Gabriel Nakamura",
                role: "Engenheiro de Sistemas",
                avatar: "gabriel.png",
                mood: { label: "Ansioso", level: "alert" },
                status: { label: "Monitoramento", level: "watch" },
                vitals: { stressPct: 71, sleepHours: "4h51", sleepScore: 72, heartBpm: 85 }
            },
            {
                id: "SC-2043",
                name: "Maya Thompson",
                role: "Psicóloga de Missão",
                avatar: "maya.png",
                mood: { label: "Estável", level: "stable" },
                status: { label: "Operacional", level: "stable" },
                vitals: { stressPct: 33, sleepHours: "7h48", sleepScore: 95, heartBpm: 66 }
            },
            {
                id: "SC-2044",
                name: "Idris Al-Mansur",
                role: "Cientista Ambiental",
                avatar: "idris.png",
                mood: { label: "Isolado", level: "alert" },
                status: { label: "Atenção", level: "alert" },
                vitals: { stressPct: 64, sleepHours: "5h02", sleepScore: 65, heartBpm: 87 }
            },
            {
                id: "SC-2045",
                name: "Sofia Álvarez",
                role: "Médica de Bordo",
                avatar: "sofia.png",
                mood: { label: "Fadiga leve", level: "alert" },
                status: { label: "Observação", level: "watch" },
                vitals: { stressPct: 58, sleepHours: "5h40", sleepScore: 76, heartBpm: 96 }
            },
            {
                id: "SC-2046",
                name: "Ethan Brooks",
                role: "Especialista em IA",
                avatar: "ethan.png",
                mood: { label: "Estável", level: "stable" },
                status: { label: "Operacional", level: "stable" },
                vitals: { stressPct: 39, sleepHours: "8h01", sleepScore: 95, heartBpm: 74 }
            }
        ]
    },

    alerts: {
        version: "1.0.0",
        generatedAt: "2026-05-28T08:49:00-03:00",
        alerts: [
            {
                id: "alert-001",
                severity: "warning",
                icon: "wave",
                title: "Tensão emocional",
                message: "Sinais biométricos indicam aumento de tensão em 2 membros da equipe.",
                time: "07:35"
            },
            {
                id: "alert-002",
                severity: "warning",
                icon: "bolt",
                title: "Fadiga circadiana",
                message: "Sono e exposição à luz sugerem desalinhamento circadiano em 1 membro.",
                time: "07:28"
            },
            {
                id: "alert-003",
                severity: "critical",
                icon: "alert",
                title: "Isolamento social",
                message: "Padrões comportamentais indicam redução de interação e risco de isolamento.",
                time: "07:15"
            }
        ]
    },

    suggestions: {
        version: "1.0.0",
        generatedAt: "2026-05-28T08:49:00-03:00",
        suggestions: [
            {
                id: "pausa-coletiva",
                icon: "pause",
                accent: "blue",
                title: "Sugerir pausa programada",
                description: "A equipe apresenta sinais de carga mental acumulada."
            },
            {
                id: "reduzir-estimulos",
                icon: "wave",
                accent: "violet",
                title: "Ajustar luz circadiana",
                description: "Exposição à luz fora da janela ideal."
            },
            {
                id: "protocolo-conexao",
                icon: "link",
                accent: "blue",
                title: "Iniciar protocolo de conexão",
                description: "Fortalecer vínculos e reduzir risco de isolamento."
            }
        ]
    },

    "simulator-events": {
        version: "1.0.0",
        generatedAt: "2026-05-28T08:49:00-03:00",
        events: [
            {
                id: "suporte",
                title: "Sobrecarga ambiental no habitat",
                description: "Ruído, luz e notificações operacionais elevam a carga mental durante uma janela crítica.",
                members: 3,
                baseStress: 62,
                baseHeart: 92,
                baseSleep: 74,
                signals: [
                    "Aumento de frequência cardíaca em 2 tripulantes",
                    "Exposição à luz fora da janela circadiana ideal",
                    "Oscilação de tom comunicacional em transmissões internas"
                ],
                responseLayers: [
                    "Redução de ruído, iluminação e notificações não essenciais",
                    "Reorganização cognitiva com respiração e pausa programada",
                    "Intervenção comunicacional com suporte estruturado",
                    "Recuperação monitorada e ajuste contínuo de protocolos"
                ]
            },
            {
                id: "isolamento",
                title: "Desalinhamento circadiano",
                description: "Ciclos de sono e vigília começam a se afastar da rotina operacional planejada.",
                members: 1,
                baseStress: 58,
                baseHeart: 83,
                baseSleep: 62,
                signals: [
                    "Queda de qualidade do sono em ciclos curtos",
                    "Redução de atividade física monitorada por actigrafia",
                    "Aumento de fadiga durante tarefas cognitivas"
                ],
                responseLayers: [
                    "Ajuste gradual da exposição à luz",
                    "Pausa programada para recuperação fisiológica",
                    "Reorientação da rotina de sono e vigília",
                    "Monitoramento de alinhamento nas próximas 24h"
                ]
            },
            {
                id: "conflito",
                title: "Conflito durante decisão crítica",
                description: "Divergência operacional aumenta o tom das comunicações e eleva risco emocional coletivo.",
                members: 4,
                baseStress: 69,
                baseHeart: 96,
                baseSleep: 68,
                signals: [
                    "Pico súbito de cortisol estimado em 2 membros",
                    "Aumento de interrupções em comunicações de comando",
                    "Sincronização cardíaca elevada (efeito grupo)"
                ],
                responseLayers: [
                    "Pausa estruturada com protocolo respiratório",
                    "Mediação assistida via Mission Control",
                    "Reabertura do canal com agenda revisada",
                    "Registro do incidente e recuperação monitorada"
                ]
            }
        ]
    },

    timeseries: {
        version: "1.0.0",
        generatedAt: "2026-05-28T08:49:00-03:00",
        index: {
            yMin: 30,
            yMax: 100,
            yTicks: [30, 50, 70, 100],
            xLabels: ["06:54", "07:34", "08:14", "08:54", "08:55", "08:55", "08:55", "08:57", "09:03"],
            values: [
                70.5, 71.2, 70.1, 71.8, 70.3, 71.9, 70.8, 72.1,
                71.5, 72.8, 71.4, 73.2, 72.5, 73.8, 73.1, 74.5,
                73.9, 75.2, 74.6, 76.1, 75.8, 77.3, 76.9, 78.5,
                78.1, 79.8, 79.3, 81.2, 80.7, 82.5, 84.8, 83.6,
                84.1, 83.9, 84.5, 84.2, 84.7, 84.4, 84.9, 84.6
            ],
            tooltip: { index: 30, time: "08:55", label: "Índice coletivo", value: "84.8" }
        },
        bio: {
            yMin: 30,
            yMax: 90,
            yTicks: [30, 45, 60, 75, 90],
            xLabels: ["06:39", "07:19", "07:59", "08:39", "08:54", "08:55", "08:56", "09:01"],
            series: [
                {
                    id: "heart",
                    label: "Cardíaca média",
                    unit: "bpm",
                    color: "blue",
                    values: [
                        78.1, 77.8, 78.3, 77.6, 78.5, 77.9, 78.6, 78.1,
                        78.9, 78.4, 79.1, 78.6, 79.3, 78.8, 79.5, 79.0,
                        79.8, 79.3, 80.1, 79.6, 80.4, 79.9, 80.7, 80.2,
                        81.0, 80.5, 81.3, 80.8, 81.6, 81.1, 82.0, 81.5,
                        82.4, 81.9, 82.8, 82.3, 83.2, 82.7, 83.6, 83.1,
                        84.0, 83.5, 84.4, 83.9, 84.8, 84.3, 85.2, 84.7,
                        85.6, 85.1
                    ]
                },
                {
                    id: "stress",
                    label: "Estresse médio",
                    unit: "%",
                    color: "yellow",
                    values: [
                        52.8, 53.2, 52.6, 53.5, 52.4, 53.7, 52.2, 53.9,
                        52.0, 54.0, 51.8, 53.6, 51.5, 53.4, 51.2, 53.1,
                        50.9, 52.8, 50.6, 52.5, 50.3, 52.2, 50.0, 51.9,
                        49.7, 51.6, 49.4, 51.3, 49.1, 51.0, 48.7, 50.7,
                        48.4, 50.4, 48.0, 50.0, 47.6, 49.6, 47.2, 49.2,
                        46.8, 48.8, 46.4, 48.4, 46.0, 48.0, 45.5, 47.5,
                        45.0, 47.0
                    ]
                }
            ]
        }
    }
};
