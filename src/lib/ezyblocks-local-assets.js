/* eslint-disable import/no-unresolved */
import cheezy1 from '!raw-loader!./default-project/7badaa0fc450c563eaff7f17f736dbdf.svg?';
import cheezy2 from '!raw-loader!./default-project/8e0cef1b108107e345d15018711ae67f.svg?';
import flying1 from '!raw-loader!./default-project/4b1bd27ec83b0d153b5334df2386a6bd.svg?';
import flying2 from '!raw-loader!./default-project/33943b60f3eb0a0cd1d4cf47b98c8f04.svg?';
/* eslint-enable import/no-unresolved */

const toSvgDataUrl = svg => `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}`;

export default {
    '7badaa0fc450c563eaff7f17f736dbdf.svg': toSvgDataUrl(cheezy1),
    '8e0cef1b108107e345d15018711ae67f.svg': toSvgDataUrl(cheezy2),
    '4b1bd27ec83b0d153b5334df2386a6bd.svg': toSvgDataUrl(flying1),
    '33943b60f3eb0a0cd1d4cf47b98c8f04.svg': toSvgDataUrl(flying2)
};
