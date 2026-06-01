window.AuraDashboard = window.AuraDashboard || {};

(function(dashboard) {
    function stressBarColor(percent) {
        if (percent >= 70) return 'crew-bar-red';
        if (percent >= 50) return 'crew-bar-yellow';
        return 'crew-bar-blue';
    }

    function heartBarColor(bpm) {
        if (bpm >= 90) return 'crew-bar-red';
        if (bpm >= 75) return 'crew-bar-yellow';
        return 'crew-bar-blue';
    }

    function heartBarPercent(bpm) {
        return Math.max(0, Math.min(100, ((bpm - 30) / 100) * 100));
    }

    dashboard.crew = {
        stressBarColor,
        heartBarColor,
        heartBarPercent
    };
})(window.AuraDashboard);
