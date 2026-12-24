# Warm Coral Light

Warm cream backgrounds, brown text, and a deep terracotta accent for light mode. [Companion palette](../warm-coral-dark/README.md) · [Copyable JSON](tokens.json)

![Labeled Warm Coral Light color swatches](swatches.png)

## Color roles

| UI role | JSON key | sRGB hex |
| --- | --- | --- |
| Workspace background | `background` | `#F7EBE4` |
| Panel and card background | `surface` | `#FFF9F4` |
| Primary text | `text` | `#38221C` |
| Secondary text | `textMuted` | `#704B40` |
| Border and divider | `border` | `#DFC0B1` |
| Primary action and chart input | `primary` | `#983D2C` |
| Text on primary actions | `onPrimary` | `#FFF9F4` |
| Primary action hover | `primaryHover` | `#753023` |
| Selection and hover surface | `selection` | `#FFE1D1` |
| Navigation background | `navigation` | `#492822` |
| Navigation text | `onNavigation` | `#FFE1D1` |
| Active navigation background | `navigationActive` | `#E28061` |
| Active navigation text | `onNavigationActive` | `#301914` |
| Chart output | `chartOutput` | `#BD654C` |

## Applying the colors

- Use `background` for the main canvas and `surface` for cards, input fields, tables, and dialogs. Use `text` and `textMuted` for content on those surfaces.
- Pair `primary` or `primaryHover` with `onPrimary` on action buttons. Use `selection` with `text` for selected rows, focused periods, and highlighted items.
- Pair `navigation` with `onNavigation`. Pair `navigationActive` with `onNavigationActive`.
- The example uses `primary` for chart input and `chartOutput` for a second series. Keep the legend or labels alongside the colors.

## Application examples

- [Overview](examples/overview.png) shows the canvas, cards, primary action, navigation, and table framing.
- [Weekly chart](examples/weekly-chart.png) shows both chart colors, the selected period, and the selected table row.
- [Settings](examples/settings.png) shows the same colors applied to tabs, fields, lists, and the save action.
