/**
 * @fileoverview
 * Utility function to detect locale: ?lang= / ?locale= URL parameter first,
 * (a valid URL language is also saved as the new preference),
 * then the last manually chosen language (localStorage), defaulting to English ('en').
 */

import queryString from 'query-string';
import {getSavedLang, reflectLangInUrl, saveLang} from './ezy-lang-pref';

// EzyBlocks Beginner offers exactly three languages: English, Latin and Dutch.
const EZY_LOCALES = ['en', 'la', 'nl'];

const detectLocale = supportedLocales => {
    supportedLocales = supportedLocales.filter(l => EZY_LOCALES.includes(l));
    const locale = 'en';

    const queryParams = queryString.parse(location.search);
    const potentialLocales = [].concat(queryParams.locale, queryParams.lang).filter(l => l);
    if (potentialLocales.length) {
        const urlLocale = String(potentialLocales[0]).toLowerCase();
        if (supportedLocales.includes(urlLocale)) {
            saveLang(urlLocale);
            return urlLocale;
        }
        return locale;
    }

    const saved = getSavedLang();
    if (saved && supportedLocales.includes(saved)) {
        reflectLangInUrl(saved);
        return saved;
    }

    return locale;
};

export {
    detectLocale
};
