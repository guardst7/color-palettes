# Slate Blue Dark

Deep slate surfaces with sky-blue and mint chart accents. These colors are recorded from Codex Usage Studio. [Companion palette](../slate-blue-light/README.md) · [Copyable JSON](tokens.json)

![Labeled Slate Blue Dark color swatches](swatches.png)

## Color roles

| UI role | JSON key | sRGB hex |
| --- | --- | --- |
| Workspace background | `background` | `#111923` |
| Panel and card background | `surface` | `#1C2938` |
| Primary text | `text` | `#E5EEF9` |
| Secondary text | `textMuted` | `#AABCD0` |
| Borders and dividers | `border` | `#34475C` |
| Primary action | `primary` | `#1466B8` |
| Text on primary actions | `onPrimary` | `#FFFFFF` |
| Primary action hover | `primaryHover` | `#084A8B` |
| Selection and hover | `selection` | `#243B55` |
| Navigation background | `navigation` | `#101823` |
| Navigation text | `onNavigation` | `#E5EEF9` |
| Active navigation background | `navigationActive` | `#304C6B` |
| Active navigation text | `onNavigationActive` | `#FFFFFF` |
| Chart input and series accent | `chartInput` | `#84C0FF` |
| Chart output | `chartOutput` | `#41CCAE` |

## Applying the colors

- Use `background` for the workspace, `surface` for cards, tables and fields, and `text` or `textMuted` for their contents.
- Pair `primary` or `primaryHover` with `onPrimary` on action buttons. Use `selection` with `text` for selected rows and periods.
- Pair `navigation` with `onNavigation` and `navigationActive` with `onNavigationActive`.
- Use `chartInput` and `chartOutput` for the chart series. Keep the legends or labels alongside the colors.

## Application examples

- [Overview](examples/overview.png) shows backgrounds, cards, navigation, and the primary action.
- [Weekly chart](examples/weekly-chart.png) shows both chart series, period selection, and the selected table row.
- [Settings](examples/settings.png) shows tabs, fields, lists, and the save action.

The screenshots show sample data and fictional transcript paths.
