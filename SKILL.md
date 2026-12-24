---
name: design-system-builder
description: Build, extend or audit a design system in Figma, in code, or in both. Use for design tokens, theming, component libraries, dark mode, UI foundations, or checking that a Figma library and its code still match.
---

# Design System Builder

Gives every design system the same order of work, the same rules and the same checks. It does not give every system the same look: the brand and the decisions belong to the person.

## Core idea

Keep three things apart:

- **Appearance:** raw values (`orange-500`, `16px`)
- **Meaning:** what a value is for (`background / primary`, `text / error`)
- **Structure:** components, sizes and states

Components use meaning, never raw values. Most rules below follow from this.

## Start here

Work out two things from the request and any files. Ask only if they are unclear.

1. **New or existing?**
2. **Where is it built: Figma, code, or both?**

| Situation | Do this |
| --- | --- |
| New system | All phases below, in order |
| Add a component | Read the existing tokens and one existing component, then phase 4 |
| Audit or fix | Inspect first, run the checks in phase 5, report before changing anything |
| Figma and code disagree | `references/figma-and-code.md` |

Read only the references you need:

| File | When |
| --- | --- |
| `references/discovery.md` | Starting a new system |
| `references/tokens.md` | Creating or changing tokens |
| `references/components.md` | Building any component |
| `references/figma.md` | Building in Figma |
| `references/code.md` | Building in code |
| `references/figma-and-code.md` | Using both |
| `references/mistakes.md` | Once before a new build, and during any audit |
| `assets/playbook-template.md` | Starting the project's decision log |

## Phases

1. **Discovery.** Ask, recommend defaults, write a one-page brief. Create nothing until the person approves it.
2. **Tokens.** Agree structure and names, calculate contrast, then create the tokens.
3. **Foundations.** Type, spacing, radius, effects and motion, each documented as it is made.
4. **Components.** One at a time: build, check, document, then start the next.
5. **Checks.** Run after every phase, not only at the end.

Pause for approval after phases 1 and 2. After that, follow the pace set in the brief.

## Rules that always apply

- **Connect values as you create them.** "Hardcode now, connect later" looks finished and silently ignores every later token change.
- **Check connections, not only looks.** A hardcoded value and a token can look identical.
- **Calculate contrast.** Never judge it by eye. Use `scripts/check_tokens.py` or the same WCAG formula.
- **Scan, then look.** Run the scan for connections, then view a screenshot of every style in every mode. Each catches faults the other misses.
- **Propose new values before using them.** If a design needs a value the tokens lack, name it, say why, and wait for a yes.
- **Never merge a conflict quietly.** If a new document or request contradicts a recorded decision, say which one, show the recorded reason, and ask which wins.
- **A polished reference is not an instruction.** Borrow what fits the brief and leave the rest.
- **Never signal meaning with color alone.** Add text or an icon.
- **Say what you could not check.** If you cannot see the result, ask the person to look and tell them exactly where.

## Keep a playbook

Create one from `assets/playbook-template.md` at the start and save it with the project. Record each real decision with what was rejected and when to revisit it. Read it at the start of every session. If you cannot find it, say so instead of working from memory.

This skill holds what is true for any project. The playbook holds what is true for this one.

## Report after each phase

- **Done:** what was created or changed
- **Checked:** what passed, what failed, what was not checked
- **Needs you:** decisions, or places to look
- **Next:** one suggested step

## Ready for version 1

- No unexplained raw values in components
- Every token has a use and a written role
- Each component has the states it needs, tested with long text and small screens
- Contrast calculated in every mode that ships
- Focus is visible on every interactive component
- Each component is documented
- If using both Figma and code: the leading source is written down and the two match
