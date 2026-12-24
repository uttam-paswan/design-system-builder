# Components

## Before building

1. Confirm it is on the brief's list.
2. Confirm the tokens and icons it needs exist.
3. Write down exact styles, sizes and states.
4. Look at one or two real systems to decide how deep the states should go. Systems disagree, so choose for this project and record why.

## States

| State | Default approach |
| --- | --- |
| Default, focus, disabled | Always, for interactive components |
| Hover, active | One shared rule in code. Draw them in Figma only if the team needs to see or hand them off |
| Loading, error, empty, selected | Only where the component really has them |

- **Disabled:** reduced opacity is acceptable, since WCAG exempts inactive controls. Use the real disabled attribute too.
- **Error:** color plus text or an icon, linked to the field for screen readers.
- **Focus:** never remove it without a visible replacement.

## Sizes

Decide on purpose, and confirm:

- **Padding only:** text and icon size stay fixed. Fewer tokens. A good default.
- **Proportional:** text and icon grow too. Use when large sizes must look clearly bigger.

Check touch targets. WCAG 2.2 AA asks for at least 24 by 24 CSS pixels, with exceptions. Around 44 is more comfortable for touch.

## Keep the options small

- Prefer switches (show icon, label text, swap icon) over a new variant for each combination.
- Multiply styles, sizes and states before building. If a Figma set passes about 30 variants, split it, usually by style.

## Order

1. Build one version completely.
2. Check it (below).
3. Get the person's eyes on it.
4. Make the other versions from it.
5. Document it, then start the next component.

## Check each component

- Every color, space, radius, type and effect value comes from a theme token
- Text pairs are used on the background they were made for
- Long text, missing icon and narrow width all hold up
- Filled and outlined styles are the same height at each size
- The focus ring is visible on every style and not cut off by a parent
- Icons keep the right color after a swap
- Light and dark both checked, if both exist
- Keyboard use and focus work (code)

## Documentation

Use what helps and leave out empty sections:

```
Purpose · Anatomy · Options · States · Content rules
Responsive behavior · Accessibility · Do / Don't
Code mapping · Open questions · Status (Draft / Beta / Stable / Deprecated)
```

Show the component in a realistic layout as well as a grid of variants.
