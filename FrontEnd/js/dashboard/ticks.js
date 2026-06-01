window.AuraDashboard = window.AuraDashboard || {};

(function(dashboard) {
    function nextLiveValue(current, target, amp, min, max) {
        const noise = (Math.random() - 0.5) * amp;
        const pull = (target - current) * 0.03;
        return Math.max(min, Math.min(max, current + noise + pull));
    }

    function setFill(element, percent) {
        if (!element) return;
        const safe = Math.max(0, Math.min(100, Number(percent) || 0));
        element.style.width = safe + '%';
    }

    function hydrateDataFills(scope) {
        const root = scope || document;
        root.querySelectorAll('[data-fill]').forEach(function(element) {
            setFill(element, element.dataset.fill);
        });
    }

    function startCountdown(options) {
        const hours = document.getElementById(options.hoursId);
        const minutes = document.getElementById(options.minutesId);
        const seconds = document.getElementById(options.secondsId);
        if (!hours || !minutes || !seconds) return;

        const pad = dashboard.clock && dashboard.clock.pad ? dashboard.clock.pad : function(value) {
            return value < 10 ? '0' + value : '' + value;
        };

        let total = options.totalSeconds;
        function render() {
            const h = Math.floor(total / 3600);
            const m = Math.floor((total % 3600) / 60);
            const s = total % 60;
            hours.textContent = pad(h);
            minutes.textContent = pad(m);
            seconds.textContent = pad(s);
        }

        render();
        setInterval(function() {
            total = total > 0 ? total - 1 : options.resetSeconds;
            render();
        }, 1000);
    }

    dashboard.ticks = {
        nextLiveValue,
        setFill,
        hydrateDataFills,
        startCountdown
    };
})(window.AuraDashboard);
