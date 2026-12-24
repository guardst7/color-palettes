# Color palette library

Reusable color palettes for desktop, web, and mobile projects. Each palette has its own directory, including related light and dark variants so either can be adopted on its own.

## Browse the gallery

Double-click [Open Gallery.cmd](Open%20Gallery.cmd) on Windows with Python 3 installed. It opens [the gallery](index.html) in your browser and reads the neighboring `palettes/` folder. Keep the launcher window open while browsing. **Refresh** discovers added, renamed, edited, and removed palettes and screenshots.

To use the HTML directly, open [index.html](index.html), click **Open folder**, and select this library or its `palettes/` folder. The browser reads the selected files locally. Some browsers ask you to select the folder again when refreshing.

Search by palette name, color role, or hex value. Open a palette to copy a hex value or enlarge an example screenshot. In the viewer, use the arrow keys to move between examples and Escape to close it.


| Palette | Best suited to | Resources |
| --- | --- | --- |
| [Forest Mint Dark](palettes/forest-mint-dark/README.md) | Dark forest surfaces, mint controls, and warm amber demo states | [Swatches](palettes/forest-mint-dark/swatches.png) · [JSON](palettes/forest-mint-dark/tokens.json) |
| [Warm Coral Dark](palettes/warm-coral-dark/README.md) | Night mode with espresso surfaces and coral accents | [Swatches](palettes/warm-coral-dark/swatches.png) · [JSON](palettes/warm-coral-dark/tokens.json) |
| [Warm Coral Light](palettes/warm-coral-light/README.md) | Light mode with cream surfaces and terracotta accents | [Swatches](palettes/warm-coral-light/swatches.png) · [JSON](palettes/warm-coral-light/tokens.json) |
| [Slate Blue Dark](palettes/slate-blue-dark/README.md) | Deep slate surfaces with sky-blue and mint chart accents | [Swatches](palettes/slate-blue-dark/swatches.png) · [JSON](palettes/slate-blue-dark/tokens.json) |
| [Slate Blue Light](palettes/slate-blue-light/README.md) | Cool white and pale slate surfaces with blue and teal chart accents | [Swatches](palettes/slate-blue-light/swatches.png) · [JSON](palettes/slate-blue-light/tokens.json) |

## Add a palette

For the file format, required assets, and browser verification steps, follow the [palette contributor guide](AGENTS.md).

1. Create a descriptive folder under `palettes/` for each variant you want to use independently.
2. Add a `README.md` with a color-role table, foreground and background pairings, and a link to the companion palette if there is one.
3. Add `tokens.json` with sRGB hex values keyed by UI role. Match these roles to the destination project's theme.
4. Add a labeled `swatches.png` and keep screenshots in `examples/`. Use sample data for screenshots. An overview, a chart or table, and a settings panel show how the colors work on different surfaces.

When adapting a palette, check text contrast against the surface it will sit on. For selected and active controls, preserve the intended foreground and background pairing. The screenshots illustrate placement and hierarchy.
