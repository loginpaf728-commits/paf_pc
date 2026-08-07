window.enableAutoSave = function(formId, storageKey) {
    const form = document.getElementById(formId);
    if (!form) return;

    // Load data - skip readonly fields
    const saved = localStorage.getItem(storageKey);
    if (saved) {
        const data = JSON.parse(saved);
        for (const [name, value] of Object.entries(data)) {
            const field = form.elements[name];
            if (field && !field.readOnly) {   // <- skip readonly
                field.value = value;
            }
        }
    }

    // Save data (Debounced) - skip readonly fields
    let timeout = null;
    form.addEventListener('input', () => {
        clearTimeout(timeout);
        timeout = setTimeout(() => {
            const formData = new FormData(form);
            const dataObj = {};
            for (const [name, value] of formData.entries()) {
                const field = form.elements[name];
                if (field && !field.readOnly) {   // <- skip readonly
                    dataObj[name] = value;
                }
            }
            localStorage.setItem(storageKey, JSON.stringify(dataObj));
            console.log(`Draft ${storageKey} tersimpan.`);
        }, 1000);
    });

    form.addEventListener('submit', () => {
        localStorage.removeItem(storageKey);
    });
};