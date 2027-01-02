function setInternalDeliveryEditable(editable) {
    const addressEl = document.getElementById("address_input");
    const picEl = document.getElementById("pic_input");
    const phoneEl = document.getElementById("phone_input");

    [addressEl, picEl, phoneEl].forEach(el => {
        if (!el) return;
        el.readOnly = !editable;
        if (editable) {
            el.classList.remove("readonly-field");
        } else {
            el.classList.add("readonly-field");
        }
    });

    if (editable) {
        if (addressEl) addressEl.placeholder = "Masukkan Nama Perusahaan & Alamat pengiriman";
        if (picEl) picEl.placeholder = "Masukkan Nama PIC Internal";
        if (phoneEl) phoneEl.placeholder = "Masukkan No. Telepon PIC Internal";
    } else {
        if (addressEl) addressEl.placeholder = "Otomatis dari Sub-Department";
        if (picEl) picEl.placeholder = "Otomatis dari Sub-Department";
        if (phoneEl) phoneEl.placeholder = "Otomatis dari Sub-Department";
    }
}

function toggleSubDeptManual(show) {
    const wrapper = document.getElementById("sub_dept_manual_wrapper");
    const nameInput = document.getElementById("sub_dept_manual_name");
    if (wrapper) wrapper.style.display = show ? "grid" : "none";
    if (nameInput) nameInput.required = show;
    setInternalDeliveryEditable(show);
}

document.addEventListener("DOMContentLoaded", function () {
    const deptSelect = document.getElementById("dept_select");
    const subDeptSelect = document.getElementById("sub_dept_select");
    const deptManualWrapper = document.getElementById("dept_manual_wrapper");
    const deptManualName = document.getElementById("dept_manual_name");

    if (deptSelect) {
        deptSelect.addEventListener("change", function (e) {
            const deptCode = e.target.value;

            if (subDeptSelect) {
                subDeptSelect.innerHTML = '<option value="">-- Pilih Sub Dept --</option>';
            }

            const picInput = document.getElementById("pic_input");
            const phoneInput = document.getElementById("phone_input");
            const deliverTo = document.querySelector('[name="address_input"]');
            if (deliverTo) deliverTo.value = "";
            if (picInput) picInput.value = "";
            if (phoneInput) phoneInput.value = "";

            if (deptCode === "manual") {
                if (deptManualWrapper) deptManualWrapper.style.display = "grid";
                if (deptManualName) deptManualName.required = true;

                if (subDeptSelect) {
                    const othersOpt = document.createElement("option");
                    othersOpt.value = "manual";
                    othersOpt.textContent = "Others (Tambah Sub-Dept Baru)";
                    subDeptSelect.appendChild(othersOpt);
                    subDeptSelect.value = "manual";
                }
                toggleSubDeptManual(true);
                return;
            }

            if (deptManualWrapper) deptManualWrapper.style.display = "none";
            if (deptManualName) {
                deptManualName.required = false;
                deptManualName.value = "";
            }
            const deptManualCode = document.getElementById("dept_manual_code");
            if (deptManualCode) deptManualCode.value = "";

            toggleSubDeptManual(false);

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

                    if (subDeptSelect) {
                        const othersOpt = document.createElement("option");
                        othersOpt.value = "manual";
                        othersOpt.textContent = "Others (Tambah Sub-Dept Baru)";
                        subDeptSelect.appendChild(othersOpt);
                    }
                });
        });
    }
});

document.addEventListener("change", function (e) {
    if (e.target.id !== "sub_dept_select") return;

    const subCode = e.target.value;
    if (!subCode) {
        toggleSubDeptManual(false);
        return;
    }

    if (subCode === "manual") {
        const picInput = document.getElementById("pic_input");
        const phoneInput = document.getElementById("phone_input");
        const deliverTo = document.querySelector('[name="address_input"]');
        if (deliverTo) deliverTo.value = "";
        if (picInput) picInput.value = "";
        if (phoneInput) phoneInput.value = "";
        toggleSubDeptManual(true);
        return;
    }

    toggleSubDeptManual(false);

    fetch(`/api/subdepartment/${subCode}`)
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
