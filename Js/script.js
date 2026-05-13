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

    // Hamburger menu toggle
    const menuIcon = document.querySelector('.menu-icon');
    const navMenu = document.querySelector('.contenido_elementos');
    
    if (menuIcon && navMenu) {
        menuIcon.addEventListener('click', (e) => {
            e.stopPropagation();
            navMenu.classList.toggle('active');
            
            // Change icon from bars to X
            const icon = menuIcon.querySelector('i');
            if (navMenu.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-xmark');
            } else {
                icon.classList.remove('fa-xmark');
                icon.classList.add('fa-bars');
            }
        });
    }

    // Close menu when clicking outside
    document.addEventListener('click', (e) => {
        if (navMenu && navMenu.classList.contains('active') && !navMenu.contains(e.target) && !menuIcon.contains(e.target)) {
            navMenu.classList.remove('active');
            menuIcon.querySelector('i').classList.replace('fa-xmark', 'fa-bars');
        }
    });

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
                    if (other !== dropdown) other.classList.remove('open');
                });
            }
        });
    });
});
