# coding: utf-8
import os

def create_coffee_website():
    base_dir = 'coffee-website'
    css_dir = os.path.join(base_dir, 'css')
    js_dir = os.path.join(base_dir, 'js')
    images_dir = os.path.join(base_dir, 'images')

    # Create directories
    os.makedirs(css_dir, exist_ok=True)
    os.makedirs(js_dir, exist_ok=True)
    os.makedirs(images_dir, exist_ok=True)

    # HTML Content
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sleek Coffee Co.</title>
    <link rel="stylesheet" href="css/style.css">
    <!-- Using a Google Font for better typography -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Roboto:wght@400;700&display=swap" rel="stylesheet">
    <!-- Font Awesome for icons (like the menu icon) -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>

    <header>
        <div class="container">
            <div class="logo">
                <a href="#">
                    <!-- Replace with your logo image -->
                    <img src="images/logo.png" alt="Sleek Coffee Co. Logo">
                    <!-- Or use text if you don't have a logo image yet -->
                    <!-- Sleek Coffee Co. -->
                </a>
            </div>
            <nav class="navbar">
                <button class="menu-toggle" aria-label="Toggle menu">
                    <i class="fas fa-bars"></i>
                </button>
                <ul class="nav-links">
                    <li><a href="#about">About Us</a></li>
                    <li><a href="#menu">Menu</a></li>
                    <li><a href="#contact">Contact</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <section class="hero" id="home">
        <div class="hero-content">
            <h1>Experience the Perfect Brew</h1>
            <p>Crafted with passion, served with a smile.</p>
            <a href="#menu" class="btn">Explore Our Menu</a>
        </div>
    </section>

    <section class="about" id="about">
        <div class="container">
            <h2>Our Story</h2>
            <div class="about-content">
                <img src="images/coffee-about.jpg" alt="About Us Image" class="about-img">
                <div class="about-text">
                     <p>Founded on a love for exceptional coffee, Sleek Coffee Co. is dedicated to sourcing the finest beans from around the world. We believe that every cup tells a story, from the farmer who grew the beans to the barista who carefully brews it. Our mission is to create a warm, welcoming space where you can escape the everyday and savor a truly remarkable coffee experience.</p>
                     <p>We roast our beans in-house to ensure peak freshness and flavor. Whether you prefer a classic espresso, a smooth pour-over, or a refreshing cold brew, our skilled baristas are here to craft your perfect drink. Join us and discover the difference quality makes.</p>
                </div>
            </div>
        </div>
    </section>

    <section class="menu" id="menu">
        <div class="container">
            <h2>Our Menu</h2>
            <div class="menu-grid">
                <div class="menu-item">
                    <img src="images/coffee1.jpg" alt="Espresso">
                    <h3>Espresso</h3>
                    <p>A rich, concentrated shot of coffee.</p>
                    <span class="price">$3.00</span>
                </div>
                <div class="menu-item">
                    <img src="images/coffee2.jpg" alt="Cappuccino">
                    <h3>Cappuccino</h3>
                    <p>Espresso with steamed milk and foam.</p>
                    <span class="price">$4.50</span>
                </div>
                <div class="menu-item">
                    <img src="images/coffee3.jpg" alt="Cold Brew">
                    <h3>Cold Brew</h3>
                    <p>Smooth, slow-steeped coffee.</p>
                    <span class="price">$5.00</span>
                </div>
                <div class="menu-item">
                    <img src="images/coffee1.jpg" alt="Latte">
                    <h3>Latte</h3>
                    <p>Espresso with steamed milk.</p>
                    <span class="price">$4.50</span>
                </div>
                <div class="menu-item">
                    <img src="images/coffee2.jpg" alt="Pour Over">
                    <h3>Pour Over</h3>
                    <p>Hand-brewed filter coffee.</p>
                    <span class="price">$4.00</span>
                </div>
                 <div class="menu-item">
                    <img src="images/coffee3.jpg" alt="Pastry">
                    <h3>Croissant</h3>
                    <p>Freshly baked butter croissant.</p>
                    <span class="price">$3.50</span>
                </div>
                <!-- Add more menu items here -->
            </div>
        </div>
    </section>

    <section class="contact" id="contact">
        <div class="container">
            <h2>Get In Touch</h2>
            <p>Visit us or send us a message.</p>
            <form action="#" method="post"> <!-- Replace # with a backend endpoint if you use one -->
                <div class="form-group">
                    <label for="name">Name:</label>
                    <input type="text" id="name" name="name" required>
                </div>
                <div class="form-group">
                    <label for="email">Email:</label>
                    <input type="email" id="email" name="email" required>
                </div>
                 <div class="form-group">
                    <label for="subject">Subject:</label>
                    <input type="text" id="subject" name="subject">
                </div>
                <div class="form-group">
                    <label for="message">Message:</label>
                    <textarea id="message" name="message" rows="6" required></textarea>
                </div>
                <button type="submit" class="btn">Send Message</button>
            </form>
        </div>
    </section>

    <footer>
        <div class="container">
            <p>&copy; 2023 Sleek Coffee Co. All rights reserved.</p>
             <div class="social-links">
                 <a href="#" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a>
                 <a href="#" aria-label="Twitter"><i class="fab fa-twitter"></i></a>
                 <a href="#" aria-label="Instagram"><i class="fab fa-instagram"></i></a>
             </div>
        </div>
    </footer>

    <script src="js/script.js"></script>
</body>
</html>'''

    # CSS Content
    css_content = '''/* Variables */
:root {
    --primary-color: #4A2B2B; /* Dark Brown */
    --secondary-color: #A0522D; /* Sienna / Coffee */
    --accent-color: #F5F5DC; /* Beige */
    --text-color: #333;
    --light-text-color: #f0f0f0;
    --heading-font: 'Playfair Display', serif;
    --body-font: 'Roboto', sans-serif;
    --padding-section: 80px 0;
}

/* Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: var(--body-font);
    line-height: 1.6;
    color: var(--text-color);
    background-color: var(--accent-color);
    scroll-behavior: smooth;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

img {
    max-width: 100%;
    height: auto;
    display: block;
}

a {
    text-decoration: none;
    color: var(--primary-color);
}

ul {
    list-style: none;
}

h1, h2, h3 {
    font-family: var(--heading-font);
    color: var(--primary-color);
    margin-bottom: 20px;
}

h2 {
    text-align: center;
    margin-bottom: 40px;
    font-size: 2.5em;
}

/* Header */
header {
    background-color: rgba(255, 255, 255, 0.95); /* Slightly transparent white */
    color: var(--primary-color);
    padding: 15px 0;
    position: sticky;
    top: 0;
    z-index: 1000;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
}

header .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo img {
    height: 40px; /* Adjust as needed */
}

.logo a {
    font-size: 1.8em;
    font-weight: bold;
    color: var(--primary-color);
    font-family: var(--heading-font);
}

.navbar .nav-links {
    display: flex;
}

.navbar .nav-links li {
    margin-left: 30px;
}

.navbar .nav-links a {
    color: var(--primary-color);
    font-weight: bold;
    padding: 5px 0;
    transition: color 0.3s ease, border-bottom 0.3s ease;
    border-bottom: 2px solid transparent;
}

.navbar .nav-links a:hover {
    color: var(--secondary-color);
    border-bottom-color: var(--secondary-color);
}

.menu-toggle {
    display: none; /* Hide button by default on larger screens */
    background: none;
    border: none;
    font-size: 1.8em;
    color: var(--primary-color);
    cursor: pointer;
}

/* Hero Section */
.hero {
    background: url('../images/hero-bg.jpg') no-repeat center center/cover;
    color: var(--light-text-color);
    height: 80vh; /* 80% of viewport height */
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    position: relative;
}

.hero::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.5); /* Dark overlay */
}

.hero-content {
    position: relative;
    z-index: 1;
    max-width: 800px;
    padding: 0 20px;
}

.hero h1 {
    font-size: 3.5em;
    margin-bottom: 20px;
    color: #fff;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
}

.hero p {
    font-size: 1.4em;
    margin-bottom: 30px;
    color: #eee;
}

.btn {
    display: inline-block;
    background-color: var(--secondary-color);
    color: #fff;
    padding: 12px 25px;
    border-radius: 5px;
    font-weight: bold;
    transition: background-color 0.3s ease;
}

.btn:hover {
    background-color: #8B4513; /* Slightly darker coffee color */
}

/* Section Styling */
section {
    padding: var(--padding-section);
}

.about {
    background-color: #fff; /* White background for contrast */
}

.about-content {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 40px; /* Space between image and text */
}

.about-img {
    flex: 1 1 350px; /* Flex basis 350px, allows shrinking/growing */
    border-radius: 8px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.about-text {
    flex: 2 1 400px; /* Text takes more space */
}

.about-text p {
    margin-bottom: 15px;
}


.menu {
    background-color: var(--accent-color);
}

.menu-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 30px;
}

.menu-item {
    background-color: #fff;
    border-radius: 8px;
    overflow: hidden; /* Ensure image corners are rounded */
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    text-align: center;
    padding-bottom: 20px;
    transition: transform 0.3s ease;
}

.menu-item:hover {
    transform: translateY(-5px); /* Slight lift effect on hover */
}

.menu-item img {
    width: 100%;
    height: 200px; /* Fixed height for images */
    object-fit: cover; /* Cover the area without distorting */
    margin-bottom: 15px;
}

.menu-item h3 {
    margin-top: 0;
    margin-bottom: 10px;
    color: var(--secondary-color);
}

.menu-item p {
    font-size: 0.9em;
    color: #666;
    padding: 0 15px;
    margin-bottom: 15px;
}

.menu-item .price {
    font-weight: bold;
    color: var(--primary-color);
    font-size: 1.1em;
}

.contact {
    background-color: #fff;
    text-align: center;
}

.contact form {
    max-width: 600px;
    margin: 20px auto 0 auto;
    padding: 20px;
    background-color: var(--accent-color);
    border-radius: 8px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    text-align: left;
}

.form-group {
    margin-bottom: 20px;
}

.form-group label {
    display: block;
    margin-bottom: 8px;
    font-weight: bold;
    color: var(--primary-color);
}

.form-group input,
.form-group textarea {
    width: 100%;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 4px;
    font-size: 1em;
    font-family: var(--body-font);
}

.form-group input:focus,
.form-group textarea:focus {
    outline: none;
    border-color: var(--secondary-color);
    box-shadow: 0 0 5px rgba(160, 82, 45, 0.3);
}

.contact .btn {
    display: block; /* Make button full width */
    width: 100%;
    text-align: center;
    padding: 15px;
    font-size: 1.1em;
}


/* Footer */
footer {
    background-color: var(--primary-color);
    color: var(--light-text-color);
    text-align: center;
    padding: 30px 0;
    font-size: 0.9em;
}

footer .container {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 15px;
}

.social-links a {
    color: var(--light-text-color);
    font-size: 1.5em;
    margin: 0 10px;
    transition: color 0.3s ease;
}

.social-links a:hover {
    color: var(--secondary-color);
}


/* --- Responsive Design --- */
@media (max-width: 768px) {
    h1 {
        font-size: 2.5em;
    }

    h2 {
        font-size: 2em;
    }

    .hero {
        height: 60vh;
    }

    /* Header & Mobile Nav */
    .navbar .nav-links {
        display: none; /* Hide navigation list by default */
        flex-direction: column;
        position: absolute;
        top: 70px; /* Position below header */
        left: 0;
        width: 100%;
        background-color: rgba(255, 255, 255, 0.98);
        box-shadow: 0 5px 5px rgba(0, 0, 0, 0.1);
        padding: 10px 0;
        border-top: 1px solid #eee;
    }

    .navbar .nav-links.active {
        display: flex; /* Show navigation when active class is present */
    }

    .navbar .nav-links li {
        margin: 10px 0;
        text-align: center;
    }

     .navbar .nav-links a {
        padding: 10px; /* Larger click area */
        border-bottom: none; /* Remove border from mobile items */
     }

     .navbar .nav-links a:hover {
         border-bottom: none;
     }


    .menu-toggle {
        display: block; /* Show menu toggle button */
    }

    /* About Section */
    .about-content {
        flex-direction: column;
        text-align: center;
    }

    .about-img {
        order: -1; /* Put image above text on mobile */
    }

    /* Section Padding */
    section {
        padding: 60px 0;
    }
}

@media (max-width: 480px) {
    h1 {
        font-size: 2em;
    }
     h2 {
        font-size: 1.8em;
    }

    .hero p {
        font-size: 1.2em;
    }

    .btn {
        padding: 10px 20px;
        font-size: 0.9em;
    }

    .menu-item img {
        height: 180px;
    }
}'''

    # JS Content
    js_content = '''document.addEventListener('DOMContentLoaded', () => {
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
'''

    # Write files
    with open(os.path.join(base_dir, 'index.html'), 'w') as f:
        f.write(html_content)

    with open(os.path.join(css_dir, 'style.css'), 'w') as f:
        f.write(css_content)

    with open(os.path.join(js_dir, 'script.js'), 'w') as f:
        f.write(js_content)

    print(f"Directory structure and files created successfully in '{base_dir}'")
    print("Please add your images (logo.png, hero-bg.jpg, coffee1.jpg, coffee2.jpg, coffee3.jpg, coffee-about.jpg) to the 'images' folder.")

if __name__ == "__main__":
    create_coffee_website()
