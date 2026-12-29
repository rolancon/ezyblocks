import React from 'react';
import ReactDOM from 'react-dom';
import {compose} from 'redux';

import AppStateHOC from '../lib/app-state-hoc.jsx';
import GUI from '../containers/gui.jsx';
import HashParserHOC from '../lib/hash-parser-hoc.jsx';
import log from '../lib/log.js';

const onClickLogo = () => {
    window.location = 'https://ezycode.tech';
};

const isLa = () => typeof window !== 'undefined' && window.__ezyLocale === 'la';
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
    },
    nl: {
        menu: 'Over EzyCode Blocks en licentie',
        title: 'EzyCode Blocks — EzyCode',
        body: 'Onafhankelijke editor voor programmeren met blokken, aangeboden door <strong>EzyCode</strong> (<a href="https://ezycode.tech" target="_blank" rel="noopener" style="color:#2563EB;">ezycode.tech</a>), met volledige ondersteuning voor Latijn (<em>Latina</em>) en Cheezy de cheeta.',
        license: 'Gebaseerd op Scratch GUI (AGPL-3.0). EzyCode Blocks is een onafhankelijk project van EzyCode en is niet verbonden aan Scratch of MIT.',
        source: 'Broncode (AGPL-3.0): <a href="https://github.com/rolancon/ezyblocks" target="_blank" rel="noopener noreferrer" style="color:#2563EB;font-weight:700;">github.com/rolancon/ezyblocks</a>',
        ok: 'OK'
    }
};
const aboutTxt = () => ABOUT_TXT[typeof window !== 'undefined' ? window.__ezyLocale : 'en'] || ABOUT_TXT.en;

const showAboutModal = () => {
    const T = aboutTxt();
    const existing = document.getElementById('ezyblocks-about-modal');
    if (existing) existing.remove();
    const overlay = document.createElement('div');
    overlay.id = 'ezyblocks-about-modal';
    overlay.style.cssText = 'position:fixed;inset:0;background:rgba(15,23,42,0.58);display:flex;align-items:center;justify-content:center;z-index:99999;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;';
    overlay.innerHTML = [
        '<div style="background:#fff;color:#1F2A44;max-width:460px;width:90%;border-radius:14px;padding:24px 26px;box-shadow:0 18px 48px rgba(0,0,0,0.28);line-height:1.5;">',
        '<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;">',
        '<strong style="font-size:1.15rem;">' + T.title + '</strong>',
        '<button id="ezyblocks-about-close" style="border:none;background:#EEF2F7;color:#1F2A44;border-radius:8px;padding:4px 10px;cursor:pointer;font-weight:700;">✕</button>',
        '</div>',
        '<p style="margin:0 0 10px;font-size:0.93rem;">' + T.body + '</p>',
        '<p style="margin:0 0 14px;font-size:0.84rem;color:#475569;">' + T.license + '</p>',
        '<p class="ezy-source-link" style="margin:0 0 14px;font-size:0.88rem;color:#0f172a;">' + T.source + '</p>',
        '<div style="text-align:right;"><button id="ezyblocks-about-ok" style="border:none;background:#FFC93C;color:#1F2A44;border-radius:8px;padding:7px 16px;cursor:pointer;font-weight:800;">' + T.ok + '</button></div>',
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
        get title () { return aboutTxt().menu; },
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
