window.AuraDashboard = window.AuraDashboard || {};

(function(dashboard) {
    let paused = false;
    let started = false;
    const months = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ'];

    function pad(value) {
        return value < 10 ? '0' + value : '' + value;
    }

    function updateGreeting() {
        const greetingTitle = document.getElementById('greetingTitle');
        if (!greetingTitle) return;

        const hour = new Date().getHours();
        let label = 'Bom dia';
        if (hour >= 12 && hour < 18) label = 'Boa tarde';
        else if (hour >= 18 || hour < 5) label = 'Boa noite';

        greetingTitle.textContent = label + ', Comandante.';
    }

    function renderClock() {
        if (paused) return;

        const now = new Date();
        const dateStr = now.getDate() + ' DE ' + months[now.getMonth()] + '. DE ' + now.getFullYear();
        const timeStr = pad(now.getHours()) + ':' + pad(now.getMinutes());
        const utcStr = 'UTC ' + pad(now.getUTCHours()) + ':' + pad(now.getUTCMinutes());
        const fullTime = timeStr + ':' + pad(now.getSeconds());

        const clockDate = document.getElementById('clockDate');
        const clockTime = document.getElementById('clockTime');
        const clockUtc = document.getElementById('clockUtc');
        const liveClock = document.getElementById('liveClock');
        const consoleClock = document.getElementById('consoleClock');

        if (clockDate) clockDate.textContent = dateStr;
        if (clockTime) clockTime.textContent = timeStr;
        if (clockUtc) clockUtc.textContent = utcStr;
        if (liveClock) liveClock.textContent = fullTime;
        if (consoleClock) consoleClock.textContent = fullTime;
    }

    function bindPauseButton() {
        const liveIndicator = document.getElementById('liveIndicator');
        const livePauseBtn = document.getElementById('livePauseBtn');
        if (!livePauseBtn || !liveIndicator) return;

        livePauseBtn.addEventListener('click', function() {
            paused = !paused;
            livePauseBtn.textContent = paused ? 'Retomar' : 'Pausar';
            livePauseBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
            liveIndicator.classList.toggle('is-paused', paused);
        });
    }

    function init() {
        if (started) return;
        started = true;

        updateGreeting();
        renderClock();
        bindPauseButton();

        setInterval(function() {
            renderClock();
            updateGreeting();
        }, 1000);
    }

    dashboard.clock = {
        init,
        pad,
        isPaused: function() {
            return paused;
        }
    };
})(window.AuraDashboard);
