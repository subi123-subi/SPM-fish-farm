// =========================================================
// AURAMARINE COMPREHENSIVE PLATFORM CORE INTERACTION ENGINE
// =========================================================

let currentSelectedFish = null;
let cartState = JSON.parse(localStorage.getItem('auramarine_cart')) || [];

document.addEventListener("DOMContentLoaded", () => {
    syncCartUI();
    initializeGlobalNotificationInterceptors();
    initializeMobileMenu();
    initializeInspectorBuses();
    initializeRadialCategoryFilters();
    
    // If on the checkout dashboard invoice view, render state items automatically
    if (document.getElementById('invoice-items-hook')) {
        renderInvoiceDetails();
    }
});

// =========================================================
// RESPONSIVE MOBILE OVERLAY CURTAIN NAVIGATION LOGIC
// =========================================================
function initializeMobileMenu() {
    const toggle = document.getElementById('mobile-toggle');
    const links = document.getElementById('nav-links');
    
    if (toggle && links) {
        // 1. Toggle mobile menu visible/hidden states via hamburger burger icon
        toggle.addEventListener('click', () => {
            links.classList.toggle('active');
            
            // Animates standard bars icon into an 'X' close times indicator gracefully
            const icon = toggle.querySelector('i');
            if (icon) {
                icon.classList.toggle('fa-bars');
                icon.classList.toggle('fa-times');
            }
        });

        // 2. FIXED HIDE LOGIC: Instantly dismisses overlay if any option, link, or item area is selected
        const individualLinks = links.querySelectorAll('a, button, li');
        individualLinks.forEach(link => {
            link.addEventListener('click', () => {
                links.classList.remove('active');
                
                // Reset toggle button back to default hamburger structure shapes
                const icon = toggle.querySelector('i');
                if (icon) {
                    icon.classList.add('fa-bars');
                    icon.classList.remove('fa-times');
                }
            });
        });
    }
}

// =========================================================
// GLOBAL TOAST ALERT MESSAGING AND NOTIFICATION HANDLERS
// =========================================================
function initializeGlobalNotificationInterceptors() {
    const alerts = document.querySelectorAll('.flash-alert');
    alerts.forEach(alert => {
        const rawText = alert.getAttribute('data-raw-msg');
        if (rawText === 'SUCCESS_LOGIN') {
            alert.innerText = "🎉 Authentication verified! Welcome to AuraMarine.";
            alert.style.background = "linear-gradient(45deg, #66fcf1, #45f3ff)";
            alert.style.color = "#0b0c10";
        }
        // Auto dismiss active message alert cards gracefully from screen
        setTimeout(() => { 
            alert.style.opacity = '0'; 
            setTimeout(() => alert.remove(), 400); 
        }, 4000);
    });
}

// =========================================================
// OVERLAY DIALOG INSPECTOR MODAL SYSTEMS
// =========================================================
function initializeInspectorBuses() {
    const cards = document.querySelectorAll('.fish-card');
    cards.forEach(card => {
        const btn = card.querySelector('.view-details-btn');
        if (btn) {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                openInspector({
                    id: card.getAttribute('data-id'),
                    name: card.getAttribute('data-name'),
                    scientific: card.getAttribute('data-scientific'),
                    desc: card.getAttribute('data-desc'),
                    price: parseFloat(card.getAttribute('data-price')),
                    img: card.getAttribute('data-img')
                });
            });
        }
    });
}

function openInspector(fishObj) {
    currentSelectedFish = fishObj;
    document.getElementById('modal-img').src = fishObj.img;
    document.getElementById('modal-title').innerText = fishObj.name;
    document.getElementById('modal-scientific').innerText = fishObj.scientific;
    document.getElementById('modal-desc').innerText = fishObj.desc;
    document.getElementById('modal-price').innerText = `₹${fishObj.price.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
    
    document.getElementById('inspector-modal').classList.add('active');
}

function closeInspector() {
    document.getElementById('inspector-modal').classList.remove('active');
}

// =========================================================
// LOCAL STORAGE SHOPPING CART RUNTIME PIPELINES
// =========================================================
function executeAddToCart() {
    if (currentSelectedFish) {
        cartState.push(currentSelectedFish);
        localStorage.setItem('auramarine_cart', JSON.stringify(cartState));
        syncCartUI();
        closeInspector();
        
        // Show a custom added runtime toast notice dynamically on screen
        const alertBox = document.createElement('div');
        alertBox.className = "flash-alert";
        alertBox.innerText = `🛒 Added ${currentSelectedFish.name} directly to your purchase queue!`;
        
        let container = document.getElementById('flash-bus');
        if (!container) {
            container = document.createElement('div');
            container.id = 'flash-bus';
            container.className = 'flash-container';
            document.body.appendChild(container);
        }
        container.appendChild(alertBox);
        setTimeout(() => alertBox.remove(), 2500);
    }
}

function syncCartUI() {
    const counter = document.getElementById('cart-counter');
    if (counter) counter.innerText = cartState.length;
}

// =========================================================
// AUTHENTICATION TAB RE-ROUTING LOGIC PANELS
// =========================================================
function switchAuthTab(panelId) {
    document.querySelectorAll('.form-panel').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    
    document.getElementById(panelId).classList.add('active');
    event.target.classList.add('active');
}

// =========================================================
// RADIAL CATALOG FILTER CHIPS FILTERING SYSTEM
// =========================================================
function initializeRadialCategoryFilters() {
    const filterChips = document.querySelectorAll('.filter-chip');
    const fishCards = document.querySelectorAll('.fish-card.mix');

    filterChips.forEach(chip => {
        chip.addEventListener('click', (e) => {
            filterChips.forEach(c => c.classList.remove('active'));
            e.target.classList.add('active');

            const trackingFilterValue = e.target.getAttribute('data-filter');

            fishCards.forEach(card => {
                const targetCardCategory = card.getAttribute('data-category');
                if (trackingFilterValue === 'all' || targetCardCategory === trackingFilterValue) {
                    card.classList.remove('hidden-by-filter');
                } else {
                    card.classList.add('hidden-by-filter');
                }
            });
        });
    });
}

// =========================================================
// INVOICE SUMMARY ELEMENT COMPUTATION MATRIX
// =========================================================
function renderInvoiceDetails() {
    const hook = document.getElementById('invoice-items-hook');
    const totalHook = document.getElementById('invoice-total');
    if (cartState.length === 0) {
        hook.innerHTML = `<p style="color: var(--text-dim);">Your shopping cart is currently empty.</p>`;
        totalHook.innerText = "₹0.00";
        return;
    }
    
    hook.innerHTML = "";
    let total = 0;
    cartState.forEach(item => {
        total += item.price;
        hook.innerHTML += `
            <div class="invoice-item-row">
                <span><strong>${item.name}</strong> <br><small style="color:var(--neon-cyan);">${item.scientific}</small></span>
                <span>₹${item.price.toLocaleString('en-IN', {minimumFractionDigits: 2})}</span>
            </div>
        `;
    });
    totalHook.innerText = `₹${total.toLocaleString('en-IN', {minimumFractionDigits: 2})}`;
}

// =========================================================
// GOOGLE PAY INTEGRATION AND SIMULATION TERMINALS
// =========================================================
function triggerGpaySimulation() {
    document.getElementById('gpay-mock-anchor').classList.add('hidden');
    
    const processor = document.createElement('p');
    processor.innerText = "Connecting secure external Google Pay session parameter context...";
    processor.style.color = "var(--neon-yellow)";
    processor.style.marginTop = "20px";
    document.getElementById('payment-success-card').parentNode.insertBefore(processor, document.getElementById('payment-success-card'));
    
    setTimeout(() => {
        processor.remove();
        document.getElementById('payment-success-card').classList.remove('hidden');
    }, 2000);
}

function clearCartAndHome() {
    localStorage.removeItem('auramarine_cart');
    window.location.href = "/";
}

// =========================================================
// PORTFOLIO CUSTOM CONTACT DELIVERY ROUTER LINK SIGNALS
// =========================================================
function toggleContactModal(event) {
    if (event) event.preventDefault();
    const contactModal = document.getElementById('contact-modal');
    if (contactModal) {
        contactModal.classList.toggle('active');
    }
}

function handleContactSubmit(event) {
    event.preventDefault();
    
    const name = document.getElementById('contact-name').value;
    const email = document.getElementById('contact-email').value;
    const message = document.getElementById('contact-message').value;
    
    const packagePayload = {
        name: name,
        email: email,
        message: message
    };

    toggleContactModal();

    fetch('/api/contact', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(packagePayload)
    })
    .then(response => response.json())
    .then(result => {
        if (result.status === 'success') {
            const alertBox = document.createElement('div');
            alertBox.className = "flash-alert";
            alertBox.style.background = "linear-gradient(45deg, #66fcf1, #45f3ff)";
            alertBox.style.color = "#0b0c10";
            alertBox.innerText = `📡 Transmission Secure! Mail routed to evaluation servers successfully.`;
            
            let container = document.getElementById('flash-bus');
            if (!container) {
                container = document.createElement('div');
                container.id = 'flash-bus';
                container.className = 'flash-container';
                document.body.appendChild(container);
            }
            container.appendChild(alertBox);
            
            document.getElementById('contactForm').reset();
            
            setTimeout(() => { 
                alertBox.style.opacity = '0'; 
                setTimeout(() => alertBox.remove(), 400); 
            }, 5000);
        } else {
            alert("Gateway notification delivery disruption encountered.");
        }
    })
    .catch(error => {
        console.error("API Transmission failure:", error);
    });
}