# Warm Coral Dark

Espresso backgrounds, warm ivory text, and a coral accent for night mode. [Companion palette](../warm-coral-light/README.md) · [Copyable JSON](tokens.json)

![Labeled Warm Coral Dark color swatches](swatches.png)

## Color roles

| UI role | JSON key | sRGB hex |
| --- | --- | --- |
| Workspace background | `background` | `#261915` |
| Panel and card background | `surface` | `#34231E` |
| Primary text | `text` | `#FFECE2` |
| Secondary text | `textMuted` | `#DFBAAA` |
| Border and divider | `border` | `#6A473B` |
| Primary action and chart input | `primary` | `#E28061` |
| Text on primary actions | `onPrimary` | `#301914` |
| Primary action hover | `primaryHover` | `#F7AE93` |
| Selection and hover surface | `selection` | `#56352B` |
| Navigation background | `navigation` | `#492822` |
| Navigation text | `onNavigation` | `#FFE1D1` |
| Active navigation background | `navigationActive` | `#E28061` |
| Active navigation text | `onNavigationActive` | `#301914` |
| Chart output | `chartOutput` | `#FFD4BE` |

## Applying the colors

- Use `background` for the main canvas and `surface` for cards, input fields, tables, and dialogs. Use `text` and `textMuted` for content on those surfaces.
- Pair `primary` or `primaryHover` with `onPrimary` on action buttons. Use `selection` with `text` for selected rows, focused periods, and highlighted items.
- Pair `navigation` with `onNavigation`. Pair `navigationActive` with `onNavigationActive`.
- The example uses `primary` for chart input and `chartOutput` for a second series. Keep the legend or labels alongside the colors.

## Application examples

- [Overview](examples/overview.png) shows the canvas, cards, primary action, navigation, and table framing.
- [Weekly chart](examples/weekly-chart.png) shows both chart colors, the selected period, and the selected table row.
- [Settings](examples/settings.png) shows the same colors applied to tabs, fields, lists, and the save action.
