window.AuraAPI = window.AuraAPI || {};

(function(api) {
    const API_BASE = 'assets/data/';

    api.loadJSON = api.loadJSON || function(name) {
        // Fonte primária: dados embutidos (mock-data.js). Garante que o
        // dashboard funcione mesmo abrindo o HTML direto (file://), onde
        // fetch() é bloqueado pelo navegador por CORS.
        var embedded = (window.AuraData || {})[name];
        if (embedded) {
            return Promise.resolve(embedded);
        }

        // Fallback: busca o JSON via HTTP (quando servido por um servidor).
        return fetch(API_BASE + name + '.json', { cache: 'no-cache' })
            .then(function(response) {
                if (!response.ok) {
                    throw new Error('HTTP ' + response.status + ' em ' + name);
                }

                return response.json();
            });
    };

    api.escapeHtml = api.escapeHtml || function(value) {
        return String(value).replace(/[&<>"']/g, function(char) {
            return {
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                '"': '&quot;',
                "'": '&#39;'
            }[char];
        });
    };
})(window.AuraAPI);
