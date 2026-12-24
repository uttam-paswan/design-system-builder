# Building in code

Plain CSS variables are the base, so this works with any framework. Tailwind 4 is the worked example. Follow the project's own stack and conventions where they differ.

## 1. Inspect first

Find the framework and version, existing tokens, global styles, theme switching, and any component library in use. Extend what is there. Do not add a second system beside it.

## 2. One token file

`assets/tokens.example.css` is a small working example.

```css
:root, [data-theme="light"] {
  /* Primitive: never used by components */
  --orange-400: #fb923c;
  --orange-500: #f97316;
  --stone-950: #0c0a09;

  /* Theme: what components use */
  --bg-brand: var(--orange-500);
  --text-on-brand: var(--stone-950);
}
[data-theme="dark"] {
  --bg-brand: var(--orange-400);
}
```

- Define every theme token in light. In dark, override what changes.
- Name light as well as `:root`, so a light section can sit inside a dark page, as on a preview page.
- Set `color-scheme` per theme so form controls and scrollbars match.
- If the theme follows the system or is saved, set it before first paint to avoid a flash.

## 3. Make tokens the only option

If the framework ships its own palette, remove it so an off-system value fails to work. In Tailwind 4:

```css
@import "tailwindcss";
@import "./tokens.css";

@theme {
  --color-*: initial;
  --text-*: initial;
  --radius-*: initial;
}
@theme inline {
  --color-bg-brand: var(--bg-brand);
  --color-text-on-brand: var(--text-on-brand);
}
```

This gives classes such as `bg-bg-brand` and `text-text-on-brand`. The repetition is the cost of keeping the token name intact. In an existing project, find uses of the default values before removing them, and agree the change first.

## 4. Type and spacing that scale

`clamp()` moves a value smoothly between two screen widths:

```
slope     = (max - min) / (maxWidth - minWidth)
intercept = min - slope * minWidth
clamp(min, intercept + slope * 100vw, max)
```

Use `rem` for the minimum, maximum and intercept so text still responds to browser settings. Scale headings and large spacing. Leave body text and small spacing fixed unless the brief says otherwise. Check at 200% zoom.

## 5. Effects

- `box-shadow` supports spread. `filter: drop-shadow()` does not, so a shadow designed with spread will look different there.
- Focus: use `outline`. It cannot be overwritten by a shadow or a border made from a shadow, and it still shows in Windows high contrast mode.

```css
:focus-visible {
  outline: 2px solid var(--ring-focus);
  outline-offset: 2px;
}
```

- If the design needs a shadow ring instead, check it on every style. A component whose border or elevation also uses `box-shadow` will lose one of them.
- A parent with `overflow: hidden` cuts focus rings off.
- Keep outlined and filled styles the same height: give both a border, transparent on the filled one, or draw the border inside.

## 6. States and motion

- Write hover and active once as a shared rule. Put hover inside `@media (hover: hover)`.
- Store durations and easings as tokens.
- Respect `prefers-reduced-motion`. Nothing essential should depend on movement.

## 7. Automatic checks

List the allowed text and background pairs in a JSON file (`assets/pairs.example.json`), then run:

```
python scripts/check_tokens.py tokens.css pairs.json --scan src
```

It resolves the variables in light and dark, calculates contrast, reports missing variables, and flags raw colors in the scanned files. It exits with an error on failure, so it can run in the project's tests.

It reads hex and `rgb()` colors. Others, such as `oklch()`, are reported as unreadable and never passed. It does not see how a page is actually composed, so still look at the result.

If the project should not depend on Python, write the same check in its own test tool.

## 8. Preview page

Build one page showing every token, and every component in every state, with a light and dark switch. It is where people review components, and where motion and keyboard use can be tried. Keep it private unless asked. Use the real components, never copies.
