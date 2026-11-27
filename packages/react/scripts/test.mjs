// Zero-dependency smoke test: runs dist/ against a tiny React stand-in in a temp folder.
import { cpSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import assert from 'node:assert/strict';

const PKG = join(dirname(fileURLToPath(import.meta.url)), '..');
const TMP = join(tmpdir(), 'freeicons-react-test-' + process.pid);
rmSync(TMP, { recursive: true, force: true });
mkdirSync(join(TMP, 'node_modules', 'react'), { recursive: true });
cpSync(join(PKG, 'dist'), join(TMP, 'dist'), { recursive: true });
writeFileSync(join(TMP, 'node_modules', 'react', 'package.json'), JSON.stringify({ name: 'react', main: 'index.js' }));
writeFileSync(join(TMP, 'node_modules', 'react', 'index.js'),
  "exports.createElement=(type,props,...children)=>({type,props:props||{},children:children.flat().filter(c=>c!=null)});" +
  "exports.forwardRef=(render)=>({$$forwardRef:true,render});");

const render = (Comp, props = {}) => Comp.render(props, null);
const styles = ['extra-thin', 'thin', 'light', 'regular', 'bold', 'solid', 'extra-thin-duotone', 'thin-duotone', 'light-duotone', 'duotone'];
const require_ = createRequire(join(TMP, 'x.js'));
let checked = 0;

for (const st of styles) {
  const esm = await import(pathToFileURL(join(TMP, 'dist', st, 'index.mjs')).href);
  const cjs = require_(join(TMP, 'dist', st, 'index.cjs'));
  assert.ok(esm.iconNames.length > 1000, `${st}: too few icons`);
  assert.deepEqual(Object.keys(cjs).sort(), Object.keys(esm).sort(), `${st}: ESM and CJS exports differ`);
  for (const name of esm.iconNames) {
    assert.equal(esm[name].render.displayName ?? esm[name].displayName, name);
    checked++;
  }
  const svg = render(esm.House);
  assert.equal(svg.type, 'svg');
  assert.match(svg.props.viewBox, /^0 0 \d+ \d+$/);
  assert.equal(svg.props.width, '1em');
  assert.equal(svg.props['aria-hidden'], true);
  assert.ok(svg.children.length >= 1 && svg.children.every((p) => p.type === 'path' && p.props.d.startsWith('M')));
}

const { House, LetterA, Number7 } = await import(pathToFileURL(join(TMP, 'dist', 'index.mjs')).href);
const titled = render(House, { title: 'Home', size: 32, color: '#ea580c', className: 'x' });
assert.equal(titled.props.role, 'img');
assert.equal(titled.props['aria-hidden'], undefined);
assert.equal(titled.children[0].type, 'title');
assert.equal(titled.props.width, 32);
assert.equal(titled.props.color, '#ea580c');
assert.equal(titled.props.className, 'x');
assert.ok(LetterA && Number7, 'letter and number components exported');

const duo = await import(pathToFileURL(join(TMP, 'dist', 'duotone', 'index.mjs')).href);
assert.ok(render(duo.House).children.some((p) => p.props.opacity === 0.4), 'duotone keeps 40% layer');

rmSync(TMP, { recursive: true, force: true });
console.log(`ok - ${checked} components across ${styles.length} styles`);
