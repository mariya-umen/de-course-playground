#!/usr/bin/env python3
"""Builds the design system pages that GitHub shows, from the tokens and the prototype.

    python3 scripts/build-design-docs.py

Output:
  docs/design-system.md        tables of colours, components, typography, text styles and the Figma components
  docs/design-system/*.png     colour and type sheets (GitHub cannot show colour chips in Markdown)
  docs/screens/*.jpg           every screen state of screens/app.html

Run `npm run tokens` first if design/figma-variables.json changed. Needs Google Chrome and Pillow.
"""
import json, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DOCS = os.path.join(ROOT, 'docs')
APP = os.path.join(ROOT, 'screens', 'app.html')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# file name, caption, route, script that brings the screen into the wanted state
SCREENS = [
    ('01-welcome', 'Welcome', '', ''),
    ('02-authorization', 'Create an account', '#auth', ''),
    ('03-setup', 'Permissions & child', '#setup', ''),
    ('04-home-empty', 'Home, empty', '#home', ''),
    ('05-home-tasks', 'Home, tasks', '#home-tasks', ''),
    ('06-quick-edit', 'Home, quick edit', '#home-tasks', "document.querySelector('#home-list .htask-row').click()"),
    ('07-listening', 'Listening', '#create',
     "stopListening(); document.getElementById('transcript').textContent = 'Teo has football every Monday\\nat 17:00'"),
    ('08-understands', 'AI understands', '#understand', ''),
    ('09-one-question', 'One question', '#understand-ask', ''),
    ('10-review', 'Review', '#review', ''),
    ('11-review-time', 'Start time', '#review', "document.querySelector('#review [data-field=when]').click()"),
    ('12-done', 'Done', '#done', ''),
    ('13-calendar', 'Calendar', '#calendar', ''),
    ('14-push', 'Push', '#push', ''),
    ('15-push-actions', 'Push, actions', '#push', 'toggleActions()'),
    ('16-log-in', 'Log in', '#login', ''),
    ('17-settings', 'Settings', '#settings', ''),
    ('18-settings-delete', 'Settings, delete data', '#settings', "document.getElementById('delete-data').click()"),
]


def chrome(url, out, width, height, scale=1):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([CHROME, '--headless=new', '--user-data-dir=' + profile, '--no-first-run', '--hide-scrollbars',
                        '--force-prefers-reduced-motion', f'--force-device-scale-factor={scale}',
                        f'--window-size={width},{height}', '--virtual-time-budget=8000', '--screenshot=' + out, url],
                       capture_output=True, timeout=120, check=True)


def screens():
    out = os.path.join(DOCS, 'screens')
    os.makedirs(out, exist_ok=True)
    app = open(APP, encoding='utf-8').read()
    app = app.replace('<head>', '<head>\n<base href="file://%s/">' % os.path.dirname(APP), 1)
    app = app.replace('const SILENCE_MS = 2500;', 'const SILENCE_MS = 999999;')

    def shoot(screen):
        name, _, route, action = screen
        page = app.replace('</body>', '<script>location.hash = "%s"; route(); setTimeout(() => { %s }, 600);</script></body>' % (route, action))
        with tempfile.TemporaryDirectory() as tmp:
            html, png = os.path.join(tmp, 'page.html'), os.path.join(tmp, 'shot.png')
            open(html, 'w', encoding='utf-8').write(page)
            chrome('file://' + html, png, 600, 956)
            Image.open(png).convert('RGB').crop((80, 0, 520, 956)).save(os.path.join(out, name + '.jpg'), quality=84, optimize=True)

    with ThreadPoolExecutor(4) as pool:  # each screenshot is a separate Chrome with its own profile
        list(pool.map(shoot, SCREENS))
    return len(SCREENS)


def sheet(name, width, body):
    """renders an HTML sheet that uses the real tokens.css"""
    css = 'file://' + os.path.join(ROOT, 'src', 'styles', 'tokens.css')
    page = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{css}">
<style>
  * {{ box-sizing: border-box; margin: 0; }}
  body {{ width: {width}px; overflow: hidden; padding: 32px; font: var(--font-weight-medium) var(--font-size-13)/1.4 var(--font-family-sans); color: var(--text-primary); background: var(--bg-canvas); }}
  h2 {{ font: var(--font-weight-bold) var(--font-size-13)/1 var(--font-family-sans); text-transform: uppercase; letter-spacing: 1px; margin: 0 0 12px; }}
  .row {{ display: flex; gap: 8px; margin-bottom: 20px; }}
  .sw {{ width: 78px; }}
  .sw i {{ display: block; height: 56px; border-radius: var(--radius-10); border: 1px solid var(--border-default); }}
  .sw b {{ display: block; margin-top: 4px; font-weight: var(--font-weight-semibold); }}
  .sw span {{ color: var(--text-secondary); }}
  .roles .sw {{ width: 108px; }}
  .type {{ display: flex; align-items: baseline; gap: 24px; padding: 10px 0; border-bottom: 1px solid var(--border-subtle); }}
  .type small {{ width: 210px; flex: none; font-size: var(--font-size-13); }}
</style><body>{body}</body>'''
    with tempfile.TemporaryDirectory() as tmp:
        html = os.path.join(tmp, 'sheet.html')
        open(html, 'w', encoding='utf-8').write(page)
        out = os.path.join(DOCS, 'design-system', name)
        chrome('file://' + html, out, width, 2000, 2)
        # trim the empty space under the content, keeping the same margin as at the top
        im = Image.open(out).convert('RGB')
        box = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).getbbox()
        im.crop((0, 0, im.width, min(im.height, box[3] + 64))).save(out, optimize=True)


def swatch(var, label, value):
    return f'<div class="sw"><i style="background: var(--{var})"></i><b>{label}</b><span>{value}</span></div>'


def refs(node, prefix, out):
    """token path -> the value as written in the variables file (alias or literal)"""
    if isinstance(node, dict) and '$value' in node:
        out[prefix] = (node['$type'], node['$value'])
    if isinstance(node, dict):
        for key, child in node.items():
            if not key.startswith('$') and isinstance(child, dict):
                refs(child, f'{prefix}.{key}' if prefix else key, out)
    return out


def main():
    source = json.load(open(os.path.join(ROOT, 'design', 'figma-variables.json'), encoding='utf-8'))[0]
    tokens = json.load(open(os.path.join(ROOT, 'tokens.json'), encoding='utf-8'))
    primitives = tokens['primitives']
    theme = refs(tokens['theme']['light'], '', {})
    dark = refs(tokens['theme']['dark'], '', {})
    components = refs(tokens['component']['light'], '', {})
    written = refs(source['VooDoo · Components']['Default']['component'], '', {})
    typography = tokens['typography']
    os.makedirs(os.path.join(DOCS, 'design-system'), exist_ok=True)

    palettes = ['lavender', 'plum', 'sky', 'meadow', 'blush', 'sunny', 'berry']
    body = ''.join(
        f'<h2>{name}</h2><div class="row">' + ''.join(swatch(f'{name}-{step}', step, t['$value']) for step, t in primitives[name].items()) + '</div>'
        for name in palettes)
    sheet('palette.png', 1000, body)

    groups = ['bg', 'surface', 'border', 'text', 'action', 'chat', 'accent', 'status', 'category']
    body = '<div class="roles">'
    for group in groups:
        keys = [k for k in theme if k.split('.')[0] == group]
        body += f'<h2>{group}</h2>'
        for start in range(0, len(keys), 6):
            body += '<div class="row">' + ''.join(swatch(k.replace('.', '-'), '.'.join(k.split('.')[1:]), theme[k][1]) for k in keys[start:start + 6]) + '</div>'
    body += '</div>'
    sheet('roles.png', 760, body)

    samples = {'display': 'You take care', 'title': 'Coming up', 'section': 'Who’s in the family', 'card-title': 'March 2027',
               'wordmark': 'nahadayka', 'tagline': 'Mom’s AI assistant for everyday routines', 'body': 'Tap the mic and tell me what to remember.',
               'body-loose': 'A few details about your child.', 'button': 'Get started', 'item-title': 'Pediatric checkup', 'value': 'Monday, 17:00',
               'label': 'Tap when you’re done', 'meta': 'Teo · every Monday', 'label-strong': 'AI created', 'weekday': 'M T W T F S S'}
    styles = tokens['textStyles']

    def part(ref):
        return ref.strip('{}').split('.')[-1]

    body = '<div>'
    for name, style in styles.items():
        v = style['$value']
        family, weight, size = part(v['fontFamily']), part(v['fontWeight']), part(v['fontSize'])
        spacing = f'letter-spacing: var(--letter-spacing-{"wordmark" if name == "wordmark" else "display"});' if family == 'display' else ''
        case = 'text-transform: uppercase;' if v.get('textCase') else ''
        if name == 'tagline':
            case += 'color: var(--text-secondary);'
        body += (f'<div class="type"><small><b>{name}</b><br>{typography["font-family"][family]["$value"]} {weight} · {size} / {part(v["lineHeight"])}</small>'
                 f'<span style="font-family: var(--font-family-{family}); font-weight: var(--font-weight-{weight}); font-size: var(--font-size-{size}); line-height: var(--line-height-{part(v["lineHeight"])}); {spacing}{case}">{samples[name]}</span></div>')
    sheet('typography.png', 880, body + '</div>')

    count = screens()

    # ---------------------------------------------------------------- the Markdown page
    md = ['# Nahadayka design system', '',
          '> Generated by `python3 scripts/build-design-docs.py` from [`design/figma-variables.json`](../design/figma-variables.json). Do not edit by hand.', '',
          'One source of truth, in this order: **Figma variables** → [`figma-variables.json`](../design/figma-variables.json) → `npm run tokens` → '
          '[`tokens.json`](../tokens.json) and [`tokens.css`](../src/styles/tokens.css) → [the prototype](../screens/app.html).', '',
          'Figma was synced with `figma-variables.json` on 2026-12-29: the variables and the Nahadayka text styles match it. The old concept frames keep their colours but are no longer linked to variables.', '',
          '## Rules', '',
          '- White screens (`--bg-canvas`); grey surfaces (`--surface-muted`) for Kvitunya’s messages, chips and icon buttons. Reference: Instagram.',
          '- Lavender 600 is the one accent: buttons, the mic, selected chips and your messages, always with a white label. Pressed is lavender 700.',
          '- Muted text (`--text-muted`) goes on white only; on grey and tinted surfaces use `--text-secondary`.',
          '- Category colours are marks (line, ring, dot) and always come with the category name in text.',
          '- `legacy-*` tokens keep the old prototype readable until its screens are rebuilt on white. Don’t use them in new screens.',
          '- Headings use Unbounded, everything else Inter.',
          '- Font sizes follow the golden ratio from 16 px: 13 small text (half a step down), 16 text, 26 screen titles, 42 extra-large text. No other sizes.',
          '- Every distance on a screen is 10, 20, 30, 40 or 70 px: 10 between chips and inside messages, 20 for screen sides, blocks and cards, 30 above a new section, 40 at the bottom, 70 at the top under the status bar. A name and its caption are one block with no gap.',
          '- Corners are 5 for tiny shapes (checkbox, stop icon, message tail), 10 for small chips, 20 for buttons, cards, messages, large chips, sheets and the tab bar mic, full for avatars, icon buttons, mood faces and the stop button.',
          '- Line heights are whole pixels, one per font size: 13/18, 16/22, 26/30, 42/50.',
          '- Design values are whole numbers. Screens are mobile only, 440 × 956.',
          '- The mascot has no outline. Her poses, mood faces, avatar and app icon, and where each one goes, are in [`assets/mascot/kvitunya/README.md`](../assets/mascot/kvitunya/README.md).', '',
          '## Colour', '', '![Colour palettes](design-system/palette.png)', '',
          '![Semantic roles, light theme](design-system/roles.png)', '',
          '## Typography', '', '![Text styles](design-system/typography.png)', '',
          '| Text style | Family | Weight | Size | Line height | Letter spacing | Used for |', '|---|---|---|---|---|---|---|']
    for name, style in styles.items():
        v = style['$value']
        family = part(v['fontFamily'])
        md.append(f'| `{name}` | {typography["font-family"][family]["$value"]} | {part(v["fontWeight"])} | {part(v["fontSize"])} | {part(v["lineHeight"])} | '
                  f'{v.get("letterSpacing", "0")} | {style.get("$description", "")} |')
    radius = ', '.join(f'`{k}` {t["$value"]}' for k, t in primitives['radius'].items())
    space = ', '.join(t['$value'] for t in primitives['space'].values())
    md += ['', '## Shape and spacing', '', f'- Radius: {radius}', f'- Space scale: {space}', '',
           '## Semantic colours', '', '| Token | CSS variable | Light | Dark |', '|---|---|---|---|']
    for key, (_, value) in theme.items():
        md.append(f'| `{key}` | `--{key.replace(".", "-")}` | `{value}` | `{dark[key][1]}` |')
    md += ['', '## Component tokens', '', '| Token | CSS variable | Points to | Value |', '|---|---|---|---|']
    for key, (_, value) in components.items():
        alias = written[key][1]
        shown = f'`{alias.strip("{}")}`' if str(alias).startswith('{') else '—'
        md.append(f'| `{key}` | `--{key.replace(".", "-")}` | {shown} | `{value}` |')
    figma = json.load(open(os.path.join(ROOT, 'design', 'figma-components.json'), encoding='utf-8'))
    md += ['', '## Figma components', '',
           'These components belong to the old blue concept; the white concept has not been built as Figma components yet. '
           f'The Figma file has {len(figma["components"])} components on the page «{figma["page"]}», built from the concept frames. '
           f'The list is a snapshot read from Figma on {figma["readFromFigma"]} ([`figma-components.json`](../design/figma-components.json)). '
           'The concept frames themselves are made of separate layers, not instances of these components.', '',
           '| Component | Size | Variables | Text styles |', '|---|---|---|---|']
    for item in figma['components']:
        used = ', '.join(f'`{v}`' for v in item['variables']) or '—'
        kinds = ', '.join(f'`{t}`' for t in item['textStyles']) or '—'
        md.append(f'| {item["name"]} | {item["width"]} × {item["height"]} | {used} | {kinds} |')
    md += ['', '## Screens of the old prototype', '', 'Every state of [the prototype](../screens/app.html), still on the old blue concept and the `legacy-*` tokens.', '', '<table>']
    for start in range(0, len(SCREENS), 4):
        row = SCREENS[start:start + 4]
        md.append('<tr>' + ''.join(f'<td align="center"><img src="screens/{n}.jpg" width="200" alt="{c}"><br>{c}</td>' for n, c, _, _ in row) + '</tr>')
    md += ['</table>', '']
    open(os.path.join(DOCS, 'design-system.md'), 'w', encoding='utf-8').write('\n'.join(md))
    print(f'ok docs/design-system.md, 3 sheets, {count} screens')


if __name__ == '__main__':
    main()
