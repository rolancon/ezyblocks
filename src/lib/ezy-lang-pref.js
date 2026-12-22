/**
 * @fileoverview
 * EzyBlocks: language preference persistence and ?lang= URL sync.
 */

const STORAGE_KEY = 'ezyblocks-beginner-lang';

const getSavedLang = () => {
    try {
        return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
        return null;
    }
};

const saveLang = locale => {
    try {
        window.localStorage.setItem(STORAGE_KEY, locale);
    } catch (e) { /* storage unavailable */ }
};

const reflectLangInUrl = locale => {
    try {
        const url = new URL(window.location.href);
        url.searchParams.delete('locale');
        url.searchParams.set('lang', locale);
        window.history.replaceState(window.history.state, '', url.pathname + url.search + url.hash);
    } catch (e) { /* ignore */ }
};

/** Called on a manual switch in the language menu. */
const rememberLang = locale => {
    saveLang(locale);
    reflectLangInUrl(locale);
};

export {
    getSavedLang,
    reflectLangInUrl,
    rememberLang,
    saveLang
};
