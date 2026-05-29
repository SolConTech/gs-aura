/*
    AURA - Arquivo JavaScript Principal
    Fase 2: Funcionalidades de Interatividade
*/

// ========== MENU HAMBÚRGUER ==========
document.addEventListener('DOMContentLoaded', function() {
    const menuToggle = document.getElementById('menuToggle');
    const nav = document.getElementById('nav');

    // Verificar se os elementos existem
    if (menuToggle && nav) {
        // Toggle do menu ao clicar no botão hambúrguer
        menuToggle.addEventListener('click', function() {
            menuToggle.classList.toggle('active');
            nav.classList.toggle('active');
        });

        // Fechar menu ao clicar em um link de navegação
        const navLinks = nav.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                menuToggle.classList.remove('active');
                nav.classList.remove('active');
            });
        });

        // Fechar menu ao clicar fora dele (desktop)
        document.addEventListener('click', function(event) {
            const isClickInsideNav = nav.contains(event.target);
            const isClickOnToggle = menuToggle.contains(event.target);

            if (!isClickInsideNav && !isClickOnToggle && nav.classList.contains('active')) {
                menuToggle.classList.remove('active');
                nav.classList.remove('active');
            }
        });
    }
});

// ========== SMOOTH SCROLL PARA LINKS INTERNOS ==========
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

// ========== VALIDAÇÃO DO FORMULÁRIO DE CONTATO ==========
document.addEventListener('DOMContentLoaded', function() {
    const contactForm = document.getElementById('contactForm');

    if (!contactForm) {
        return;
    }

    const fields = {
        name: document.getElementById('name'),
        email: document.getElementById('email'),
        subject: document.getElementById('subject'),
        message: document.getElementById('message')
    };

    const errors = {
        name: document.getElementById('nameError'),
        email: document.getElementById('emailError'),
        subject: document.getElementById('subjectError'),
        message: document.getElementById('messageError')
    };

    const feedback = document.getElementById('formFeedback');

    function setError(fieldName, message) {
        fields[fieldName].classList.add('input-error');
        errors[fieldName].textContent = message;
    }

    function clearError(fieldName) {
        fields[fieldName].classList.remove('input-error');
        errors[fieldName].textContent = '';
    }

    function isValidEmail(email) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    }

    contactForm.addEventListener('submit', function(event) {
        event.preventDefault();

        let isValid = true;
        Object.keys(fields).forEach(clearError);
        feedback.textContent = '';
        feedback.className = 'form-feedback';

        if (fields.name.value.trim().length < 3) {
            setError('name', 'Informe um nome com pelo menos 3 caracteres.');
            isValid = false;
        }

        if (!isValidEmail(fields.email.value.trim())) {
            setError('email', 'Informe um e-mail válido.');
            isValid = false;
        }

        if (fields.subject.value === '') {
            setError('subject', 'Selecione um assunto.');
            isValid = false;
        }

        if (fields.message.value.trim().length < 10) {
            setError('message', 'Escreva uma mensagem com pelo menos 10 caracteres.');
            isValid = false;
        }

        if (!isValid) {
            feedback.textContent = 'Revise os campos destacados antes de enviar.';
            feedback.classList.add('form-feedback-error');
            return;
        }

        contactForm.reset();
        feedback.textContent = 'Mensagem validada com sucesso. Obrigado pelo contato!';
        feedback.classList.add('form-feedback-success');
    });
});

// ========== DASHBOARD ==========
document.addEventListener('DOMContentLoaded', function() {
    const dashboard = document.querySelector('.dashboard');
    if (!dashboard) return;

    // ----- Saudação dinâmica -----
    const greetingTitle = document.getElementById('greetingTitle');
    function updateGreeting() {
        const hour = new Date().getHours();
        let label = 'Bom dia';
        if (hour >= 12 && hour < 18) label = 'Boa tarde';
        else if (hour >= 18 || hour < 5) label = 'Boa noite';
        greetingTitle.textContent = label + ', Comandante.';
    }

    // ----- Relógio ao vivo -----
    const meses = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ'];
    const clockDate = document.getElementById('clockDate');
    const clockTime = document.getElementById('clockTime');
    const clockUtc = document.getElementById('clockUtc');
    const liveClock = document.getElementById('liveClock');
    const consoleClock = document.getElementById('consoleClock');
    const liveIndicator = document.getElementById('liveIndicator');
    const livePauseBtn = document.getElementById('livePauseBtn');
    let clockPaused = false;

    function pad(n) { return n < 10 ? '0' + n : '' + n; }

    function renderClock() {
        if (clockPaused) return;
        const now = new Date();
        const dateStr = now.getDate() + ' DE ' + meses[now.getMonth()] + '. DE ' + now.getFullYear();
        const timeStr = pad(now.getHours()) + ':' + pad(now.getMinutes());
        const utcStr = 'UTC ' + pad(now.getUTCHours()) + ':' + pad(now.getUTCMinutes());
        const fullTime = pad(now.getHours()) + ':' + pad(now.getMinutes()) + ':' + pad(now.getSeconds());
        if (clockDate) clockDate.textContent = dateStr;
        if (clockTime) clockTime.textContent = timeStr;
        if (clockUtc) clockUtc.textContent = utcStr;
        if (liveClock) liveClock.textContent = fullTime;
        if (consoleClock) consoleClock.textContent = fullTime;
    }

    updateGreeting();
    renderClock();
    setInterval(function() {
        renderClock();
        updateGreeting();
    }, 1000);

    if (livePauseBtn && liveIndicator) {
        livePauseBtn.addEventListener('click', function() {
            clockPaused = !clockPaused;
            livePauseBtn.textContent = clockPaused ? 'Retomar' : 'Pausar';
            liveIndicator.classList.toggle('is-paused', clockPaused);
        });
    }

    // ----- API local (assets/data/*.json) -----
    const API_BASE = 'assets/data/';

    function loadJSON(name) {
        return fetch(API_BASE + name + '.json', { cache: 'no-cache' })
            .then(res => {
                if (!res.ok) throw new Error('HTTP ' + res.status + ' em ' + name);
                return res.json();
            });
    }

    function escapeHtml(str) {
        return String(str).replace(/[&<>"']/g, c => ({
            '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
        }[c]));
    }

    const API_ERROR_HINT = ' <small>(rode o site via Live Server — fetch em <code>file://</code> é bloqueado pelo navegador).</small>';

    // ----- Seleção de cenário (carregada da API) -----
    const simEventsContainer = document.getElementById('simEvents');
    const selectedEventLabel = document.getElementById('selectedEventLabel');
    const simBannerTitle = document.getElementById('simBannerTitle');
    const simBannerText = document.getElementById('simBannerText');
    const membersCount = document.getElementById('membersCount');
    const responseLayersList = document.getElementById('responseLayersList');
    const responseLayersCount = document.getElementById('responseLayersCount');
    let currentEvent = null;
    let eventsData = [];
    let eventButtons = [];

    function applyEvent(idx) {
        const ev = eventsData[idx];
        if (!ev) return;
        eventButtons.forEach((b, i) => b.classList.toggle('is-active', i === idx));
        currentEvent = {
            id: ev.id,
            title: ev.title,
            text: ev.description,
            members: ev.members,
            stress: ev.baseStress,
            heart: ev.baseHeart,
            sleep: ev.baseSleep,
            signals: ev.signals || [],
            responseLayers: ev.responseLayers || []
        };
        if (selectedEventLabel) selectedEventLabel.textContent = currentEvent.title;
        if (simBannerTitle) simBannerTitle.textContent = 'Cenário selecionado: ' + currentEvent.title;
        if (simBannerText) simBannerText.textContent = currentEvent.text;
        if (membersCount) membersCount.textContent = currentEvent.members + ' pessoa' + (currentEvent.members > 1 ? 's' : '');
        if (responseLayersList && currentEvent.responseLayers.length) {
            responseLayersList.innerHTML = currentEvent.responseLayers
                .map(l => '<li>' + escapeHtml(l) + '</li>').join('');
        }
        if (responseLayersCount) {
            responseLayersCount.textContent = currentEvent.responseLayers.length + ' etapas';
        }
    }

    function loadEvents() {
        if (!simEventsContainer) return Promise.resolve();
        return loadJSON('simulator-events').then(data => {
            eventsData = data.events || [];
            if (!eventsData.length) throw new Error('Sem cenários na resposta da API');
            simEventsContainer.setAttribute('data-api-state', 'ok');
            simEventsContainer.innerHTML = '';
            eventButtons = [];
            eventsData.forEach((ev, idx) => {
                const btn = document.createElement('button');
                btn.type = 'button';
                btn.className = 'sim-event' + (idx === 0 ? ' is-active' : '');
                btn.dataset.eventId = ev.id;
                const strong = document.createElement('strong');
                strong.textContent = ev.title;
                const span = document.createElement('span');
                span.textContent = ev.description;
                btn.appendChild(strong);
                btn.appendChild(span);
                btn.addEventListener('click', () => applyEvent(idx));
                simEventsContainer.appendChild(btn);
                eventButtons.push(btn);
            });
            applyEvent(0);
        }).catch(err => {
            console.error('Falha ao carregar cenários:', err);
            simEventsContainer.setAttribute('data-api-state', 'error');
            simEventsContainer.innerHTML = '<p class="api-error">⚠ Não foi possível carregar os cenários da API.' + API_ERROR_HINT + '</p>';
            const startBtn = document.getElementById('simStartBtn');
            if (startBtn) {
                startBtn.disabled = true;
                startBtn.textContent = 'API indisponível';
            }
        });
    }
    loadEvents();

    // ----- Slider de intensidade -----
    const intensitySlider = document.getElementById('intensitySlider');
    const intensityValue = document.getElementById('intensityValue');
    if (intensitySlider && intensityValue) {
        intensitySlider.addEventListener('input', function() {
            intensityValue.textContent = intensitySlider.value + '%';
        });
    }

    // ----- Simulação -----
    const simStartBtn = document.getElementById('simStartBtn');
    const simStateBadge = document.getElementById('simStateBadge');
    const responseStateLabel = document.getElementById('responseStateLabel');
    const responseIndex = document.getElementById('responseIndex');
    const responseHint = document.getElementById('responseHint');
    const consoleTag = document.getElementById('consoleTag');
    const consoleTitle = document.getElementById('consoleTitle');
    const consoleMessage = document.getElementById('consoleMessage');
    const meterStress = document.getElementById('meterStress');
    const meterStressLabel = document.getElementById('meterStressLabel');
    const meterHeart = document.getElementById('meterHeart');
    const meterHeartLabel = document.getElementById('meterHeartLabel');
    const meterSleep = document.getElementById('meterSleep');
    const meterSleepLabel = document.getElementById('meterSleepLabel');
    const signalsLabel = document.getElementById('signalsLabel');
    const signalsBody = document.getElementById('signalsBody');

    // KPIs
    const kpiIndex = document.getElementById('kpiIndex');
    const kpiIndexStatus = document.getElementById('kpiIndexStatus');
    const kpiStress = document.getElementById('kpiStress');
    const kpiHeart = document.getElementById('kpiHeart');
    const kpiSleep = document.getElementById('kpiSleep');

    let simRunning = false;
    let simTimers = [];

    function setBadge(label, variant) {
        if (!simStateBadge) return;
        simStateBadge.classList.remove('sim-state-idle', 'sim-state-running', 'sim-state-done');
        simStateBadge.classList.add('sim-state-' + variant);
        simStateBadge.innerHTML = '<span class="sim-state-dot"></span> ' + label;
    }

    function setMeter(fillEl, labelEl, percent, unit) {
        if (!fillEl) return;
        const safe = Math.max(0, Math.min(100, percent));
        fillEl.style.width = safe + '%';
        fillEl.classList.remove('sim-meter-fill-blue', 'sim-meter-fill-yellow', 'sim-meter-fill-red');
        if (safe >= 70) fillEl.classList.add('sim-meter-fill-red');
        else if (safe >= 50) fillEl.classList.add('sim-meter-fill-yellow');
        else fillEl.classList.add('sim-meter-fill-blue');
        if (labelEl) labelEl.textContent = unit ? Math.round(percent) + unit : Math.round(percent) + '';
    }

    function clearSimTimers() {
        simTimers.forEach(t => clearTimeout(t));
        simTimers = [];
    }

    function resetSim() {
        clearSimTimers();
        simRunning = false;
        setBadge('Aguardando simulação', 'idle');
        if (responseStateLabel) responseStateLabel.textContent = 'Sem alertas';
        if (consoleTag) consoleTag.textContent = 'Sem alertas ativos';
        if (consoleTitle) consoleTitle.textContent = 'Monitoramento nominal';
        if (consoleMessage) consoleMessage.textContent = 'O app está aguardando um evento para iniciar a resposta operacional.';
        if (responseIndex) responseIndex.textContent = '80';
        if (responseHint) responseHint.textContent = 'Clique em iniciar simulação para ver o app detectar sinais, alterar indicadores e acionar as camadas de resposta.';
        setMeter(meterStress, meterStressLabel, 51, '%');
        setMeter(meterHeart, meterHeartLabel, 55, ' bpm');
        if (meterHeartLabel) meterHeartLabel.textContent = '78 bpm';
        setMeter(meterSleep, meterSleepLabel, 83, '/100');
        if (meterSleepLabel) meterSleepLabel.textContent = '83/100';
        if (signalsLabel) signalsLabel.textContent = 'Aguardando';
        if (signalsBody) signalsBody.textContent = 'A simulação revelará variações biométricas, gatilhos comunicacionais e oscilações de sono.';
        if (kpiIndex) kpiIndex.textContent = '80';
        if (kpiIndexStatus) kpiIndexStatus.textContent = 'Saudável';
        if (kpiStress) kpiStress.textContent = '51';
        if (kpiHeart) kpiHeart.textContent = '78';
        if (kpiSleep) kpiSleep.textContent = '80';
        if (simStartBtn) simStartBtn.textContent = 'Iniciar simulação';
    }

    function runSim() {
        if (!currentEvent || simRunning) return;
        simRunning = true;
        const intensity = intensitySlider ? parseInt(intensitySlider.value, 10) / 100 : 0.7;
        const stressTarget = Math.round(currentEvent.stress * (0.7 + intensity * 0.6));
        const heartTarget = Math.round(currentEvent.heart * (0.85 + intensity * 0.3));
        const sleepTarget = Math.max(40, Math.round(currentEvent.sleep * (1.1 - intensity * 0.35)));
        const indexTarget = Math.max(20, Math.round(80 - intensity * (stressTarget - 30)));

        setBadge('Simulação em curso', 'running');
        if (responseStateLabel) responseStateLabel.textContent = 'Em análise';
        if (simStartBtn) simStartBtn.textContent = 'Reiniciar simulação';

        // Etapa 1 — detecção
        simTimers.push(setTimeout(() => {
            if (consoleTag) consoleTag.textContent = 'Detecção em curso';
            if (consoleTitle) consoleTitle.textContent = 'Sinais biométricos elevados';
            if (consoleMessage) consoleMessage.textContent = 'AURA identificou variação fora do padrão associada a "' + currentEvent.title + '".';
            const signals = currentEvent.signals || [];
            if (signalsLabel) signalsLabel.textContent = signals.length + ' padrões detectados';
            if (signalsBody) signalsBody.textContent = signals.length
                ? signals.join(' · ')
                : 'Aumento de frequência cardíaca, queda de qualidade do sono e oscilação de tom comunicacional.';
            setMeter(meterStress, meterStressLabel, stressTarget, '%');
            setMeter(meterHeart, meterHeartLabel, (heartTarget / 130) * 100);
            if (meterHeartLabel) meterHeartLabel.textContent = heartTarget + ' bpm';
            if (kpiStress) kpiStress.textContent = stressTarget;
            if (kpiHeart) kpiHeart.textContent = heartTarget;
        }, 700));

        // Etapa 2 — resposta
        simTimers.push(setTimeout(() => {
            if (consoleTag) consoleTag.textContent = 'Resposta acionada';
            if (consoleTitle) consoleTitle.textContent = 'Aplicando camadas de resposta';
            if (consoleMessage) consoleMessage.textContent = 'Redução de estímulos e abertura de canal privado com membros impactados em andamento.';
            setMeter(meterSleep, meterSleepLabel, sleepTarget);
            if (meterSleepLabel) meterSleepLabel.textContent = sleepTarget + '/100';
            if (kpiSleep) kpiSleep.textContent = sleepTarget;
            if (responseIndex) responseIndex.textContent = indexTarget;
            if (kpiIndex) kpiIndex.textContent = indexTarget;
            if (kpiIndexStatus) {
                kpiIndexStatus.textContent = indexTarget >= 70 ? 'Saudável' : (indexTarget >= 50 ? 'Atenção' : 'Crítico');
            }
        }, 1800));

        // Etapa 3 — estabilização
        simTimers.push(setTimeout(() => {
            if (consoleTag) consoleTag.textContent = 'Estabilização';
            if (consoleTitle) consoleTitle.textContent = 'Tripulação retomando padrão nominal';
            if (consoleMessage) consoleMessage.textContent = 'Após as ações da AURA, indicadores começam a convergir para a faixa segura.';
            const recoveryStress = Math.round(stressTarget * 0.7);
            const recoveryHeart = Math.round(heartTarget * 0.9);
            const recoveryIndex = Math.min(85, indexTarget + 12);
            setMeter(meterStress, meterStressLabel, recoveryStress, '%');
            setMeter(meterHeart, meterHeartLabel, (recoveryHeart / 130) * 100);
            if (meterHeartLabel) meterHeartLabel.textContent = recoveryHeart + ' bpm';
            if (responseIndex) responseIndex.textContent = recoveryIndex;
            if (kpiIndex) kpiIndex.textContent = recoveryIndex;
            if (kpiStress) kpiStress.textContent = recoveryStress;
            if (kpiHeart) kpiHeart.textContent = recoveryHeart;
            if (kpiIndexStatus) kpiIndexStatus.textContent = recoveryIndex >= 70 ? 'Saudável' : 'Atenção';
            setBadge('Simulação concluída', 'done');
            if (responseStateLabel) responseStateLabel.textContent = 'Concluído';
            if (responseHint) responseHint.textContent = 'Cenário finalizado. Ajuste o cenário ou a intensidade e rode novamente.';
            simRunning = false;
        }, 3200));
    }

    if (simStartBtn) {
        simStartBtn.addEventListener('click', function() {
            if (simRunning) {
                resetSim();
                return;
            }
            if (currentEvent) {
                // Se já houve simulação concluída, reseta antes de rodar de novo
                if (simStartBtn.textContent === 'Reiniciar simulação') {
                    resetSim();
                    setTimeout(runSim, 200);
                } else {
                    runSim();
                }
            }
        });
    }

    // ----- Alertas (API) -----
    const alertListEl = document.getElementById('alertList');
    const alertIconMap = { wave: '∿', bolt: '⚡', alert: '⚠', heart: '♥' };

    function loadAlerts() {
        if (!alertListEl) return Promise.resolve();
        return loadJSON('alerts').then(data => {
            const alerts = data.alerts || [];
            alertListEl.setAttribute('data-api-state', 'ok');
            alertListEl.innerHTML = alerts.map(a => {
                const icon = alertIconMap[a.icon] || '∿';
                const sev = a.severity === 'critical' ? 'alert-critical' : 'alert-warning';
                return '<li class="alert-item ' + sev + '">'
                    + '<span class="alert-icon" aria-hidden="true">' + icon + '</span>'
                    + '<div class="alert-body"><strong>' + escapeHtml(a.title) + '</strong>'
                    + '<p>' + escapeHtml(a.message) + '</p></div>'
                    + '<time>' + escapeHtml(a.time) + '</time>'
                    + '</li>';
            }).join('');
        }).catch(err => {
            console.error('Falha ao carregar alertas:', err);
            alertListEl.setAttribute('data-api-state', 'error');
            alertListEl.innerHTML = '<li class="api-error">⚠ Não foi possível carregar os alertas.' + API_ERROR_HINT + '</li>';
        });
    }
    loadAlerts();

    // ----- Sugestões (API) -----
    const suggestListEl = document.getElementById('suggestList');
    const suggestIconMap = { pause: 'II', wave: '∿', link: '⊕', heart: '♥' };

    function markSuggestionApplied(btn) {
        btn.textContent = '✓';
        btn.style.color = '#2ee59d';
        btn.style.borderColor = 'rgba(46,229,157,0.5)';
        btn.style.background = 'rgba(46,229,157,0.15)';
    }

    function loadSuggestions() {
        if (!suggestListEl) return Promise.resolve();
        return loadJSON('suggestions').then(data => {
            const suggestions = data.suggestions || [];
            suggestListEl.setAttribute('data-api-state', 'ok');
            suggestListEl.innerHTML = suggestions.map(s => {
                const icon = suggestIconMap[s.icon] || '·';
                const accent = s.accent === 'violet' ? ' suggest-item-violet' : '';
                return '<li class="suggest-item' + accent + '">'
                    + '<span class="suggest-icon">' + icon + '</span>'
                    + '<div class="suggest-body"><strong>' + escapeHtml(s.title) + '</strong>'
                    + '<p>' + escapeHtml(s.description) + '</p></div>'
                    + '<button type="button" class="suggest-action" data-suggest-id="' + escapeHtml(s.id) + '" aria-label="Aplicar sugestão ' + escapeHtml(s.title) + '">→</button>'
                    + '</li>';
            }).join('');
            suggestListEl.querySelectorAll('.suggest-action').forEach(btn => {
                btn.addEventListener('click', () => markSuggestionApplied(btn));
            });
        }).catch(err => {
            console.error('Falha ao carregar sugestões:', err);
            suggestListEl.setAttribute('data-api-state', 'error');
            suggestListEl.innerHTML = '<li class="api-error">⚠ Não foi possível carregar as sugestões.' + API_ERROR_HINT + '</li>';
        });
    }
    loadSuggestions();

    // "Aplicar todas" — consulta os botões em tempo de clique (após o fetch popular)
    const applyAllBtn = document.getElementById('applyAllBtn');
    if (applyAllBtn) {
        applyAllBtn.addEventListener('click', function() {
            const actions = suggestListEl ? suggestListEl.querySelectorAll('.suggest-action') : [];
            if (!actions.length) return;
            actions.forEach(markSuggestionApplied);
            applyAllBtn.textContent = 'Todas aplicadas';
            applyAllBtn.disabled = true;
        });
    }

    // ----- Gráficos SVG -----
    const SVG_NS = 'http://www.w3.org/2000/svg';

    function svgEl(name, attrs) {
        const el = document.createElementNS(SVG_NS, name);
        if (attrs) Object.keys(attrs).forEach(k => el.setAttribute(k, attrs[k]));
        return el;
    }

    function buildAreaPath(points, baseY) {
        if (!points.length) return '';
        let d = 'M ' + points[0].x + ' ' + baseY;
        d += ' L ' + points.map(p => p.x + ' ' + p.y).join(' L ');
        d += ' L ' + points[points.length - 1].x + ' ' + baseY + ' Z';
        return d;
    }

    function buildLinePath(points) {
        if (!points.length) return '';
        return 'M ' + points.map(p => p.x + ' ' + p.y).join(' L ');
    }

    function renderLineChart(container, options) {
        const W = 600;
        const H = 240;
        const padL = 40, padR = 10, padT = 16, padB = 28;
        const innerW = W - padL - padR;
        const innerH = H - padT - padB;

        const svg = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, preserveAspectRatio: 'none' });

        // Gradientes
        const defs = svgEl('defs');
        ['blue', 'yellow'].forEach((color, idx) => {
            const grad = svgEl('linearGradient', {
                id: 'chart-area-' + color,
                x1: '0', y1: '0', x2: '0', y2: '1'
            });
            const stops = color === 'blue'
                ? [['0%', '#60a5fa', '0.35'], ['100%', '#60a5fa', '0']]
                : [['0%', '#facc15', '0.25'], ['100%', '#facc15', '0']];
            stops.forEach(s => {
                grad.appendChild(svgEl('stop', { offset: s[0], 'stop-color': s[1], 'stop-opacity': s[2] }));
            });
            defs.appendChild(grad);
        });
        svg.appendChild(defs);

        // Eixo Y (linhas + labels)
        const yMin = options.yMin;
        const yMax = options.yMax;
        const yTicks = options.yTicks;
        yTicks.forEach(t => {
            const y = padT + innerH - ((t - yMin) / (yMax - yMin)) * innerH;
            svg.appendChild(svgEl('line', {
                x1: padL, y1: y, x2: W - padR, y2: y,
                class: 'chart-grid-line'
            }));
            const label = svgEl('text', {
                x: padL - 8, y: y + 3,
                class: 'chart-axis-label',
                'text-anchor': 'end'
            });
            label.textContent = t;
            svg.appendChild(label);
        });

        // Eixo X (labels)
        const xLabels = options.xLabels;
        xLabels.forEach((lbl, i) => {
            const x = padL + (i / (xLabels.length - 1)) * innerW;
            const text = svgEl('text', {
                x: x, y: H - 8,
                class: 'chart-axis-label',
                'text-anchor': 'middle'
            });
            text.textContent = lbl;
            svg.appendChild(text);
        });

        // Mapeia série -> coordenadas
        function mapSeries(values) {
            return values.map((v, i) => ({
                x: padL + (i / (values.length - 1)) * innerW,
                y: padT + innerH - ((v - yMin) / (yMax - yMin)) * innerH,
                v: v
            }));
        }

        // Séries
        options.series.forEach(serie => {
            const pts = mapSeries(serie.values);
            if (serie.area) {
                svg.appendChild(svgEl('path', {
                    d: buildAreaPath(pts, padT + innerH),
                    class: 'chart-area-' + serie.color
                }));
            }
            svg.appendChild(svgEl('path', {
                d: buildLinePath(pts),
                class: 'chart-line chart-line-' + serie.color
            }));
        });

        // Tooltip fixo (se fornecido)
        if (options.tooltip) {
            const tp = options.tooltip;
            const primaryPts = mapSeries(options.series[0].values);
            const idx = Math.min(primaryPts.length - 1, Math.max(0, tp.index));
            const point = primaryPts[idx];

            svg.appendChild(svgEl('line', {
                x1: point.x, y1: padT, x2: point.x, y2: padT + innerH,
                class: 'chart-cursor-line'
            }));

            // Caixa de tooltip
            const boxW = 156, boxH = 50;
            let boxX = point.x - boxW - 12;
            if (boxX < padL) boxX = point.x + 12;
            const boxY = Math.max(padT, point.y - boxH / 2);

            svg.appendChild(svgEl('rect', {
                x: boxX, y: boxY, width: boxW, height: boxH,
                rx: 6, ry: 6,
                class: 'chart-tooltip'
            }));
            const tTime = svgEl('text', {
                x: boxX + 14, y: boxY + 20,
                class: 'chart-tooltip-time'
            });
            tTime.textContent = tp.time;
            svg.appendChild(tTime);
            const tVal = svgEl('text', {
                x: boxX + 14, y: boxY + 38,
                class: 'chart-tooltip-value'
            });
            tVal.textContent = tp.label + ' : ' + tp.value;
            svg.appendChild(tVal);

            // Ponto no cursor
            svg.appendChild(svgEl('circle', {
                cx: point.x, cy: point.y, r: 5,
                class: 'chart-cursor-dot'
            }));
        }

        container.innerHTML = '';
        container.appendChild(svg);
    }

    // Gráficos carregados da API (timeseries.json)
    function loadCharts() {
        const indexChart = document.querySelector('[data-chart="index"]');
        const bioChart = document.querySelector('[data-chart="bio"]');
        if (!indexChart && !bioChart) return Promise.resolve();
        return loadJSON('timeseries').then(data => {
            if (indexChart && data.index) {
                renderLineChart(indexChart, {
                    yMin: data.index.yMin,
                    yMax: data.index.yMax,
                    yTicks: data.index.yTicks,
                    xLabels: data.index.xLabels,
                    series: [{ values: data.index.values, color: 'blue', area: true }],
                    tooltip: data.index.tooltip
                });
            }
            if (bioChart && data.bio) {
                renderLineChart(bioChart, {
                    yMin: data.bio.yMin,
                    yMax: data.bio.yMax,
                    yTicks: data.bio.yTicks,
                    xLabels: data.bio.xLabels,
                    series: (data.bio.series || []).map(s => ({
                        values: s.values, color: s.color, area: false
                    }))
                });
            }
        }).catch(err => {
            console.error('Falha ao carregar séries temporais:', err);
            [indexChart, bioChart].forEach(el => {
                if (!el) return;
                el.setAttribute('data-api-state', 'error');
                el.innerHTML = '<p class="api-error">⚠ Não foi possível carregar a série temporal.' + API_ERROR_HINT + '</p>';
            });
        });
    }
    loadCharts();

    // ----- Countdown janela de comunicação -----
    const cdHours = document.getElementById('cdHours');
    const cdMinutes = document.getElementById('cdMinutes');
    const cdSeconds = document.getElementById('cdSeconds');
    if (cdHours && cdMinutes && cdSeconds) {
        let cdTotal = (1 * 3600) + (3 * 60) + 45;
        function renderCountdown() {
            const h = Math.floor(cdTotal / 3600);
            const m = Math.floor((cdTotal % 3600) / 60);
            const s = cdTotal % 60;
            cdHours.textContent = pad(h);
            cdMinutes.textContent = pad(m);
            cdSeconds.textContent = pad(s);
        }
        renderCountdown();
        setInterval(() => {
            cdTotal = cdTotal > 0 ? cdTotal - 1 : (2 * 3600);
            renderCountdown();
        }, 1000);
    }
});
