let orders = [];

/* SHOW SECTIONS */

function showSection(sectionId) {

    document.querySelectorAll(".page-section").forEach(section => {
        section.classList.remove("active");
    });

    document.getElementById(sectionId).classList.add("active");
}


/* LOAD PRODUCTS */

async function loadProducts() {

    const response = await fetch("/products");

    const products = await response.json();

    displayProducts(products, "allProducts");

    displayProducts(products, "results");
}


/* DISPLAY PRODUCTS */

function displayProducts(products, containerId) {

    const container = document.getElementById(containerId);

    container.innerHTML = "";

    if (products.length === 0) {

        container.innerHTML = `
            <h2>No products found</h2>
        `;

        return;
    }

    products.forEach(product => {

        container.innerHTML += `

        <div class="product-card">

            <img src="${product.image}" alt="${product.name}">

            <div class="product-info">

                <h3>${product.name}</h3>

                <p>${product.description}</p>

                <p class="price">${product.price}</p>

                <span class="category">${product.category}</span>

                <button class="buy-btn"
                    onclick="placeOrder(
                        '${product.name}',
                        '${product.price}'
                    )">
                    Buy Now
                </button>

            </div>

        </div>

        `;
    });
}


/* SEARCH PRODUCTS */

async function searchProducts() {

    const query = document
        .getElementById("searchInput")
        .value;

    const response = await fetch("/search?q=" + encodeURIComponent(query));

    const products = await response.json();

    displayProducts(products, "results");
}


/* ========================= */
/* NEW CODE - PRESS ENTER TO SEARCH */
/* ========================= */

document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("searchInput");

    if (searchInput) {

        searchInput.addEventListener("keydown", function (event) {

            if (event.key === "Enter") {

                event.preventDefault();

                searchProducts();

            }

        });

    }

});


/* PLACE ORDER */

function placeOrder(productName, productPrice) {

    const order = {
        name: productName,
        price: productPrice,
        status: "Order Placed"
    };

    orders.push(order);

    updateOrders();

    alert(productName + " ordered successfully!");

    showSection("orders");
}


/* UPDATE ORDERS SECTION */

function updateOrders() {

    const ordersContainer = document.getElementById("ordersContainer");

    if (orders.length === 0) {

        ordersContainer.innerHTML = `
            <div class="info-box">
                No orders placed yet.
            </div>
        `;

        return;
    }

    ordersContainer.innerHTML = "";

    orders.forEach(order => {

        ordersContainer.innerHTML += `

        <div class="order-card">

            <div>

                <h3>${order.name}</h3>

                <p>${order.price}</p>

            </div>

            <div class="order-status">
                ${order.status}
            </div>

        </div>

        `;
    });
}


/* SUBMIT COMPLAINT */

function submitComplaint() {

    const name = document.getElementById("complaintName").value;

    const email = document.getElementById("complaintEmail").value;

    const message = document.getElementById("complaintMessage").value;

    if (!name || !email || !message) {

        alert("Please fill all fields");

        return;
    }

    alert("Complaint submitted successfully!");

    document.getElementById("complaintName").value = "";

    document.getElementById("complaintEmail").value = "";

    document.getElementById("complaintMessage").value = "";
}


/* INITIAL LOAD */

loadProducts();

updateOrders();