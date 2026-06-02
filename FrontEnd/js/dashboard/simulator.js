document.addEventListener('DOMContentLoaded', function() {
    const dashboard = document.querySelector('.dashboard');
    if (!dashboard) return;

    const dashboardModules = window.AuraDashboard || {};
    const clockModule = dashboardModules.clock || {};
    const ticksModule = dashboardModules.ticks || {};
    const environmentModule = dashboardModules.environment || {};
    const crewModule = dashboardModules.crew || {};
    const chartModule = dashboardModules.charts || {};

    if (clockModule.init) clockModule.init();
    if (environmentModule.initVideo) environmentModule.initVideo();
    if (ticksModule.hydrateDataFills) ticksModule.hydrateDataFills(dashboard);

    const pad = clockModule.pad || function(n) { return n < 10 ? '0' + n : '' + n; };
    const setFill = ticksModule.setFill || function(el, pct) { if (el) el.style.width = pct + '%'; };
    const nextLiveValue = ticksModule.nextLiveValue || function(current, target, amp, min, max) {
        const noise = (Math.random() - 0.5) * amp;
        const pull = (target - current) * 0.03;
        return Math.max(min, Math.min(max, current + noise + pull));
    };
    const isDashboardPaused = function() {
        return clockModule.isPaused ? clockModule.isPaused() : false;
    };

    // ----- API local (assets/data/*.json) -----
    const auraApi = window.AuraAPI || {};
    const loadJSON = auraApi.loadJSON;
    const getAlerts = auraApi.getAlerts || function() { return loadJSON('alerts'); };
    const getCrew = auraApi.getCrew || function() { return loadJSON('crew'); };
    const getSimulatorEvents = auraApi.getSimulatorEvents || function() { return loadJSON('simulator-events'); };
    const getSuggestions = auraApi.getSuggestions || function() { return loadJSON('suggestions'); };
    const getTimeseries = auraApi.getTimeseries || function() { return loadJSON('timeseries'); };

    const escapeHtml = auraApi.escapeHtml || function(str) {
        return String(str).replace(/[&<>"']/g, c => ({
            '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
        }[c]));
    };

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
        return getSimulatorEvents().then(data => {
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
                btn.setAttribute('aria-label', 'Selecionar cenário: ' + ev.title);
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
            console.warn('Falha ao carregar cenários:', err);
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
    if (intensitySlider) {
        function updateIntensitySlider() {
            const min = parseInt(intensitySlider.min, 10) || 0;
            const max = parseInt(intensitySlider.max, 10) || 100;
            const value = parseInt(intensitySlider.value, 10) || min;
            const percent = ((value - min) / (max - min)) * 100;
            intensitySlider.style.setProperty('--sim-slider-fill', percent + '%');
            if (intensityValue) intensityValue.textContent = value + '%';
        }

        updateIntensitySlider();
        intensitySlider.addEventListener('input', updateIntensitySlider);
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
    let simModalOpen = false;
    let lastModalStage = 0;
    let videoSwapTimer = null;

    const simModal = document.getElementById('simModal');
    const simModalBody = document.getElementById('simModalBody');
    const simModalClose = document.getElementById('simModalClose');
    const simModalBackdrop = document.getElementById('simModalBackdrop');
    const simModalReset = document.getElementById('simModalReset');
    const simModalStepLabel = document.getElementById('simModalStepLabel');
    const simModalRisk = document.getElementById('simModalRisk');
    const simModalProgress = document.getElementById('simModalProgress');
    const simModalMode = document.getElementById('simModalMode');
    const simModalMessage = document.getElementById('simModalMessage');
    const simModalDetail = document.getElementById('simModalDetail');
    const simModalIntensity = document.getElementById('simModalIntensity');
    const simModalStress = document.getElementById('simModalStress');
    const simModalHabitat = document.getElementById('simModalHabitat');
    const simModalTimeline = document.getElementById('simModalTimeline');
    const simModalVideo = document.getElementById('simModalVideo');
    const simModalVideoSource = document.getElementById('simModalVideoSource');
    const simModalFeedBadge = document.getElementById('simModalFeedBadge');
    const simModalFeed = document.querySelector('.sim-modal-feed');
    const simModalBrand = document.getElementById('simModalBrand');

    function setBadge(label, variant) {
        if (!simStateBadge) return;
        simStateBadge.classList.remove('sim-state-idle', 'sim-state-running', 'sim-state-done');
        simStateBadge.classList.add('sim-state-' + variant);
        simStateBadge.innerHTML = '<span class="sim-state-dot"></span> ' + label;
    }

    function setMeter(fillEl, labelEl, percent, unit) {
        if (!fillEl) return;
        const safe = Math.max(0, Math.min(100, percent));
            setFill(fillEl, safe);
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
        lastModalStage = 0;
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
        applyModalStage(0, {
            intensity: intensitySlider ? parseInt(intensitySlider.value, 10) : 70,
            stress: 51,
            habitat: 'Nominal'
        });
    }

    function applyModalStage(step, metrics) {
        lastModalStage = step;
        const stages = [
            {
                mode: 'Estado nominal',
                risk: 'Baixo',
                riskClass: '',
                message: 'Tripulação em equilíbrio operacional.',
                detail: 'Operação estável, evento sob controle e intensidade inicial calibrada para a leitura atual do Dashboard.',
                habitat: 'Nominal'
            },
            {
                mode: 'Detecção de anomalia',
                risk: 'Médio',
                riskClass: 'is-watch',
                message: 'AURA detectou queda de estabilidade emocional e aumento de carga cognitiva.',
                detail: currentEvent ? currentEvent.text : 'Sinais biométricos, comportamentais e ambientais indicam risco preventivo.',
                habitat: 'Atenção'
            },
            {
                mode: 'Resposta adaptativa',
                risk: 'Alto',
                riskClass: 'is-critical',
                message: 'Camadas adaptativas ativadas para reduzir estímulos e proteger a tomada de decisão.',
                detail: 'Iluminação, ruído, notificações e pausa cognitiva entram em ajuste progressivo pelo motor de resposta adaptativa.',
                habitat: 'Adaptativo'
            },
            {
                mode: 'Recuperação monitorada',
                risk: 'Controlado',
                riskClass: 'is-watch',
                message: 'Resposta inicial concluída. Tripulação em recuperação monitorada.',
                detail: 'Indicadores retornam parcialmente à zona segura e a linha do tempo fica registrada para análise da missão.',
                habitat: 'Recuperação'
            },
            {
                mode: 'Encerramento da simulação',
                risk: 'Concluído',
                riskClass: '',
                message: 'AURA concluiu o ciclo de resposta adaptativa.',
                detail: 'O habitat encerra a simulação com registro da resposta, recuperação monitorada e estabilidade operacional preservada.',
                habitat: 'Concluído'
            }
        ];
        const stage = stages[step] || stages[0];
        const videoStages = [
            {
                src: 'assets/media/videos/simulacao1.mp4',
                state: 'nominal',
                feed: 'Nominal'
            },
            {
                src: 'assets/media/videos/simulacao2.mp4',
                state: 'alert',
                feed: 'Alerta'
            },
            {
                src: 'assets/media/videos/simulacao3.mp4',
                state: 'alert',
                feed: 'Resposta ativa'
            },
            {
                src: 'assets/media/videos/simulacao3.mp4',
                state: 'recovery',
                feed: 'Recuperação'
            },
            {
                src: 'assets/media/videos/simulacao4.mp4',
                state: 'closing',
                feed: 'AURA'
            }
        ];
        const videoStage = videoStages[step] || videoStages[0];
        const intensity = metrics && typeof metrics.intensity === 'number' ? metrics.intensity : (intensitySlider ? parseInt(intensitySlider.value, 10) : 70);
        const stress = metrics && typeof metrics.stress === 'number' ? metrics.stress : 51;
        const habitat = metrics && metrics.habitat ? metrics.habitat : stage.habitat;

        if (simModalStepLabel) simModalStepLabel.textContent = step >= 4 ? 'Encerramento' : 'Etapa ' + (step + 1) + ' de 4';
        if (simModalRisk) {
            simModalRisk.classList.remove('is-watch', 'is-critical');
            if (stage.riskClass) simModalRisk.classList.add(stage.riskClass);
            simModalRisk.textContent = stage.risk;
        }
        if (simModalProgress) simModalProgress.style.width = Math.min(100, (step + 1) * 25) + '%';
        if (simModalMode) simModalMode.textContent = stage.mode;
        if (simModalMessage) simModalMessage.textContent = stage.message;
        if (simModalDetail) simModalDetail.textContent = stage.detail;
        if (simModalIntensity) simModalIntensity.textContent = Math.round(intensity) + '%';
        if (simModalStress) simModalStress.textContent = Math.round(stress) + '%';
        if (simModalHabitat) simModalHabitat.textContent = habitat;
        if (simModalFeed) {
            simModalFeed.classList.toggle('is-alert', videoStage.state === 'alert');
            simModalFeed.classList.toggle('is-recovery', videoStage.state === 'recovery');
            simModalFeed.classList.toggle('is-closing', videoStage.state === 'closing');
        }
        if (simModalBrand) simModalBrand.setAttribute('aria-hidden', videoStage.state === 'closing' ? 'false' : 'true');
        if (simModalFeedBadge) simModalFeedBadge.textContent = videoStage.feed;
        if (simModalVideo && simModalVideoSource && simModalVideoSource.getAttribute('src') !== videoStage.src) {
            if (videoSwapTimer) clearTimeout(videoSwapTimer);
            if (simModalFeed) simModalFeed.classList.add('is-switching');
            videoSwapTimer = setTimeout(function() {
                simModalVideoSource.setAttribute('src', videoStage.src);
                simModalVideo.load();
                simModalVideo.oncanplay = function() {
                    if (simModalFeed) simModalFeed.classList.remove('is-switching');
                    simModalVideo.oncanplay = null;
                };
                simModalVideo.play().catch(function() {
                    if (simModalFeed) simModalFeed.classList.remove('is-switching');
                });
            }, 220);
        }
        if (simModalTimeline) {
            simModalTimeline.querySelectorAll('li').forEach(item => {
                const itemStep = parseInt(item.getAttribute('data-step'), 10);
                item.classList.toggle('is-done', itemStep <= step);
                item.classList.toggle('is-current', itemStep === step);
            });
        }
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
        applyModalStage(0, { intensity: intensity * 100, stress: 51, habitat: 'Nominal' });

        // Etapa 1 — detecção
        simTimers.push(setTimeout(() => {
            applyModalStage(1, { intensity: intensity * 100, stress: stressTarget, habitat: 'Atenção' });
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
        }, 2500));

        // Etapa 2 — resposta
        simTimers.push(setTimeout(() => {
            applyModalStage(2, { intensity: intensity * 100, stress: stressTarget, habitat: 'Adaptativo' });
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
        }, 6000));

        // Etapa 3 — estabilização
        simTimers.push(setTimeout(() => {
            if (consoleTag) consoleTag.textContent = 'Estabilização';
            if (consoleTitle) consoleTitle.textContent = 'Tripulação retomando padrão nominal';
            if (consoleMessage) consoleMessage.textContent = 'Após as ações da AURA, indicadores começam a convergir para a faixa segura.';
            const recoveryStress = Math.round(stressTarget * 0.7);
            const recoveryHeart = Math.round(heartTarget * 0.9);
            const recoveryIndex = Math.min(85, indexTarget + 12);
            applyModalStage(3, { intensity: intensity * 100, stress: recoveryStress, habitat: 'Recuperação' });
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
        }, 10000));

        // Encerramento visual: reforça marca e slogan depois da recuperação.
        simTimers.push(setTimeout(() => {
            applyModalStage(4, { intensity: intensity * 100, stress: Math.round(stressTarget * 0.7), habitat: 'Concluído' });
        }, 12800));
    }

    function openSimModal() {
        if (!simModal) return;
        simModalOpen = true;
        simModal.hidden = false;
        document.body.classList.add('sim-modal-lock');
        if (simStartBtn) simStartBtn.classList.add('is-active');
        applyModalStage(lastModalStage, {
            intensity: intensitySlider ? parseInt(intensitySlider.value, 10) : 70,
            stress: lastModalStage ? parseInt(meterStressLabel ? meterStressLabel.textContent : '51', 10) || 51 : 51
        });
        if (simModalClose) simModalClose.focus();
    }

    function closeSimModal() {
        if (!simModal || simModal.hidden) return;
        simModalOpen = false;
        simModal.hidden = true;
        document.body.classList.remove('sim-modal-lock');
        if (simStartBtn) simStartBtn.classList.remove('is-active');
        if (simStartBtn) simStartBtn.focus();
    }

    if (simModalClose) simModalClose.addEventListener('click', closeSimModal);
    if (simModalBackdrop) simModalBackdrop.addEventListener('click', closeSimModal);
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') closeSimModal();
    });
    if (simModalReset) {
        simModalReset.addEventListener('click', function() {
            resetSim();
            setTimeout(runSim, 120);
        });
    }

    if (simStartBtn) {
        simStartBtn.addEventListener('click', function() {
            if (simModalOpen) return;
            if (currentEvent) {
                // Se já houve simulação concluída, reseta antes de rodar de novo
                if (simStartBtn.textContent === 'Reiniciar simulação') {
                    resetSim();
                    setTimeout(runSim, 200);
                } else {
                    runSim();
                }
                openSimModal();
            }
        });
    }

    // ----- Alertas (API) -----
    const alertListEl = document.getElementById('alertList');
    const alertIconMap = { wave: '∿', bolt: '⚡', alert: '⚠', heart: '♥' };

    function loadAlerts() {
        if (!alertListEl) return Promise.resolve();
        return getAlerts().then(data => {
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
            console.warn('Falha ao carregar alertas:', err);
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
        btn.classList.add('is-applied');
        btn.setAttribute('aria-label', 'Sugestão aplicada');
    }

    function loadSuggestions() {
        if (!suggestListEl) return Promise.resolve();
        return getSuggestions().then(data => {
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
            console.warn('Falha ao carregar sugestões:', err);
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

    // ----- Tripulação (API) -----
    const crewGridEl = document.getElementById('crewGrid');
    const crewCountStable = document.getElementById('crewCountStable');
    const crewCountWatch = document.getElementById('crewCountWatch');
    const crewCountCritical = document.getElementById('crewCountCritical');

    const stressBarColor = crewModule.stressBarColor || function(pct) {
        if (pct >= 70) return 'crew-bar-red';
        if (pct >= 50) return 'crew-bar-yellow';
        return 'crew-bar-blue';
    };

    const heartBarColor = crewModule.heartBarColor || function(bpm) {
        if (bpm >= 90) return 'crew-bar-red';
        if (bpm >= 75) return 'crew-bar-yellow';
        return 'crew-bar-blue';
    };

    const heartBarPct = crewModule.heartBarPercent || function(bpm) {
        // Normaliza ~30..130 bpm → 0..100%
        return Math.max(0, Math.min(100, ((bpm - 30) / 100) * 100));
    };

    // Geração determinística de histórico de estresse (24h) por tripulante.
    function seededRandomFactory(seed) {
        let s = 0;
        for (let i = 0; i < seed.length; i++) s = (s * 131 + seed.charCodeAt(i)) % 2147483647;
        if (s <= 0) s += 2147483646;
        return function() {
            s = (s * 16807) % 2147483647;
            return s / 2147483647;
        };
    }

    function generateStressHistory24h(memberId, baseStress) {
        const rnd = seededRandomFactory(memberId + ':stress');
        const values = [];
        let v = Math.max(20, Math.min(85, baseStress * 0.85 + (rnd() - 0.5) * 10));
        for (let i = 0; i < 24; i++) {
            const drift = (baseStress - v) * 0.08;
            const noise = (rnd() - 0.5) * 14;
            v = Math.max(8, Math.min(96, v + drift + noise));
            values.push(v);
        }
        values[values.length - 1] = baseStress;
        return values;
    }

    function computeStressTrend(values) {
        const tail = values.slice(-6);
        const head = values.slice(0, 6);
        const avg = arr => arr.reduce((a, b) => a + b, 0) / arr.length;
        const diff = avg(tail) - avg(head);
        if (diff > 5) return { label: 'Aumentando', symbol: '↑', mod: 'up' };
        if (diff < -5) return { label: 'Diminuindo', symbol: '↓', mod: 'down' };
        return { label: 'Estável', symbol: '→', mod: 'flat' };
    }

    function buildSparklineSVG(values, trendMod) {
        const W = 220, H = 56;
        const padT = 6, padB = 6, padL = 4, padR = 4;
        const innerW = W - padL - padR;
        const innerH = H - padT - padB;
        const min = Math.min.apply(null, values);
        const max = Math.max.apply(null, values);
        const range = (max - min) || 1;
        const pts = values.map((v, i) => {
            const x = padL + (i / (values.length - 1)) * innerW;
            const y = padT + innerH - ((v - min) / range) * innerH;
            return x.toFixed(1) + ',' + y.toFixed(1);
        });
        const lineD = 'M ' + pts.join(' L ');
        const areaD = lineD
            + ' L ' + (W - padR).toFixed(1) + ',' + (H - padB).toFixed(1)
            + ' L ' + padL.toFixed(1) + ',' + (H - padB).toFixed(1) + ' Z';
        const lastIdx = values.length - 1;
        const last = pts[lastIdx].split(',');
        return ''
            + '<svg class="crew-spark crew-spark-' + trendMod + '" viewBox="0 0 ' + W + ' ' + H + '" '
            +   'preserveAspectRatio="none" aria-hidden="true">'
            +   '<path class="crew-spark-area" d="' + areaD + '"></path>'
            +   '<path class="crew-spark-line" d="' + lineD + '"></path>'
            +   '<circle class="crew-spark-dot" cx="' + last[0] + '" cy="' + last[1] + '" r="2.6"></circle>'
            + '</svg>';
    }

    const PSY_NOTES = {
        stable:   'Resposta emocional dentro do esperado. Sono regular nas últimas 72h. Manter rotina circadiana.',
        watch:    'Leve irritabilidade comunicacional detectada. Recomendada pausa cognitiva de 30 min antes do próximo ciclo.',
        alert:    'Padrões de sobrecarga emocional. Sessão privada agendada na próxima janela de descanso.',
        critical: 'Sinais de exaustão sustentada. Intervenção psicológica ativa via canal privado seguro.'
    };

    const AURA_ACTIONS = {
        stable:   'Manter monitoramento contínuo',
        watch:    'Reduzir carga cognitiva por 2h',
        alert:    'Sessão de relaxamento guiado',
        critical: 'Acionar protocolo de contenção emocional'
    };

    const CREW_ACTIVITY = {
        stable:   'Operação nominal',
        watch:    'Descanso ativo',
        alert:    'Pausa cognitiva',
        critical: 'Suporte ativo'
    };

    function buildCrewBack(member) {
        const level = member.status.level;
        const history = generateStressHistory24h(member.id, member.vitals.stressPct);
        const trend = computeStressTrend(history);
        const sparkline = buildSparklineSVG(history, trend.mod);
        const note = PSY_NOTES[level] || PSY_NOTES.stable;
        const action = AURA_ACTIONS[level] || AURA_ACTIONS.stable;

        return ''
            + '<div class="crew-back-section">'
            +   '<span class="crew-back-eyebrow">Estresse · últimas 24h</span>'
            +   '<div class="crew-spark-wrap">' + sparkline + '</div>'
            +   '<span class="crew-trend crew-trend-' + trend.mod + '">'
            +     '<span class="crew-trend-arrow">' + trend.symbol + '</span>'
            +     '<span>' + trend.label + '</span>'
            +   '</span>'
            + '</div>'
            + '<div class="crew-back-section">'
            +   '<span class="crew-back-eyebrow">Última nota da psicóloga</span>'
            +   '<p class="crew-back-note">' + escapeHtml(note) + '</p>'
            + '</div>'
            + '<div class="crew-back-section crew-back-action">'
            +   '<span class="crew-back-eyebrow">Ação recomendada AURA</span>'
            +   '<strong class="crew-back-action-text">' + escapeHtml(action) + '</strong>'
            +   '<a class="crew-back-link" href="tripulante.html">Abrir perfil biométrico</a>'
            + '</div>';
    }

    let liveCrewState = [];

    function renderCrew(members) {
        if (!crewGridEl) return;
        crewGridEl.setAttribute('data-api-state', 'ok');
        crewGridEl.innerHTML = members.map(m => {
            const v = m.vitals;
            const stressColor = stressBarColor(v.stressPct);
            const stressPulse = v.stressPct > 60 ? ' crew-bar-pulse' : '';
            const hPct = heartBarPct(v.heartBpm).toFixed(0);
            const hColor = heartBarColor(v.heartBpm);
            const cid = escapeHtml(m.id);
            return ''
                + '<article class="crew-card" data-crew-id="' + cid + '" tabindex="0" role="button" aria-pressed="false" aria-label="Detalhes de ' + escapeHtml(m.name) + '">'
                +   '<div class="crew-card-inner">'
                +     '<div class="crew-card-face crew-card-front">'
                +       '<header class="crew-card-head">'
                +         '<img src="assets/media/avatars/' + escapeHtml(m.avatar) + '" alt="' + escapeHtml(m.name) + '" class="crew-avatar">'
                +         '<div class="crew-id">'
                +           '<span class="crew-code">' + escapeHtml(m.id) + '</span>'
                +           '<h4>' + escapeHtml(m.name) + '</h4>'
                +           '<p>' + escapeHtml(m.role) + '</p>'
                +         '</div>'
                +         '<span class="crew-status crew-status-' + escapeHtml(m.status.level) + '">' + escapeHtml(m.status.label) + '</span>'
                +       '</header>'
                +       '<p class="crew-mood"><span class="crew-mood-dot crew-mood-' + escapeHtml(m.mood.level) + '"></span>Humor: <strong>' + escapeHtml(m.mood.label) + '</strong></p>'
                +       '<div class="crew-metric">'
                +         '<span class="crew-metric-row"><span>Estresse</span><span data-crew-field="stressLabel">' + v.stressPct + '%</span></span>'
                +         '<div class="crew-bar"><span class="crew-bar-fill ' + stressColor + stressPulse + '" data-crew-field="stressBar" data-fill="' + v.stressPct + '"></span></div>'
                +       '</div>'
                +       '<div class="crew-metric">'
                +         '<span class="crew-metric-row"><span>Qualidade do sono</span><span data-crew-field="sleepLabel">' + escapeHtml(v.sleepHours) + ' · ' + v.sleepScore + '/100</span></span>'
                +         '<div class="crew-bar"><span class="crew-bar-fill crew-bar-yellow" data-crew-field="sleepBar" data-fill="' + v.sleepScore + '"></span></div>'
                +       '</div>'
                +       '<div class="crew-metric">'
                +         '<span class="crew-metric-row"><span>Frequência cardíaca</span><span data-crew-field="heartLabel">' + v.heartBpm + ' bpm</span></span>'
                +         '<div class="crew-bar"><span class="crew-bar-fill ' + hColor + '" data-crew-field="heartBar" data-fill="' + hPct + '"></span></div>'
                +       '</div>'
                +       '<div class="crew-foot">'
                +         '<span class="crew-foot-status">'
                +           '<span class="crew-foot-dot crew-foot-dot-' + escapeHtml(m.status.level) + '" aria-hidden="true"></span>'
                +           '<span class="crew-foot-text">'
                +             '<span class="crew-foot-eyebrow">Atividade</span>'
                +             '<strong>' + escapeHtml(CREW_ACTIVITY[m.status.level] || CREW_ACTIVITY.stable) + '</strong>'
                +           '</span>'
                +         '</span>'
                +         '<span class="crew-foot-hint" aria-hidden="true">'
                +           '<span class="crew-foot-hint-icon">⤾</span>'
                +           '<span>detalhes</span>'
                +         '</span>'
                +       '</div>'
                +     '</div>'
                +     '<div class="crew-card-face crew-card-back">'
                +       '<header class="crew-back-head">'
                +         '<div>'
                +           '<span class="crew-code">' + escapeHtml(m.id) + '</span>'
                +           '<h4>' + escapeHtml(m.name) + '</h4>'
                +         '</div>'
                +         '<span class="crew-status crew-status-' + escapeHtml(m.status.level) + '">' + escapeHtml(m.status.label) + '</span>'
                +       '</header>'
                +       buildCrewBack(m)
                +     '</div>'
                +   '</div>'
                + '</article>';
        }).join('');

        // Resumo: Estáveis · Em atenção · Críticos
        let stable = 0, watch = 0, critical = 0;
        members.forEach(m => {
            const lvl = m.status.level;
            if (lvl === 'stable') stable++;
            else if (lvl === 'critical') critical++;
            else watch++;
        });
        if (crewCountStable) crewCountStable.textContent = stable;
        if (crewCountWatch) crewCountWatch.textContent = watch;
        if (crewCountCritical) crewCountCritical.textContent = critical;
        if (ticksModule.hydrateDataFills) ticksModule.hydrateDataFills(crewGridEl);

        // Snapshot vivo: guarda valores-base e refs para o tick lento
        liveCrewState = members.map(m => {
            const card = crewGridEl.querySelector('[data-crew-id="' + m.id + '"]');
            if (!card) return null;
            return {
                id: m.id,
                baseStress: m.vitals.stressPct,
                baseHeart: m.vitals.heartBpm,
                baseSleep: m.vitals.sleepScore,
                sleepHours: m.vitals.sleepHours,
                stress: m.vitals.stressPct,
                heart: m.vitals.heartBpm,
                sleep: m.vitals.sleepScore,
                refs: {
                    stressLabel: card.querySelector('[data-crew-field="stressLabel"]'),
                    stressBar:   card.querySelector('[data-crew-field="stressBar"]'),
                    sleepLabel:  card.querySelector('[data-crew-field="sleepLabel"]'),
                    sleepBar:    card.querySelector('[data-crew-field="sleepBar"]'),
                    heartLabel:  card.querySelector('[data-crew-field="heartLabel"]'),
                    heartBar:    card.querySelector('[data-crew-field="heartBar"]')
                }
            };
        }).filter(Boolean);
    }

    function loadCrew() {
        if (!crewGridEl) return Promise.resolve();
        return getCrew().then(data => {
            const members = data.members || [];
            if (!members.length) throw new Error('Sem tripulantes na resposta');
            renderCrew(members);
        }).catch(err => {
            console.warn('Falha ao carregar tripulação:', err);
            crewGridEl.setAttribute('data-api-state', 'error');
            crewGridEl.innerHTML = '<p class="api-error">⚠ Não foi possível carregar a tripulação da API.' + API_ERROR_HINT + '</p>';
        });
    }
    loadCrew();

    // Flip 3D: clique/teclado em qualquer card vira o cartão (botão interno não dispara).
    if (crewGridEl) {
        function toggleCardFlip(card) {
            const flipped = card.classList.toggle('is-flipped');
            card.setAttribute('aria-pressed', flipped ? 'true' : 'false');
        }
        crewGridEl.addEventListener('click', function(e) {
            const card = e.target.closest('.crew-card');
            if (!card || !crewGridEl.contains(card)) return;
            toggleCardFlip(card);
        });
        crewGridEl.addEventListener('keydown', function(e) {
            if (e.key !== 'Enter' && e.key !== ' ') return;
            const card = e.target.closest('.crew-card');
            if (!card || e.target !== card) return;
            e.preventDefault();
            toggleCardFlip(card);
        });
    }

    // ===== Tick lento (5s) — Estado Circadiano + Ambiente + Tripulação =====
    // Cada métrica é uma série com valor atual, alvo (valor inicial) e amplitude do ruído.
    // O passo usa nextLiveValue (random walk com leve gravidade ao alvo) — já definido para os gráficos.

    const SLOW_TICK_MS = 5000;

    // --- Estado Circadiano (sleep em horas, demais em %) ---
    const circState = {
        sleep:   { v: 7 + 2 / 60, target: 7 + 2 / 60, amp: 0.06, min: 6.0, max: 9.0 },
        rec:     { v: 76, target: 76, amp: 1.8, min: 60, max: 100 },
        light:   { v: 68, target: 68, amp: 2.2, min: 50, max: 92 },
        align:   { v: 84, target: 84, amp: 1.3, min: 60, max: 96 },
        fatigue: { v: 31, target: 31, amp: 2.0, min: 15, max: 60 }
    };
    const circIds = {
        sleep:   ['circSleepValue',   'circSleepBar'],
        rec:     ['circRecValue',     'circRecBar'],
        light:   ['circLightValue',   'circLightBar'],
        align:   ['circAlignValue',   'circAlignBar'],
        fatigue: ['circFatigueValue', 'circFatigueBar']
    };

    function tickCircadian() {
        Object.keys(circState).forEach(k => {
            const s = circState[k];
            s.v = nextLiveValue(s.v, s.target, s.amp, s.min, s.max);
        });
        // Sono médio: texto "HhMM" + bar mapeada de 5..9h → 0..100%
        const sH = Math.floor(circState.sleep.v);
        const sM = Math.floor((circState.sleep.v - sH) * 60);
        const sleepText = sH + 'h' + (sM < 10 ? '0' : '') + sM;
        const sleepBarPct = Math.max(0, Math.min(100, ((circState.sleep.v - 5) / 4) * 100));
        const sleepValueEl = document.getElementById(circIds.sleep[0]);
        const sleepBarEl = document.getElementById(circIds.sleep[1]);
        if (sleepValueEl) sleepValueEl.textContent = sleepText;
        setFill(sleepBarEl, sleepBarPct.toFixed(0));
        // Demais métricas: rótulo "X%" + bar com mesma %
        ['rec', 'light', 'align', 'fatigue'].forEach(k => {
            const v = Math.round(circState[k].v);
            const [vId, bId] = circIds[k];
            const vEl = document.getElementById(vId);
            const bEl = document.getElementById(bId);
            if (vEl) vEl.textContent = v + '%';
            setFill(bEl, v);
        });
        // Badge "Alinhamento XX%"
        const badge = document.getElementById('circBadge');
        if (badge) badge.textContent = 'Alinhamento ' + Math.round(circState.align.v) + '%';
    }

    // --- Ambiente (cada um com formato/precisão própria) ---
    const envState = {
        o2:       { v: 98.0,  target: 98.0,  amp: 0.18, min: 96,   max: 100, fmt: v => v.toFixed(0) + ' %' },
        energy:   { v: 92.0,  target: 92.0,  amp: 0.45, min: 85,   max: 99,  fmt: v => v.toFixed(0) + ' %' },
        temp:     { v: 22.1,  target: 22.1,  amp: 0.18, min: 20.5, max: 23.5, fmt: v => v.toFixed(1).replace('.', ',') + ' °C' },
        pressure: { v: 101.0, target: 101.0, amp: 0.3,  min: 99,   max: 103, fmt: v => v.toFixed(0) + ' kPa' },
        light:    { v: 65,    target: 65,    amp: 2.5,  min: 40,   max: 92,  fmt: v => v.toFixed(0) + ' %' },
        noise:    { v: 35,    target: 35,    amp: 3.0,  min: 18,   max: 70,  fmt: v => v.toFixed(0) + ' %' }
    };
    const envIds = {
        o2: 'envO2', energy: 'envEnergy', temp: 'envTemp',
        pressure: 'envPressure', light: 'envLight', noise: 'envNoise'
    };

    function tickEnv() {
        Object.keys(envState).forEach(k => {
            const s = envState[k];
            s.v = nextLiveValue(s.v, s.target, s.amp, s.min, s.max);
            const el = document.getElementById(envIds[k]);
            if (el) el.textContent = s.fmt(s.v);
        });
    }

    // --- Tripulação: varia estresse, sono (score) e FC; mantém o texto de horas de sono ---
    function tickCrewVitals() {
        liveCrewState.forEach(m => {
            m.stress = nextLiveValue(m.stress, m.baseStress, 1.8, 5, 100);
            m.heart  = nextLiveValue(m.heart,  m.baseHeart,  1.8, 45, 130);
            m.sleep  = nextLiveValue(m.sleep,  m.baseSleep,  0.6, 50, 100);

            const sPct = Math.round(m.stress);
            const hBpm = Math.round(m.heart);
            const sleepScore = Math.round(m.sleep);

            if (m.refs.stressLabel) m.refs.stressLabel.textContent = sPct + '%';
            if (m.refs.stressBar) {
                setFill(m.refs.stressBar, sPct);
                const pulse = sPct > 60 ? ' crew-bar-pulse' : '';
                m.refs.stressBar.className = 'crew-bar-fill ' + stressBarColor(sPct) + pulse;
            }
            if (m.refs.heartLabel) m.refs.heartLabel.textContent = hBpm + ' bpm';
            if (m.refs.heartBar) {
                setFill(m.refs.heartBar, heartBarPct(hBpm).toFixed(0));
                m.refs.heartBar.className = 'crew-bar-fill ' + heartBarColor(hBpm);
            }
            if (m.refs.sleepLabel) m.refs.sleepLabel.textContent = m.sleepHours + ' · ' + sleepScore + '/100';
            setFill(m.refs.sleepBar, sleepScore);
        });
    }

    function tickSlowState() {
        if (isDashboardPaused() || simRunning) return;
        tickCircadian();
        tickEnv();
        tickCrewVitals();
    }

    let slowTickId = null;
    function startSlowTick() {
        if (slowTickId) return;
        slowTickId = setInterval(tickSlowState, SLOW_TICK_MS);
    }
    startSlowTick();

    // ===== Gráficos vivos (carregam da API + tick 1Hz client-side) =====
    const liveCharts = {
        index: null, // { container, baseConfig, values, target, amp }
        bio: null    // { container, baseConfig, seriesValues, seriesColors, targets, amps }
    };

    function currentHHMM() {
        const now = new Date();
        return pad(now.getHours()) + ':' + pad(now.getMinutes());
    }

    function drawIndexChart() {
        if (!liveCharts.index) return;
        const s = liveCharts.index;
        const last = s.values[s.values.length - 1];
        chartModule.renderLineChart(s.container, {
            yMin: s.baseConfig.yMin,
            yMax: s.baseConfig.yMax,
            yTicks: s.baseConfig.yTicks,
            xLabels: s.baseConfig.xLabels,
            series: [{ values: s.values.slice(), color: 'blue', area: true }],
            tooltip: {
                index: s.values.length - 1,
                time: currentHHMM(),
                label: 'Índice coletivo',
                value: last.toFixed(1)
            }
        });
    }

    function drawBioChart() {
        if (!liveCharts.bio) return;
        const s = liveCharts.bio;
        chartModule.renderLineChart(s.container, {
            yMin: s.baseConfig.yMin,
            yMax: s.baseConfig.yMax,
            yTicks: s.baseConfig.yTicks,
            xLabels: s.baseConfig.xLabels,
            series: s.seriesValues.map((vals, i) => ({
                values: vals.slice(), color: s.seriesColors[i], area: false
            }))
        });
    }

    function tickLiveCharts() {
        // Pausa global: respeita o botão "Pausar" e a simulação em curso
        if (isDashboardPaused() || simRunning) return;

        if (liveCharts.index) {
            const s = liveCharts.index;
            const last = s.values[s.values.length - 1];
            const next = nextLiveValue(last, s.target, s.amp, s.baseConfig.yMin, s.baseConfig.yMax);
            s.values.shift();
            s.values.push(next);
            drawIndexChart();
        }

        if (liveCharts.bio) {
            const s = liveCharts.bio;
            s.seriesValues = s.seriesValues.map((vals, i) => {
                const last = vals[vals.length - 1];
                const next = nextLiveValue(last, s.targets[i], s.amps[i], s.baseConfig.yMin, s.baseConfig.yMax);
                const out = vals.slice(1);
                out.push(next);
                return out;
            });
            drawBioChart();
        }

        // Sincroniza KPIs do topo com o último valor das séries
        if (liveCharts.index) {
            const last = liveCharts.index.values[liveCharts.index.values.length - 1];
            if (kpiIndex) kpiIndex.textContent = Math.round(last);
            if (kpiIndexStatus) {
                kpiIndexStatus.textContent = last >= 70 ? 'Saudável' : (last >= 50 ? 'Atenção' : 'Crítico');
            }
        }
        if (liveCharts.bio && liveCharts.bio.seriesValues.length >= 2) {
            const heart = liveCharts.bio.seriesValues[0];
            const stress = liveCharts.bio.seriesValues[1];
            if (kpiHeart) kpiHeart.textContent = Math.round(heart[heart.length - 1]);
            if (kpiStress) kpiStress.textContent = Math.round(stress[stress.length - 1]);
        }
    }

    let liveTickId = null;
    function startLiveTick() {
        if (liveTickId) return;
        liveTickId = setInterval(tickLiveCharts, 1000);
    }

    function loadCharts() {
        const indexChart = document.querySelector('[data-chart="index"]');
        const bioChart = document.querySelector('[data-chart="bio"]');
        if (!indexChart && !bioChart) return Promise.resolve();
        return getTimeseries().then(data => {
            if (indexChart && data.index) {
                liveCharts.index = {
                    container: indexChart,
                    baseConfig: {
                        yMin: data.index.yMin,
                        yMax: data.index.yMax,
                        yTicks: data.index.yTicks,
                        xLabels: data.index.xLabels.slice()
                    },
                    values: data.index.values.slice(),
                    target: 82,
                    amp: 1.4
                };
                drawIndexChart();
            }
            if (bioChart && data.bio) {
                const series = data.bio.series || [];
                liveCharts.bio = {
                    container: bioChart,
                    baseConfig: {
                        yMin: data.bio.yMin,
                        yMax: data.bio.yMax,
                        yTicks: data.bio.yTicks,
                        xLabels: data.bio.xLabels.slice()
                    },
                    seriesValues: series.map(s => s.values.slice()),
                    seriesColors: series.map(s => s.color),
                    // Alvos: cardíaca tende a ~84 bpm, estresse tende a cair levemente para ~45%
                    targets: series.map(s => s.color === 'blue' ? 84 : 45),
                    amps:    series.map(s => 1.2)
                };
                drawBioChart();
            }
            startLiveTick();
        }).catch(err => {
            console.warn('Falha ao carregar séries temporais:', err);
            [indexChart, bioChart].forEach(el => {
                if (!el) return;
                el.setAttribute('data-api-state', 'error');
                el.innerHTML = '<p class="api-error">⚠ Não foi possível carregar a série temporal.' + API_ERROR_HINT + '</p>';
            });
        });
    }
    loadCharts();

    if (ticksModule.startCountdown) {
        ticksModule.startCountdown({
            hoursId: 'cdHours',
            minutesId: 'cdMinutes',
            secondsId: 'cdSeconds',
            totalSeconds: (1 * 3600) + (3 * 60) + 45,
            resetSeconds: 2 * 3600
        });
    }
});
