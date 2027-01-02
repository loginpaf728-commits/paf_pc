document.addEventListener("DOMContentLoaded", () => {
    let cachedVendors = [];

    function fillVendorDelivery(v) {
        const orderTo = document.querySelector('[name="order_to"]');
        const attn = document.querySelector('[name="attn_vendor"]');
        const telp = document.querySelector('[name="telp_vendor"]');

        if (!v) {
            if (orderTo) orderTo.value = "";
            if (attn) attn.value = "";
            if (telp) telp.value = "";
            return;
        }
        if (orderTo) orderTo.value = (v.name || "") + "\n" + (v.address || "");
        if (attn) attn.value = v.pic || "";
        if (telp) telp.value = v.phone || "";
    }

    function enhanceVendorSelect(select, vendors) {
        // Isi <select> asli agar tetap kompatibel dengan submit form & autosave
        vendors.forEach(v => {
            const opt = document.createElement("option");
            opt.value = v.code;
            opt.textContent = v.name;
            select.appendChild(opt);
        });

        // Buat wrapper searchable combobox
        const wrapper = document.createElement("div");
        wrapper.className = "vendor-combobox";

        const searchInput = document.createElement("input");
        searchInput.type = "text";
        searchInput.className = "vendor-search-input";
        searchInput.placeholder = "Cari atau pilih vendor...";
        searchInput.autocomplete = "off";

        const listEl = document.createElement("div");
        listEl.className = "vendor-search-list";
        listEl.style.display = "none";

        select.style.display = "none";
        select.parentNode.insertBefore(wrapper, select);
        wrapper.appendChild(searchInput);
        wrapper.appendChild(listEl);
        wrapper.appendChild(select);

        // Jika select sudah punya value (misal dari autosave), sinkronkan teksnya
        if (select.value) {
            const initial = vendors.find(v => v.code === select.value);
            if (initial) searchInput.value = initial.name;
        }

        function renderList(query) {
            const q = (query || "").trim().toLowerCase();
            const filtered = q
                ? vendors.filter(v =>
                    (v.name || "").toLowerCase().includes(q) ||
                    (v.code || "").toLowerCase().includes(q)
                )
                : vendors;

            listEl.innerHTML = "";
            if (filtered.length === 0) {
                const empty = document.createElement("div");
                empty.className = "vendor-search-empty";
                empty.textContent = "Vendor tidak ditemukan";
                listEl.appendChild(empty);
                return;
            }

            filtered.forEach(v => {
                const item = document.createElement("div");
                item.className = "vendor-search-item";
                if (select.value === v.code) item.classList.add("active");

                const nameSpan = document.createElement("span");
                nameSpan.textContent = v.name;
                const codeSpan = document.createElement("span");
                codeSpan.className = "badge-code";
                codeSpan.textContent = v.code;

                item.appendChild(nameSpan);
                item.appendChild(codeSpan);

                item.addEventListener("pointerdown", (e) => {
                    e.preventDefault();
                    select.value = v.code;
                    searchInput.value = v.name;
                    listEl.style.display = "none";
                    select.dispatchEvent(new Event("change", { bubbles: true }));
                });

                listEl.appendChild(item);
            });
        }

        searchInput.addEventListener("focus", () => {
            renderList("");
            listEl.style.display = "block";
        });

        searchInput.addEventListener("input", () => {
            if (!searchInput.value.trim()) {
                select.value = "";
                select.dispatchEvent(new Event("change", { bubbles: true }));
            }
            renderList(searchInput.value);
            listEl.style.display = "block";
        });

        searchInput.addEventListener("blur", () => {
            setTimeout(() => {
                listEl.style.display = "none";
                // Kembalikan teks ke vendor terpilih jika user mengetik sebagian tanpa memilih
                const selected = vendors.find(v => v.code === select.value);
                searchInput.value = selected ? selected.name : "";
            }, 150);
        });
    }

    fetch("/api/vendors")
        .then(res => res.json())
        .then(vendors => {
            cachedVendors = Array.isArray(vendors) ? vendors : [];
            document.querySelectorAll(".vendor-dropdown").forEach(dropdown => {
                enhanceVendorSelect(dropdown, cachedVendors);
            });
        })
        .catch(err => console.error("Gagal memuat vendor:", err));

    document.addEventListener("change", function (e) {
        if (!e.target.classList.contains("vendor-dropdown")) return;
        // Hanya Quotation #1 yang mengisi Delivery Info (Order To, Attention, Telephone)
        if (e.target.name !== "vendor_q1") return;

        const code = e.target.value;
        if (!code) {
            fillVendorDelivery(null);
            return;
        }

        const cached = cachedVendors.find(v => v.code === code);
        if (cached) {
            fillVendorDelivery(cached);
            return;
        }

        fetch(`/api/vendor/${encodeURIComponent(code)}`)
            .then(res => res.json())
            .then(fillVendorDelivery)
            .catch(err => console.error(err));
    });
});
