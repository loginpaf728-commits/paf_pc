document.addEventListener("DOMContentLoaded", function () {
    const deptSelect = document.getElementById("dept_select");
    const subDeptSelect = document.getElementById("sub_dept_select");

    // 1. Event saat Department dipilih
    if (deptSelect) {
        deptSelect.addEventListener("change", function (e) {
            const deptCode = e.target.value;
            
            if (subDeptSelect) subDeptSelect.innerHTML = '<option value="">-- Pilih Sub Dept --</option>';

            // CARA AMAN: Cek dulu apakah elemennya ada di halaman ini
            const picInput = document.getElementById("pic_input");
            const phoneInput = document.getElementById("phone_input");
            const deliverTo = document.querySelector('[name="address_input"]');
            
            if (deliverTo) deliverTo.value = "";
            if (picInput) picInput.value = "";
            if (phoneInput) phoneInput.value = "";

            if (!deptCode) return;

            fetch("/api/subdepartments")
                .then(response => response.json())
                .then(data => {
                    data.filter(sub => sub.department_code === deptCode)
                        .forEach(sub => {
                            const option = document.createElement("option");
                            option.value = sub.code;
                            option.textContent = sub.name;
                            if (subDeptSelect) subDeptSelect.appendChild(option);
                        });
                });
        });
    }
    
    // ... (sisa kode lainnya)
});
document.addEventListener("change", function(e) {
    if (e.target.id !== "sub_dept_select") return;

    const subCode = e.target.value;
    if (!subCode) return;

    fetch(`/api/subdepartment/${subCode}`)
    .then(res => res.json())
    .then(data => {
    console.log('HASIL:', data);

    const deliverTo = document.querySelector('[name="address_input"]');
    console.log('deliverTo element:', deliverTo);   // <-- tambahin ini

    if (deliverTo) {
        deliverTo.value = (data.company_name || "") + "\n" + (data.company_address || "");
    } else {
        console.warn('address_input textarea TIDAK DITEMUKAN di DOM!');
    }

    const picField = document.getElementById("pic_input");
    if (picField) picField.value = data.pic || "";

    const phoneField = document.getElementById("phone_input");
    if (phoneField) phoneField.value = data.phone || "";
})
    .catch(err => console.error(err));
});