# Using Figma and code together

## Choose which one leads

| Leads | Choose it when |
| --- | --- |
| Figma | Designers change the system often and developers follow |
| Code | The product is live, or components depend on motion and interaction |

Write the choice in the playbook. It can change: many systems start in Figma and move to code after launch. When that happens, record the date and mark the other as a record or a follower.

## Map the names once

| Figma | CSS | Framework |
| --- | --- | --- |
| `Background/Primary` | `--bg-primary` | `--color-bg-primary` |

Keep the full table in the project, not in the chat.

## After an export from Figma, check

- **Count:** does the number of tokens match, in every mode?
- **Shadows:** did color, opacity and spread all come through?
- **Type:** Figma usually holds one size. Which sizes should scale?
- **Leftovers:** are there variables from an old or unrelated library? Do not import them.
- **Missing by nature:** motion, hover rules and responsive scaling usually need to be written in code.
- **Pointers:** do theme tokens still point at primitives, or did they become raw values?

## Compare the two

List each token as matching, different, only in Figma, or only in code. Do the same for component options and states. Report the list and ask before changing either side. The leading source wins unless the person says otherwise.

A fix made in one place only is normal. Leaving it unrecorded is the problem: note it in the playbook with where it was fixed and whether the other side should follow.
