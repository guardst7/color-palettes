# Slate Blue Light

Cool white and pale slate surfaces with blue and teal chart accents. These colors are recorded from Codex Usage Studio. [Companion palette](../slate-blue-dark/README.md) · [Copyable JSON](tokens.json)

![Labeled Slate Blue Light color swatches](swatches.png)

## Color roles

| UI role | JSON key | sRGB hex |
| --- | --- | --- |
| Workspace background | `background` | `#F2F5F9` |
| Panel and card background | `surface` | `#FFFFFF` |
| Primary text | `text` | `#14253C` |
| Secondary text | `textMuted` | `#52667F` |
| Borders and dividers | `border` | `#D5DFEB` |
| Primary action | `primary` | `#1466B8` |
| Text on primary actions | `onPrimary` | `#FFFFFF` |
| Primary action hover | `primaryHover` | `#084A8B` |
| Selection and hover | `selection` | `#E2EFFD` |
| Navigation background | `navigation` | `#172B45` |
| Navigation text | `onNavigation` | `#EAF1FA` |
| Active navigation background | `navigationActive` | `#294E75` |
| Active navigation text | `onNavigationActive` | `#FFFFFF` |
| Chart input and series accent | `chartInput` | `#095DB7` |
| Chart output | `chartOutput` | `#168578` |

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
