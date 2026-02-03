
# Prompt: Build "Vidya Kunj Coaching Institute" Website

## Project Overview
Create a multi-page, responsive website for "Vidya Kunj Coaching Institute" using Flask (Python) for the backend and HTML/CSS/JS for the frontend. The design should be modern, professional, and visually engaging, suitable for an educational institution.

## Tech Stack
- **Backend**: Flask (Python) with Jinja2 templating.
- **Frontend**: Vanilla HTML5, CSS3 (Modern features like Flexbox, Grid, Variables), JavaScript (ES6+).
- **Icons**: Font Awesome (CDN).
- **Fonts**: Google Fonts ('Poppins' for headings, 'Open Sans' for body).

## Design System (Important)
- **Primary Color**: `#0f2c59` (Deep Navy Blue - Trust/Education).
- **Secondary Color**: `#1a4282` (Lighter Navy).
- **Accent Color**: `#ffa500` (Gold/Amber - Highlights).
- **Style**: Clean, "Glassmorphism" touches, card-based layouts, and smooth animations (`fadeInUp`, `slideIn`).
- **Hero Section**: Full-width background image with a dark gradient overlay, large typography, and centered call-to-action buttons.
- **Responsiveness**: Mobile-first approach. Navbar should collapse into a hamburger menu on small screens. Footer should stack.

## Structure & Pages
1.  **Home (`index.html`)**:
    - **Hero**: Immersive banner with "Join Now" and "View Courses" buttons.
    - **About Snippet**: Director's message and photo.
    - **Highlights**: Icons showing "Govt Recognized", "Expert Faculty", "Results".
    - **Courses Preview**: Special batches (Morning/Evening).
    - **Results Preview**: Top 3 toppers.
    - **Teachers Preview**: Faculty profiles.
    - **Cultural Glimpses**: Horizontal scroll-snap slider with "Photo Frame" styled images.
    - **Facilities**: Why choose us icons.
    - **Call to Action**: Footer area invite.

2.  **About (`about.html`)**:
    - Detailed history, mission/vision, and full Director's message.

3.  **Courses (`courses.html`)**:
    - Detailed breakdown of batches (Class 9-10, 11-12, NEET/JEE).

4.  **Teachers (`teachers.html`)**:
    - Grid of faculty members with photos, qualifications, and subjects.

5.  **Results (`results.html`)**:
    - "Hall of Fame" showcasing toppers with marks and photos.

6.  **Facilities (`facilities.html`)**:
    - Grid of amenities (Smart Classes, CCTV, Library/Study Hall, etc.).

7.  **Gallery (`gallery.html`)**:
    - Grid of event photos (Saraswati Puja, Sports Day, etc.).
    - Should also include the "Cultural Glimpses" slider from Home.

8.  **Contact (`contact.html`)**:
    - Contact info (Phone, Address).
    - **Google Map**: A "View on Google Maps" button (no iframe).
    - No query form (direct contact preferred).

## Key Features
- **Active Navigation**: The navbar link for the current page should be highlighted.
- **Footer**: 3-column grid layout (About, Quick Links, Contact Info).
- **Animations**: Elements should animate in on scroll (using IntersectionObserver).
- **WhatsApp Float**: verified floating WhatsApp button in the bottom right.

## File Structure
```
/vidya_kunj
  /static
    /css
      style.css
    /images
      (placeholders for logo, hero-bg, director, teachers, toppers, events)
  /templates
    base.html (layout with nav and footer)
    index.html
    about.html
    courses.html
    teachers.html
    results.html
    facilities.html
    gallery.html
    contact.html
  app.py (Flask routes)
```
