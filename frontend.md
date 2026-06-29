# Frontend Redesign Prompt – Professional Invoice Builder UI

## Objective

Redesign the entire frontend interface of the invoice generator application to achieve a modern, elegant, professional, and human-designed appearance.

The current UI should no longer resemble an AI-generated interface that relies heavily on emojis, oversized buttons, excessive spacing, colorful cards, or unnecessary decorative elements.

Focus exclusively on the frontend layer without modifying any backend logic, API endpoints, database structure, authentication flow, state management, or business logic.

---

# Core Design Principles

- Professional SaaS appearance.
- Minimal and clean interface.
- Business-oriented design.
- Elegant typography.
- Consistent spacing.
- Fast and responsive experience.
- Desktop-first with excellent mobile support.
- Human-designed layout instead of AI-generated layouts.
- Reduce visual noise.
- Prioritize usability and readability.

---

# Strict Rules

## Do Not Change

- API requests.
- Backend routes.
- Controllers.
- Database schema.
- Authentication logic.
- Validation logic.
- Existing business processes.
- Invoice calculations.
- Form submission logic.
- State management.
- Hooks and services.

Frontend only.

---

# Remove Completely

Remove all of the following:

- Emoji icons.
- Windows emoji sets.
- Decorative emoji in buttons.
- Decorative emoji in titles.
- Emoji navigation items.
- Emoji statistics cards.
- Large colorful gradient cards.
- Oversized shadows.
- Extremely rounded components.
- Oversized paddings.
- Large empty whitespace.
- Floating decorative icons.
- Glassmorphism effects.
- Neumorphism effects.
- Animated backgrounds.
- Excessive gradients.
- AI-style dashboard cards.

Examples to remove:

❌ Create Invoice
📊 Dashboard
💰 Revenue
📦 Products
🧾 Invoice

Replace with professional icons only.

---

# Design System

## Color Palette

Primary:

- #2563EB

Primary Hover:

- #1D4ED8

Background:

- #F8FAFC

Card:

- #FFFFFF

Border:

- #E5E7EB

Text Primary:

- #111827

Text Secondary:

- #6B7280

Success:

- #16A34A

Danger:

- #DC2626

Warning:

- #F59E0B

---

# Typography

Use:

- Inter
- Geist
- Poppins

Font hierarchy:

Heading:

- font-weight: 600–700

Body:

- font-weight: 400–500

Small labels:

- font-weight: 500

Avoid:

- Extra bold fonts.
- Cartoon fonts.
- Decorative fonts.

---

# Layout Improvements

## Main Container

```css
max-width: 1400px;
margin: auto;
padding: 24px;
```

Desktop:

- 12-column grid.

Tablet:

- 2-column layout.

Mobile:

- Single column.

---

# Navbar

Create a professional navbar.

Height:

- 64px

Style:

- White background.
- Bottom border.
- Sticky position.
- Small shadow.

Left:

- Logo.
- Company name.

Center:

- Navigation.

Right:

- User profile.
- Settings.
- Notifications.

Avoid:

- Large avatars.
- Giant logos.
- Emoji menus.

---

# Sidebar

Width:

- 240px

Features:

- Collapsible.
- Minimal icons.
- Active state indicator.
- Hover effect.

Example:

- Dashboard
- Invoices
- Customers
- Products
- Reports
- Settings

Use:

- Lucide Icons.
- Heroicons.
- Tabler Icons.

Avoid:

- Emoji icons.

---

# Dashboard Cards

Cards should be compact.

Height:

- 100px to 120px.

Structure:

Small icon.
Title.
Value.
Small growth indicator.

Example:

---

Total Revenue
Rp 12.500.000
+12.4%

---

No gradients.

No emojis.

No oversized icons.

---

# Buttons

Buttons should never be full width unless inside mobile forms.

Primary button:

```css
height: 40px;
padding: 0 16px;
border-radius: 8px;
font-weight: 500;
```

Secondary button:

```css
height: 40px;
padding: 0 16px;
```

Danger button:

```css
height: 40px;
```

Rules:

- Avoid width: 100%.
- Keep buttons compact.
- Use icon + text only when necessary.
- Avoid giant call-to-action buttons.

Examples:

✔ Save
✔ Create Invoice
✔ Export PDF

Avoid:

❌ CREATE INVOICE NOW
❌ GENERATE MAGIC PDF

---

# Form Design

Label:

- Above inputs.
- Small font.

Spacing:

- 16px vertical.

Input height:

```css
height: 42px;
```

Textarea:

```css
min-height: 100px;
```

Border:

```css
1px solid #E5E7EB
```

Focus:

```css
border-color: #2563eb;
box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
```

---

# Tables

Invoice tables should appear like business software.

Features:

- Sticky header.
- Hover state.
- Zebra rows optional.
- Pagination.
- Search.
- Sorting.

Example columns:

| Invoice | Customer | Date | Total | Status |
| ------- | -------- | ---- | ----- | ------ |

Status badges:

Paid:

- Green.

Pending:

- Yellow.

Overdue:

- Red.

---

# Invoice Editor

Split layout:

Left:

- Invoice form.

Right:

- Live preview.

Desktop:

- 60 / 40.

Mobile:

- Stack vertically.

Preview should resemble:

- Real paper.
- A4 dimensions.
- White background.
- Small shadow.

---

# Modal Design

Width:

- 500px to 700px.

Padding:

- 24px.

Footer:

- Cancel button.
- Primary action button.

No large animations.

Use fade and scale only.

---

# Empty States

Replace large illustrations with simple states.

Example:

No invoices found.

Create your first invoice to begin.

Button:
Create Invoice

---

# Icons

Recommended:

- Lucide React.
- Heroicons.
- Tabler Icons.

Size:

```css
18px
20px
22px
```

Avoid:

- 40px icons.
- Decorative illustrations.

---

# Shadows

Use subtle shadows only.

```css
box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
```

Cards:

```css
0 1px 3px rgba(0,0,0,0.08);
```

Avoid:

- Heavy shadows.
- Floating cards.

---

# Border Radius

Buttons:

- 8px

Inputs:

- 8px

Cards:

- 12px

Tables:

- 10px

Avoid:

- 30px radius.
- Pill shapes everywhere.

---

# Animations

Use only:

- Fade.
- Slide.
- Scale.

Duration:

```css
150ms–250ms
```

Avoid:

- Bounce.
- Spin.
- Floating.
- Infinite animations.

---

# Responsive Behavior

Desktop:

- Sidebar visible.

Tablet:

- Sidebar collapsible.

Mobile:

- Drawer navigation.

Buttons:

- Normal width.

Tables:

- Horizontal scroll.

Forms:

- Single column.

---

# Recommended Libraries

```bash
npm install lucide-react
npm install clsx
npm install tailwind-merge
npm install framer-motion
```

Optional:

```bash
npm install sonner
npm install react-hook-form
```

---

# Tailwind Improvements

Use spacing system:

```html
gap-4 gap-6 p-4 p-6 p-8
```

Avoid:

```html
p-16 p-20 gap-20
```

---

# Card Example

```html
<div class="rounded-xl border bg-white p-5 shadow-sm">
  <h3>Total Revenue</h3>
  <p>Rp 12.500.000</p>
</div>
```

---

# Final Goals

The final UI should resemble:

- Modern accounting software.
- Professional SaaS applications.
- Corporate invoice platforms.
- Business management systems.

Design inspiration:

- Stripe Dashboard.
- Notion.
- Linear.
- Vercel Dashboard.
- QuickBooks.
- Xero.
- FreshBooks.

The application should feel:

- Clean.
- Fast.
- Elegant.
- Professional.
- User-friendly.
- Trustworthy.

The interface must look handcrafted by a professional UI/UX designer rather than generated automatically by AI.

Backend functionality, business logic, APIs, calculations, and application behavior must remain completely unchanged.
