# Website UI Improvement Plan

This document outlines the plan to improve the visual design (colors, fonts, layout) and navigation/menu structure of the Hugo website using the 'archie' theme.

## 1. Analyze Current State

*   **Visuals:** The current theme uses `Inter` and `JetBrains Mono` fonts, with a color palette based on charcoal (`#2d3436`), teal (`#00b894`), mint (`#81ecec`), and purple (`#6c5ce7`). The layout is centered with a max-width of 1200px. Paragraphs specifically use `Fira Sans`.
*   **Navigation:** The navigation is defined in `config.json` with items: About, Posts, RSS, Projects, Tools. The styling in `themes/archie/assets/css/main.css` seems basic for the header area.

## 2. Proposed Improvement Plan

```mermaid
graph TD
    A[Start: Improve UI] --> B{Analyze Current Theme};
    B --> C[Define New Visual Style];
    C --> C1[Choose New Color Palette];
    C --> C2[Select/Refine Typography];
    C --> C3[Adjust Layout/Spacing?];
    B --> D[Improve Navigation];
    D --> D1[Review Menu Structure];
    D --> D2[Design New Nav Style];
    D --> D3[Identify/Modify HTML Template];
    C --> E{Implementation Strategy};
    D --> E;
    E --> E1[Create custom.css];
    E --> E2[Load custom.css in base template];
    E --> E3[Update CSS Variables & Styles];
    E --> E4[Modify HTML (if needed)];
    E --> F[Review Plan with User];
    F -- Approved --> G[Switch to Code Mode for Implementation];
    F -- Needs Changes --> B;
```

## Detailed Steps

*   **Visual Design Refresh:**
    *   **Colors:** Select a new, cohesive color palette (e.g., defining primary, secondary, accent colors) and update the CSS variables (`--maincolor`, `--bordercl`, etc.) in a custom CSS file. Ensure good contrast for accessibility.
    *   **Typography:** Review the font choices. Could stick with `Inter` and `JetBrains Mono` or select alternatives. Decide whether to keep `Fira Sans` for paragraphs or use the primary font consistently. Update font variables (`--font-primary`, `--font-code`) and related styles.
    *   **Layout:** Evaluate the current `max-width`, padding, and general spacing. Minor adjustments can improve readability and visual balance.
*   **Navigation Improvement:**
    *   **Structure:** Confirm if the current menu items (`About`, `Posts`, `RSS`, `Projects`, `Tools`) are still appropriate or need changes.
    *   **Styling:** Design a more distinct look for the navigation menu. This involves defining styles for the menu container, links, hover effects, and potentially active states. Target the correct HTML elements (likely within `themes/archie/layouts/partials/header.html`).
*   **Implementation:**
    *   Create a new file: `assets/css/custom.css`.
    *   Modify the base template (`themes/archie/layouts/_default/baseof.html`) to load `custom.css` *after* `main.css`.
    *   Add new CSS rules and override existing theme styles in `custom.css`.
    *   If the navigation structure requires HTML changes, modify `themes/archie/layouts/partials/header.html`.