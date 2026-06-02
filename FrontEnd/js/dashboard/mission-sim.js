/* ============================================================
   AURA — Simulação coletiva de missão (4 fases)
   ------------------------------------------------------------
   Botões "Iniciar Simulação AURA" e "Modo Demonstração".
   Conduz o dashboard por 4 fases (nominal → detecção → resposta
   adaptativa → recuperação), atualizando KPIs coletivos, modo do
   habitat, risco, mensagem, ambiente e a linha do tempo.
   Pausa os ticks ao vivo (window.AuraMissionSimRunning) para que
   os valores da simulação não sejam sobrescritos.
   ============================================================ */
document.addEventListener('DOMContentLoaded', function() {
    const startBtn = document.getElementById('missionStartBtn');
    const demoBtn = document.getElementById('missionDemoBtn');
    const resetBtn = document.getElementById('missionResetBtn');
    if (!startBtn || !demoBtn) return;

    // Elementos atualizados pela simulação
    const el = {
        index: document.getElementById('kpiIndex'),
        indexStatus: document.getElementById('kpiIndexStatus'),
        stress: document.getElementById('kpiStress'),
        sleep: document.getElementById('kpiSleep'),
        mode: document.getElementById('missionMode'),
        risk: document.getElementById('missionRisk'),
        message: document.getElementById('missionMessage'),
        light: document.getElementById('envLight'),
        noise: document.getElementById('envNoise'),
        crewGrid: document.getElementById('crewGrid'),
        timeline: document.getElementById('missionTimeline')
    };

    // Definição das 4 fases (valores do enunciado da simulação)
    const STAGES = [
        {
            name: 'Estado nominal',
            index: 82, stress: 41, sleep: 76, heart: 62, indexStatus: 'Saudável',
            risk: { label: 'Baixo', cls: 'risk-baixo' },
            mode: 'Equilíbrio operacional',
            message: 'Tripulação em equilíbrio operacional.',
            light: 68, noise: 42, crewAlert: false, step: 0,
            badge: { label: 'Aguardando simulação', variant: 'idle' },
            respState: 'Sem alertas',
            console: { tag: 'Sem alertas ativos', title: 'Monitoramento nominal', message: 'AURA aguarda um evento para iniciar a resposta operacional.' },
            respHint: 'Use “Iniciar Simulação AURA” ou “Modo Demonstração” para ver a detecção, a resposta e a recuperação.'
        },
        {
            name: 'Detecção de anomalia',
            index: 64, stress: 67, sleep: 61, heart: 92, indexStatus: 'Atenção',
            risk: { label: 'Médio', cls: 'risk-medio' },
            mode: 'Atenção preventiva',
            message: 'AURA detectou queda de estabilidade emocional e aumento de carga cognitiva.',
            light: 68, noise: 42, crewAlert: true, step: 1,
            badge: { label: 'Simulação em curso', variant: 'running' },
            respState: 'Em análise',
            console: { tag: 'Detecção em curso', title: 'Sinais biométricos elevados', message: 'Variação fora do padrão: queda de estabilidade emocional e aumento de carga cognitiva.' },
            respHint: 'Sinais cruzados de estresse, sono e comunicação indicam tensão crescente.'
        },
        {
            name: 'Resposta adaptativa',
            index: 64, stress: 67, sleep: 61, heart: 88, indexStatus: 'Atenção',
            risk: { label: 'Médio', cls: 'risk-medio' },
            mode: 'Recuperação cognitiva',
            message: 'Camadas adaptativas ativadas para reduzir estímulos e proteger a tomada de decisão.',
            light: 52, noise: 34, crewAlert: true, step: 2,
            badge: { label: 'Resposta acionada', variant: 'running' },
            respState: 'Resposta ativa',
            console: { tag: 'Resposta acionada', title: 'Aplicando camadas de resposta', message: 'Redução de estímulos (luz, ruído, notificações) e abertura de canal de suporte em andamento.' },
            respHint: 'Ambiente adaptado: iluminação reduzida para 52% e ruído alvo abaixo de 35%.'
        },
        {
            name: 'Recuperação monitorada',
            index: 74, stress: 53, sleep: 61, heart: 80, indexStatus: 'Controlado',
            risk: { label: 'Controlado', cls: 'risk-controlado' },
            mode: 'Recuperação monitorada',
            message: 'Resposta inicial concluída. Tripulação em recuperação monitorada.',
            light: 56, noise: 36, crewAlert: false, step: 3,
            badge: { label: 'Simulação concluída', variant: 'done' },
            respState: 'Concluído',
            console: { tag: 'Estabilização', title: 'Tripulação retomando padrão nominal', message: 'Após as ações da AURA, os indicadores convergem para a faixa segura.' },
            respHint: 'Recuperação monitorada. Reinicie para rodar novamente.'
        }
    ];

    const RISK_CLASSES = ['risk-baixo', 'risk-medio', 'risk-alto', 'risk-controlado', 'risk-critico'];
    const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    let running = false;
    let timers = [];
    let rafs = [];

    function clearTimers() {
        timers.forEach(clearTimeout);
        timers = [];
        rafs.forEach(cancelAnimationFrame);
        rafs = [];
    }

    // Animação numérica suave entre dois valores inteiros
    function animateNumber(node, from, to, duration, suffix) {
        if (!node) return;
        suffix = suffix || '';
        if (reduceMotion || duration <= 0) {
            node.textContent = Math.round(to) + suffix;
            return;
        }
        const start = performance.now();
        function frame(now) {
            const t = Math.min(1, (now - start) / duration);
            const eased = 1 - Math.pow(1 - t, 3); // easeOutCubic
            node.textContent = Math.round(from + (to - from) * eased) + suffix;
            if (t < 1) rafs.push(requestAnimationFrame(frame));
        }
        rafs.push(requestAnimationFrame(frame));
    }

    function readInt(node) {
        if (!node) return 0;
        const n = parseInt(String(node.textContent).replace(/[^\d-]/g, ''), 10);
        return isNaN(n) ? 0 : n;
    }

    function applyStage(stage, animate) {
        const dur = animate && !reduceMotion ? 900 : 0;
        animateNumber(el.index, readInt(el.index), stage.index, dur);
        animateNumber(el.stress, readInt(el.stress), stage.stress, dur);
        animateNumber(el.sleep, readInt(el.sleep), stage.sleep, dur);
        if (el.indexStatus) el.indexStatus.textContent = stage.indexStatus;
        if (el.mode) el.mode.textContent = stage.mode;
        if (el.message) el.message.textContent = stage.message;
        if (el.risk) {
            RISK_CLASSES.forEach(c => el.risk.classList.remove(c));
            el.risk.classList.add(stage.risk.cls);
            el.risk.textContent = stage.risk.label;
        }
        if (el.light) el.light.textContent = stage.light + ' %';
        if (el.noise) el.noise.textContent = stage.noise + ' %';
        if (el.crewGrid) el.crewGrid.classList.toggle('crew-grid-alert', !!stage.crewAlert);
        highlightTimeline(stage.step);
        applyStageToPanel(stage, dur);
    }

    // Atualiza o painel de resposta detalhado (console, índice, medidores e badge)
    function applyStageToPanel(stage, dur) {
        const p = window.AuraSimPanel;
        if (!p) return;
        if (p.badge) {
            p.badge.classList.remove('sim-state-idle', 'sim-state-running', 'sim-state-done');
            p.badge.classList.add('sim-state-' + stage.badge.variant);
            p.badge.innerHTML = '<span class="sim-state-dot"></span> ' + stage.badge.label;
        }
        if (p.responseStateLabel) p.responseStateLabel.textContent = stage.respState;
        if (p.consoleTag) p.consoleTag.textContent = stage.console.tag;
        if (p.consoleTitle) p.consoleTitle.textContent = stage.console.title;
        if (p.consoleMessage) p.consoleMessage.textContent = stage.console.message;
        if (p.responseHint) p.responseHint.textContent = stage.respHint;
        animateNumber(p.responseIndex, readInt(p.responseIndex), stage.index, dur);

        setMeter(p.meterStress, p.meterStressLabel, stage.stress, stage.stress + '%', toneFor(stage.stress, 70, 50), p.setFill);
        const heartPct = Math.round((stage.heart / 130) * 100);
        setMeter(p.meterHeart, p.meterHeartLabel, heartPct, stage.heart + ' bpm', toneFor(stage.heart, 90, 75), p.setFill);
        setMeter(p.meterSleep, p.meterSleepLabel, stage.sleep, stage.sleep + '/100', 'blue', p.setFill);
    }

    function toneFor(value, redAt, yellowAt) {
        if (value >= redAt) return 'red';
        if (value >= yellowAt) return 'yellow';
        return 'blue';
    }

    function setMeter(fillEl, labelEl, widthPct, labelText, tone, setFill) {
        if (fillEl) {
            const w = Math.max(0, Math.min(100, widthPct));
            if (setFill) setFill(fillEl, w); else fillEl.style.width = w + '%';
            fillEl.classList.remove('sim-meter-fill-blue', 'sim-meter-fill-yellow', 'sim-meter-fill-red');
            fillEl.classList.add('sim-meter-fill-' + tone);
        }
        if (labelEl) labelEl.textContent = labelText;
    }

    function highlightTimeline(step) {
        if (!el.timeline) return;
        el.timeline.querySelectorAll('.mission-tl-item').forEach(item => {
            const s = parseInt(item.getAttribute('data-step'), 10);
            item.classList.toggle('is-done', s <= step);
            item.classList.toggle('is-current', s === step);
        });
    }

    function setButtonsDisabled(disabled) {
        startBtn.disabled = disabled;
        demoBtn.disabled = disabled;
    }

    function runSequence(opts) {
        opts = opts || {};
        if (running) return;
        running = true;
        window.AuraMissionSimRunning = true; // pausa os ticks ao vivo
        clearTimers();
        setButtonsDisabled(true);
        if (resetBtn) resetBtn.hidden = true;

        const stepDelay = opts.demo ? 2600 : 2200;

        // Fase 1 imediata, depois 2, 3 e 4 em intervalos
        applyStage(STAGES[0], true);
        [1, 2, 3].forEach((i) => {
            timers.push(setTimeout(() => applyStage(STAGES[i], true), stepDelay * i));
        });

        // Final da sequência
        timers.push(setTimeout(() => {
            running = false;
            setButtonsDisabled(false);
            if (resetBtn) resetBtn.hidden = false;

            if (opts.demo) {
                // No modo demonstração, volta sozinho ao estado nominal
                timers.push(setTimeout(() => resetSim(true), 3200));
            }
        }, stepDelay * 3 + 600));
    }

    function resetSim(keepLive) {
        clearTimers();
        running = false;
        setButtonsDisabled(false);
        if (resetBtn) resetBtn.hidden = true;
        window.AuraMissionSimRunning = false; // libera os ticks ao vivo
        if (el.crewGrid) el.crewGrid.classList.remove('crew-grid-alert');
        // Restaura a leitura nominal de partida
        applyStage(STAGES[0], !keepLive);
        highlightTimeline(-1);
    }

    startBtn.addEventListener('click', function() { runSequence({ demo: false }); });
    demoBtn.addEventListener('click', function() { runSequence({ demo: true }); });
    if (resetBtn) resetBtn.addEventListener('click', function() { resetSim(false); });

    // Sincroniza o painel detalhado com o estado nominal ao carregar
    // (aguarda o simulator.js expor window.AuraSimPanel).
    setTimeout(function() { applyStageToPanel(STAGES[0], 0); }, 0);
});
