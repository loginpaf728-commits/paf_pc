window.enableAutoSave = function(formId, storageKey) {
    const form = document.getElementById(formId);
    if (!form) return;

    // Load data - hanya untuk field non-array & non-readonly
    const saved = localStorage.getItem(storageKey);
    if (saved) {
        try {
            const data = JSON.parse(saved);
            for (const [name, value] of Object.entries(data)) {
                const elements = form.querySelectorAll(`[name="${CSS.escape(name)}"]`);
                if (!elements.length) continue;

                // Radio group
                if (elements[0].type === 'radio') {
                    elements.forEach(el => {
                        el.checked = (el.value === value);
                    });
                    continue;
                }

                // Skip array fields (misal item_no, item_price, dll.)
                if (elements.length > 1) continue;

                const field = elements[0];
                if (field.readOnly || field.type === 'hidden') continue;

                if (field.type === 'checkbox') {
                    field.checked = Boolean(value);
                } else {
                    field.value = value;
                }
            }
        } catch (e) {
            console.warn('Gagal memuat draft autosave:', e);
        }
    }

    // Save data (Debounced)
    let timeout = null;
    form.addEventListener('input', () => {
        clearTimeout(timeout);
        timeout = setTimeout(() => {
            const dataObj = {};
            const seenNames = new Set();

            form.querySelectorAll('input[name], select[name], textarea[name]').forEach(el => {
                const name = el.name;
                if (!name || seenNames.has(name)) return;
                seenNames.add(name);

                const elements = form.querySelectorAll(`[name="${CSS.escape(name)}"]`);
                if (elements[0].type === 'radio') {
                    const checked = Array.from(elements).find(r => r.checked);
                    if (checked) dataObj[name] = checked.value;
                    return;
                }

                if (elements.length > 1 || el.readOnly || el.type === 'hidden') return;

                if (el.type === 'checkbox') {
                    dataObj[name] = el.checked;
                } else {
                    dataObj[name] = el.value;
                }
            });

            localStorage.setItem(storageKey, JSON.stringify(dataObj));
        }, 1000);
    });

    form.addEventListener('submit', () => {
        localStorage.removeItem(storageKey);
    });
};
