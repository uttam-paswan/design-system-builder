# Mistakes to avoid

All of these come from a real build. Most looked correct on screen.

## Tokens

| Mistake | Do this |
| --- | --- |
| Raw values "to connect later" | Connect on creation |
| Connected to a primitive, not a theme token | Scan for the wrong layer as well as for missing connections |
| The same set of values forced on every category | Name a real use for each token |
| A third token layer because it seems thorough | Name the component that needs it first |
| A text color reused outside its pair | Give text on the page its own token |
| Shadow opacity left outside the token | Store it in the color token |
| Brand and background treated as one | Keep identity and surfaces separate |

## Components

| Mistake | Do this |
| --- | --- |
| Every possible state drawn up front | Check real systems, then choose |
| Dozens of variants built separately | Finish one, then clone it |
| Several components half built | Finish and check one at a time |
| Focus ring checked on one style only | Look at it on every style, in light and dark |
| Outlined buttons a little taller than filled ones | Keep the border out of the layout size |
| Trusting a clean scan | Take a screenshot too. A connected value can still look wrong |
| Repeated workarounds for the same tool limit | After two failures, question the approach |

## Scope and references

| Mistake | Do this |
| --- | --- |
| Example components quietly joining the list | Confirm before building |
| A polished document treated as the plan | Compare it with the brief and name the conflicts |
| Changing a decision without the reason | Record the new evidence. Changing your mind for a reason is fine |

## Documentation

| Mistake | Do this |
| --- | --- |
| Token values typed into tables | Generate them from the live token |
| Token added, documentation forgotten | Treat them as one task |
| Assuming the AI has the playbook | Check that the file is there at the start |
| Two places that both look current | Write down which one leads |

## Code

| Mistake | Do this |
| --- | --- |
| Trusting an export to be complete | Use the checklist in `figma-and-code.md` |
| Framework defaults left available | Remove them so off-system values fail |
| A shadow border and a shadow focus ring on one element | Use `outline` for focus |
| Contrast rules kept only as notes | Turn them into a test |
