// Builds dist/ for @freeicons/react from the generated icon data in ../../site/data/*.js
// (written by tools/generate_icons.py). Run: npm run build
import { readFileSync, writeFileSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const PKG = join(HERE, '..');
const DATA = join(PKG, '..', '..', 'site', 'data');
const DIST = join(PKG, 'dist');

const decode = (file) => {
  const s = readFileSync(file, 'utf8');
  const i = s.indexOf(']={');
  const start = i >= 0 ? i + 2 : s.indexOf('=') + 1;
  return JSON.parse(s.slice(start).trim().replace(/;$/, ''));
};

export const componentName = (name) => {
  if (/^[0-9]$/.test(name)) return 'Number' + name;
  if (/^[a-z]$/.test(name)) return 'Letter' + name.toUpperCase();
  return name.split('-').map((w) => w[0].toUpperCase() + w.slice(1)).join('');
};

const index = decode(join(DATA, 'index.js'));
const styles = index.styles;
const names = index.icons.map((i) => i.name).sort();

const seen = new Map();
for (const n of names) {
  const c = componentName(n);
  if (seen.has(c)) throw new Error(`Component name clash: ${n} and ${seen.get(c)} -> ${c}`);
  seen.set(c, n);
}

if (existsSync(DIST)) rmSync(DIST, { recursive: true });
mkdirSync(DIST, { recursive: true });

const shared = (cjs) => `${cjs ? "'use strict';\nconst { createElement, forwardRef } = require('react');" : "import { createElement, forwardRef } from 'react';"}

function makeIcon(displayName, w, h, paths) {
  const Icon = forwardRef(function Icon({ size = '1em', color = 'currentColor', title, children, ...rest }, ref) {
    const kids = paths.map((p, i) =>
      createElement('path', p[1] < 1 ? { key: i, fill: 'currentColor', opacity: p[1], d: p[0] } : { key: i, fill: 'currentColor', d: p[0] }));
    if (title) kids.unshift(createElement('title', { key: 't' }, title));
    return createElement('svg', {
      ref,
      xmlns: 'http://www.w3.org/2000/svg',
      viewBox: '0 0 ' + w + ' ' + h,
      width: size,
      height: size,
      color,
      role: title ? 'img' : undefined,
      'aria-hidden': title ? undefined : true,
      focusable: 'false',
      ...rest,
    }, kids, children);
  });
  Icon.displayName = displayName;
  return Icon;
}
${cjs ? 'module.exports = { makeIcon };' : 'export { makeIcon };'}
`;

writeFileSync(join(DIST, 'shared.mjs'), shared(false));
writeFileSync(join(DIST, 'shared.cjs'), shared(true));

const typesHeader = `import type { ForwardRefExoticComponent, RefAttributes, SVGProps } from 'react';

export interface IconProps extends Omit<SVGProps<SVGSVGElement>, 'ref' | 'color'> {
  /** Width and height of the icon. Default '1em' (scales with font size). */
  size?: number | string;
  /** Icon colour. Default 'currentColor' (inherits the CSS text colour). */
  color?: string;
  /** Accessible name. When set the icon gets role="img"; otherwise it is aria-hidden. */
  title?: string;
}

export type FreeIcon = ForwardRefExoticComponent<IconProps & RefAttributes<SVGSVGElement>>;
`;

let total = 0;
for (const st of styles) {
  const data = decode(join(DATA, `${st}.js`));
  const dir = join(DIST, st);
  mkdirSync(dir, { recursive: true });
  const lines = [];
  const dts = [typesHeader];
  for (const n of names) {
    const g = data[n];
    if (!g) continue;
    const c = componentName(n);
    lines.push(`export const ${c} = /*#__PURE__*/ makeIcon(${JSON.stringify(c)}, ${g.w}, ${g.h}, ${JSON.stringify(g.p)});`);
    dts.push(`export declare const ${c}: FreeIcon;`);
    total++;
  }
  const iconNames = names.filter((n) => data[n]).map(componentName);
  dts.push(`export declare const iconNames: readonly string[];`);
  writeFileSync(join(dir, 'index.mjs'), `import { makeIcon } from '../shared.mjs';\n${lines.join('\n')}\nexport const iconNames = ${JSON.stringify(iconNames)};\n`);
  const cjsLines = lines.map((l) => l.replace(/^export const (\w+) = /, 'exports.$1 = '));
  writeFileSync(join(dir, 'index.cjs'), `'use strict';\nconst { makeIcon } = require('../shared.cjs');\n${cjsLines.join('\n')}\nexports.iconNames = ${JSON.stringify(iconNames)};\n`);
  writeFileSync(join(dir, 'index.d.ts'), dts.join('\n') + '\n');
}

writeFileSync(join(DIST, 'index.mjs'), `export * from './regular/index.mjs';\n`);
writeFileSync(join(DIST, 'index.cjs'), `'use strict';\nmodule.exports = require('./regular/index.cjs');\n`);
writeFileSync(join(DIST, 'index.d.ts'), `export * from './regular/index';\n`);

console.log(`Built ${names.length} icons x ${styles.length} styles = ${total} components -> dist/`);
