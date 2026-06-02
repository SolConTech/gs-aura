/* ============================================================
   AURA — Relatórios interativos
   ------------------------------------------------------------
   Filtros de período (24h / 7d / 30d) que atualizam os cards
   consolidados e um gráfico de barras desenhado em CSS/JS puro,
   além do botão "Exportar relatório simulado".
   ============================================================ */
document.addEventListener('DOMContentLoaded', function() {
    const cardsEl = document.getElementById('reportCards');
    const chartEl = document.getElementById('reportChart');
    const chartCap = document.getElementById('reportChartCap');
    const filters = document.querySelectorAll('.report-filter');
    const exportBtn = document.getElementById('reportExportBtn');
    const exportMsg = document.getElementById('reportExportMsg');
    if (!cardsEl || !chartEl) return;

    const DATA = {
        '24h': { label: 'Últimas 24h', index: 74, stress: 53, sleep: 61, alerts: 4, interventions: 6, recovery: 68, serie: [70, 66, 64, 68, 72, 74] },
        '7d':  { label: 'Últimos 7 dias', index: 78, stress: 48, sleep: 69, alerts: 13, interventions: 21, recovery: 74, serie: [74, 76, 75, 78, 77, 79, 78] },
        '30d': { label: 'Últimos 30 dias', index: 81, stress: 43, sleep: 72, alerts: 38, interventions: 64, recovery: 79, serie: [76, 77, 79, 78, 80, 81, 80, 82] }
    };

    function renderCards(d) {
        const cards = [
            { label: 'Índice emocional médio', value: d.index, suffix: '', tone: 'good' },
            { label: 'Estresse médio', value: d.stress, suffix: '%', tone: 'warn' },
            { label: 'Sono médio', value: d.sleep, suffix: '/100', tone: 'info' },
            { label: 'Alertas críticos', value: d.alerts, suffix: '', tone: 'warn' },
            { label: 'Intervenções aplicadas', value: d.interventions, suffix: '', tone: 'info' },
            { label: 'Recuperação estimada', value: d.recovery, suffix: '%', tone: 'good' }
        ];
        cardsEl.innerHTML = cards.map(function(c) {
            return '<article class="report-card report-card-' + c.tone + '">' +
                '<span class="report-card-label">' + c.label + '</span>' +
                '<strong class="report-card-value">' + c.value + c.suffix + '</strong>' +
                '</article>';
        }).join('');
    }

    function renderChart(d) {
        const max = Math.max.apply(null, d.serie);
        const min = Math.min.apply(null, d.serie) - 4;
        chartEl.innerHTML = '';
        d.serie.forEach(function(v) {
            const bar = document.createElement('div');
            bar.className = 'report-bar';
            // altura dinâmica via JS (não é CSS inline no HTML)
            bar.style.height = Math.round(((v - min) / (max - min)) * 100) + '%';
            const val = document.createElement('span');
            val.className = 'report-bar-val';
            val.textContent = v;
            bar.appendChild(val);
            chartEl.appendChild(bar);
        });
        if (chartCap) chartCap.textContent = d.label;
    }

    function select(range) {
        const d = DATA[range];
        if (!d) return;
        filters.forEach(function(b) {
            const active = b.getAttribute('data-range') === range;
            b.classList.toggle('is-active', active);
            b.setAttribute('aria-pressed', active ? 'true' : 'false');
        });
        renderCards(d);
        renderChart(d);
        if (exportMsg) {
            exportMsg.textContent = '';
            exportMsg.classList.remove('is-visible');
        }
    }

    filters.forEach(function(b) {
        b.addEventListener('click', function() { select(b.getAttribute('data-range')); });
    });

    if (exportBtn && exportMsg) {
        exportBtn.addEventListener('click', function() {
            exportMsg.textContent = 'Relatório AURA gerado com sucesso para análise da missão.';
            exportMsg.classList.add('is-visible');
        });
    }

    select('24h');
});
