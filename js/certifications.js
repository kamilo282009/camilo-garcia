(function () {
    'use strict';

    /* Elements */
    const links = document.querySelectorAll('.certs a.cert[href]');
    if (!links.length) return;

    const candidates = [];
    links.forEach(link => {
        const href = link.getAttribute('href') || '';
        if (/\.(jpe?g|png|gif|webp|svg|avif|bmp)$/i.test(href)) {
            candidates.push({ el: link, href, type: 'image' });
        } else if (/\.pdf$/i.test(href)) {
            candidates.push({ el: link, href, type: 'pdf' });
        }
    });
    if (!candidates.length) return;

    /* DOM Creation */
    const lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('hidden', '');
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-label', 'Certificate preview');
    lb.innerHTML = `
        <div class="lightbox-backdrop" data-lb-close></div>
        <button class="lightbox-close" type="button" data-lb-close aria-label="Close">
            <svg viewBox="0 0 14 14" width="14" height="14" aria-hidden="true">
                <path d="M1.5 1.5L12.5 12.5M12.5 1.5L1.5 12.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
            </svg>
        </button>
        <figure class="lightbox-figure">
            <div class="lightbox-media"></div>
            <figcaption class="lightbox-caption">
                <span class="lightbox-title"></span>
                <span class="lightbox-meta"></span>
            </figcaption>
        </figure>
    `;
    document.body.appendChild(lb);

    const mediaEl = lb.querySelector('.lightbox-media');
    const titleEl = lb.querySelector('.lightbox-title');
    const metaEl = lb.querySelector('.lightbox-meta');
    const closeBtn = lb.querySelector('.lightbox-close');
    let lastFocus = null;

    /* Open / Close */
    const open = (item) => {
        lastFocus = document.activeElement;
        mediaEl.innerHTML = '';

        const tEl = item.el.querySelector('.cert-title');
        const issuerEl = item.el.querySelector('.cert-issuer');
        const dateEl = item.el.querySelector('.cert-date');
        const titleText = tEl ? tEl.textContent.trim() : 'Certificate';

        if (item.type === 'image') {
            const img = document.createElement('img');
            img.className = 'lightbox-img';
            img.src = item.href;
            img.alt = titleText;
            mediaEl.appendChild(img);
        } else {
            const frame = document.createElement('iframe');
            frame.className = 'lightbox-frame';
            frame.src = item.href;
            frame.title = titleText;
            mediaEl.appendChild(frame);
        }

        titleEl.textContent = titleText;

        const parts = [];
        if (issuerEl) parts.push(issuerEl.textContent.trim());
        if (dateEl) parts.push(dateEl.textContent.trim());
        metaEl.textContent = parts.join(' · ');

        lb.removeAttribute('hidden');
        document.body.classList.add('modal-open');
        closeBtn.focus();
    };

    const close = () => {
        lb.setAttribute('hidden', '');
        document.body.classList.remove('modal-open');
        setTimeout(() => {
            if (lb.hasAttribute('hidden')) mediaEl.innerHTML = '';
        }, 300);
        if (lastFocus) lastFocus.focus();
    };

    /* Events */
    candidates.forEach(item => {
        item.el.addEventListener('click', (e) => {
            if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
            e.preventDefault();
            open(item);
        });
    });

    lb.querySelectorAll('[data-lb-close]').forEach(el => {
        el.addEventListener('click', close);
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !lb.hasAttribute('hidden')) close();
    });
})();