Run `npm run tokens` to regenerate `tokens.json` and `src/styles/tokens.css` (Light/Dark themes) from `design/figma-variables.json` — the Figma variables export, which includes the `VooDoo · Typography` collection (Inter for text, Unbounded for display, weights 400–900, sizes 13, 16, 26 and 42, line heights 18, 22 and 30; the VooDoo text styles are bound to these variables). To check that a fresh Figma export still matches the repo, run `npm run typography:check -- <export.json>`.

Design system pages shown on GitHub (`docs/design-system.md`, `docs/design-system/`, `docs/screens/`) are generated: after changing tokens or screens run `npm run tokens`, then `python3 scripts/build-design-docs.py` (and `python3 scripts/functional-map/build_map.py` for the map). The prototype takes colours and component sizes from component tokens, not hand-written values. Figma variables and `design/figma-variables.json` are kept identical. Exception, since 2026-12-18: the final palette (lavender, plum, sky, meadow, blush, sunny, berry) is in the repo first and the Figma variables still have the old palette, font sizes, line heights and spacing; sync Figma before the next export. Don’t run `figma-plugin/typography-sync` until then: it writes the old orange palette and sizes. The Figma components live on the page «↳ Нагадайка»; `design/figma-components.json` lists them and has to be updated when they change.

Product spec for "Нагадайка" (the app this design system/course case is being built for): see [docs/product-spec.md](docs/product-spec.md) — read it before product, UX, or AI-logic work.

Typography is part of the design system: pages use the `--font-family-*`, `--font-weight-*` and `--font-size-*` tokens (Inter and Unbounded are loaded by `tokens.css`) and never hard-code fonts. Font sizes follow the golden ratio (since 2026-12-21): 16 is the base for text, 16 × 1.618 = 26 for screen titles, 26 × 1.618 = 42 for extra-large text, and half a step down, 16 ÷ √1.618 = 13, for small text. Use no other sizes. Each size has one line height in whole pixels: 13/18, 16/22, 26/30. Screen titles and the welcome headline are Unbounded Medium (titles since 2026-12-21), section headings Unbounded Regular, card titles Unbounded Bold, the wordmark is Unbounded Bold uppercase, everything else is Inter.

Visual concept (since 2026-12-18, design concept artifact "Nahadayka design concept"): white screens (`--bg-canvas`), Instagram as the main reference: flat lists with thin dividers (`--border-subtle`), chat bubbles (your messages `--chat-user-bg` lavender 600, Kvitunya’s `--chat-assistant-bg` plum 100), story-like rings coloured by category (`--category-*-line`). The purple felt flower is the mascot. The old blue prototype (`screens/app.html`) keeps its dark-ground layout through the `--legacy-*` tokens until its screens are rebuilt; don’t use `legacy-*` in new screens.

Spacing (since 2026-12-21): every gap, padding and margin on a screen is `--space-10`, `-20`, `-30`, `-40` or `-70` (sides 20, bottom 40, top 70); a name and its caption are one block with no gap. The old prototype keeps its own coordinates until its screens are rebuilt.

Corners (since 2026-12-21): `--radius-5` tiny shapes (checkbox, stop icon, message tail), `--radius-10` small chips, `--radius-20` buttons, cards, messages, large chips, sheets and the tab bar mic, `--radius-full` avatars, icon buttons, mood faces and the stop button. The old prototype keeps its own corners.

Mascot (since 2026-12-22): Kvitunya, the purple felt flower. Her poses and where each one goes are in `assets/mascot/kvitunya/README.md`. Pick the pose by the moment: waving to greet, listening when the app listens, thinking while the AI works, surprised for oops moments, happy for success, sleeping in the evening, calm everywhere else. "How was your day" uses the five `kvitunya-mood-*` faces.

Design values (sizes, stroke widths, spacing, coordinates, radii) are whole numbers only — no decimals or fractions. Round, don't use `0.5`-style values or em fractions.

Language: since 2026-12-17 English is the main language of the project, for all UI copy, wireframes, docs and communication with Maria. The tone rules below still apply in English (second person "you", neutral CTAs such as "Get started"). The approved screen flow is docs/screen-map.md.

Tone of voice in the app (all UI copy, push notifications, errors): friendly and always informal — address the user as «ти» (never «Ви»), short and warm, first person for Нагадайка. Friendly, not familiar: no slang, and button labels stay neutral and clear («Почати», not «Погнали»). Don't overload copy with extra meanings or jokes — if a phrase can be cut without losing meaning, cut it. No jokes about health or in errors/critical messages. When asked to "slightly rewrite" a text, keep its message exact. Approved phrases are not changed without a request. The mascot is called Квітуня; the product is Нагадайка. Details: docs/product-spec.md, section 3.1.

Mascot imagery: no outline or stroke around Kvitunya. Every pose except the meadow is a PNG cut-out with no background, so it goes on any surface. The old flower in `assets/mascot/nagadayka-*` belongs only to the old prototype (`screens/app.html`, `logo.html`); don't use it in new screens.

Screens are built for mobile only; no desktop layouts. The Figma frames are 440 × 956 (file "DE", page "Нагадайка концепт"): HTML screens use those design pixels and scale to the phone width, and Figma is the source of truth for layout and copy.

Workflow for screens: build one screen at a time; a screen is done only when Maria writes that it is ок. Use the style of the Figma concept ("Нагадайка концепт"), propose improvements separately instead of silently changing the concept.

Lavender elements (primary buttons, the mic button, selected chips and options, your messages) always use the white label (`--text-on-accent`), never a dark one.

Git workflow: all changes go through pull requests (a feature branch per change set, never commits straight to main). After Maria approves the work, open the PR and merge it automatically (merge commit, delete the branch), then update local main.
