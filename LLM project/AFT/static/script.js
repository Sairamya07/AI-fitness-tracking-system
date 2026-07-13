document.addEventListener('DOMContentLoaded', () => {
    // Handle form submission and loader on dashboard
    const analyzeForm = document.getElementById('analyzeForm');
    const analyzeBtn = document.getElementById('analyzeBtn');

    if (analyzeForm && analyzeBtn) {
        analyzeForm.addEventListener('submit', function (e) {
            // Optional: you can add custom validation here before submission

            // Show loader, hide text
            const icon = analyzeBtn.querySelector('i');
            const loader = analyzeBtn.querySelector('.loader-spinner');

            icon.style.display = 'none';
            if (loader) loader.style.display = 'block';

            // Change button appearance
            analyzeBtn.style.opacity = '0.8';
            analyzeBtn.style.cursor = 'wait';

            // Note: form will submit naturally to the backend
        });
    }

    // Add subtle hover animations to activity cards
    const inputCards = document.querySelectorAll('.input-card');
    inputCards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            const icon = card.querySelector('i');
            if (icon) {
                icon.style.transform = 'scale(1.2) rotate(5deg)';
                icon.style.transition = 'transform 0.3s ease';
            }
        });

        card.addEventListener('mouseleave', () => {
            const icon = card.querySelector('i');
            if (icon) {
                icon.style.transform = 'scale(1) rotate(0deg)';
            }
        });
    });

    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    if (alerts.length > 0) {
        setTimeout(() => {
            alerts.forEach(alert => {
                alert.style.opacity = '0';
                alert.style.transition = 'opacity 0.5s ease';
                setTimeout(() => alert.remove(), 500);
            });
        }, 5000);
    }
});
