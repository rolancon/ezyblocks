/* eslint-disable import/no-unresolved */
import cheezy1 from '!raw-loader!./default-project/187860a4f6762a3ec50da427272c08cf.svg?';
import cheezy2 from '!raw-loader!./default-project/05e147acd936bfc1d69eba1fcb1e5d50.svg?';
import flying1 from '!raw-loader!./default-project/066d92385e29c5e0c9bb1a5495bb7267.svg?';
import flying2 from '!raw-loader!./default-project/143c62916ac25b7180e9aeb653eea7be.svg?';
import topdown from '!raw-loader!./default-project/3932f01aef900ae12f0d6b76de3e1821.svg?';
/* eslint-enable import/no-unresolved */

const toSvgDataUrl = svg => `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}`;

export default {
    '187860a4f6762a3ec50da427272c08cf.svg': toSvgDataUrl(cheezy1),
    '05e147acd936bfc1d69eba1fcb1e5d50.svg': toSvgDataUrl(cheezy2),
    '066d92385e29c5e0c9bb1a5495bb7267.svg': toSvgDataUrl(flying1),
    '143c62916ac25b7180e9aeb653eea7be.svg': toSvgDataUrl(flying2),
    '3932f01aef900ae12f0d6b76de3e1821.svg': toSvgDataUrl(topdown)
};
