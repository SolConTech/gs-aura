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

// ========== METEOROS DO BACKGROUND ==========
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
