// ==========================================
// Help Center JavaScript
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    // ==========================
    // FAQ Search
    // ==========================

    const searchInput = document.getElementById("searchHelp");

    if (searchInput) {

        searchInput.addEventListener("keyup", function () {

            const value = this.value.toLowerCase();

            const items = document.querySelectorAll(".accordion-item");

            items.forEach(function (item) {

                const text = item.innerText.toLowerCase();

                if (text.includes(value)) {

                    item.style.display = "block";

                } else {

                    item.style.display = "none";

                }

            });

        });

    }

    // ==========================
    // Contact Form Validation
    // ==========================

    const form = document.querySelector(".contact-box form");

    if (form) {

        form.addEventListener("submit", function (e) {

            e.preventDefault();

            const inputs = form.querySelectorAll("input, textarea");

            let valid = true;

            inputs.forEach(function (input) {

                if (input.value.trim() === "") {

                    input.style.borderColor = "red";

                    valid = false;

                } else {

                    input.style.borderColor = "#ced4da";

                }

            });

            if (valid) {

                alert("Thank you! Your support request has been submitted.");

                form.reset();

            }

        });

    }

    // ==========================
    // Reveal on Scroll
    // ==========================

    const cards = document.querySelectorAll(
        ".help-card, .support-card, .contact-box, .accordion-item"
    );

    function revealOnScroll() {

        const trigger = window.innerHeight * 0.85;

        cards.forEach(function (card) {

            const top = card.getBoundingClientRect().top;

            if (top < trigger) {

                card.classList.add("show-card");

            }

        });

    }

    window.addEventListener("scroll", revealOnScroll);

    revealOnScroll();

});

// ==========================
// Scroll To Top Button
// ==========================

const topButton = document.createElement("button");

topButton.innerHTML = "↑";

topButton.id = "scrollTop";

document.body.appendChild(topButton);

window.addEventListener("scroll", function () {

    if (window.scrollY > 300) {

        topButton.style.display = "block";

    } else {

        topButton.style.display = "none";

    }

});

topButton.addEventListener("click", function () {

    window.scrollTo({

        top: 0,

        behavior: "smooth"

    });

});