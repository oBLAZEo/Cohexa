document.addEventListener('DOMContentLoaded', () => {
    // Get the elements
    const menuToggle = document.querySelector('.menu-toggle');
    const navLinks = document.querySelector('.nav-links');
    const navItems = document.querySelectorAll('.nav-links a'); // Select all navigation links

    // Add event listener to the toggle button
    if (menuToggle && navLinks) {
        menuToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            // Optional: Change icon
            const toggleIcon = menuToggle.querySelector('i');
            if (navLinks.classList.contains('active')) {
                toggleIcon.classList.remove('fa-bars');
                toggleIcon.classList.add('fa-times'); // Use 'X' icon when menu is open
            } else {
                 toggleIcon.classList.remove('fa-times');
                 toggleIcon.classList.add('fa-bars'); // Use 'bars' icon when menu is closed
            }
        });
    } else {
        console.error("Menu toggle button or nav links not found!");
    }

    // Optional: Close the menu when a link is clicked (for mobile)
    if (navItems && navLinks) {
         navItems.forEach(item => {
             item.addEventListener('click', () => {
                 if (navLinks.classList.contains('active')) {
                     navLinks.classList.remove('active');
                     // Also reset icon if using the icon change logic
                     const toggleIcon = menuToggle.querySelector('i');
                     toggleIcon.classList.remove('fa-times');
                     toggleIcon.classList.add('fa-bars');
                 }
             });
         });
    }
});
