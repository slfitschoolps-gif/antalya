document.addEventListener('DOMContentLoaded', () => {
    const mobileToggle = document.getElementById('mobile-toggle');
    const mainNav = document.getElementById('main-nav');
    const navBackdrop = document.getElementById('nav-backdrop');
    const body = document.body;

    if (!mobileToggle || !mainNav || !navBackdrop) return;

    const toggleMenu = () => {
        const isOpen = mainNav.classList.contains('mobile-open');

        if (isOpen) {
            mainNav.classList.remove('mobile-open');
            navBackdrop.classList.remove('active');
            mobileToggle.classList.remove('active');
            body.style.overflow = '';
        } else {
            mainNav.classList.add('mobile-open');
            navBackdrop.classList.add('active');
            mobileToggle.classList.add('active');
            body.style.overflow = 'hidden';
        }
    };

    mobileToggle.addEventListener('click', toggleMenu);
    navBackdrop.addEventListener('click', toggleMenu);

    // Close menu when clicking on a link
    mainNav.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', () => {
            if (mainNav.classList.contains('mobile-open')) {
                toggleMenu();
            }
        });
    });
});
