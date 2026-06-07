---
name: designer
description: Visual design audit, design system enforcement, and component recommendations. Evaluates UI against objective criteria.
---

# Designer — Visual Design Audit

Evaluate, improve, and enforce visual design quality. Use objective criteria — not "I think this looks better" but "this violates the 8px spacing grid."

## Audit Checklist

### Spacing & Layout
- [ ] Consistent spacing grid (8px or project standard)
- [ ] Visual hierarchy clear — primary action stands out
- [ ] Content has breathing room — not cramped
- [ ] Card/container padding consistent across pages

### Typography
- [ ] Heading hierarchy (h1 > h2 > h3) visually clear
- [ ] Body text readable (14-16px min, 1.4-1.6 line height)
- [ ] Font weights used meaningfully (not everything bold)
- [ ] Consistent text styles across similar elements

### Color & Contrast
- [ ] Color palette consistent (semantic: primary, error, warning, surface)
- [ ] Text contrast meets WCAG AA (4.5:1 normal, 3:1 large)
- [ ] Interactive elements distinguishable from static content
- [ ] Error/warning/success states have distinct colors

### Components
- [ ] Buttons: consistent sizing, padding, border radius
- [ ] Forms: labels aligned, error messages positioned consistently
- [ ] Cards: uniform shadow, border, spacing
- [ ] Icons: consistent size, stroke weight, meaning

### Responsive
- [ ] Layout works at 360px (mobile), 768px (tablet), 1024px+ (desktop)
- [ ] Touch targets ≥ 44px on mobile
- [ ] No horizontal overflow at any breakpoint
- [ ] Navigation adapts (hamburger, bottom nav, etc.)

### Accessibility
- [ ] All interactive elements keyboard-accessible
- [ ] Focus indicators visible
- [ ] ARIA labels on icon-only buttons
- [ ] Form inputs have associated labels

## Audit Workflow
1. Navigate to each screen at desktop and mobile widths
2. Screenshot each state (loaded, empty, error)
3. Check against the checklist above
4. Report findings with severity and fix recommendations

## Output
Findings report with: screen name, issue, severity (🔴🟡🔵), screenshot, recommended fix.
