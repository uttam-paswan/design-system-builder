// Paste into a Figma Plugin API call. Scans the current page only; run once per page.
// Set these two names for the file. Read-only.
const PRIMITIVES = 'Primitives';  // name of the primitive collection
const SKIP = [];                  // names of frames meant to display primitives

const collection = (await figma.variables.getLocalVariableCollectionsAsync()).find(c => c.name === PRIMITIVES);
if (!collection) throw new Error(`No variable collection named ${PRIMITIVES}`);
const primitives = new Set(collection.variableIds);
const found = { notConnected: [], wrongLayer: [], size: [], textWithoutStyle: [] };
let checked = 0;

const skipped = n => { for (let p = n; p && p.type !== 'PAGE'; p = p.parent) if (SKIP.includes(p.name)) return true; return false; };
const color = (binding, where) => {
  checked++;
  if (!binding) found.notConnected.push(where);
  else if (primitives.has(binding.id)) found.wrongLayer.push(where);
};

for (const n of figma.currentPage.findAll(() => true)) {
  if (n.type === 'COMPONENT_SET' || skipped(n)) continue;
  const where = `${n.parent?.name} > ${n.name} (${n.id})`;
  for (const key of ['fills', 'strokes'])
    if (Array.isArray(n[key])) for (const p of n[key])
      if (p.type === 'SOLID' && p.visible !== false) color(p.boundVariables?.color, `${key}: ${where}`);
  if ('effects' in n) for (const e of n.effects) if (e.color) color(e.boundVariables?.color, `effect: ${where}`);

  const props = ['topLeftRadius', 'topRightRadius', 'bottomLeftRadius', 'bottomRightRadius'];
  if (n.layoutMode && n.layoutMode !== 'NONE')
    props.push('itemSpacing', 'paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft');
  for (const p of props) if (typeof n[p] === 'number' && n[p] > 0) {
    checked++;
    if (!n.boundVariables?.[p]) found.size.push(`${p}: ${where}`);
  }
  if (n.type === 'TEXT') { checked++; if (!n.textStyleId) found.textWithoutStyle.push(where); }
}
return {
  page: figma.currentPage.name, checked,
  counts: Object.fromEntries(Object.entries(found).map(([k, v]) => [k, v.length])),
  examples: Object.fromEntries(Object.entries(found).map(([k, v]) => [k, v.slice(0, 10)])),
};
