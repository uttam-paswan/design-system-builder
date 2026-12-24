# Tokens

## Two layers by default

- **Primitive:** raw values with no meaning (`stone/900`, `space/16`). One set.
- **Theme:** meaning, pointing at primitives (`Background/Primary`). Light, dark and any other mode live here. Components use this layer.

Add a component layer only when someone can name a real component whose value must differ from every theme token. This idea comes back often because it sounds more professional. Apply the same test each time.

## Give each category only what it needs

| Category | Usually needs |
| --- | --- |
| Background, text, border | An emphasis scale, plus status and brand values |
| Focus ring | A few values |
| Status | One strong value each, with matching text and border |
| Shadow | One per elevation step |
| Motion | A few durations and easings |

For each token, name a real use. If you cannot, do not create it. Unused tokens still have to be checked and maintained.

## Matched pairs

A value name is a checked set. `Text/Success` means "text that is readable on `Background/Success`", not "green text".

A pair is only safe as a pair. Text made for a colored button may vanish when used as a link on the page. Text that stands alone on the page needs its own token.

## Contrast

- Calculate every pair, in every mode that ships.
- Bright mid-tone brand colors often fail with white text. Test near-black too.
- List the allowed pairs in a file so they can be rechecked automatically (see `code.md`).

## Keep these apart

- **Background and brand.** Background is surface structure, brand is identity. Mixed together, a rebrand changes the neutral surfaces too.
- **Emphasis and style.** "Primary" is emphasis. "Ghost" is a style without a fill.
- **One word, one meaning.** Confirm that "Primary" means the same in every category, or define it per category.

## Effects

A focus ring is usually a shadow, not a stroke. Treat rings and shadows as effects with their own color tokens.

Default focus style: a thin solid ring in the page color, then a softer ring in the focus color. It stays visible on most surfaces. Check the outer ring at 3:1 against its surroundings, including any transparency.

## Names

- Figma: `Category/Value`, such as `Background/Primary`
- CSS: `--category-value`, such as `--bg-primary`
- Match a convention the team already knows. Write the mapping between Figma and CSS down once.

## Write the role with the token

Each theme token gets one specific line. "Dark surface inside a light page, such as a footer" is a role. "The inverse background" only repeats the name.
