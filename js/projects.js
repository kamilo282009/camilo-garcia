(function () {
    'use strict';

    /* Elements */
    const modal = document.getElementById('project-modal');
    if (!modal) return;

    const titleEl = modal.querySelector('#modal-title');
    const bodyEl = modal.querySelector('.modal-body');
    const downloadBtn = modal.querySelector('#modal-download-btn');
    const langEl = modal.querySelector('.modal-lang');
    const closeBtn = modal.querySelector('.modal-close');

    let lastFocus = null;
    let currentCodeText = "";
    let currentFileExtension = ".py";
    const MAX_LINES = 300;

    /* Modal Controls */
    const openModal = async (title, filePath, isReadme = false) => {
        lastFocus = document.activeElement;
        titleEl.textContent = title || 'Project';
        bodyEl.innerHTML = '<pre><code>Loading...</code></pre>';
        currentCodeText = "";

        if (langEl) langEl.textContent = isReadme ? 'readme' : 'python';
        
        currentFileExtension = filePath.split('.').pop();
        
        if (downloadBtn) downloadBtn.style.display = 'none';

        modal.hidden = false;
        document.body.classList.add('modal-open');
        if (closeBtn) closeBtn.focus();

        try {
            const response = await fetch(filePath);
            if (!response.ok) throw new Error('File not found');
            
            let fileText = await response.text();
            let lines = fileText.split(/\r?\n/);

            while (lines.length > 0 && lines[0].trim() === '') lines.shift();
            while (lines.length > 0 && lines[lines.length - 1].trim() === '') lines.pop();

            fileText = lines.join('\n');
            currentCodeText = fileText;

            if (fileText === "") {
                bodyEl.innerHTML = `
                    <div class="code-message">
                        <div>No content available for this file.</div>
                    </div>`;
                return;
            }

            if (!isReadme && lines.length > MAX_LINES) {
                const previewLines = lines.slice(0, 15).join('\n');
                
                bodyEl.innerHTML = `
                    <div class="code-blur-preview">
                        <pre><code></code></pre>
                    </div>
                    <div class="code-message">
                        <div>File too long to display.</div>
                        <div>Download to get the full file.</div>
                    </div>`;
                
                bodyEl.querySelector('.code-blur-preview code').textContent = previewLines;
            } else {
                bodyEl.innerHTML = '<pre><code></code></pre>';
                bodyEl.querySelector('code').textContent = fileText;
            }

            if (downloadBtn) downloadBtn.style.display = 'inline-flex';

        } catch (error) {
            console.error('Error fetching file:', error);
            bodyEl.innerHTML = `
                <div class="code-message">
                    <div>Error loading file.</div>
                    <div>Make sure the file exists and you are using a local server.</div>
                </div>`;
            if (downloadBtn) downloadBtn.style.display = 'none'; 
        }
    };

    const closeModal = () => {
        modal.hidden = true;
        document.body.classList.remove('modal-open');
        if (lastFocus) lastFocus.focus();
    };

    /* Event Listeners */
    document.querySelectorAll('.project-action').forEach(btn => {
        btn.addEventListener('click', () => {
            const isReadme = btn.hasAttribute('data-readme');
            const filePath = isReadme ? btn.getAttribute('data-readme') : btn.getAttribute('data-code');
            const title = btn.getAttribute('data-title');
            openModal(title, filePath, isReadme);
        });
    });

    modal.querySelectorAll('[data-close]').forEach(el => {
        el.addEventListener('click', closeModal);
    });

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && !modal.hidden) closeModal();
    });

    /* Download Logic */
    if (downloadBtn) {
        downloadBtn.addEventListener('click', () => {
            if (!currentCodeText) return;

            const safeTitle = titleEl.textContent
                .toLowerCase()
                .trim()
                .replace(/\s+/g, '_');
            
            const filename = `${safeTitle}.${currentFileExtension}`;
            const blob = new Blob([currentCodeText], { type: 'text/plain' });
            const url = URL.createObjectURL(blob);
            
            const a = document.createElement('a');
            a.href = url;
            a.download = filename; 
            document.body.appendChild(a);
            a.click();
            
            document.body.removeChild(a);
            URL.revokeObjectURL(url);

            const span = downloadBtn.querySelector('span');
            if (span) {
                const original = span.textContent;
                span.textContent = 'Downloaded!';
                setTimeout(() => { span.textContent = original; }, 2000);
            }
        });
    }

})();