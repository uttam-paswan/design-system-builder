# Building in Figma

These patterns use Figma's Plugin API, for example through the Figma connector. If a Figma skill such as `figma-use` is available, load it first for tool rules. No write access? Give the person exact steps to do by hand.

Figma changes. If something here does not behave as written, test it on a temporary page, trust the result and tell the person.

## Setup

- One variable collection for primitives, one for theme colors with a mode per theme.
- Hide primitives from pickers with empty scopes, so designers choose theme tokens.
- Set each variable's web code syntax to its CSS name inside `var()`: `var(--bg-primary)`.

## Connect values as you create them

```javascript
// Color. Use the token's current color as the fallback, not a placeholder:
// inside nested instances Figma can keep showing the fallback.
node.fills = [figma.variables.setBoundVariableForPaint(
  { type: 'SOLID', color: currentColor }, 'color', colorVar)];

// Spacing, stroke, radius (each corner separately)
frame.setBoundVariable('itemSpacing', spaceVar);
frame.setBoundVariable('paddingTop', spaceVar);
frame.setBoundVariable('strokeWeight', widthVar);
for (const c of ['topLeftRadius', 'topRightRadius', 'bottomLeftRadius', 'bottomRightRadius'])
  frame.setBoundVariable(c, radiusVar);
```

**Type:** create a text style, bind `fontFamily`, `fontStyle`, `fontSize` and `lineHeight` on the style, then apply the style. Load the font first. Binding a plain text layer works too, but each layer then has to be maintained separately.

## Effects

An effect's color can follow a variable. Its opacity cannot be bound separately, so store the opacity inside the color token, with one token per distinct opacity.

```javascript
let e = { type: 'DROP_SHADOW', color: { r: 0, g: 0, b: 0, a: 1 },
  offset: { x: 0, y: 4 }, radius: 8, spread: -2, visible: true, blendMode: 'NORMAL' };
e = figma.variables.setBoundVariableForEffect(e, 'color', shadowVar); // returns a new effect
effectStyle.effects = [e];
```

These tokens hold a literal color with transparency instead of pointing at a primitive. Note that in the playbook: they will not follow a palette change.

### Focus rings

Built with spread shadows, a focus ring needs four things, or it is invisible or wrong:

- **Order:** the outer ring first, the page-color ring last. Figma paints later effects on top.
- **On the component:** `clipsContent = true` and a fill. Without both, Figma does not draw spread. Give a style with no fill the page color in its focus state.
- **Around the component:** parent frames with `clipsContent = false`, or they cut the ring off.
- **A look at the result** on every style. All of these pass a connection scan.

## Light and dark side by side

Set the mode on a frame around the example, not on the shape:

```javascript
frame.setExplicitVariableModeForCollection(themeCollection, darkModeId);
```

## Icons

- Import with `figma.createNodeFromSvg()`, then turn the result into a component. It avoids problems with path formats.
- Set `constraints = { horizontal: 'SCALE', vertical: 'SCALE' }`, or resizing clips the icon.
- Import icons as components need them.

## Variants

Build one component fully, check it, then `clone()` it and change only what differs. Every variant then starts from a checked base.

Swappable icons need an instance-swap property whose default is a real icon component. Try creating it through the API and test a swap. If it fails or an icon comes out empty, ask the person to build that one component by hand, then clone it.

Set icon colors **after** adding the swap property, because adding it can reset them. Then swap an icon on a filled style and check the color again.

Outlined and filled styles should be the same height. Set `strokesIncludedInLayout = false`, or the border adds to the size.

New layers cannot be added inside an instance. Change the main component.

## Two scans after every batch

1. **Not connected:** solid fills, strokes or effect colors with no bound variable.
2. **Connected to the wrong layer:** bound to a primitive instead of a theme token.

`scripts/figma-scan.js` does both, plus spacing, radius and text styles. Run it once per page and report the counts. List any frame meant to display primitives in its `SKIP` setting.

A clean scan proves values are connected. It does not prove they look right, so take a screenshot in light and dark as well.

## Documentation pages

- One page per foundation: color, type, spacing, effects, icons.
- Color table: name, variable, role, light, dark. Others: name, variable, value, live example.
- Bind the examples to the tokens they show, and generate value text from the live token. Typed values go out of date.
- Match the page naming already in the file.
