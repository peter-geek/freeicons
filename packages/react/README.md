# @freeicons/react

1,787 free icons in 10 styles as tree-shakeable React components.

> freeicons is an AI-generated icon library, hosted by an individual as a way of giving back to the developer community and to designers. *It's a gift... please take it.*

## Install

```bash
npm install @freeicons/react
```

## Use

```jsx
import { House, Bell, MagnifyingGlass } from "@freeicons/react/regular";

export function Toolbar() {
  return (
    <nav style={{ color: "#c2410c" }}>
      <House />                                  {/* 1em, inherits the text colour */}
      <Bell size={24} />                         {/* fixed size */}
      <MagnifyingGlass color="#111827" title="Search" /> {/* accessible name */}
    </nav>
  );
}
```

Only the icons you import end up in your bundle.

### Styles

Import from the style you want. `@freeicons/react` on its own is the same as `/regular`.

| Import path | Look |
|---|---|
| `@freeicons/react/extra-thin` | hairline outline |
| `@freeicons/react/thin` | fine outline |
| `@freeicons/react/light` | light outline |
| `@freeicons/react/regular` | standard outline |
| `@freeicons/react/bold` | heavy outline |
| `@freeicons/react/solid` | filled |
| `@freeicons/react/extra-thin-duotone` | hairline outline + 40% tinted fill |
| `@freeicons/react/thin-duotone` | fine outline + 40% tinted fill |
| `@freeicons/react/light-duotone` | light outline + 40% tinted fill |
| `@freeicons/react/duotone` | regular outline + 40% tinted fill |

```jsx
import { House as HouseSolid } from "@freeicons/react/solid";
import { House as HouseDuotone } from "@freeicons/react/duotone";
```

### Props

| Prop | Type | Default | |
|---|---|---|---|
| `size` | `number \| string` | `"1em"` | width and height |
| `color` | `string` | `"currentColor"` | icon colour; the default follows CSS `color` |
| `title` | `string` | — | accessible name; without it the icon is `aria-hidden` |
| …rest | SVG props | | `className`, `style`, `onClick`, `ref`… are passed to the `<svg>` |

### Names

Component names are the icon name in PascalCase: `arrow-right-from-bracket` → `ArrowRightFromBracket`.
Single letters and digits are `LetterA` … `LetterZ` and `Number0` … `Number9`.
Every style module also exports `iconNames`, the list of all component names.

Browse every icon, with copy-paste names and SVG/PNG downloads, on the freeicons website.

## Licence

The icons are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free for personal and commercial use, please credit freeicons (for example "Icons by freeicons"). The component code is MIT. See [LICENSE](LICENSE).
