document.addEventListener('DOMContentLoaded', () => {

    // 1. Autofill PAF Number
    const mrInput = document.getElementById('mr_number');
    const pafInput = document.getElementById('paf_number');

    if (mrInput && pafInput) {
        mrInput.addEventListener('input', function() {
            const start = this.selectionStart;
            const end = this.selectionEnd;
            this.value = this.value.toUpperCase();
            if (start !== null && end !== null) {
                this.setSelectionRange(start, end);
            }

            const val = this.value.trim();

            pafInput.value = (val
                ? (val.includes('-')
                    ? 'PAF' + val.substring(val.indexOf('-'))
                    : 'PAF-' + val)
                : '').toUpperCase();
        });
    }


    // 2. Autofill tanggal
    const mainDate = document.getElementById('main_date');

    if (mainDate) {
        if (!mainDate.value) {
            const today = new Date();
            mainDate.value =
                today.getFullYear() + "-" +
                String(today.getMonth() + 1).padStart(2, '0') + "-" +
                String(today.getDate()).padStart(2, '0');
        }

        const syncApprovalDates = () => {
            document.querySelectorAll('.auto-date')
                .forEach(el => el.value = mainDate.value);
        };

        syncApprovalDates();
        mainDate.addEventListener('change', syncApprovalDates);
    }


    // 3. Dropdown Manual (TOP & STOCK)
    function setupManualDropdown(selectId, inputId) {
        const select = document.getElementById(selectId);
        const input = document.getElementById(inputId);

        if (!select || !input) return;

        select.addEventListener('change', function() {

            if (this.value === 'manual') {
                input.style.display = 'block';
                input.required = true;
                input.focus();
            } else {
                input.style.display = 'none';
                input.required = false;
                input.value = '';
            }

        });
    }


    setupManualDropdown('top', 'top_manual');
    setupManualDropdown('stock_select', 'stock_manual');


});

document.getElementById('reason_others')
.addEventListener('change', function() {

    const input = document.getElementById('others_detail');

    if (this.checked) {
        input.style.display = 'inline-block';
    } else {
        input.style.display = 'none';
        input.value = '';
    }

});
