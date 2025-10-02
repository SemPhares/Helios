document.addEventListener('DOMContentLoaded', () => {
    const state = window.HELIOS_DATA || {};
    const prompts = state.prompts || [];

    const randomizeButtons = document.querySelectorAll('[data-randomize]');
    const promptTitle = document.querySelector('.prompt-title') || document.querySelector('.meditation-prompt h1');
    const promptSubtitle = document.querySelector('.meditation-prompt p');
    const cardsGrid = document.querySelector('[data-cards-grid]');
    const cardsPool = state.cardPool || state.cards || [];
    let sessionCards = state.cards || [];

    const pickRandomPrompt = () => {
        if (!prompts.length || !promptTitle) {
            return;
        }
        let next = prompts[Math.floor(Math.random() * prompts.length)];
        if (promptTitle.textContent.trim() === next && prompts.length > 1) {
            next = prompts.filter(p => p !== next)[Math.floor(Math.random() * (prompts.length - 1))];
        }
        promptTitle.textContent = next;
        if (promptSubtitle) {
            promptSubtitle.textContent = 'Helios peut ajuster les ressources en fonction de chaque nouvelle intention.';
        }
    };

    randomizeButtons.forEach(button => {
        button.addEventListener('click', () => {
            pickRandomPrompt();
            redrawCards();
        });
    });

    // Shuffle cards on landing randomization
    const sampleCards = () => {
        if (!cardsPool.length) {
            return sessionCards;
        }
        const pool = [...cardsPool];
        const picks = [];
        while (pool.length && picks.length < 3) {
            const next = pool.splice(Math.floor(Math.random() * pool.length), 1)[0];
            picks.push(next);
        }
        sessionCards = picks;
        return sessionCards;
    };

    const redrawCards = () => {
        if (!cardsGrid) {
            return;
        }
        const fragment = document.createDocumentFragment();
        const cardsToRender = sampleCards();
        cardsToRender.forEach(card => {
            const article = document.createElement('article');
            article.className = 'meditation-card';
            article.innerHTML = `
                <span class="card-tag">${card.tag}</span>
                <h2>${card.title}</h2>
                <p>${card.description}</p>
                <button type="button" class="ghost-button">Explorer cette piste</button>
            `;
            fragment.appendChild(article);
        });
        cardsGrid.innerHTML = '';
        cardsGrid.appendChild(fragment);
    };

    if (cardsGrid) {
        redrawCards();
    }

    // Tabs interactions
    const tabContainer = document.querySelector('[data-tabs]');
    if (tabContainer) {
        const activateTab = (button) => {
            tabContainer.querySelectorAll('.tab-chip').forEach(tab => tab.classList.remove('is-active'));
            button.classList.add('is-active');
        };

        tabContainer.addEventListener('click', (event) => {
            const target = event.target.closest('.tab-chip');
            if (!target) {
                return;
            }
            activateTab(target);
        });

        const addButton = document.querySelector('[data-add-tab]');
        if (addButton) {
            addButton.addEventListener('click', () => {
                const label = window.prompt('Nom du nouvel onglet ?', 'Plan personnel');
                if (!label) {
                    return;
                }
                const newTab = document.createElement('button');
                newTab.className = 'tab-chip is-active';
                newTab.textContent = label;
                newTab.setAttribute('data-tab-label', label);
                tabContainer.querySelector('.tabs-scroll').appendChild(newTab);
                activateTab(newTab);
            });
        }
    }

    // Filters & verse preview
    const filterBar = document.querySelector('[data-filter-bar]');
    const versePreview = document.querySelector('[data-verse-preview]');
    const verseRef = document.querySelector('[data-verse-ref]');

    const buildReference = () => {
        if (!filterBar) {
            return '';
        }
        const selected = Array.from(filterBar.querySelectorAll('.filter-group')).map(group => {
            const selectedOption = group.querySelector('.filter-pill.is-selected');
            return selectedOption ? selectedOption.textContent.trim() : null;
        });
        if (selected.some(choice => !choice)) {
            return '';
        }
        const [version, livre, chapitre, verset] = selected;
        return `${livre} ${chapitre}:${verset} · ${version}`;
    };

    const updateVersePreview = () => {
        const ref = buildReference();
        if (!versePreview) {
            return;
        }
        if (!ref) {
            versePreview.setAttribute('hidden', '');
            return;
        }
        versePreview.removeAttribute('hidden');
        if (verseRef) {
            verseRef.textContent = ref;
        }
    };

    if (filterBar) {
        filterBar.addEventListener('click', (event) => {
            const pill = event.target.closest('.filter-pill');
            if (!pill) {
                return;
            }
            const group = pill.closest('.filter-group');
            group.querySelectorAll('.filter-pill').forEach(btn => btn.classList.remove('is-selected'));
            pill.classList.add('is-selected');
            updateVersePreview();
        });
    }

    // Editor formatting tools
    const editor = document.querySelector('[data-editor]');
    if (editor) {
        const toolbar = document.querySelector('.editor-toolbar');
        toolbar?.addEventListener('click', (event) => {
            const button = event.target.closest('[data-format]');
            if (!button) {
                return;
            }
            const command = button.getAttribute('data-format');
            const commandValue = button.getAttribute('data-format-arg');
            editor.focus();
            document.execCommand(command, false, commandValue);
        });

        editor.addEventListener('input', () => {
            if (!editor.textContent.trim()) {
                editor.classList.add('is-empty');
            } else {
                editor.classList.remove('is-empty');
            }
        });
    }

    // Quick search suggestions behaviour
    const quickSearch = document.getElementById('quick-search');
    if (quickSearch) {
        quickSearch.addEventListener('focus', () => quickSearch.parentElement?.classList.add('is-active'));
        quickSearch.addEventListener('blur', () => quickSearch.parentElement?.classList.remove('is-active'));
    }
});


        if (!editor.textContent.trim()) {
            editor.classList.add('is-empty');
        }
