// ==========================
// Navbar Shadow on Scroll
// ==========================

window.addEventListener("scroll", function () {

    const navbar = document.querySelector(".navbar");

    if (window.scrollY > 40) {
        navbar.classList.add("shadow");
    } else {
        navbar.classList.remove("shadow");
    }

});

// ==========================
// Smooth Scroll
// ==========================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        const target = document.querySelector(this.getAttribute("href"));

        if (target) {

            target.scrollIntoView({
                behavior: "smooth"
            });

        }

    });

});

// ==========================
// Set Minimum Date = Today
// ==========================

const dateInput = document.querySelector("#appointment_date");

if (dateInput) {

    const today = new Date();

    const yyyy = today.getFullYear();

    const mm = String(today.getMonth() + 1).padStart(2, "0");

    const dd = String(today.getDate()).padStart(2, "0");

    dateInput.min = `${yyyy}-${mm}-${dd}`;

}

// ==========================
// Form Validation
// ==========================

const form = document.querySelector("#appointmentForm");

if (form) {

    form.addEventListener("submit", function (e) {

        const patient = document.querySelector("#patient_name").value.trim();

        const phone = document.querySelector("#phone").value.trim();

        const email = document.querySelector("#email").value.trim();

        if (patient === "") {

            alert("Please enter patient name.");

            e.preventDefault();

            return;
        }

        if (phone.length < 10) {

            alert("Please enter a valid phone number.");

            e.preventDefault();

            return;
        }

        if (!email.includes("@")) {

            alert("Please enter a valid email.");

            e.preventDefault();

            return;
        }

    });

}

// ==========================
// Success Message
// ==========================

const success = document.querySelector(".success-message");

if (success) {

    setTimeout(() => {

        success.style.display = "none";

    }, 5000);

}

// ==========================
// Scroll to Top Button
// ==========================

const topBtn = document.querySelector("#topBtn");

window.onscroll = function () {

    if (document.body.scrollTop > 300 || document.documentElement.scrollTop > 300) {

        if (topBtn) {

            topBtn.style.display = "block";

        }

    } else {

        if (topBtn) {

            topBtn.style.display = "none";

        }

    }

};

if (topBtn) {

    topBtn.addEventListener("click", function () {

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    });

}

// ==========================
// Loading Animation
// ==========================

window.addEventListener("load", function () {

    const loader = document.querySelector(".loader");

    if (loader) {

        loader.style.display = "none";

    }

});