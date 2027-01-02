document.addEventListener("DOMContentLoaded", () => {
    const deptSelect = document.getElementById("dept_select");
    if (!deptSelect) return;

    fetch("/api/departments")
        .then(res => res.json())
        .then(data => {
            data.forEach(d => {
                const option = document.createElement("option");
                option.value = d.code;
                option.textContent = d.name;
                deptSelect.appendChild(option);
            });

            const othersOpt = document.createElement("option");
            othersOpt.value = "manual";
            othersOpt.textContent = "Others (Tambah Department Baru)";
            deptSelect.appendChild(othersOpt);
        });
});
