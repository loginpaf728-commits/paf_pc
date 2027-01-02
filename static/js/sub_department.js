document.addEventListener("DOMContentLoaded", function () {
    const deptSelect = document.getElementById("dept_select");
    const subDeptSelect = document.getElementById("sub_dept_select");

    if (deptSelect) {
        deptSelect.addEventListener("change", function (e) {
            const deptCode = (e.target.value || "").trim().toUpperCase();

            if (subDeptSelect) {
                subDeptSelect.innerHTML = '<option value="">-- Pilih Sub Dept --</option>';
            }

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
                    if (!Array.isArray(data) || !subDeptSelect) return;
                    // Abaikan response lama jika user sudah mengganti department lagi
                    if ((deptSelect.value || "").trim().toUpperCase() !== deptCode) return;

                    subDeptSelect.innerHTML = '<option value="">-- Pilih Sub Dept --</option>';
                    data
                        .filter(sub => (sub.department_code || "").trim().toUpperCase() === deptCode)
                        .forEach(sub => {
                            const option = document.createElement("option");
                            option.value = sub.code;
                            option.textContent = sub.name;
                            subDeptSelect.appendChild(option);
                        });
                })
                .catch(err => console.error("Gagal memuat sub-department:", err));
        });
    }
});

document.addEventListener("change", function (e) {
    if (e.target.id !== "sub_dept_select") return;

    const subCode = (e.target.value || "").trim();
    if (!subCode) return;

    fetch(`/api/subdepartment/${encodeURIComponent(subCode)}`)
        .then(res => res.json())
        .then(data => {
            if (!data) return;

            const deliverTo = document.querySelector('[name="address_input"]');
            if (deliverTo) {
                deliverTo.value = (data.company_name || "") + "\n" + (data.company_address || "");
            }

            const picField = document.getElementById("pic_input");
            if (picField) picField.value = data.pic || "";

            const phoneField = document.getElementById("phone_input");
            if (phoneField) phoneField.value = data.phone || "";
        })
        .catch(err => console.error(err));
});
