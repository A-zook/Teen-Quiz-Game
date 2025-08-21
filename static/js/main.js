// Main JavaScript file for Teen Quiz Game

// Utility functions
function showLoader() {
    const loader = document.createElement('div');
    loader.className = 'loading-spinner';
    loader.innerHTML = '<i class="fas fa-spinner fa-spin"></i><p>Loading...</p>';
    return loader;
}

function hideElement(element) {
    if (element) {
        element.classList.add('hidden');
    }
}

function showElement(element) {
    if (element) {
        element.classList.remove('hidden');
    }
}

// Add smooth scrolling for anchor links
document.addEventListener('DOMContentLoaded', function() {
    // Smooth scrolling for anchor links
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href && href !== '#') {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth'
                    });
                }
            }
        });
    });
    
    // Add loading states to buttons
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            if (this.type === 'submit') {
                const originalText = this.innerHTML;
                this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
                this.disabled = true;
                
                // Re-enable after 3 seconds (fallback)
                setTimeout(() => {
                    this.innerHTML = originalText;
                    this.disabled = false;
                }, 3000);
            }
        });
    });
    
    // Add ripple effect to buttons
    const rippleButtons = document.querySelectorAll('.btn');
    rippleButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.classList.add('ripple');
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
});

// Add CSS for ripple effect
const style = document.createElement('style');
style.textContent = `
    .btn {
        position: relative;
        overflow: hidden;
    }
    
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.4);
        transform: scale(0);
        animation: ripple-animation 0.6s linear;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Form validation helpers
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function validatePassword(password) {
    return password.length >= 6;
}

function validateUsername(username) {
    return username.length >= 3 && /^[a-zA-Z0-9_]+$/.test(username);
}

// Show success/error messages
function showMessage(message, type = 'info') {
    const messageDiv = document.createElement('div');
    messageDiv.className = `alert alert-${type}`;
    messageDiv.textContent = message;
    
    // Style the message
    messageDiv.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        border-radius: 8px;
        color: white;
        font-weight: 500;
        z-index: 1000;
        max-width: 300px;
        word-wrap: break-word;
        animation: slideIn 0.3s ease;
    `;
    
    // Set background color based on type
    if (type === 'success') {
        messageDiv.style.background = 'linear-gradient(135deg, #4CAF50, #45a049)';
    } else if (type === 'error') {
        messageDiv.style.background = 'linear-gradient(135deg, #f44336, #d32f2f)';
    } else {
        messageDiv.style.background = 'linear-gradient(135deg, #2196F3, #1976D2)';
    }
    
    document.body.appendChild(messageDiv);
    
    // Remove after 4 seconds
    setTimeout(() => {
        messageDiv.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            if (messageDiv.parentNode) {
                messageDiv.parentNode.removeChild(messageDiv);
            }
        }, 300);
    }, 4000);
}

// Add slide in/out animations
const animationStyle = document.createElement('style');
animationStyle.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(animationStyle);

// Local storage helpers
function saveToStorage(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
    } catch (e) {
        console.warn('Could not save to localStorage:', e);
    }
}

function loadFromStorage(key) {
    try {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    } catch (e) {
        console.warn('Could not load from localStorage:', e);
        return null;
    }
}

// Theme preferences (for future use)
function setTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    saveToStorage('theme', theme);
}

function loadTheme() {
    const savedTheme = loadFromStorage('theme') || 'default';
    setTheme(savedTheme);
}

// Initialize theme on load
document.addEventListener('DOMContentLoaded', loadTheme);

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Alt + H: Go to home/dashboard
    if (e.altKey && e.key === 'h') {
        e.preventDefault();
        window.location.href = '/dashboard';
    }
    
    // Alt + Q: Start quiz
    if (e.altKey && e.key === 'q') {
        e.preventDefault();
        window.location.href = '/quiz';
    }
    
    // Alt + L: View leaderboard
    if (e.altKey && e.key === 'l') {
        e.preventDefault();
        window.location.href = '/leaderboard';
    }
    
    // Alt + S: View statistics
    if (e.altKey && e.key === 's') {
        e.preventDefault();
        window.location.href = '/statistics';
    }
    
    // Escape: Close modals
    if (e.key === 'Escape') {
        const modals = document.querySelectorAll('.modal:not(.hidden)');
        modals.forEach(modal => {
            modal.classList.add('hidden');
        });
    }
});

// Add keyboard shortcut hints
function addKeyboardHints() {
    const hints = document.createElement('div');
    hints.innerHTML = `
        <div style="position: fixed; bottom: 10px; left: 10px; background: rgba(0,0,0,0.8); color: white; padding: 10px; border-radius: 5px; font-size: 12px; z-index: 1000;">
            <strong>Shortcuts:</strong> Alt+H (Home) | Alt+Q (Quiz) | Alt+L (Leaderboard) | Alt+S (Stats)
        </div>
    `;
    
    // Only show on desktop
    if (window.innerWidth > 768) {
        document.body.appendChild(hints.firstElementChild);
        
        // Hide after 5 seconds
        setTimeout(() => {
            const hint = document.querySelector('[style*="Shortcuts"]');
            if (hint) {
                hint.style.opacity = '0';
                setTimeout(() => hint.remove(), 300);
            }
        }, 5000);
    }
}

// Show keyboard hints on first visit
document.addEventListener('DOMContentLoaded', function() {
    if (!loadFromStorage('hintsShown')) {
        addKeyboardHints();
        saveToStorage('hintsShown', true);
    }
});

// Export functions for use in other scripts
window.QuizGame = {
    showMessage,
    saveToStorage,
    loadFromStorage,
    validateEmail,
    validatePassword,
    validateUsername,
    showLoader,
    hideElement,
    showElement
};