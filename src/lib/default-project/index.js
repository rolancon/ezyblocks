import projectData from './project-data';

/* eslint-disable import/no-unresolved */
import popWav from '!arraybuffer-loader!./83a9787d4cb6f3b7632b4ddfebf74367.wav?';
import meowWav from '!arraybuffer-loader!./83c36d806dc92327b9e7049a565c6bff.wav?';
import backdrop from '!raw-loader!./cd21514d0531fdffb22204e0ec5ed84a.svg?';
import costume1 from '!raw-loader!./7badaa0fc450c563eaff7f17f736dbdf.svg?';
import costume2 from '!raw-loader!./8e0cef1b108107e345d15018711ae67f.svg?';
import flying1 from '!raw-loader!./4b1bd27ec83b0d153b5334df2386a6bd.svg?';
import flying2 from '!raw-loader!./33943b60f3eb0a0cd1d4cf47b98c8f04.svg?';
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
        id: '7badaa0fc450c563eaff7f17f736dbdf',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(costume1)
    }, {
        id: '8e0cef1b108107e345d15018711ae67f',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(costume2)
    }, {
        id: '4b1bd27ec83b0d153b5334df2386a6bd',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(flying1)
    }, {
        id: '33943b60f3eb0a0cd1d4cf47b98c8f04',
        assetType: 'ImageVector',
        dataFormat: 'SVG',
        data: encoder.encode(flying2)
    }];
};

export default defaultProject;
