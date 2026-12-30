# EzyBlocks

EzyBlocks is the EzyCode Beginner blocks editor, live at <https://ezycode.tech/blocks/> (Latin interface: <https://ezycode.tech/blocks/?lang=la>). It is a modified version of [`scratchfoundation/scratch-gui`](https://github.com/scratchfoundation/scratch-gui) **v5.3.0**.

This repository is the complete Corresponding Source of the editor running on ezycode.tech.

## License

EzyBlocks is licensed under the **GNU Affero General Public License v3.0 only** (`AGPL-3.0-only`), the same license as upstream scratch-gui. See [LICENSE](LICENSE). Upstream copyright and license notices are kept intact; see also [TRADEMARK](TRADEMARK) and [UPSTREAM-README.md](UPSTREAM-README.md).

## Non-affiliation and trademarks

EzyBlocks and EzyCode are independent projects by EzyCode (<https://ezycode.tech>). They are **not affiliated with, endorsed by, or sponsored by the Scratch Foundation or MIT**. "Scratch", the Scratch logo and Scratch Cat are trademarks of the Scratch Foundation and are not used as EzyBlocks branding.

## Modifications

All changes are applied in this source tree and documented in [`ezyblocks/`](ezyblocks/):

- **Languages:** English, Dutch (`nl`, official Scratch translation) and a full Latin (`la`) translation of the UI, blocks, extensions and paint editor (`ezyblocks/l10n/la/`). The language menu offers only these three.
- **Mascot:** original mascot **Cheezy** the cheetah replaces Scratch Cat (`ezyblocks/assets/`).
- **Branding:** EzyBlocks / EzyCode branding and an About modal.
- **Color Mode:** color mode menu (Latin: *Modus colorum*).
- `ezyblocks/apply-ezyblocks-patch.py` is the script that applies all EzyBlocks patch steps to a clean scratch-gui v5.3.0 checkout.

## Build from source

Requires Node.js (see `.nvmrc`).

```sh
npm ci --legacy-peer-deps
npm run build
```

The static editor is written to `build/`. To build the smaller editor as deployed under `/blocks/`:

```sh
CI=true NODE_ENV=production EZYBLOCKS_BUILD=1 npm run build
```

This writes the editor to `ezy-out/`.

Installation automatically patches five dependency files through the `postinstall` script
(`ezyblocks/apply-dependency-patches.cjs`). It copies the committed files from
`ezyblocks/dependency-patches/`: the English, Latin and Dutch translations, the Latin locale
registration, and the relative path for the storage worker. The script is idempotent and also
runs before building or starting the editor. After installing with `--ignore-scripts`, run
`node ezyblocks/apply-dependency-patches.cjs` manually.


## Contributors

- [rolancon](https://github.com/rolancon)
- Grok Bot

## Contact

contact@ezycode.tech
