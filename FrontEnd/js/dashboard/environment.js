window.AuraDashboard = window.AuraDashboard || {};

(function(dashboard) {
    function initVideo() {
        const envVideo = document.getElementById('envVideo');
        if (!envVideo) return;

        const playlist = (envVideo.dataset.playlist || '')
            .split('|')
            .map(function(src) { return src.trim(); })
            .filter(Boolean);
        let videoIndex = 0;

        function playVideo(index) {
            if (!playlist.length) return;
            videoIndex = index % playlist.length;
            envVideo.src = playlist[videoIndex];
            envVideo.load();
            const playPromise = envVideo.play();
            if (playPromise) playPromise.catch(function() {});
        }

        envVideo.addEventListener('ended', function() {
            playVideo(videoIndex + 1);
        });

        if (playlist.length > 1) {
            playVideo(0);
        }
    }

    dashboard.environment = {
        initVideo
    };
})(window.AuraDashboard);
