// script.js

document.addEventListener('DOMContentLoaded', () => {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Interactive filter dots
    const dots = document.querySelectorAll('.filter-dot');
    dots.forEach(dot => {
        dot.addEventListener('click', () => {
            // Remove active class from all
            dots.forEach(d => d.classList.remove('active'));
            // Add active to clicked
            dot.classList.add('active');
        });
    });
    
    // Scroll Reveal Animation using Intersection Observer
    const revealCallback = (entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                // Once it has revealed, we can stop observing it
                observer.unobserve(entry.target);
            }
        });
    };

    const revealObserver = new IntersectionObserver(revealCallback, {
        threshold: 0.15 // Reveal when 15% of the element is visible
    });

    document.querySelectorAll('.reveal').forEach(el => {
        revealObserver.observe(el);
    });

    // Nuevo menú hamburguesa toggle
    const menuIcon = document.querySelector('.menu-icon');
    const mobileMenuContainer = document.querySelector('.mobile-menu-container');
    const mobileMenuOverlay = document.querySelector('.mobile-menu-overlay');
    const menuCloseBtn = document.querySelector('.menu-close-btn');
    const body = document.body;
    
    if (menuIcon && mobileMenuContainer && mobileMenuOverlay) {
        // Abrir menú
        menuIcon.addEventListener('click', (e) => {
            e.stopPropagation();
            mobileMenuContainer.classList.add('active');
            mobileMenuOverlay.classList.add('active');
            body.classList.add('menu-open');
            
            // Ocultar el icono del menú hamburguesa
            menuIcon.style.display = 'none';
        });
        
        // Cerrar menú con botón X
        if (menuCloseBtn) {
            menuCloseBtn.addEventListener('click', () => {
                closeMobileMenu();
            });
        }
        
        // Cerrar menú con overlay
        mobileMenuOverlay.addEventListener('click', () => {
            closeMobileMenu();
        });
        
        // Cerrar menú con Escape key
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && mobileMenuContainer.classList.contains('active')) {
                closeMobileMenu();
            }
        });
        
        // Función para cerrar el menú
        function closeMobileMenu() {
            mobileMenuContainer.classList.remove('active');
            mobileMenuOverlay.classList.remove('active');
            body.classList.remove('menu-open');
            
            // Mostrar nuevamente el icono del menú hamburguesa
            menuIcon.style.display = 'flex';
            
            // Cerrar todos los dropdowns
            const dropdowns = document.querySelectorAll('.nav-item-dropdown');
            dropdowns.forEach(dropdown => {
                dropdown.classList.remove('open');
            });
        }
    }

    // Mobile Dropdowns (Click instead of hover on small screens)
    const dropdowns = document.querySelectorAll('.nav-item-dropdown');
    dropdowns.forEach(dropdown => {
        const link = dropdown.querySelector('a');
        link.addEventListener('click', (e) => {
            if (window.innerWidth <= 768) {
                e.preventDefault();
                e.stopPropagation();
                
                // Toggle current dropdown
                dropdown.classList.toggle('open');
                
                // Close others
                dropdowns.forEach(other => {
                    if (other !== dropdown && other.closest('.mobile-menu-content')) {
                        other.classList.remove('open');
                    }
                });
            }
        });
    });
});
