![Tunako](logos/tunako-full.svg)

Tunako is the suite of business apps made by the Invoicerr team: chat, mail and calendar, documents, files, notes, tasks, HR, AI. Its identity is called **Récif** ("reef"). It is the sister of **Lagune** ("lagoon"), the identity of Invoicerr: same ink, same neutrals, same fonts, same sign geometry. Only the colour and the way the sign is cut change.

A few French words are proper names of this identity and stay as they are: **Récif** and **Lagune** (the two identities), and the colour tokens `corail` (coral), `lagune` (the lagoon azure), `encre` (ink) and `ecume` (sea foam, "écume" in text). The token names are the same in the code and in this book.

## What is in this repository

- `logos/`: the nine Tunako logo SVGs and their usage notes ([logos/README.md](logos/README.md)), and the sixteen app logo sets in `logos/apps/` (see [App marks](#app-marks)).
- `tokens/`: `tokens.json` (source of truth) and `tokens.css` (generated from it).
- `fonts/`: IBM Plex Sans and Newsreader, self-hosted woff2 files, with their SIL OFL licence texts.
- `previews/`: three standalone HTML pages (`cover.html`, `logo.html`, `button.html`) that open from disk.
- `docs/`: [name-defence.md](docs/name-defence.md) (international defence of the name) and [components.md](docs/components.md) (Logo and Button guidelines).
- `tools/`: `build_tokens_css.py` (regenerates `tokens/tokens.css`), `gen_logos.py` (regenerates the Tunako logos) and `gen_apps.py` (regenerates the app logos).

## Brand architecture

- **Tunako** is the only brand to defend for the whole suite. Each app carries the Tunako sign and a function name: "Tunako Mail", "Tunako Chat", "Tunako Docs", "Tunako Drive", "Tunako Notes", "Tunako Tasks", "Tunako People" (HR), "Tunako AI" (the AI chat). Inside an app's interface, the function alone is enough ("Mail").
- **Invoicerr** remains a separate brand with its own identity (Lagune). Inside Tunako it appears under its own name and its `lagune` colour, never repainted in `corail`.
- Code: one GitHub organisation, `tunako-app`, and one repository per app, named by its function in lowercase English: `tunako-app/mail`, `tunako-app/chat`, `tunako-app/docs`, `tunako-app/drive`, `tunako-app/notes`, `tunako-app/tasks`, `tunako-app/people`, `tunako-app/ai`.

The name itself, its availability and the filing plan are in [docs/name-defence.md](docs/name-defence.md).

## Voice

- Short sentences, action verbs on buttons ("Share", "Send", "Create folder").
- Sentence case everywhere: "Shared files", never "Shared Files" nor spaced capitals.
- No emoji in the interface or in brand texts.
- Talk about what the person does, not about the technology: "The file is shared with the team", not "Sync successful".
- The name is always written "Tunako", capital T, never "TUNAKO" nor "tunako" in running text.

## Colour

- Put text in `foreground` on `background`, `card`, `sunken` and `raised`. Secondary text: `ink-2`, then `muted-foreground` for help text.
- `corail` is rare: the sign, the single primary action of a screen, the active selection. Never two `corail` buttons side by side.
- On `corail`, write in `on-corail`, never in white: white gives only 3.3:1.
- `lagune` is only used to designate Invoicerr.
- `destructive` is close to `corail` (1.5:1 between them): a destructive action always carries its word and its icon, and appears only in a confirmation.
- A status is always a shape and a word, never a colour alone (`success`, `warning`, `info`, `destructive-soft` and their `-foreground`).
- The neutrals are Invoicerr's (hue 230): a Tunako page and an Invoicerr page follow each other without a break.

### Colour tokens

Defined in [tokens/tokens.json](tokens/tokens.json), exposed as CSS custom properties in [tokens/tokens.css](tokens/tokens.css) (`--corail`, `--background`, and so on). Light is the default; dark applies under `[data-theme="dark"]`.

| Token | Light | Dark | Usage |
| --- | --- | --- | --- |
| `corail` | `oklch(0.660 0.160 38)` | `oklch(0.760 0.140 38)` | The Tunako colour: the piece of the mark that slides, the single primary action of a screen, the active selection. Always with `on-corail` on top (5.1:1 in light, 8.6:1 in dark), never white (3.3:1, rejected). As a shape on `background`: 3.1:1 in light, 8.4:1 in dark. |
| `on-corail` | `oklch(0.180 0.028 230)` | `oklch(0.160 0.024 230)` | Text and icons placed on `corail`. |
| `encre` | `#0f1f2a` | `#ebeff2` | The mark and the name in one colour, on `background` and `card`. In dark, it is the foam (`ecume`). Same ink as Invoicerr. |
| `ecume` | `#ebeff2` | `#ebeff2` | The mark on a fixed dark ground (video, photo, slide), whatever the theme. 16.4:1 on the dark ground. |
| `lagune` | `oklch(0.640 0.130 230)` | `oklch(0.760 0.136 230)` | Invoicerr's azure. Only to designate Invoicerr inside Tunako (link to invoicing, Invoicerr app card). Never for a Tunako action. |
| `algue` | `oklch(0.630 0.118 176)` | `oklch(0.760 0.120 176)` | The Create family (Docs, Notes, Drive): logo piece, card accent, icon tile. Never for body text. |
| `sable` | `oklch(0.655 0.144 68)` | `oklch(0.760 0.140 68)` | The Organise family (Tasks, Forms, Home, Expenses): logo piece, card accent, icon tile. Never for body text. |
| `anemone` | `oklch(0.640 0.160 338)` | `oklch(0.760 0.140 338)` | The Run family (People, Vault, ID, Devices, Sign): logo piece, card accent, icon tile. Never for body text. |
| `background` | `oklch(0.975 0.005 230)` | `oklch(0.175 0.014 230)` | Page background. Neutrals shared with Invoicerr (hue 230). |
| `card` | `oklch(0.995 0.003 230)` | `oklch(0.225 0.016 230)` | Panels, cards, dialogs. |
| `sunken` | `oklch(0.955 0.008 230)` | `oklch(0.200 0.014 230)` | Wells and hovered row. |
| `raised` | `oklch(0.999 0.003 230)` | `oklch(0.250 0.017 230)` | Popovers, one step above a card. |
| `foreground` | `oklch(0.200 0.030 230)` | `oklch(0.950 0.006 230)` | Body text on `background`, `card`, `sunken`, `raised` (16.8:1 in light, 16.4:1 in dark). |
| `ink-2` | `oklch(0.360 0.026 230)` | `oklch(0.840 0.012 230)` | Secondary text that must stay very legible, on the same grounds. |
| `muted-foreground` | `oklch(0.470 0.020 230)` | `oklch(0.680 0.020 230)` | Help text, metadata, timestamps, on `background` and `card` (6.3:1 in light, 6.6:1 in dark). |
| `border` | `oklch(0.890 0.010 230)` | `rgba(255, 255, 255, 0.1)` | Rules between rows and around panels. Decorative: never carries information on its own. |
| `input` | `oklch(0.660 0.015 230)` | `rgba(255, 255, 255, 0.42)` | Border of fields and controls, 3:1 against `card`. |
| `link` | `oklch(0.520 0.150 38)` | `oklch(0.780 0.120 40)` | Links in text, on `background` and `card` (5.5:1 in light, 8.2:1 in dark). |
| `focus` | `oklch(0.520 0.150 38)` | `oklch(0.780 0.120 40)` | The only focus ring: 2 px, offset by 2 px. At least 3:1 on every ground, `corail` included in light (the ring sits beside it, never on top). |
| `success` | `oklch(0.920 0.060 145)` | `oklch(0.280 0.060 145)` | Background of a success status, always with a word and a shape. |
| `success-foreground` | `oklch(0.300 0.110 145)` | `oklch(0.850 0.130 145)` | Text on `success`. |
| `warning` | `oklch(0.920 0.070 70)` | `oklch(0.280 0.070 55)` | Background of a warning, always with a word and a shape. |
| `warning-foreground` | `oklch(0.320 0.130 55)` | `oklch(0.850 0.140 80)` | Text on `warning`. |
| `info` | `oklch(0.920 0.045 210)` | `oklch(0.280 0.050 225)` | Background of an information message. |
| `info-foreground` | `oklch(0.300 0.080 225)` | `oklch(0.850 0.090 210)` | Text on `info`. |
| `destructive` | `oklch(0.570 0.220 24)` | `oklch(0.680 0.200 24)` | Button for a destructive action, in a confirmation only. Close to coral (1.5:1 between them): always with its word ("Delete") and its icon, never next to a coral button without them. |
| `destructive-foreground` | `oklch(0.990 0.010 24)` | `oklch(0.160 0.030 24)` | Text on `destructive`. |
| `destructive-soft` | `oklch(0.930 0.060 24)` | `oklch(0.280 0.070 24)` | Background of a form error or a failed status. |
| `destructive-soft-foreground` | `oklch(0.350 0.160 24)` | `oklch(0.850 0.130 24)` | Text on `destructive-soft`. |

## Typography

- **IBM Plex Sans** for the whole interface (`body` 15 px, `small` 14 px, `caption` 13 px). **Newsreader** for page and section titles (`title-1`, `title-2`, `display`) and for amounts (`figure`, in tabular figures). Both are self-hosted (`fonts/`), under the SIL OFL 1.1 licence.
- The logo is not text: use the SVGs from the Logos group. The `wordmark` style is only for when the name must stay live text.
- A monospace font (`--font-mono`) only for what people copy: keys, identifiers.

## Shapes, spacing, shadows

- Radii by role: `radius-control` (6 px) for controls, `radius-popover` (8 px) for popovers and dialogs, `radius-panel` (10 px) for panels, `radius-icon` for app icon tiles.
- Spacing on the 4 px grid: `space-1` to `space-12`.
- Only two shadows: `elev-sheet` for panels, `elev-pop` for popovers and dialogs. Elsewhere, rules in `border`.
- Focus: a 2 px line in `focus`, offset by 2 px, on every focusable element. Never remove an outline without drawing this one.

## The mark

- **Construction.** Invoicerr's rounded plane (side 320, radius 72 in a 512 box) is cut by two perpendicular faults at 19.3 degrees, the angle of Invoicerr's fault. The four pieces are 24 units apart. The top-right piece slides 28 units along the fault (half of Invoicerr's slide): the app you are in, within a suite that stays one single shape.
- **Versions.** `tunako-full.svg` (sign and name, two tones) on a light ground; `tunako-full-dark.svg` on a dark ground; `tunako-full-ink.svg` in a single ink (print, engraving); `tunako-mark.svg` (sign alone) as soon as space is short; `tunako-icon.svg` for app icons and the favicon on a tile. The other four files are listed in [logos/README.md](logos/README.md).
- **Minimum size.** Sign: 16 px. Full logo: 96 px wide.
- **Clear space.** Around the logo, leave at least the height of one piece of the sign (a quarter of its height).
- **Don'ts.** Do not recolour the pieces (only the sliding piece is `corail`), do not change the angle, do not remove the gap between the pieces, do not put the `corail` sign on a `corail` ground, do not retype the name in another font.

## App marks

Each of the sixteen apps has its own mark, cut from the same plane as the Tunako mark: the rounded square, cut only along the two Tunako faults (19.3 degrees off the axes), pieces 24 units apart. The piece that says what the app does takes the app's family colour and slides 28 units along a fault, as the coral piece does in the Tunako mark. Everything else is ink (`#0f1f2a`), or foam (`#ebeff2`) on a dark ground.

| Family | Colour | Apps |
| --- | --- | --- |
| Talk | `corail` `#e26943` | Chat (two messages, the other person's slides aside), Mail (the envelope flap lifts), CRM (the last stage of the pipeline, the deal won, rises), AI (the spark at the centre of a pinwheel) |
| Create | `algue` `#00a086` | Docs (the bookmark ribbon rises), Notes (the sticky note peels off its corner), Drive (the drawer pulls out) |
| Organise | `sable` `#c97d00` | Tasks (the first box, ticked, steps out), Forms (labels and fields; the field being filled slides out), Home (the launcher's first tile lifts), Expenses (the receipt prints down) |
| Run | `anemone` `#c861ad` | People (one person steps forward), Vault (the door inside the frame), ID (the photo on the badge), Devices (a laptop and a phone; the phone checks in), Sign (the signature line under the document) |

Files, in `logos/apps/`, six per app: `<app>-mark.svg` (two tones, light ground), `<app>-mark-dark.svg` (dark ground), `<app>-mark-ink.svg` (one ink), `<app>-icon.svg` (family-colour tile, ink mark), `<app>-full.svg` and `<app>-full-dark.svg` (the mark with "Tunako" in IBM Plex Sans Bold and the app name in Regular). An app is named "Tunako <App>" in full and "<App>" inside its own interface. `tools/gen_apps.py` regenerates all of them; never edit the SVGs by hand.

## Iconography

- Lucide icons, like Invoicerr: 2 px stroke, rounded corners, in `currentColor`. No filled icons, no emoji.
- An icon alone always has an accessible label; a destructive-action icon is always accompanied by its word.

## Components

Logo and Button guidelines: [docs/components.md](docs/components.md). Rendered examples: `previews/`.

## Licence

See [LICENSE.md](LICENSE.md).
