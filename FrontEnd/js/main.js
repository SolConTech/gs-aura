document.addEventListener('DOMContentLoaded', function() {
    const menuToggle = document.getElementById('menuToggle');
    const nav = document.getElementById('nav');
    let menuOpen = false;

    if (menuToggle && nav) {
        function setMenuState(isOpen) {
            menuOpen = isOpen;
            menuToggle.classList.toggle('active', isOpen);
            menuToggle.classList.toggle('is-open', isOpen);
            nav.classList.toggle('active', isOpen);
            nav.classList.toggle('is-open', isOpen);
            document.body.classList.toggle('menu-open', isOpen);
            menuToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
            menuToggle.setAttribute('aria-label', isOpen ? 'Fechar menu de navegação' : 'Abrir menu de navegação');
        }

        menuToggle.addEventListener('click', function() {
            setMenuState(!menuOpen);
        });

        const navLinks = nav.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                setMenuState(false);
            });
        });

        document.addEventListener('click', function(event) {
            const isClickInsideNav = nav.contains(event.target);
            const isClickOnToggle = menuToggle.contains(event.target);

            if (!isClickInsideNav && !isClickOnToggle && menuOpen) {
                setMenuState(false);
            }
        });

        document.addEventListener('keydown', function(event) {
            if (event.key === 'Escape' && menuOpen) {
                setMenuState(false);
                menuToggle.focus();
            }
        });
    }

    const scrollTopBtn = document.querySelector('.scroll-top-btn') || document.createElement('button');
    if (!scrollTopBtn.classList.contains('scroll-top-btn')) {
        scrollTopBtn.type = 'button';
        scrollTopBtn.className = 'scroll-top-btn';
        scrollTopBtn.setAttribute('aria-label', 'Voltar ao topo');
        scrollTopBtn.textContent = '↑';
        document.body.appendChild(scrollTopBtn);
    }

    function syncScrollTopButton() {
        scrollTopBtn.classList.toggle('is-visible', window.scrollY > 400);
    }

    syncScrollTopButton();
    window.addEventListener('scroll', syncScrollTopButton, { passive: true });
    scrollTopBtn.addEventListener('click', function() {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    const cycleSteps = document.querySelectorAll('.aura-cycle-step');
    const cycleHeading = document.getElementById('auraCycleHeading');
    const cycleText = document.getElementById('auraCycleText');
    const cycleIndex = document.getElementById('auraCycleIndex');
    const cycleEyebrow = document.getElementById('auraCycleEyebrow');
    const cycleSignals = document.getElementById('auraCycleSignals');
    const cycleDecision = document.getElementById('auraCycleDecision');
    const cycleAction = document.getElementById('auraCycleAction');
    const cycleOutcome = document.getElementById('auraCycleOutcome');
    const cycleFlowSteps = document.querySelectorAll('.aura-cycle-flow span');
    const cycleData = {
        monitorar: {
            index: '01',
            title: 'Monitorar',
            text: 'AURA coleta sinais fisiológicos, comportamentais e ambientais de forma contínua.'
        },
        interpretar: {
            index: '02',
            title: 'Interpretar',
            text: 'O sistema cruza padrões de sono, estresse, voz, interação e ambiente para identificar riscos antes da crise.'
        },
        adaptar: {
            index: '03',
            title: 'Adaptar',
            text: 'O habitat responde ajustando luz, ruído, notificações, pausas e organização das tarefas.'
        },
        recuperar: {
            index: '04',
            title: 'Recuperar',
            text: 'AURA acompanha a resposta da tripulação e verifica se o estado coletivo voltou a uma zona segura.'
        }
    };

    Object.assign(cycleData, {
        monitorar: {
            index: '01',
            title: 'Monitorar',
            eyebrow: 'Leitura continua',
            text: 'AURA observa a tripulacao e o habitat sem interromper a rotina operacional. O objetivo e criar uma linha de base confiavel antes de qualquer sinal critico.',
            signals: ['Frequencia cardiaca e variabilidade', 'Sono, fadiga e exposicao a luz', 'Ruido, temperatura, pressao e CO2'],
            decision: 'Estabelecer padrao nominal individual e coletivo.',
            action: 'Manter telemetria passiva, registrar variacoes e preservar o ambiente estavel.',
            outcome: 'Contexto operacional claro antes da anomalia.'
        },
        interpretar: {
            index: '02',
            title: 'Interpretar',
            eyebrow: 'Correlacao de risco',
            text: 'O sistema cruza sinais fisiologicos, comportamentais e ambientais para separar oscilacao normal de risco real e apontar a causa provavel.',
            signals: ['Estresse acima do limiar', 'Sono reduzido combinado com baixa luz', 'Mudanca de tom e interacao da equipe'],
            decision: 'Classificar risco como baixo, atencao, critico ou controlado.',
            action: 'Priorizar alertas e explicar o motivo da recomendacao.',
            outcome: 'Risco visivel antes de virar crise.'
        },
        adaptar: {
            index: '03',
            title: 'Adaptar',
            eyebrow: 'Resposta do habitat',
            text: 'Quando o risco sobe, AURA aciona camadas ambientais e cognitivas para reduzir carga mental e proteger decisoes criticas da missao.',
            signals: ['Pico de estresse coletivo', 'Ruido e notificacoes excessivas', 'Conflito ou fadiga em tarefa critica'],
            decision: 'Selecionar a intervencao de menor atrito para estabilizar o grupo.',
            action: 'Ajustar luz, reduzir ruido, pausar notificacoes e recomendar pausa guiada.',
            outcome: 'Ambiente menos agressivo e tomada de decisao preservada.'
        },
        recuperar: {
            index: '04',
            title: 'Recuperar',
            eyebrow: 'Estabilidade monitorada',
            text: 'Depois da resposta, AURA acompanha se os indicadores retornam a uma zona segura e registra o ciclo para analise da missao.',
            signals: ['Queda gradual do estresse', 'Frequencia cardiaca estabilizando', 'Retomada de interacao e rotina'],
            decision: 'Confirmar recuperacao parcial ou manter acompanhamento intensivo.',
            action: 'Registrar timeline, manter ajustes suaves e liberar retorno progressivo as tarefas.',
            outcome: 'Tripulacao em recuperacao monitorada, sem apagar o historico do evento.'
        }
    });

    cycleSteps.forEach(function(button) {
        button.addEventListener('click', function() {
            const step = button.getAttribute('data-cycle-step');
            const data = cycleData[step];
            if (!data) return;
            cycleSteps.forEach(function(item) {
                const active = item === button;
                item.classList.toggle('is-active', active);
                item.setAttribute('aria-selected', active ? 'true' : 'false');
            });
            if (cycleIndex) cycleIndex.textContent = data.index;
            if (cycleHeading) cycleHeading.textContent = data.title;
            if (cycleText) cycleText.textContent = data.text;
            if (cycleEyebrow) cycleEyebrow.textContent = data.eyebrow;
            if (cycleSignals) {
                cycleSignals.innerHTML = data.signals.map(function(signal) {
                    return '<li>' + signal + '</li>';
                }).join('');
            }
            if (cycleDecision) cycleDecision.textContent = data.decision;
            if (cycleAction) cycleAction.textContent = data.action;
            if (cycleOutcome) cycleOutcome.textContent = data.outcome;
            cycleFlowSteps.forEach(function(item, index) {
                item.classList.toggle('is-active', index < Number(data.index));
            });
        });
    });
});

document.addEventListener('DOMContentLoaded', function() {
    const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduceMotion) return;

    const layer = document.createElement('div');
    layer.className = 'meteor-layer';
    layer.setAttribute('aria-hidden', 'true');
    document.body.appendChild(layer);

    const random = (min, max) => Math.random() * (max - min) + min;
    const maxActiveMeteors = window.innerWidth < 768 ? 2 : 4;

    function spawnMeteor() {
        if (document.hidden || layer.children.length >= maxActiveMeteors) return;

        const meteor = document.createElement('span');
        meteor.className = 'meteor';
        meteor.style.setProperty('--meteor-left', random(54, 118).toFixed(2) + 'vw');
        meteor.style.setProperty('--meteor-top', random(-8, 68).toFixed(2) + 'vh');
        meteor.style.setProperty('--meteor-length', random(72, 190).toFixed(0) + 'px');
        meteor.style.setProperty('--meteor-angle', random(132, 154).toFixed(2) + 'deg');
        meteor.style.setProperty('--meteor-x', '-' + random(42, 98).toFixed(2) + 'vw');
        meteor.style.setProperty('--meteor-y', random(24, 76).toFixed(2) + 'vh');
        meteor.style.setProperty('--meteor-duration', random(900, 2200).toFixed(0) + 'ms');
        meteor.style.setProperty('--meteor-opacity', random(0.28, 0.76).toFixed(2));

        layer.appendChild(meteor);
        meteor.addEventListener('animationend', function() {
            meteor.remove();
        }, { once: true });
    }

    function scheduleMeteor() {
        const delay = random(900, 5200);
        window.setTimeout(function() {
            spawnMeteor();
            scheduleMeteor();
        }, delay);
    }

    window.setTimeout(spawnMeteor, random(300, 1600));
    window.setTimeout(spawnMeteor, random(1800, 4200));
    scheduleMeteor();
});

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});
