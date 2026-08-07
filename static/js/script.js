// 1. Fitur Autofill PAF Number dari MR Number
const mrInput = document.getElementById('mr_number');
const pafInput = document.getElementById('paf_number');

if (mrInput && pafInput) {
    mrInput.addEventListener('input', function() {
        const mrValue = this.value.trim();
        if (mrValue) {
            const firstDashIndex = mrValue.indexOf('-');
            if (firstDashIndex !== -1) {
                pafInput.value = 'PAF' + mrValue.substring(firstDashIndex);
            } else {
                pafInput.value = 'PAF-' + mrValue;
            }
        } else {
            pafInput.value = '';
        }
    });
}

// 2. Fitur Mirroring Tanggal Requestor ke Approval
const mainDate = document.getElementById('main_date');
const autoDates = document.querySelectorAll('.auto-date');

if (mainDate) {
    mainDate.addEventListener('change', function() {
        const selectedDate = this.value;
        autoDates.forEach(function(input) {
            input.value = selectedDate;
        });
    });
}


// 3. Logika Autofill untuk SEMUA Vendor Dropdown
document.addEventListener('change', function(e) {
    if (e.target.classList.contains('vendor-dropdown')) {
        const vendorCode = e.target.value;
        if (!vendorCode) return;

        fetch(`/api/vendor/${vendorCode}`)
            .then(res => res.json())
            .then(data => {
                // Hanya Q1 yang mengisi kolom bawah (sesuai kebutuhanmu)
                if (e.target.name === 'vendor_q1') {
                    document.querySelector('input[name="order_to"]').value = `${data.name} - ${data.address}`;
                    document.querySelector('input[name="attn_vendor"]').value = data.pic;
                    document.querySelector('input[name="telp_vendor"]').value = data.phone;
                }
            });
    }
});

// Hanya picu autofill jika yang diubah adalah vendor_q1
const q1Select = document.querySelector('select[name="vendor_q1"]');

if (q1Select) {
    q1Select.addEventListener('change', function() {
        const vendorCode = this.value;
        if (!vendorCode) return;
        
        fetch(`/api/vendor/${vendorCode}`)
            .then(response => response.json())
            .then(data => {
                if (data.name) {
                    // Ini hanya akan mengisi jika vendor_q1 yang diubah
                    document.querySelector('input[name="order_to"]').value = `${data.name} - ${data.address}`;
                    document.querySelector('input[name="attn_vendor"]').value = data.pic;
                    document.querySelector('input[name="telp_vendor"]').value = data.phone;
                }
            });
    });
}

// 1. Load Department saat halaman dibuka
fetch('/api/departments')
    .then(res => res.json())
    .then(data => {
        const select = document.getElementById('dept_select');
        data.forEach(d => {
            let opt = document.createElement('option');
            opt.value = d.code;
            opt.innerHTML = d.name;
            select.appendChild(opt);
        });
    });

// 2. Saat Dept dipilih, update Sub-Dept
document.getElementById('dept_select').addEventListener('change', function() {
    const deptCode = this.value;
    const subSelect = document.getElementById('sub_dept_select');
    subSelect.innerHTML = '<option value="">Pilih Sub-Dept...</option>'; // Reset

    fetch('/api/subdepartments')
        .then(res => res.json())
        .then(data => {
            // Filter sub-department berdasarkan dept_code
            const filtered = data.filter(s => s.department_code === deptCode);
            filtered.forEach(s => {
                let opt = document.createElement('option');
                opt.value = s.code;
                opt.innerHTML = s.name;
                // Simpan data PIC & Phone di atribut data
                opt.dataset.address = s.address || "";
                opt.dataset.pic = s.pic || "";
                opt.dataset.phone = s.phone || "";
                subSelect.appendChild(opt);
            });
        });
});

// 3. Logika Autofill PIC & Phone saat Sub-Dept dipilih
// document.getElementById('sub_dept_select').addEventListener('change', function() {

//     const selectedOption = this.options[this.selectedIndex];

//     if (selectedOption.value) {

//         document.getElementById('address_input').value =
//             selectedOption.dataset.address || "";

//         document.getElementById('pic_input').value =
//             selectedOption.dataset.pic || "";

//         document.getElementById('phone_input').value =
//             selectedOption.dataset.phone || "";

//     } else {

//         document.getElementById('address_input').value = "";
//         document.getElementById('pic_input').value = "";
//         document.getElementById('phone_input').value = "";

//     }

// });