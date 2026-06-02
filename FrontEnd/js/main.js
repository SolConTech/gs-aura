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
        });
    });
});

// Marca o link da página atual na navegação (classe ativa + aria-current="page").
document.addEventListener('DOMContentLoaded', function() {
    const navEl = document.getElementById('nav');
    if (!navEl) return;

    const normalizePage = function(path) {
        let file = (path || '').split('/').pop().split('?')[0].split('#')[0];
        file = file.replace(/\.html$/, '');
        return file === '' ? 'index' : file;
    };

    const currentPage = normalizePage(window.location.pathname);

    navEl.querySelectorAll('.nav-link').forEach(function(link) {
        const linkPage = normalizePage(link.getAttribute('href'));
        if (linkPage === currentPage) {
            link.classList.add('nav-link-active');
            link.setAttribute('aria-current', 'page');
        } else {
            link.classList.remove('nav-link-active');
            link.removeAttribute('aria-current');
        }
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
