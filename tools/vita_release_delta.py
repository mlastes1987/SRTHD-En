"""Package the Vita translation as deltas to apply against an owned game copy."""

import argparse
import json
from pathlib import Path
import shutil
import tempfile
import zipfile

from release_patch import apply, delta
from vita_release import PAYLOAD_PATHS, sha


def build(original, original_self, repatch_zip, output):
    with zipfile.ZipFile(repatch_zip) as source:
        manifest = json.loads(source.read('manifest.json'))
        if manifest['title_id'] != 'PCSG00260' or {e['path'] for e in manifest['files']} != PAYLOAD_PATHS:
            raise ValueError('Expected the PCSG00260 rePatch package')
        version = manifest['version']
        output.mkdir(parents=True, exist_ok=True)
        destination = output / f'SRW-HD-Vita-PCSG00260-English-{version}-rePatch-Patcher.zip'
        with tempfile.TemporaryDirectory(dir=output) as temporary:
            candidate = Path(temporary) / destination.name
            checksums = {}
            with zipfile.ZipFile(candidate, 'w', zipfile.ZIP_DEFLATED) as bundle:
                for entry in manifest['files']:
                    relative = entry['path']
                    original_bytes = (original / relative).read_bytes()
                    target = source.read(entry['output'])
                    if sha(original_bytes) != entry['source_sha256'] or sha(target) != entry['output_sha256']:
                        raise ValueError(f'Unexpected source or target hash for {relative}')
                    patch_source = original_self.read_bytes() if relative == 'eboot.bin' else original_bytes
                    if relative == 'eboot.bin' and not patch_source.startswith(b'SCE\0'):
                        raise ValueError('Expected an original decrypted Vita SELF')
                    patch = delta(patch_source, target)
                    if apply(patch_source, patch) != target:
                        raise ValueError(f'Delta verification failed for {relative}')
                    patch_path = 'patches/' + Path(relative).name + '.srwdiff'
                    bundle.writestr(patch_path, patch)
                    entry['patch'] = patch_path
                    entry['patch_sha256'] = sha(patch)
                    entry['patch_source_sha256'] = sha(patch_source)
                    checksums[patch_path] = sha(patch)
                manifest['kind'] = 'rePatch delta patcher'
                files = {
                    'manifest.json': json.dumps(manifest, indent=2).encode('utf8') + b'\n',
                    'make_repatch.py': Path(__file__).with_name('make_vita_repatch.py').read_bytes(),
                    'README.txt': (
                        f'Super Robot Wars HD English {version} for Vita PCSG00260 v1.00\n\n'
                        'Extract the complete ZIP. Supply an unmodified copy of your own game\n'
                        'and export its decrypted SELF from Vita3K (Decrypt SELF).\n'
                        'Use Python 3.10+ to generate the overlay in a separate directory:\n\n'
                        '  python make_repatch.py --game "path to PCSG00260" --self "path to decrypted SELF" --output "path to output"\n\n'
                        'Follow README-PLAYTEST.txt in the output directory for installation.\n'
                    ).encode('utf8'),
                    'README-PLAYTEST.txt': source.read('README-PLAYTEST.txt'),
                }
                for path, data in files.items():
                    bundle.writestr(path, data)
                    checksums[path] = sha(data)
                bundle.writestr('SHA256SUMS.txt', ''.join(f'{digest}  {path}\n'
                                                        for path, digest in sorted(checksums.items())))
            with zipfile.ZipFile(candidate) as bundle:
                if bundle.testzip() is not None or any(sha(bundle.read(path)) != digest
                                                       for path, digest in checksums.items()):
                    raise ValueError('ZIP verification failed')
            if destination.exists():
                raise FileExistsError(destination)
            shutil.move(candidate, destination)
        destination.with_suffix('.zip.sha256').write_text(
            f'{sha(destination.read_bytes())}  {destination.name}\n',
            encoding='ascii',
        )
        return destination


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    parser.add_argument('--self', dest='original_self', type=Path, required=True)
    parser.add_argument('--repatch-zip', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=Path('release'))
    args = parser.parse_args()
    print(build(args.game, args.original_self, args.repatch_zip, args.output))
