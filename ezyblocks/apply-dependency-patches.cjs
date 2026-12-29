// Apply the committed EzyBlocks dependency files after installation and before building.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = path.resolve(__dirname, '..');
const vendor = path.join(__dirname, 'dependency-patches');
const hash = data => crypto.createHash('sha256').update(data)
    .digest('hex');

const applyDependencyPatches = () => {
    const manifest = JSON.parse(fs.readFileSync(path.join(vendor, 'manifest.json'), 'utf8'));
    const changes = [];

    // Check every file before writing any of them.
    for (const entry of manifest.files) {
        const target = path.join(root, 'node_modules', entry.path);
        const desired = fs.readFileSync(path.join(vendor, 'files', entry.source));
        if (hash(desired) !== entry.patched) {
            throw new Error(`EzyBlocks: vendored dependency file is damaged: ${entry.path}`);
        }
        if (!fs.existsSync(target)) {
            throw new Error(`EzyBlocks: missing dependency file node_modules/${entry.path}. Run npm install.`);
        }
        const current = fs.readFileSync(target);
        const currentHash = hash(current);
        if (currentHash === entry.patched) {
            continue; // eslint-disable-line no-continue
        }
        if (currentHash !== entry.original) {
            const {version} = JSON.parse(fs.readFileSync(
                path.join(root, 'node_modules', entry.package, 'package.json'), 'utf8'
            ));
            throw new Error(
                `EzyBlocks: unexpected contents in node_modules/${entry.path} ` +
                `(installed version ${version}, expected ${entry.version}). ` +
                'Restore the locked dependencies with npm ci --legacy-peer-deps.'
            );
        }
        changes.push({entry, target, desired});
    }

    for (const {entry, target, desired} of changes) {
        const temp = `${target}.ezyblocks-${process.pid}.tmp`;
        try {
            fs.writeFileSync(temp, desired, {mode: fs.statSync(target).mode});
            fs.renameSync(temp, target);
        } finally {
            if (fs.existsSync(temp)) fs.unlinkSync(temp);
        }
        console.log(`EzyBlocks: patched node_modules/${entry.path}`); // eslint-disable-line no-console
    }
    console.log('EzyBlocks: dependency patches applied (English, Latin and Dutch).'); // eslint-disable-line no-console
};

if (require.main === module) {
    try {
        applyDependencyPatches();
    } catch (error) {
        console.error(error.message);
        process.exitCode = 1;
    }
}

module.exports = applyDependencyPatches;
