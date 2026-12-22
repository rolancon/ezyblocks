import projectData from './project-data';

/* eslint-disable import/no-unresolved */
import popWav from '!arraybuffer-loader!./83a9787d4cb6f3b7632b4ddfebf74367.wav?';
import meowWav from '!arraybuffer-loader!./83c36d806dc92327b9e7049a565c6bff.wav?';
import backdrop from '!raw-loader!./cd21514d0531fdffb22204e0ec5ed84a.svg?';
import costume1 from '!raw-loader!./187860a4f6762a3ec50da427272c08cf.svg?';
import costume2 from '!raw-loader!./05e147acd936bfc1d69eba1fcb1e5d50.svg?';
import flying1 from '!raw-loader!./066d92385e29c5e0c9bb1a5495bb7267.svg?';
import flying2 from '!raw-loader!./143c62916ac25b7180e9aeb653eea7be.svg?';
import topdown from '!raw-loader!./3932f01aef900ae12f0d6b76de3e1821.svg?';
/* eslint-enable import/no-unresolved */

const defaultProject = translator => {
    let _TextEncoder;
    if (typeof TextEncoder === 'undefined') {
        _TextEncoder = require('fastestsmallesttextencoderdecoder').TextEncoder;
    } else {
        _TextEncoder = TextEncoder;
    }
    const encoder = new _TextEncoder();

    const projectJson = projectData(translator);
    return [{
        id: 0,
        assetType: 'Project',
        dataFormat: 'JSON',
        data: JSON.stringify(projectJson)
    }, {
        id: '83a9787d4cb6f3b7632b4ddfebf74367',
        assetType: 'Sound',
        dataFormat: 'WAV',
        data: new Uint8Array(popWav)
    }, {
        id: '83c36d806dc92327b9e7049a565c6bff',
        assetType: 'Sound',
        dataFormat: 'WAV',
        data: new Uint8Array(meowWav)
    }, {
        id: 'cd21514d0531fdffb22204e0ec5ed84a',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(backdrop)
    }, {
        id: '187860a4f6762a3ec50da427272c08cf',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(costume1)
    }, {
        id: '05e147acd936bfc1d69eba1fcb1e5d50',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(costume2)
    }, {
        id: '066d92385e29c5e0c9bb1a5495bb7267',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(flying1)
    }, {
        id: '143c62916ac25b7180e9aeb653eea7be',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(flying2)
    }, {
        id: '3932f01aef900ae12f0d6b76de3e1821',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(topdown)
    }];
};

export default defaultProject;
