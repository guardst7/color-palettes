# Forest Mint Dark

Deep forest surfaces, mint controls, and a warm amber accent for demo states. The palette comes from Chordroom’s dark interface. [JSON tokens](tokens.json)

![Forest Mint Dark swatches with role names and hex values](swatches.png)

## Color roles

| JSON key | sRGB hex | Use |
| --- | --- | --- |
| `background` | `#101A18` | Workspace background |
| `surface` | `#192521` | Cards and panels |
| `text` | `#F0F2E9` | Primary text and active tabs |
| `textMuted` | `#A4B5AA` | Secondary text and idle labels |
| `border` | `#324039` | Borders and dividers |
| `primary` | `#B8E8C9` | Primary action, focus rings, and active indicators |
| `onPrimary` | `#15271C` | Text and icons on primary actions |
| `primaryHover` | `#CEF3DA` | Primary action hover |
| `selection` | `#2C4939` | Selected or hovered key options |
| `secondaryHover` | `#27382E` | Secondary action hover |
| `statusSurface` | `#24322C` | Status badge background |
| `demoAccent` | `#E6AD7D` | Demo status and demo signal |
| `liveSignal` | `#A9D8BA` | Live signal bars |
| `diagramLine` | `#627568` | Diagram strings and grid lines |
| `diagramSurface` | `#14201B` | Scale fretboard and signature staff |

## Applying the colors

- Use `background` for the workspace and `surface` for panels. Pair both with `text` or `textMuted`.
- Pair `primary` and `primaryHover` with `onPrimary`. Reuse mint for focus rings and active tab underlines.
- Use `statusSurface` behind the badge label. Use `demoAccent` for demo states and retain a text label alongside the color.
- Use `diagramSurface` behind diagrams and `diagramLine` for the grid. Use mint to emphasize the active marker.

## Application example

- [Chord listener](examples/overview.png) shows the forest surfaces, muted labels, mint action, and status badge with the microphone off.

