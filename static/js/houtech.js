/* ==========================================================================
   Houtech — Modern interactions (vanilla JS, no jQuery)
   ========================================================================== */
(function () {
    'use strict';

    document.addEventListener('DOMContentLoaded', function () {

        /* ---- Sticky navbar shadow ---- */
        const nav = document.querySelector('.site-nav');
        const onScroll = function () {
            if (nav) nav.classList.toggle('scrolled', window.scrollY > 20);
            const top = document.querySelector('.to-top');
            if (top) top.classList.toggle('show', window.scrollY > 500);
        };
        window.addEventListener('scroll', onScroll, { passive: true });
        onScroll();

        /* ---- Back to top ---- */
        const toTop = document.querySelector('.to-top');
        if (toTop) {
            toTop.addEventListener('click', function () {
                window.scrollTo({ top: 0, behavior: 'smooth' });
            });
        }

        /* ---- Hero slider (crossfade) ---- */
        const slides = Array.from(document.querySelectorAll('.hero-slide'));
        const dots = Array.from(document.querySelectorAll('.hero-dots button'));
        if (slides.length > 1) {
            let idx = 0;
            let timer;
            const go = function (n) {
                slides[idx].classList.remove('active');
                if (dots[idx]) dots[idx].classList.remove('active');
                idx = (n + slides.length) % slides.length;
                slides[idx].classList.add('active');
                if (dots[idx]) dots[idx].classList.add('active');
            };
            const start = function () { timer = setInterval(function () { go(idx + 1); }, 6000); };
            const reset = function () { clearInterval(timer); start(); };
            dots.forEach(function (d, i) {
                d.addEventListener('click', function () { go(i); reset(); });
            });
            start();
        }

        /* ---- Scroll reveal ---- */
        const reveals = document.querySelectorAll('[data-reveal]');
        if ('IntersectionObserver' in window && reveals.length) {
            const io = new IntersectionObserver(function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('in');
                        io.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.14 });
            reveals.forEach(function (el) { io.observe(el); });
        } else {
            reveals.forEach(function (el) { el.classList.add('in'); });
        }

        /* ---- Counter animation ---- */
        const counters = document.querySelectorAll('[data-count]');
        const animate = function (el) {
            const target = parseFloat(el.getAttribute('data-count')) || 0;
            const dur = 1600;
            const start = performance.now();
            const step = function (now) {
                const p = Math.min((now - start) / dur, 1);
                const eased = 1 - Math.pow(1 - p, 3);
                el.textContent = Math.floor(eased * target).toString();
                if (p < 1) requestAnimationFrame(step);
                else el.textContent = target.toString();
            };
            requestAnimationFrame(step);
        };
        if ('IntersectionObserver' in window && counters.length) {
            const cio = new IntersectionObserver(function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) { animate(entry.target); cio.unobserve(entry.target); }
                });
            }, { threshold: 0.5 });
            counters.forEach(function (el) { cio.observe(el); });
        } else {
            counters.forEach(animate);
        }

        /* ---- Skill bars ---- */
        const skills = document.querySelectorAll('.skill .fill');
        if ('IntersectionObserver' in window && skills.length) {
            const sio = new IntersectionObserver(function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        const pct = entry.target.getAttribute('data-percent') || '0';
                        entry.target.style.width = pct + '%';
                        sio.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.4 });
            skills.forEach(function (el) { sio.observe(el); });
        } else {
            skills.forEach(function (el) { el.style.width = (el.getAttribute('data-percent') || '0') + '%'; });
        }

        /* ---- Simple tabs ---- */
        document.querySelectorAll('[data-tabs]').forEach(function (group) {
            const btns = group.querySelectorAll('.ht-tabs button');
            const panes = group.querySelectorAll('.ht-tab-pane');
            btns.forEach(function (btn) {
                btn.addEventListener('click', function () {
                    const target = btn.getAttribute('data-target');
                    btns.forEach(function (b) { b.classList.remove('active'); });
                    panes.forEach(function (p) { p.classList.remove('active'); });
                    btn.classList.add('active');
                    const pane = group.querySelector('#' + target);
                    if (pane) pane.classList.add('active');
                });
            });
        });

        /* ---- Scroll progress indicator ---- */
        const progress = document.querySelector('.scroll-progress');
        if (progress) {
            const updateProgress = function () {
                const doc = document.documentElement;
                const max = doc.scrollHeight - doc.clientHeight;
                const pct = max > 0 ? (doc.scrollTop / max) * 100 : 0;
                progress.style.width = pct + '%';
            };
            window.addEventListener('scroll', updateProgress, { passive: true });
            window.addEventListener('resize', updateProgress);
            updateProgress();
        }

        /* ---- Material ripple ---- */
        const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        if (!reduceMotion) {
            document.querySelectorAll('.btn, .fab-main, .fab-action, [data-ripple]').forEach(function (el) {
                el.classList.add('ht-ripple');
            });
            document.addEventListener('click', function (e) {
                const host = e.target.closest('.ht-ripple');
                if (!host) return;
                const rect = host.getBoundingClientRect();
                const size = Math.max(rect.width, rect.height);
                const span = document.createElement('span');
                span.className = 'ripple';
                span.style.width = span.style.height = size + 'px';
                span.style.left = (e.clientX - rect.left - size / 2) + 'px';
                span.style.top = (e.clientY - rect.top - size / 2) + 'px';
                host.appendChild(span);
                setTimeout(function () { span.remove(); }, 650);
            });
        }

        /* ---- Portfolio filter ---- */
        document.querySelectorAll('[data-filter-group]').forEach(function (group) {
            const btns = group.querySelectorAll('.pf-filter button');
            const items = group.querySelectorAll('[data-cat]');
            btns.forEach(function (btn) {
                btn.addEventListener('click', function () {
                    const filter = btn.getAttribute('data-filter');
                    btns.forEach(function (b) { b.classList.remove('active'); });
                    btn.classList.add('active');
                    items.forEach(function (item) {
                        const cats = (item.getAttribute('data-cat') || '').trim().split(/\s+/);
                        const show = filter === 'all' || cats.indexOf(filter) > -1;
                        item.style.display = show ? '' : 'none';
                    });
                });
            });
        });

        /* ---- Testimonial carousel ---- */
        document.querySelectorAll('[data-carousel]').forEach(function (wrap) {
            const track = wrap.querySelector('.tstm-track');
            const prev = wrap.querySelector('[data-dir="prev"]');
            const next = wrap.querySelector('[data-dir="next"]');
            if (!track) return;
            const step = function () {
                const card = track.querySelector('.testimonial');
                return card ? card.getBoundingClientRect().width + 26 : 320;
            };
            if (next) next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: 'smooth' }); });
            if (prev) prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: 'smooth' }); });
        });

        /* ---- Floating action button (speed dial) ---- */
        const fab = document.querySelector('.fab-dial');
        if (fab) {
            const fabMain = fab.querySelector('.fab-main');
            fabMain.addEventListener('click', function (e) {
                e.stopPropagation();
                const open = fab.classList.toggle('open');
                fabMain.setAttribute('aria-expanded', open ? 'true' : 'false');
            });
            document.addEventListener('click', function (e) {
                if (!fab.contains(e.target)) {
                    fab.classList.remove('open');
                    fabMain.setAttribute('aria-expanded', 'false');
                }
            });
            document.addEventListener('keydown', function (e) {
                if (e.key === 'Escape') {
                    fab.classList.remove('open');
                    fabMain.setAttribute('aria-expanded', 'false');
                }
            });
        }

        /* ---- Gallery lightbox ---- */
        const lightbox = document.getElementById('lightbox');
        if (lightbox) {
            const lbImg = lightbox.querySelector('.lb-img');
            const lbCounter = lightbox.querySelector('.lb-counter');
            const photos = Array.prototype.slice.call(document.querySelectorAll('[data-lightbox]'));
            let current = 0;

            const show = function (i) {
                if (!photos.length) return;
                current = (i + photos.length) % photos.length;
                const link = photos[current];
                lbImg.setAttribute('src', link.getAttribute('href'));
                lbImg.setAttribute('alt', link.querySelector('img') ? link.querySelector('img').alt : '');
                if (lbCounter) lbCounter.textContent = (current + 1) + ' / ' + photos.length;
            };
            const open = function (i) {
                show(i);
                lightbox.classList.add('open');
                lightbox.setAttribute('aria-hidden', 'false');
                document.body.style.overflow = 'hidden';
            };
            const close = function () {
                lightbox.classList.remove('open');
                lightbox.setAttribute('aria-hidden', 'true');
                document.body.style.overflow = '';
            };

            photos.forEach(function (link, i) {
                link.addEventListener('click', function (e) {
                    e.preventDefault();
                    open(i);
                });
            });
            lightbox.querySelector('.lb-close').addEventListener('click', close);
            lightbox.querySelector('.lb-next').addEventListener('click', function (e) { e.stopPropagation(); show(current + 1); });
            lightbox.querySelector('.lb-prev').addEventListener('click', function (e) { e.stopPropagation(); show(current - 1); });
            lightbox.addEventListener('click', function (e) { if (e.target === lightbox) close(); });
            document.addEventListener('keydown', function (e) {
                if (!lightbox.classList.contains('open')) return;
                if (e.key === 'Escape') close();
                else if (e.key === 'ArrowRight') show(current + 1);
                else if (e.key === 'ArrowLeft') show(current - 1);
            });
        }

    });
})();
