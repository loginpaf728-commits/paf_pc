document.addEventListener("DOMContentLoaded", () => {

    fetch("/api/vendors")
        .then(res => res.json())
        .then(vendors => {

            const dropdowns =
                document.querySelectorAll(".vendor-dropdown");

            dropdowns.forEach(dropdown => {

                vendors.forEach(v => {

                    let opt = document.createElement("option");

                    opt.value = v.code;

                    opt.text = v.name;

                    dropdown.appendChild(opt);

                });

            });

        });

});


document.addEventListener("change", function(e){

    if(!e.target.classList.contains("vendor-dropdown")) return;

    fetch(`/api/vendor/${e.target.value}`)
    .then(res => res.json())
    .then(data => {

        // Nama vendor + alamat di baris berbeda
        document.querySelector('[name="order_to"]').value =
            data.name + "\n" + data.address;

        // PIC vendor
        document.querySelector('[name="attn_vendor"]').value =
            data.pic;

        // Telephone vendor
        document.querySelector('[name="telp_vendor"]').value =
            data.phone;

    });

});