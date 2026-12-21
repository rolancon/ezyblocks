/**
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
