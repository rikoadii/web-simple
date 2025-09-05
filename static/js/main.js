// DASS-21 Web App JavaScript
// This file handles the UI interactions and API calls for the DASS-21 assessment tool

document.addEventListener("DOMContentLoaded", function() {
    console.log("DASS-21 Assessment Tool loaded successfully");
    
    // Initialize any additional functionality if needed
    initializeApp();
});

function initializeApp() {
    // Any initialization code can go here
    console.log("App initialized");
}

// Utility function to validate form completion
function validateFormCompletion(formId, expectedCount) {
    const form = document.getElementById(formId);
    const checkedInputs = form.querySelectorAll('input[type="radio"]:checked');
    return checkedInputs.length === expectedCount;
}

// Utility function to show success message
function showSuccessMessage(message) {
    // Create a temporary success notification
    const notification = document.createElement('div');
    notification.className = 'fixed top-4 right-4 bg-green-500 text-white px-6 py-3 rounded-lg shadow-lg z-50';
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Remove after 3 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.parentNode.removeChild(notification);
        }
    }, 3000);
}

// Utility function to show error message
function showErrorMessage(message) {
    // Create a temporary error notification
    const notification = document.createElement('div');
    notification.className = 'fixed top-4 right-4 bg-red-500 text-white px-6 py-3 rounded-lg shadow-lg z-50';
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.parentNode.removeChild(notification);
        }
    }, 5000);
}

// Export functions for global access
window.showSuccessMessage = showSuccessMessage;
window.showErrorMessage = showErrorMessage;