#!/usr/bin/env python3
"""
Reproducible EzyBlocks Beginner patch script for scratch-gui.
"""
import hashlib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
L10N_LA = Path(__file__).resolve().parent / "l10n" / "la"
ASSETS = Path(__file__).resolve().parent / "assets"
WORDMARK = Path(__file__).resolve().parent / "assets" / "wordmark-wit.svg"
FAVICON = Path(__file__).resolve().parent / "assets" / "fav-h.svg"

MODE_LABELS = {
    "en": "EzyBlocks Beginner",
    "la": "EzyBlocks Tiro",
    "nl": "EzyBlocks Beginner",
    "fr": "EzyBlocks Débutant",
    "de": "EzyBlocks Anfänger",
    "es": "EzyBlocks Principiante",
    "es-419": "EzyBlocks Principiante",
    "it": "EzyBlocks Principiante",
    "ca": "EzyBlocks Principiant",
    "eo": "EzyBlocks Komencanto",
    "fil": "EzyBlocks Baguhan",
    "af": "EzyBlocks Beginner",
    "fy": "EzyBlocks Begjinner",
}

def replace_scratch_brand(text: str) -> str:
    if not isinstance(text, str) or "Scratch" not in text:
        return text
    parts = re.split(r'(\{[^}]+\}|https?://\S+)', text)
    out = []
    for part in parts:
        if part.startswith("{") or part.startswith("http"):
            out.append(part)
        else:
            p = re.sub(r'\bScratch\s+3(?:\.0)?\b', 'EzyCode Blocks', part)
            p = re.sub(r'\bScratch\b', 'EzyCode Blocks', p)
            out.append(p)
    return "".join(out)

# 1. Assets & Cheezy the Cheetah SVGs
shutil.copy2(WORDMARK, ROOT / "src/components/menu-bar/ezycode-wordmark.svg")
shutil.copy2(FAVICON, ROOT / "static/favicon.svg")
(ROOT / "static/img/flags").mkdir(parents=True, exist_ok=True)
shutil.copy2(ASSETS / "flag-la.svg", ROOT / "static/img/flags/la.svg")
shutil.copy2(ASSETS / "flag-la.svg", ROOT / "src/components/menu-bar/flag-la.svg")

c1_bytes = (ASSETS / "cheezy-1.svg").read_bytes()
c2_bytes = (ASSETS / "cheezy-2.svg").read_bytes()
c1_md5 = hashlib.md5(c1_bytes).hexdigest()
c2_md5 = hashlib.md5(c2_bytes).hexdigest()

dp_dir = ROOT / "src/lib/default-project"
(dp_dir / f"{c1_md5}.svg").write_bytes(c1_bytes)
(dp_dir / f"{c2_md5}.svg").write_bytes(c2_bytes)

dp_index = (dp_dir / "index.js").read_text()
dp_index = re.sub(
    r"import costume1 from '!raw-loader!\./[a-f0-9]+\.svg\?';",
    f"import costume1 from '!raw-loader!./{c1_md5}.svg?';",
    dp_index,
)
dp_index = re.sub(
    r"import costume2 from '!raw-loader!\./[a-f0-9]+\.svg\?';",
    f"import costume2 from '!raw-loader!./{c2_md5}.svg?';",
    dp_index,
)
dp_index = re.sub(
    r"id: '[a-f0-9]+',\s*assetType: 'ImageVector',\s*dataFormat: 'SVG',\s*data: encoder\.encode\(costume1\)",
    f"id: '{c1_md5}',\n        assetType: 'ImageVector',\n        dataFormat: 'SVG',\n        data: encoder.encode(costume1)",
    dp_index,
)
dp_index = re.sub(
    r"id: '[a-f0-9]+',\s*assetType: 'ImageVector',\s*dataFormat: 'SVG',\s*data: encoder\.encode\(costume2\)",
    f"id: '{c2_md5}',\n        assetType: 'ImageVector',\n        dataFormat: 'SVG',\n        data: encoder.encode(costume2)",
    dp_index,
)
(dp_dir / "index.js").write_text(dp_index)

dp_data = (dp_dir / "project-data.js").read_text()
dp_data = re.sub(
    r"name: translator\(messages\.sprite, \{index: 1\}\),",
    "name: 'Cheezy',",
    dp_data,
)
dp_data = re.sub(
    r"assetId: '[a-f0-9]+',\s*name: (?:translator\(messages\.costume, \{index: 1\}\)|'Cheezy 1'),\s*bitmapResolution: 1,\s*md5ext: '[a-f0-9]+\.svg',\s*dataFormat: 'svg',\s*rotationCenterX: \d+,\s*rotationCenterY: \d+",
    f"assetId: '{c1_md5}',\n                        name: 'Cheezy 1',\n                        bitmapResolution: 1,\n                        md5ext: '{c1_md5}.svg',\n                        dataFormat: 'svg',\n                        rotationCenterX: 48,\n                        rotationCenterY: 50",
    dp_data,
)
dp_data = re.sub(
    r"assetId: '[a-f0-9]+',\s*name: (?:translator\(messages\.costume, \{index: 2\}\)|'Cheezy 2'),\s*bitmapResolution: 1,\s*md5ext: '[a-f0-9]+\.svg',\s*dataFormat: 'svg',\s*rotationCenterX: \d+,\s*rotationCenterY: \d+",
    f"assetId: '{c2_md5}',\n                        name: 'Cheezy 2',\n                        bitmapResolution: 1,\n                        md5ext: '{c2_md5}.svg',\n                        dataFormat: 'svg',\n                        rotationCenterX: 48,\n                        rotationCenterY: 50",
    dp_data,
)
(dp_dir / "project-data.js").write_text(dp_data)
print(f"[1/6] Assets & Cheezy SVGs wired (md5s: {c1_md5[:8]}, {c2_md5[:8]})")

# 2. Wire 100% Classical Latin + Scratch -> EzyCode Blocks + Mode Labels
la_blocks = json.loads((L10N_LA / "blocks.json").read_text())
la_blocks_patched = {k: replace_scratch_brand(v) for k, v in la_blocks.items()}
(ROOT / "src/lib/ezyblocks-la-blocks.json").write_text(
    json.dumps(la_blocks_patched, ensure_ascii=False, indent=2) + "\n"
)

blocks_js_path = ROOT / "src/lib/blocks.js"
blocks_js = blocks_js_path.read_text()
inject_marker = "ScratchBlocks.ScratchMsgs.locales.la = require('./ezyblocks-la-blocks.json');"
if inject_marker not in blocks_js:
    blocks_js = blocks_js.replace(
        "const ScratchBlocks = useCatBlocks ? require('cat-blocks') : require('scratch-blocks');",
        "const ScratchBlocks = useCatBlocks ? require('cat-blocks') : require('scratch-blocks');\n"
        "    if (ScratchBlocks && ScratchBlocks.ScratchMsgs && ScratchBlocks.ScratchMsgs.locales) {\n"
        "        ScratchBlocks.ScratchMsgs.locales.la = require('./ezyblocks-la-blocks.json');\n"
        "    }",
        1,
    )
    blocks_js_path.write_text(blocks_js)

sup_path = ROOT / "node_modules/scratch-l10n/src/supported-locales.mjs"
sup_txt = sup_path.read_text()
if "la: { name: 'Latina' }" not in sup_txt:
    sup_txt = sup_txt.replace(
        "  lv: { name: 'Latviešu' },",
        "  la: { name: 'Latina' },\n  lv: { name: 'Latviešu' },",
        1,
    )
if "locale: 'la'" not in sup_txt:
    sup_txt = sup_txt.replace(
        "const customLocales = {",
        "const customLocales = {\n  la: {\n    locale: 'la',\n    parentLocale: 'it',\n  },",
        1,
    )
sup_path.write_text(sup_txt)

editor_msgs_path = ROOT / "node_modules/scratch-l10n/locales/editor-msgs.js"
raw_em = editor_msgs_path.read_text()
m = re.search(r"export\s+default\s*(\{.*\})\s*;?\s*$", raw_em, re.S)
assert m, "Could not parse editor-msgs.js"
editor_msgs = json.loads(m.group(1))

la_interface = json.loads((L10N_LA / "interface.json").read_text())
la_extensions = json.loads((L10N_LA / "extensions.json").read_text())
la_paint = json.loads((L10N_LA / "paint-editor.json").read_text())
la_combined = {}
la_combined.update(la_interface)
la_combined.update(la_extensions)
la_combined.update(la_paint)
editor_msgs["la"] = la_combined

for loc, msgs in editor_msgs.items():
    for k, v in list(msgs.items()):
        msgs[k] = replace_scratch_brand(v)
    msgs["ezyblocks.mode.beginner"] = MODE_LABELS.get(loc, "EzyBlocks Beginner")

editor_msgs_path.write_text(
    "// GENERATED FILE (patched for EzyCode Blocks):\nexport default "
    + json.dumps(editor_msgs, ensure_ascii=False, indent=2)
    + ";\n"
)
print(f"[2/6] Latin l10n wired ({len(la_blocks_patched)} blocks, {len(editor_msgs['la'])} editor msgs, {len(editor_msgs)} locales)")

# 3. detect-locale.js (EN default + ?lang= / ?locale= override)
detect_path = ROOT / "src/lib/detect-locale.js"
detect_path.write_text("""/**
 * @fileoverview
 * Utility function to detect locale from the URL parameter, defaulting to English ('en').
 */

import queryString from 'query-string';

const detectLocale = supportedLocales => {
    const locale = 'en';

    const queryParams = queryString.parse(location.search);
    const potentialLocales = [].concat(queryParams.locale, queryParams.lang).filter(l => l);
    if (!potentialLocales.length) {
        return locale;
    }

    const urlLocale = String(potentialLocales[0]).toLowerCase();
    if (supportedLocales.includes(urlLocale)) {
        return urlLocale;
    }

    return locale;
};

export {
    detectLocale
};
""")
print("[3/6] detect-locale.js patched (EN default + ?lang= override)")

# 4. menu-bar.jsx, menu-bar.css, language-menu.jsx
mb_css_path = ROOT / "src/components/menu-bar/menu-bar.css"
mb_css = mb_css_path.read_text()
if ".ezyblocks-brand" not in mb_css:
    mb_css += """

/* EzyCode Blocks Beginner branding */
.ezyblocks-brand {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    cursor: pointer;
    text-decoration: none;
    padding: 0 4px;
}

.ezyblocks-wordmark {
    height: 1.85rem;
    width: auto;
    display: block;
}

.ezyblocks-mode-badge {
    display: inline-flex;
    align-items: center;
    padding: 3px 9px;
    border-radius: 999px;
    background: #FFC93C;
    color: #1F2A44;
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.01em;
    line-height: 1.1;
    white-space: nowrap;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.16);
}

.ezyblocks-flag-icon {
    width: 18px;
    height: 12px;
    margin-right: 6px;
    border-radius: 2px;
    vertical-align: middle;
    box-shadow: 0 0 0 1px rgba(0, 0, 0, 0.18);
}
"""
    mb_css_path.write_text(mb_css)

mb_jsx_path = ROOT / "src/components/menu-bar/menu-bar.jsx"
mb_jsx = mb_jsx_path.read_text()
if "ezycode-wordmark.svg" not in mb_jsx:
    mb_jsx = mb_jsx.replace(
        "import scratchLogo from './scratch-logo.svg';",
        "import scratchLogo from './ezycode-wordmark.svg';",
        1,
    )
old_logo_block = """                        <div className={classNames(styles.menuBarItem)}>
                            <img
                                id="logo_img"
                                alt="Scratch"
                                className={classNames(styles.scratchLogo, {
                                    [styles.clickable]: typeof this.props.onClickLogo !== 'undefined'
                                })}
                                draggable={false}
                                src={this.props.logo}
                                onClick={this.props.onClickLogo}
                            />
                        </div>"""
new_logo_block = """                        <div className={classNames(styles.menuBarItem)}>
                            <div
                                id="logo_img"
                                className={styles.ezyblocksBrand}
                                onClick={this.props.onClickLogo}
                                role="button"
                                tabIndex={0}
                            >
                                <img
                                    alt="EzyCode Blocks"
                                    className={styles.ezyblocksWordmark}
                                    draggable={false}
                                    src={this.props.logo}
                                />
                                <span className={styles.ezyblocksModeBadge} data-testid="ezyblocks-mode-badge">
                                    <FormattedMessage
                                        defaultMessage="EzyBlocks Beginner"
                                        description="Localized EzyBlocks Beginner mode label"
                                        id="ezyblocks.mode.beginner"
                                    />
                                </span>
                            </div>
                        </div>"""
if old_logo_block in mb_jsx:
    mb_jsx = mb_jsx.replace(old_logo_block, new_logo_block, 1)
if "ezyblocks.mode.beginner" in mb_jsx and "modeTitle + ' — EzyCode'" not in mb_jsx:
    mb_jsx = mb_jsx.replace(
        "    render () {",
        """    render () {
        if (typeof document !== 'undefined' && this.props.intl && this.props.intl.formatMessage) {
            const modeTitle = this.props.intl.formatMessage({
                id: 'ezyblocks.mode.beginner',
                defaultMessage: 'EzyBlocks Beginner'
            });
            const fullTitle = modeTitle + ' — EzyCode';
            if (document.title !== fullTitle) {
                document.title = fullTitle;
            }
        }""",
        1,
    )
mb_jsx = re.sub(r'defaultMessage="([^"]*?)Scratch([^"]*?)"', r'defaultMessage="\1EzyCode Blocks\2"', mb_jsx)
mb_jsx_path.write_text(mb_jsx)

lm_path = ROOT / "src/components/menu-bar/language-menu.jsx"
lm_jsx = lm_path.read_text()
if "flag-la.svg" not in lm_jsx:
    lm_jsx = lm_jsx.replace(
        "import check from './check.svg';",
        "import check from './check.svg';\nimport flagLa from './flag-la.svg';",
        1,
    )
    lm_jsx = lm_jsx.replace(
        "                                    {locales[locale].name}",
        """                                    {locale === 'la' && (
                                        <img
                                            alt=""
                                            className={styles.ezyblocksFlagIcon}
                                            src={flagLa}
                                        />
                                    )}
                                    {locales[locale].name}""",
        1,
    )
    lm_path.write_text(lm_jsx)
print("[4/6] MenuBar & LanguageMenu patched")

# 5. index.ejs and render-gui.jsx
ejs_path = ROOT / "src/playground/index.ejs"
ejs = ejs_path.read_text()
ejs = ejs.replace('href="static/favicon.ico"', 'type="image/svg+xml" href="static/favicon.svg"')
ejs_path.write_text(ejs)

rg_path = ROOT / "src/playground/render-gui.jsx"
rg_path.write_text("""import React from 'react';
import ReactDOM from 'react-dom';
import {compose} from 'redux';

import AppStateHOC from '../lib/app-state-hoc.jsx';
import GUI from '../containers/gui.jsx';
import HashParserHOC from '../lib/hash-parser-hoc.jsx';
import log from '../lib/log.js';

const onClickLogo = () => {
    window.location = 'https://ezycode.tech';
};

const showAboutModal = () => {
    const existing = document.getElementById('ezyblocks-about-modal');
    if (existing) existing.remove();
    const overlay = document.createElement('div');
    overlay.id = 'ezyblocks-about-modal';
    overlay.style.cssText = 'position:fixed;inset:0;background:rgba(15,23,42,0.58);display:flex;align-items:center;justify-content:center;z-index:99999;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;';
    overlay.innerHTML = [
        '<div style="background:#fff;color:#1F2A44;max-width:460px;width:90%;border-radius:14px;padding:24px 26px;box-shadow:0 18px 48px rgba(0,0,0,0.28);line-height:1.5;">',
        '<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;">',
        '<strong style="font-size:1.15rem;">EzyCode Blocks — EzyCode</strong>',
        '<button id="ezyblocks-about-close" style="border:none;background:#EEF2F7;color:#1F2A44;border-radius:8px;padding:4px 10px;cursor:pointer;font-weight:700;">✕</button>',
        '</div>',
        '<p style="margin:0 0 10px;font-size:0.93rem;">Independent static block-programming editor hosted by <strong>EzyCode</strong> (<a href="https://ezycode.tech" target="_blank" rel="noopener" style="color:#2563EB;">ezycode.tech</a>), featuring full Classical Latin (<em>Latina</em>) support and Cheezy the Cheetah.</p>',
        '<p style="margin:0 0 14px;font-size:0.84rem;color:#475569;">Based on Scratch GUI (AGPL-3.0). EzyCode Blocks is an independent project by EzyCode and is not affiliated with Scratch or MIT.</p>',
        '<div style="text-align:right;"><button id="ezyblocks-about-ok" style="border:none;background:#FFC93C;color:#1F2A44;border-radius:8px;padding:7px 16px;cursor:pointer;font-weight:800;">OK</button></div>',
        '</div>'
    ].join('');
    overlay.addEventListener('click', e => {
        if (e.target === overlay || e.target.id === 'ezyblocks-about-close' || e.target.id === 'ezyblocks-about-ok') {
            overlay.remove();
        }
    });
    document.body.appendChild(overlay);
};

const onClickAbout = [
    {
        title: 'About EzyCode Blocks & License',
        onClick: showAboutModal
    },
    {
        title: 'ezycode.tech',
        onClick: () => window.open('https://ezycode.tech', '_blank', 'noopener')
    }
];

const handleTelemetryModalCancel = () => {
    log('User canceled telemetry modal');
};

const handleTelemetryModalOptIn = () => {
    log('User opted into telemetry');
};

const handleTelemetryModalOptOut = () => {
    log('User opted out of telemetry');
};

export default appTarget => {
    GUI.setAppElement(appTarget);

    const WrappedGui = compose(
        AppStateHOC,
        HashParserHOC
    )(GUI);

    ReactDOM.render(
        <WrappedGui
            canEditTitle
            backpackVisible={false}
            canSave={false}
            showComingSoon={false}
            onClickAbout={onClickAbout}
            onClickLogo={onClickLogo}
            onTelemetryModalCancel={handleTelemetryModalCancel}
            onTelemetryModalOptIn={handleTelemetryModalOptIn}
            onTelemetryModalOptOut={handleTelemetryModalOptOut}
        />,
        appTarget);
};
""")
print("[5/6] index.ejs & render-gui.jsx patched")

# 6. webpack.config.js lean static build mode (EZYBLOCKS_BUILD=1)
wp_path = ROOT / "webpack.config.js"
wp = wp_path.read_text()
if "EZYBLOCKS_BUILD" not in wp:
    wp = wp.replace("title: 'Scratch 3.0 GUI'", "title: 'EzyBlocks Beginner — EzyCode'")
    marker = "const buildDist ="
    if marker in wp:
        lean_tail = """if (process.env.EZYBLOCKS_BUILD === '1') {
    const ezyConfig = baseConfig.clone()
        .merge({
            entry: {
                gui: './src/playground/index.jsx'
            },
            devtool: false,
            output: {
                path: path.resolve(__dirname, 'ezy-out')
            }
        })
        .addPlugin(new HtmlWebpackPlugin({
            ...commonHtmlWebpackPluginOptions,
            chunks: ['gui'],
            template: 'src/playground/index.ejs',
            title: 'EzyBlocks Beginner — EzyCode'
        }))
        .addPlugin(new CopyWebpackPlugin({
            patterns: [
                {
                    from: 'static',
                    to: 'static'
                },
                {
                    from: 'static/img/flags/la.svg',
                    to: 'img/flags/la.svg'
                },
                {
                    from: 'node_modules/scratch-storage/dist/web/chunks',
                    to: 'chunks',
                    noErrorOnMissing: true
                }
            ]
        }));
    module.exports = ezyConfig.get();
} else {
"""
        wp = wp.replace(marker, lean_tail + "    " + marker, 1) + "\n}\n"
        wp_path.write_text(wp)
print("[6/6] webpack.config.js patched for lean EZYBLOCKS_BUILD=1 output")

# 7. Fix scratch-storage hardcoded publicPath "/" -> "./" so fetch-worker loads under /blocks/
ss_path = ROOT / "node_modules/scratch-storage/dist/web/scratch-storage.js"
if ss_path.exists():
    ss = ss_path.read_text()
    ss_new = ss.replace('__webpack_require__.p = "/";', '__webpack_require__.p = "./";')
    if ss_new != ss:
        ss_path.write_text(ss_new)
        print("[7/7] scratch-storage publicPath patched ('/' -> './') for /blocks/ subpath hosting")

# 8. Language menu: only English, Dutch + Latina, plain labels (no flag icon). Overrides step 4's flag patch.
import subprocess
subprocess.run(["git", "checkout", "--", "src/components/menu-bar/language-menu.jsx"], cwd=ROOT, check=True)
lm_path = ROOT / "src/components/menu-bar/language-menu.jsx"
lm_jsx = lm_path.read_text()
lm_jsx = lm_jsx.replace(
    "Object.keys(locales)\n",
    "Object.keys(locales)\n                            .filter(locale => ['en', 'nl', 'la'].includes(locale))\n",
    1,
)
assert "['en', 'nl', 'la']" in lm_jsx, "language menu filter not applied"
lm_path.write_text(lm_jsx)
print("[8/8] Language menu limited to English, Dutch + Latina (no flag)")

# 9. Latin polish: "Color Mode" label + localized About menu item & modal
em_path = ROOT / "node_modules/scratch-l10n/locales/editor-msgs.js"
em_raw = em_path.read_text()
mm = re.search(r"export\s+default\s*(\{.*\})\s*;?\s*$", em_raw, re.S)
em = json.loads(mm.group(1))
em["la"]["gui.menuBar.colorMode"] = "Modus colorum"
em_path.write_text("// GENERATED FILE (patched for EzyCode Blocks):\nexport default " + json.dumps(em, ensure_ascii=False, indent=2) + ";\n")

mbp = ROOT / "src/components/menu-bar/menu-bar.jsx"
mb = mbp.read_text()
if "window.__ezyLocale" not in mb:
    mb = mb.replace("    render () {", "    render () {\n        if (typeof window !== 'undefined' && this.props.intl) window.__ezyLocale = this.props.intl.locale;", 1)
    mbp.write_text(mb)

rgp = ROOT / "src/playground/render-gui.jsx"
rg = rgp.read_text()
rg = rg.replace("const showAboutModal = () => {", """const isLa = () => typeof window !== 'undefined' && window.__ezyLocale === 'la';
const ABOUT_TXT = {
    en: {
        menu: 'About EzyCode Blocks & License',
        title: 'EzyCode Blocks — EzyCode',
        body: 'Independent static block-programming editor hosted by <strong>EzyCode</strong> (<a href="https://ezycode.tech" target="_blank" rel="noopener" style="color:#2563EB;">ezycode.tech</a>), featuring full Classical Latin (<em>Latina</em>) support and Cheezy the Cheetah.',
        license: 'Based on Scratch GUI (AGPL-3.0). EzyCode Blocks is an independent project by EzyCode and is not affiliated with Scratch or MIT.',
        source: 'Source code (AGPL-3.0): <a href="https://github.com/rolancon/ezyblocks" target="_blank" rel="noopener noreferrer" style="color:#2563EB;font-weight:700;">github.com/rolancon/ezyblocks</a>',
        ok: 'OK'
    },
    la: {
        menu: 'De EzyCode Blocks et licentia',
        title: 'De EzyCode Blocks',
        body: 'Editor programmationis per modulos, ab <strong>EzyCode</strong> (<a href="https://ezycode.tech" target="_blank" rel="noopener" style="color:#2563EB;">ezycode.tech</a>) oblatus, cum lingua Latina plena et Cheezy gepardo.',
        license: 'EzyCode Blocks (EzyBlocks Tiro) in Scratch GUI (AGPL-3.0) fundatur. Est inceptum sui iuris ab EzyCode factum nec cum Scratch Foundation aut MIT coniunctum.',
        source: 'Codex fontis (AGPL-3.0): <a href="https://github.com/rolancon/ezyblocks" target="_blank" rel="noopener noreferrer" style="color:#2563EB;font-weight:700;">github.com/rolancon/ezyblocks</a>',
        ok: 'Bene'
    }
};
const aboutTxt = () => (isLa() ? ABOUT_TXT.la : ABOUT_TXT.en);

const showAboutModal = () => {
    const T = aboutTxt();""", 1)
rg = rg.replace("'<strong style=\"font-size:1.15rem;\">EzyCode Blocks — EzyCode</strong>',", "'<strong style=\"font-size:1.15rem;\">' + T.title + '</strong>',")
rg = re.sub(r"'<p style=\"margin:0 0 10px;font-size:0.93rem;\">Independent.*?</p>',", lambda m: "'<p style=\"margin:0 0 10px;font-size:0.93rem;\">' + T.body + '</p>',", rg, flags=re.S)
rg = rg.replace("color:#475569;\">Based on Scratch GUI (AGPL-3.0). EzyCode Blocks is an independent project by EzyCode and is not affiliated with Scratch or MIT.</p>',", "color:#475569;\">' + T.license + '</p>',")
rg = rg.replace("color:#475569;\">' + T.license + '</p>',\n", "color:#475569;\">' + T.license + '</p>',\n        '<p class=\"ezy-source-link\" style=\"margin:0 0 14px;font-size:0.88rem;color:#0f172a;\">' + T.source + '</p>',\n", 1)
rg = rg.replace("font-weight:800;\">OK</button>", "font-weight:800;\">' + T.ok + '</button>")
rg = rg.replace("        title: 'About EzyCode Blocks & License',", "        get title () { return aboutTxt().menu; },")
assert "T.license" in rg and "T.ok" in rg and "aboutTxt().menu" in rg and "T.body" in rg and "T.source" in rg, "about patch failed"
rgp.write_text(rg)
print("[9/9] Latin polish: Modus colorum + Latin About menu/modal")
