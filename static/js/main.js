document.addEventListener('DOMContentLoaded', () => {
    // Fade out flash messages
    const flashMessages = document.querySelectorAll('.flash-msg');
    setTimeout(() => {
        flashMessages.forEach(msg => {
            msg.style.opacity = '0';
            setTimeout(() => msg.remove(), 500);
        });
    }, 4000);

    // Sidebar navigation highlight (logic handled inline in dashboard, but this is a backup/enhancement)
    const currentHash = window.location.hash;
    if (currentHash) {
        const activeLink = document.querySelector(`.sidebar-nav a[href="${currentHash}"]`);
        if (activeLink) {
            // Trigger the click logic if needed, or just set class
            // activeLink.click(); 
        }
    }
});

// Mock Payment Function
function initiatePayment(orderId) {
    if(confirm("Do you want to pay the Full Amount now to get 5% Discount?")) {
        alert("Payment Successful! Discount Applied. Order #" + orderId + " is confirmed.");
        // In real app, make API call here
    } else {
        if(confirm("Pay 50% now and rest at the restaurant?")) {
            alert("Partial Payment Successful. Order #" + orderId + " is confirmed.");
        }
    }
}

// Mock Feedback
function openFeedback(orderId) {
    let rating = prompt("Rate your food (1-5):");
    if(rating && rating >= 1 && rating <= 5) {
        let comment = prompt("Any comments?");
        alert("Thank you for your feedback!");
    } else {
        alert("Invalid rating.");
    }
}

// Mock Table Update
function updateTableStatus() {
    // This function would collect form data and send to backend
    alert("Table status updated successfully!");
}
