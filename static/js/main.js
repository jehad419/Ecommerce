
document.addEventListener("DOMContentLoaded", function () {

    // Add to Cart
    document.querySelectorAll(".add-to-cart").forEach(button => {
        button.addEventListener("click", function () {
            const originalText = this.innerText;

            this.innerText = "Added ✓";
            this.classList.add("btn-success");

            setTimeout(() => {
                this.innerText = originalText;
                this.classList.remove("btn-success");
            }, 1500);
        });
    });


    // Wishlist Toggle
    document.querySelectorAll(".wishlist-btn").forEach(button => {
        button.addEventListener("click", function () {
            this.classList.toggle("active");

            const icon = this.querySelector("i");

            if (icon) {
                icon.classList.toggle("bi-heart");
                icon.classList.toggle("bi-heart-fill");
            }
        });
    });


    // Quantity Controls
    document.querySelectorAll(".quantity-control").forEach(control => {
        const input = control.querySelector("input");
        const minus = control.querySelector(".qty-minus");
        const plus = control.querySelector(".qty-plus");

        if (!input) return;

        minus?.addEventListener("click", () => {
            let value = parseInt(input.value) || 1;

            if (value > 1) {
                input.value = value - 1;
            }
        });

        plus?.addEventListener("click", () => {
            let value = parseInt(input.value) || 1;
            input.value = value + 1;
        });

        input.addEventListener("change", () => {
            if (parseInt(input.value) < 1 || !input.value) {
                input.value = 1;
            }
        });
    });


    // Product Color Selection
    document.querySelectorAll(".color-dot").forEach(button => {
        button.addEventListener("click", function () {
            document.querySelectorAll(".color-dot").forEach(item => {
                item.classList.remove("selected");
            });

            this.classList.add("selected");

            const selectedColor = document.getElementById("selectedColor");

            if (selectedColor) {
                selectedColor.innerText =
                    "Selected: " + this.dataset.color;
            }
        });
    });


    // Product Size Selection
    document.querySelectorAll(".size-btn").forEach(button => {
        button.addEventListener("click", function () {
            document.querySelectorAll(".size-btn").forEach(item => {
                item.classList.remove("selected");
            });

            this.classList.add("selected");
        });
    });


    // Price Range
    const priceRange = document.getElementById("priceRange");
    const priceValue = document.getElementById("priceValue");

    if (priceRange && priceValue) {
        priceRange.addEventListener("input", function () {
            priceValue.innerText = this.value;
        });
    }


    // Remove Cart Item
    document.querySelectorAll(".remove-item").forEach(button => {
        button.addEventListener("click", function (event) {
            event.preventDefault();

            const cartItem = this.closest(".cart-item");

            if (cartItem) {
                cartItem.remove();
            }
        });
    });


    // Remove Wishlist Item
    document.querySelectorAll(".remove-wishlist").forEach(button => {
        button.addEventListener("click", function () {
            const productCard = this.closest(".col-6");

            if (productCard) {
                productCard.remove();
            }
        });
    });


    // Payment Method Selection
    const paymentOptions = document.querySelectorAll(
        'input[name="payment"]'
    );

    const cardInfo = document.getElementById("card-info");
    const payButton = document.getElementById("payButton");

    paymentOptions.forEach(option => {
        option.addEventListener("change", function () {

            document.querySelectorAll(".payment-option").forEach(item => {
                item.classList.remove("selected");
            });

            this.closest(".payment-option").classList.add("selected");

            if (cardInfo) {
                cardInfo.style.display =
                    this.value === "stripe" ? "block" : "none";
            }

            if (payButton) {
                payButton.innerText =
                    this.value === "stripe"
                    ? "Pay ৳4,300"
                    : "Place Order";
            }
        });
    });


    // Checkout Form Demo
    const checkoutForm = document.getElementById("checkoutForm");

    checkoutForm?.addEventListener("submit", function (event) {
        event.preventDefault();

        if (this.checkValidity()) {
            window.location.href = "payment.html";
        } else {
            this.reportValidity();
        }
    });


    // Newsletter Demo
    document.querySelectorAll(".newsletter-form").forEach(form => {
        form.addEventListener("submit", function (event) {
            event.preventDefault();
            alert("Thanks for subscribing!");
        });
    });

});


// Product Image Gallery
function changeImage(element) {

    const mainImage = document.getElementById("mainProductImage");

    if (!mainImage) return;

    mainImage.src = element.src;

    document.querySelectorAll(".gallery-thumb").forEach(image => {
        image.classList.remove("active");
    });

    element.classList.add("active");
}
const quantityInput = document.getElementById("quantity");
const minusBtn = document.querySelector(".qty-minus");
const plusBtn = document.querySelector(".qty-plus");

minusBtn.addEventListener("click", () => {
    let quantity = Number(quantityInput.value);
    let min = Number(quantityInput.min);

    if (quantity > min) {
        quantityInput.value = quantity - 1;
    }
});

plusBtn.addEventListener("click", () => {
    let quantity = Number(quantityInput.value);
    let max = Number(quantityInput.max);

    if (quantity < max) {
        quantityInput.value = quantity + 1;
    }
});

// Prevent invalid manual input
quantityInput.addEventListener("change", () => {
    let quantity = Number(quantityInput.value);
    let min = Number(quantityInput.min);
    let max = Number(quantityInput.max);

    if (!Number.isInteger(quantity) || quantity < min) {
        quantityInput.value = min;
    } else if (quantity > max) {
        quantityInput.value = max;
    }
});



sizeButtons.forEach(button => {
    button.addEventListener("click", () => {

        const stock = Number(button.dataset.stock);

        quantityInput.max = stock;
        quantityInput.value = stock > 0 ? 1 : 0;

        document.getElementById("addToCart").disabled = stock <= 0;

    });
});

