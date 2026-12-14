---
name: CareCart
colors:
  surface: '#fff8f9'
  surface-dim: '#e4d7dc'
  surface-bright: '#fff8f9'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#fef0f6'
  surface-container: '#f8eaf0'
  surface-container-high: '#f2e5ea'
  surface-container-highest: '#ecdfe4'
  on-surface: '#201a1e'
  on-surface-variant: '#554246'
  inverse-surface: '#362e32'
  inverse-on-surface: '#fbedf3'
  outline: '#887176'
  outline-variant: '#dbc0c5'
  surface-tint: '#a4355c'
  primary: '#992c53'
  on-primary: '#ffffff'
  primary-container: '#b8456b'
  on-primary-container: '#ffedf0'
  inverse-primary: '#ffb1c4'
  secondary: '#9a405d'
  on-secondary: '#ffffff'
  secondary-container: '#fd8fae'
  on-secondary-container: '#782542'
  tertiary: '#5b5457'
  on-tertiary: '#ffffff'
  tertiary-container: '#746c6f'
  on-tertiary-container: '#fbeff3'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffd9e0'
  primary-fixed-dim: '#ffb1c4'
  on-primary-fixed: '#3f001a'
  on-primary-fixed-variant: '#851c44'
  secondary-fixed: '#ffd9e1'
  secondary-fixed-dim: '#ffb1c4'
  on-secondary-fixed: '#3f001a'
  on-secondary-fixed-variant: '#7c2845'
  tertiary-fixed: '#ebe0e3'
  tertiary-fixed-dim: '#cfc4c8'
  on-tertiary-fixed: '#201a1d'
  on-tertiary-fixed-variant: '#4c4548'
  background: '#fff8f9'
  on-background: '#201a1e'
  surface-variant: '#ecdfe4'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 2.5rem
    fontWeight: '600'
    lineHeight: 3rem
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 2rem
    fontWeight: '600'
    lineHeight: 2.5rem
    letterSpacing: -0.015em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 1.5rem
    fontWeight: '600'
    lineHeight: 2rem
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 1.5rem
    fontWeight: '600'
    lineHeight: 2rem
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Inter
    fontSize: 1.25rem
    fontWeight: '600'
    lineHeight: 1.75rem
  title-md:
    fontFamily: Inter
    fontSize: 1.125rem
    fontWeight: '600'
    lineHeight: 1.5rem
  body-lg:
    fontFamily: Inter
    fontSize: 1.125rem
    fontWeight: '400'
    lineHeight: 1.75rem
  body-md:
    fontFamily: Inter
    fontSize: 1rem
    fontWeight: '400'
    lineHeight: 1.5rem
  body-sm:
    fontFamily: Inter
    fontSize: 0.875rem
    fontWeight: '400'
    lineHeight: 1.25rem
  label-lg:
    fontFamily: Inter
    fontSize: 0.875rem
    fontWeight: '600'
    lineHeight: 1.25rem
    letterSpacing: 0.01em
  label-md:
    fontFamily: Inter
    fontSize: 0.75rem
    fontWeight: '500'
    lineHeight: 1rem
    letterSpacing: 0.02em
  price-lg:
    fontFamily: Inter
    fontSize: 1.25rem
    fontWeight: '700'
    lineHeight: 1.5rem
  price-md:
    fontFamily: Inter
    fontSize: 1rem
    fontWeight: '700'
    lineHeight: 1.25rem
rounded:
  sm: 0.5rem
  DEFAULT: 1rem
  md: 1.5rem
  lg: 2rem
  xl: 3rem
  full: 9999px
spacing:
  gutter: 1.5rem
  gutter-mobile: 1rem
  margin: 2rem
  margin-mobile: 1rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2rem
  space-2xl: 3rem
---

## Brand & Style

This design system establishes an empathetic, approachable, and highly dependable digital healthcare environment. Built around the ethos of accessible wellness, it trades sterile clinical blues and impersonal corporate aesthetics for the reassuring warmth of soft rose tones, clean surfaces, and generous negative space.

### Aesthetic Principles
- **Modern Clinical Warmth:** Soft, warm neutral backdrops combined with deep rose accents communicate comfort, human care, and professional rigor.
- **Utilitarian Clarity:** High legibility, unembellished typography, and standardized status signifiers reduce cognitive load during critical healthcare purchases.
- **Tactile Softness:** Pill geometries and gentle ambient shadows remove sharp tension, offering an intuitive, gentle tactile experience.
- **Absolute Restraint:** No gradients, blue, teal, or violet hues are permitted. Hierarchy is driven purely by clean contrasts, subtle surface steps, and disciplined stroke weights.

## Colors

The palette is deliberately disciplined, relying on a monochromatic spectrum of warm rose tints and muted plum neutrals to maintain tranquility and precision.

### Color Tokens & Usage
- **Primary Rose (`#B8456B`):** Brand anchor. Used for primary CTAs, active states, key interactive highlights, section underlines, and price tags.
- **Primary Dark (`#8A3350`):** Pressed and hovered states for primary interactive elements, plus high-emphasis rose text.
- **Primary Soft Tint (`#FAEEF2`):** Low-contrast interactive surfaces, product imagery backdrops, and active chip fills.
- **Page Background (`#FAF6F7`):** Warm, off-white canvas tone that reduces eye strain and provides organic contrast for white cards.
- **Surface Cards (`#FFFFFF`):** Crisp pure white applied to interactive modules, elevated product tiles, and floating sheets.
- **Text Main (`#2A2327`):** Deep plum-charcoal ensuring WCAG AAA legibility for headings and critical information.
- **Text Muted (`#6B5F64`):** Soft neutral for secondary metadata, descriptions, standard availability, and inactive UI labels.
- **Borders & Dividers (`#EADFE3`):** Delicate separation lines and subtle container boundaries.
- **Functional Semantics:**
  - **Danger / Prescription (`#B3261E`):** Prescription badges ("Rx"), error messaging, and "Out of stock" warnings.
  - **Low Stock Amber (`#B45309`):** Urgency states such as "Only 3 left".
  - **Success Green (`#2E7D32`):** Order confirmations, successful delivery steps, and verified pharmacy credentials.

*Strict Constraint:* Gradients, cool blues, teal accents, and purple shades are strictly prohibited across all surfaces, borders, and visual assets.

## Typography

Typography is uniform, precise, and highly functional. Inter is employed across all levels to optimize clinical scanning, tabular numerical data, and readability on low-resolution displays.

### Hierarchy & Content Patterns
- **Headings:** Semi-bold weight (`600`) ensures gentle authority without typographic aggression. Section titles feature a dedicated structural accent: an inline 4px high, 32px wide solid rose (`#B8456B`) horizontal bar positioned 8px directly below the baseline.
- **Body Copy:** Set in regular weight (`400`) at comfortable line-height ratios (1.5x) to maintain effortless parsing of medical descriptions and dosage details.
- **Currency & Pricing:** Always rendered bold (`700`) using the Nigerian Naira symbol (`₦`). Price values are strictly tinted with Primary Rose (`#B8456B`) to immediately highlight transactional figures.

## Layout & Spacing

The layout model favors open, breathing compositions that keep pharmaceutical catalogs orderly and digestible.

### Grid & Breakpoints
- **Desktop (1024px+):** 12-column responsive fluid grid, centered within a max-width of 1280px. Outer margins are `2rem` (`margin`), with `1.5rem` gutters (`gutter`).
- **Tablet (768px - 1023px):** 8-column fluid grid with `1.5rem` margins and `1rem` gutters.
- **Mobile (up to 767px):** 4-column layout with `1rem` outer margin (`margin-mobile`) and `1rem` gutter (`gutter-mobile`).

### Spacing Rhythm
- Use `space-xs` (4px) and `space-sm` (8px) for tightly coupled inline items (e.g., icons next to text, badge internal paddings).
- Use `space-md` (16px) for inner card content padding and standard list item gaps.
- Use `space-lg` (24px) for stacking card blocks and internal component clusters.
- Use `space-xl` (32px) and `space-2xl` (48px) exclusively for vertical section transitions and major layout dividers.

## Elevation & Depth

To maintain a serene, non-intrusive clinical ambiance, elevation avoids high-contrast drop shadows or layered floating sheets.

### Soft Ambient Diffusion
- **Base Canvas:** The page background sits at `#FAF6F7`, creating an organic, low-strain canvas.
- **Product Tiles & Cards:** White `#FFFFFF` surfaces sit flush with zero outline borders. Depth is realized purely via an ambient, diffused shadow:
  - `box-shadow: 0 4px 16px -2px rgba(184, 69, 107, 0.05), 0 2px 6px -1px rgba(42, 35, 39, 0.04);`
- **Elevated Modals & Floating Cart:** For elevated overlays, the blur expands while maintaining low opacity:
  - `box-shadow: 0 12px 32px -4px rgba(42, 35, 39, 0.08), 0 4px 12px -2px rgba(184, 69, 107, 0.06);`
- **Header Structure:** The navigation header is pure white (`#FFFFFF`) grounded with a structural 3px solid rose (`#B8456B`) bottom edge border. It never uses floating elevation or solid colored fills.

## Shapes

The design uses a Level 3 (pill-shaped) geometry to reinforce a friendly, modern wellness environment.

### Shape Tokens & Radius Scale
- **Pill Elements (`rounded-full` / 9999px):** All buttons, search bars, chips, prescription pills, and status tags are completely circularized at their ends.
- **Cards & Surfaces (`rounded-xl` / 12px):** Product cards, notification callouts, and informational banners strictly utilize 12px smooth corner radiuses.
- **Asset Containers (`rounded-lg` / 8px to 12px):** Product graphic frames use rounded squircle containers tinted with `#FAEEF2`.
- **Form Controls (`rounded-full`):** Global search and single-line text inputs feature pill caps to harmonize with interactive buttons.

## Components

### Header
- Fixed white (`#FFFFFF`) surface across all screens.
- Bottom edge features a prominent 3px solid `#B8456B` border.
- Integrated search bar is pill-shaped (`rounded-full`) with a `#FAF6F7` background, placeholder text in `#6B5F64`, and an interior search icon in `#B8456B`.

### Buttons
- **Primary:** Fully rounded pill (`rounded-full`), solid `#B8456B` fill, white `#FFFFFF` text, `label-lg` semi-bold typography. Active/hover state transitions to `#8A3350`.
- **Secondary / Outline:** Fully rounded pill, 1.5px solid `#B8456B` border, `#B8456B` text, transparent background. Hover adds `#FAEEF2` background.
- **Disabled / Out of Stock:** Fully rounded pill, `#EADFE3` background, `#6B5F64` text, no hover state, non-clickable cursor.

### Product Cards
- **Geometry:** 12px rounded corners (`rounded-xl`), `#FFFFFF` surface, completely borderless, supported by soft diffused shadow.
- **Imagery Frame:** A centered rounded square container finished in soft tint `#FAEEF2`. Inside, packaging is shown exclusively as flat packaging illustrations (minimalist box, bottle, or tube). No real-world stock photography, hands, or human figures.
- **Typography & Values:** Title in `#2A2327` (`title-md`), availability in `#6B5F64` (`body-sm`), and price explicitly formatted with bold Primary Rose (e.g., `₦4,500`).

### Status Badges & Prescription Markers
- **In Stock:** Subtle inline metadata in muted grey `#6B5F64`.
- **Low Stock:** Pill badge or inline text in `#B45309` (e.g., "Only 3 left").
- **Out of Stock:** Crisp label in `#B3261E`, accompanied by a disabled pill button.
- **Rx Prescription Badge:** Distinctive pill badge composed of a soft red background (`#FDF2F2`), thin 1px `#B3261E` border, and bold `#B3261E` label displaying "Rx Required" or "Rx".

### Inputs & Selection Controls
- **Inputs:** Pill-shaped (`rounded-full`), `#FFFFFF` background with 1px `#EADFE3` border. Focus ring applies a clean 1.5px `#B8456B` perimeter without glowing shadows.
- **Checkboxes & Radios:** 20px controls with a 1.5px border in `#6B5F64`. When checked, the background fills with `#B8456B` hosting a white stroke mark.

### Iconography
- Rendered in a single, consistent 1.5px or 2px clean stroke weight.
- Never filled; icons use `#B8456B` for active/brand actions and `#6B5F64` for supportive navigation.