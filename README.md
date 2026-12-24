![Design System Builder: a free skill for Figma, code or both](assets/design-system-builder-cover.png)

# Design System Builder

A skill that helps Claude build, extend or check a design system in Figma, in code, or in both. It brings the order of work, the rules and the checks. You bring the brand and the decisions.

## A starting point, not a finished design system

There is no library of ready-made components inside. This gives you a way to build your own, without repeating many of the mistakes and back and forth behind it.

It doesn't cover every component, so you will hit problems it hasn't seen. When you do, work out what went wrong, fix it, and write it in your own playbook. There's a template in `assets/`.

## Use it

1. Add this folder to Claude as a skill.
2. Say "Help me build a design system."
3. Answer the questions and approve the brief. Nothing is built before that.

To let Claude work in a Figma file, connect Figma first. The code part needs no connection.

## What else you can ask

- "Check my design system and tell me what's wrong."
- "Add a select component that matches the others."
- "Compare my Figma tokens with my code."
- "Start a playbook for this project."

## What's inside

| Path | What it holds |
| --- | --- |
| `SKILL.md` | The process and the rules |
| `references/` | Discovery, tokens, components, Figma, code, using both, mistakes |
| `assets/` | Playbook template, example tokens, example color pairs |
| `scripts/check_tokens.py` | Contrast, missing variables and raw colors in code |
| `scripts/figma-scan.js` | Values in Figma that aren't connected to the right token |

Try the check on the example:

```
python scripts/check_tokens.py assets/tokens.example.css assets/pairs.example.json
```

## Limits

It makes the process consistent, not the design. It can't judge whether something looks right, so review the work as it goes. Figma's API changes, so the skill asks Claude to test anything that behaves differently.

## Background

It comes from a real build by [Uttam Paswan](https://uttampaswan.design/). Related: [Design system discovery](https://github.com/uttam-paswan/design-system-discovery) and [Figma technical patterns](https://github.com/uttam-paswan/figma-technical-patterns).

## License

MIT. See `LICENSE`.
