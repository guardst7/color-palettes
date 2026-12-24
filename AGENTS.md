# Adding palettes to the library

Follow this guide when asked to save a new palette in `C:\Repos\color-palettes`. Read the source project for the colors, save the entry in this library, and verify it in the gallery.

## 1. Identify the palette

- For an existing app, read the theme or stylesheet that the running app uses. Trace colors to their actual UI roles. Include the colors for surfaces, text, actions, and meaningful states. Capture specialized colors such as chart series or diagram markers when they matter to reuse.
- Give the palette a reusable name and use a matching lowercase, hyphenated folder name. If the source ships distinct light and dark themes, create one entry per variant. Record the source app name in `tokens.json` so someone can find the palette by searching for the app.
- Document the source and the foreground and background colors that go together. If source colors or screenshot access are unavailable, report what's missing. Use the actual theme values for an existing project and capture the actual UI for its screenshots.

## 2. Save a complete entry

Create this structure directly under `palettes/`, with one folder for each palette variant.

```text
palettes/
  forest-mint-dark/
    tokens.json
    README.md
    swatches.png
    examples/
      overview.png
```

### Token file

Save valid UTF-8 JSON in `tokens.json`. The gallery requires a nonblank string `name` and a nonempty `colors` object. Every color value must be a quoted six-digit hex string with a leading `#`. A single invalid color can cause the gallery to skip the whole entry.

Set `variant` to `light` or `dark` as appropriate and set `colorSpace` to `sRGB`. Set `source` to the app's display name when adapting an existing project. The gallery searches that field along with the palette name, folder name, variant, roles, and hex values. Use consistent camelCase role keys such as `background`, `surface`, `text`, `textMuted`, `border`, `primary`, and `onPrimary` where those roles exist. Add roles as needed, using their actual values.

This abbreviated example shows the format. See the [complete Forest Mint Dark token file](palettes/forest-mint-dark/tokens.json) for a full entry.

```json
{
  "name": "Forest Mint Dark",
  "variant": "dark",
  "colorSpace": "sRGB",
  "source": "Chordroom",
  "colors": {
    "background": "#101A18",
    "surface": "#192521",
    "text": "#F0F2E9",
    "primary": "#B8E8C9",
    "onPrimary": "#15271C"
  }
}
```

### Documentation and images

- In the entry's `README.md`, describe the palette and its source. Include a table with each role, exact hex value, and where to use it. Document foreground and background pairings, link to a companion variant if available, and link to the token file and examples with relative paths.
- Generate `swatches.png` from the same token values. Show a labeled chip and hex value for every role. The gallery renders swatches from the JSON and links to this sheet separately.
- Put screenshots directly in `examples/`. Use descriptive filenames such as `overview.png` or `settings.png`. Include at least one screenshot and add views that show distinct uses of the colors. For existing apps, capture the actual interface with sample data or a clean idle screen. For a new palette, use a representative preview and describe it as such. PNG is preferred. The gallery also discovers JPG, JPEG, WebP, GIF, and AVIF.
- Add a row to the library [README](README.md) so Markdown readers can find the entry. The gallery discovers entries from the folder structure at runtime.

## 3. Verify in the browser

1. Open the shared library using `Open Gallery.cmd`, or select the library folder from `index.html`. Confirm the browser is pointed at the library you updated.
2. Click **Refresh** or **Reselect folder**, then confirm the new card appears under **All palettes**. Use the variant filter and search by palette name and by source app name, when applicable.
3. Open the card. Check that the color roles and hex values match the token file. Open the swatch sheet and each screenshot to confirm they render. Check that the README links resolve.
4. If the card is missing, check the selected folder and the gallery's warning message. Confirm `palettes/<folder>/tokens.json` is at the expected depth, parses as JSON, and contains valid values for every color. Use the browser to confirm the card is visible after making any correction.

Report the palette name, link its README, and state what you verified. A successful catalog response establishes discovery by the server. Browser verification establishes that users can see and open the card.

