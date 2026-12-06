(function () {
    'use strict';

    /* Year */
    const yearEl = document.getElementById('year');
    if (yearEl) {
        yearEl.textContent = new Date().getFullYear();
    }

    /* Time */
    const timeEl = document.getElementById('local-time');
    if (timeEl) {
        let formatter = null;
        
        try {
            formatter = new Intl.DateTimeFormat('es-CO', {
                timeZone: 'America/Bogota',
                hour: '2-digit',
                minute: '2-digit',
                hour12: false
            });
        } catch (err) {
            formatter = null;
        }

        const tick = () => {
            const now = new Date();
            if (formatter) {
                timeEl.textContent = formatter.format(now);
            } else {
                const hh = String(now.getHours()).padStart(2, '0');
                const mm = String(now.getMinutes()).padStart(2, '0');
                timeEl.textContent = `${hh}:${mm}`;
            }
        };

        tick();
        setInterval(tick, 15000);
    }

    /* Ready State */
    document.documentElement.classList.add('is-ready');

})();