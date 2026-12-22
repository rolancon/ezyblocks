/**
 * @fileoverview
 * Utility function to detect locale: ?lang= / ?locale= URL parameter first,
 * (a valid URL language is also saved as the new preference),
 * then the last manually chosen language (localStorage), defaulting to English ('en').
 */

import queryString from 'query-string';
import {getSavedLang, reflectLangInUrl, saveLang} from './ezy-lang-pref';

const detectLocale = supportedLocales => {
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
