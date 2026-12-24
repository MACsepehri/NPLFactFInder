(() => {
    const input = document.getElementById('entry-text');
    const button = document.getElementById('submit-button');
    const resultsBox = document.getElementById('results');
    const resultList = document.getElementById('result-list');
    const errorBox = document.getElementById('error-box');

    const TOP_K = 5;

    function setLoading(loading) {
        button.classList.toggle('loading', loading);
        button.disabled = loading;
    }

    function showError(message) {
        errorBox.textContent = message;
        errorBox.hidden = false;
    }

    function clearError() {
        errorBox.hidden = true;
    }

    function formatSimilarity(value) {
        if (value === undefined || value === null || isNaN(value)) return '';
        return 'شباهت: ' + (Math.round(value * 100) + '%');
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    function renderResults(items) {
        resultList.innerHTML = '';

        items.forEach((item) => {
            const card = document.createElement('div');
            card.className = 'result-card';

            const meta = document.createElement('div');
            meta.className = 'result-meta';

            const badge = document.createElement('span');
            badge.className = 'category-badge';
            badge.textContent = item.category || 'عمومی';
            meta.appendChild(badge);

            const sim = document.createElement('span');
            sim.className = 'similarity';
            sim.textContent = formatSimilarity(item.similarity);
            if (sim.textContent) meta.appendChild(sim);

            const text = document.createElement('p');
            text.className = 'result-text';
            text.textContent = item.text;

            card.appendChild(meta);
            card.appendChild(text);

            if (item.source) {
                const link = document.createElement('a');
                link.className = 'source-link';
                link.href = item.source;
                link.target = '_blank';
                link.rel = 'noopener';
                link.textContent = 'منبع ↗';
                card.appendChild(link);
            }

            resultList.appendChild(card);
        });

        resultsBox.hidden = false;
        resultsBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    async function predict() {
        const interests = input.value.trim();
        if (!interests) return;

        setLoading(true);
        clearError();
        resultsBox.hidden = true;

        try {
            const res = await fetch('/api/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ interests, top_k: TOP_K }),
            });

            const data = await res.json();

            if (!res.ok) {
                throw new Error(data.error || 'خطا در ارتباط با سرور');
            }

            renderResults(data.results);
        } catch (err) {
            showError(err.message);
        } finally {
            setLoading(false);
        }
    }

    button.addEventListener('click', predict);

    input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') predict();
    });
})();
