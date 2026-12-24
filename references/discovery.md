# Discovery

Settle what is cheap to change on paper and expensive to change later.

## How to run it

- Read shared files, links and code first. State what you already know instead of asking it.
- Ask a few related questions at a time, starting with purpose.
- Recommend: "I'd default to X because Y. Want something else?"
- If they say "you decide", use the default and list it under assumed defaults.
- Skip what does not apply. Do not skip what does because they are keen to start.

## Questions

**1. Purpose**
- One product, a portfolio, a library for several products, a client handoff, or a public release?
- When speed and completeness conflict, which wins?
- Who uses it: designers, developers, or both?

**2. Where it lives**
- Figma, code, or both? Which stack?
- After launch, where will the current version be maintained? If both, which one leads?

**3. Look**
- Light, dark or both? Do both ship now, or is one only prepared?
- Which products do they like? Name the pattern those share instead of copying one.
- Typefaces: available, and licensed for this use?
- Brand color as an exact value.

**4. Platform**
- Web, mobile web or native? Breakpoints (web default: 375 / 768 / 1440)?
- Should type and spacing scale smoothly between sizes, or step at breakpoints?

**5. Tokens**
- Will it be rebranded or reused? If so, include more than one hue family.
- Any naming convention to match?

**6. Components**
- A closed list for version 1. A component mentioned as an example is not in scope until confirmed.
- Default: fewer components, each finished.
- Icons: which library, or custom? Settle this before any component needs one.

**7. States and motion**
- Which states does each component need?
- What moves, and does any component depend on motion to make sense? If so, design that component in code.

**8. Accessibility**
- Default: WCAG AA. Normal text 4.5:1, large text and interface parts 3:1, visible focus.

**9. Release**
- Private, client-owned or public? License? Versioning?
- Which Figma plan? Check current limits on modes and library publishing before promising them.

**10. Ways of working**
- Check in after each phase, or keep going with sensible defaults?

## Output

Write this, then ask for approval or changes.

```
# Design System Brief: <name>
Purpose, and what wins in a conflict:
Users and stack:
Where it is built, and which source leads:
Look (modes, color, type, references):
Platforms, breakpoints, scaling:
Token structure and names:
Version 1 components (closed list):
Icons:
States and motion:
Accessibility bar:
Release, license, versioning:
Ways of working:
Out of scope:
Assumed defaults:
Open questions:
```
