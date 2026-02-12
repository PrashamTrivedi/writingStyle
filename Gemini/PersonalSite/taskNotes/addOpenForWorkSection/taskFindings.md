# Add Open for Work Section to Personal Website

## Task Description
We need to show on the site that Prasham is open for new work/freelance gigs/consultations and provide clear contact information for potential clients.

## Current State Analysis
- Hugo-based personal website for Prasham H Trivedi
- Already positioned as a technology consultant with 15+ years experience
- About page mentions accepting new clients for 2025
- Has social links and contact information in data/socials.yml
- Uses custom layouts and shortcodes for content management

## Plan

### 1. Create a Prominent "Open for Work" Banner/Section
- Add a prominent banner on the homepage below the header
- Use eye-catching styling to make it stand out
- Include availability status and call-to-action

### 2. Create Custom Homepage Layout
- Override the theme's default index.html to include the open-for-work section
- Place it prominently before the blog posts list
- Make it visually distinct with custom CSS

### 3. Add "Work with Me" Menu Item
- Add a dedicated "Work with Me" menu item in the navigation
- Link to a dedicated page or section about hiring/consulting

### 4. Create Contact/Hire Me Shortcode
- Create a reusable shortcode for contact information
- Include multiple contact methods (email, LinkedIn, calendar link if available)
- Make it easy to embed anywhere on the site

### 5. Update About Page
- Make the "accepting new clients" section more prominent
- Add clear pricing/engagement information if needed
- Include testimonials or case studies links

### 6. Add Structured Data
- Add JSON-LD structured data for professional services
- Help with SEO and professional visibility

### 7. Create Dedicated "Hire Me" Page
- Create a comprehensive page about working with Prasham
- Include services offered, process, pricing, testimonials
- Add contact form or clear contact instructions

### 8. Add Visual Elements
- Create or source professional icons for the work availability section
- Use consistent branding and colors
- Ensure mobile responsiveness

## Implementation Steps

1. **Create Custom Homepage Layout** (`layouts/index.html`)
   - Override theme's default layout
   - Add prominent "Open for Work" section
   - Include call-to-action buttons

2. **Create "Hire Me" Shortcode** (`layouts/shortcodes/hireme.html`)
   - Reusable contact component
   - Multiple contact methods
   - Professional styling

3. **Update Navigation Menu** (`config.json`)
   - Add "Work with Me" menu item
   - Proper weighting and positioning

4. **Create Dedicated Work Page** (`content/work/index.md`)
   - Comprehensive hiring information
   - Services and process details
   - Contact information

5. **Add Custom CSS** (`assets/css/custom.css`)
   - Styling for open-for-work section
   - Professional appearance
   - Mobile-responsive design

6. **Update About Page** (`content/about/index.md`)
   - Make availability more prominent
   - Add clear next steps for clients

7. **Add Structured Data** (homepage layout)
   - JSON-LD for professional services
   - SEO optimization

8. **Test and Optimize**
   - Test on mobile and desktop
   - Ensure all links work
   - Optimize for performance

## Expected Outcome
- Clear, prominent visibility of availability for work
- Easy-to-find contact information
- Professional presentation of services
- Improved client acquisition potential
- Better SEO for professional services

## Files to Create/Modify
- `layouts/index.html` (create)
- `layouts/shortcodes/hireme.html` (create)
- `content/work/index.md` (create)
- `assets/css/custom.css` (update)
- `config.json` (update)
- `content/about/index.md` (update)

## Todo List
- [ ] Create custom homepage layout with prominent "open for work" section
- [ ] Design and implement professional-looking banner/section
- [ ] Create reusable contact shortcode
- [ ] Add "Work with Me" menu item to navigation
- [ ] Create dedicated hiring/consultation page
- [ ] Update about page to be more client-focused
- [ ] Add custom CSS for professional styling
- [ ] Add structured data for SEO
- [ ] Test responsive design on mobile/desktop
- [ ] Review and optimize all contact information