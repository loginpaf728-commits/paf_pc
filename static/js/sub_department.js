document.addEventListener("DOMContentLoaded", function () {
    const deptSelect = document.getElementById("dept_select");
    const subDeptSelect = document.getElementById("sub_dept_select");

    let cachedSubDepts = null;
    let loadPromise = null;

    function loadAllSubDepts() {
        if (cachedSubDepts) return Promise.resolve(cachedSubDepts);
        if (!loadPromise) {
            loadPromise = fetch("/api/subdepartments")
                .then(res => res.json())
                .then(data => {
                    cachedSubDepts = Array.isArray(data) ? data : [];
                    return cachedSubDepts;
                })
                .catch(err => {
                    console.error("Gagal memuat sub-department:", err);
                    loadPromise = null; // izinkan retry jika gagal
                    return [];
                });
        }
        return loadPromise;
    }

    function fillInternalDelivery(data) {
        if (!data) return;
        const deliverTo = document.querySelector('[name="address_input"]');
        if (deliverTo) {
            deliverTo.value = (data.company_name || "") + "\n" + (data.company_address || "");
        }
        const picField = document.getElementById("pic_input");
        if (picField) picField.value = data.pic || "";
        const phoneField = document.getElementById("phone_input");
        if (phoneField) phoneField.value = data.phone || "";
    }

    function populateSubDepts(deptCode) {
        if (!subDeptSelect) return;

        const cleanDept = (deptCode || "").trim().toUpperCase();
        subDeptSelect.innerHTML = '<option value="">-- Pilih Sub Dept --</option>';

        const deliverTo = document.querySelector('[name="address_input"]');
        const picInput = document.getElementById("pic_input");
        const phoneInput = document.getElementById("phone_input");
        if (deliverTo) deliverTo.value = "";
        if (picInput) picInput.value = "";
        if (phoneInput) phoneInput.value = "";

        if (!cleanDept) return;

        if (!cachedSubDepts) {
            subDeptSelect.innerHTML = '<option value="">Memuat Sub Dept...</option>';
        }

        loadAllSubDepts().then(data => {
            if ((deptSelect?.value || "").trim().toUpperCase() !== cleanDept) return;

            subDeptSelect.innerHTML = '<option value="">-- Pilih Sub Dept --</option>';
            data
                .filter(sub => (sub.department_code || "").trim().toUpperCase() === cleanDept)
                .forEach(sub => {
                    const option = document.createElement("option");
                    option.value = sub.code;
                    option.textContent = sub.name;
                    subDeptSelect.appendChild(option);
                });
        });
    }

    // Preload langsung saat halaman dibuka agar saat pilih Dept langsung muncul (0ms)
    loadAllSubDepts();

    if (deptSelect) {
        deptSelect.addEventListener("change", function (e) {
            populateSubDepts(e.target.value);
        });
    }

    if (subDeptSelect) {
        subDeptSelect.addEventListener("change", function (e) {
            const subCode = (e.target.value || "").trim().toUpperCase();
            if (!subCode) return;

            // Cek cache dulu (instan tanpa tunggu network)
            if (cachedSubDepts) {
                const match = cachedSubDepts.find(s => (s.code || "").trim().toUpperCase() === subCode);
                if (match) {
                    fillInternalDelivery(match);
                    return;
                }
            }

            fetch(`/api/subdepartment/${encodeURIComponent(subCode)}`)
                .then(res => res.json())
                .then(fillInternalDelivery)
                .catch(err => console.error(err));
        });
    }
});
