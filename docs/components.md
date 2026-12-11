# Components

Rendered examples are in `previews/` (`logo.html`, `button.html`).

## Logo

Tunako's logo in its two common uses: full on a light ground and on a dark ground, plus the sign alone and the icon tile.

- The consumer supplies only the placement: put the SVG file in an `<img>` with `alt="Tunako"`, without recolouring it.
- Light ground (`background`, `card`): `tunako-full.svg`. Dark ground: `tunako-full-dark.svg`. Single ink: `tunako-full-ink.svg`.
- Sign alone as soon as the full logo would be under 96 px wide; never under 16 px.
- `tunako-icon.svg` tile for app icons, the favicon and the GitHub organisation avatar.
- Don't: recolour a piece, stretch, add a shadow, put the two-tone sign on `corail`.

## Button

Tunako's buttons: one primary action in `corail`, the others neutral, and the destructive action reserved for confirmations.

- The consumer supplies the label (a verb, in sentence case) and, if needed, a Lucide icon on the left.
- Primary: `corail` background, `on-corail` text, `radius-control`, 38 px high (32 px when small). Only one per screen.
- Secondary: `card` background, `input` border, `foreground` text.
- Destructive: `destructive` background, `destructive-foreground` text, always with its icon and its word, only in a confirmation.
- Focus: 2 px line in `focus`, offset by 2 px.
- Don't: white text on `corail` (3.3:1), two `corail` buttons side by side, a `corail` button and a `destructive` one without their words.
