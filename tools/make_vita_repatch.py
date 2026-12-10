"""Generate a Vita rePatch overlay from the bundled deltas and an owned game."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import tempfile
import zlib


FILES = ('eboot.bin', 'DATA/kurodata/KDataVITA.cpk')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def apply_delta(source, patch):
    data = zlib.decompress(patch, -15)
    if data[:8] != b'SRWDIF01':
        raise ValueError('Unexpected delta format')
    size, = struct.unpack_from('<Q', data, 8)
    pos = 16
    target = bytearray()
    while data[pos:pos + 1] != b'E':
        kind = data[pos:pos + 1]
        pos += 1
        if kind == b'C':
            offset, count = struct.unpack_from('<II', data, pos)
            if offset + count > len(source):
                raise ValueError('Delta copy extends past the source')
            target.extend(source[offset:offset + count])
            pos += 8
        elif kind == b'A':
            count, = struct.unpack_from('<I', data, pos)
            pos += 4
            if pos + count > len(data):
                raise ValueError('Truncated delta')
            target.extend(data[pos:pos + count])
            pos += count
        else:
            raise ValueError('Invalid delta operation')
        if len(target) > size:
            raise ValueError('Delta exceeds its expected output size')
    if len(target) != size or pos + 1 != len(data):
        raise ValueError('Unexpected delta size')
    return target


def make_overlay(bundle, game, original_self, output):
    output = output.resolve()
    if output.is_relative_to(game.resolve()):
        raise ValueError('Choose an output directory outside the original game')
    if output.exists():
        raise FileExistsError(f'Output directory already exists: {output}')
    manifest = json.loads((bundle / 'manifest.json').read_text(encoding='utf8'))
    entries = manifest['files']
    if manifest['title_id'] != 'PCSG00260' or sorted(e['path'] for e in entries) != sorted(FILES):
        raise ValueError('Expected the PCSG00260 patch manifest')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as directory:
        staged = Path(directory) / 'overlay'
        for entry in entries:
            relative = entry['path']
            expected_patch = 'patches/' + Path(relative).name + '.srwdiff'
            expected_target = 'rePatch/PCSG00260/' + relative
            if entry['patch'] != expected_patch or entry['output'] != expected_target:
                raise ValueError(f'Unexpected file paths for {relative}')
            source = (game / relative).read_bytes()
            patch = (bundle / expected_patch).read_bytes()
            if sha(source) != entry['source_sha256']:
                raise ValueError(f'Original file does not match PCSG00260 v1.00: {relative}')
            patch_source = original_self.read_bytes() if relative == 'eboot.bin' else source
            if sha(patch_source) != entry['patch_source_sha256']:
                raise ValueError(f'Delta source checksum mismatch: {relative}')
            if sha(patch) != entry['patch_sha256']:
                raise ValueError(f'Patch checksum mismatch: {relative}')
            target = apply_delta(patch_source, patch)
            if sha(target) != entry['output_sha256']:
                raise ValueError(f'Patched file checksum mismatch: {relative}')
            destination = staged / expected_target
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(target)
        shutil.copy2(bundle / 'manifest.json', staged)
        shutil.copy2(bundle / 'README-PLAYTEST.txt', staged)
        paths = sorted(path for path in staged.rglob('*') if path.is_file())
        (staged / 'SHA256SUMS.txt').write_text(''.join(
            f'{sha(path.read_bytes())}  {path.relative_to(staged).as_posix()}\n' for path in paths
        ), encoding='utf8')
        staged.rename(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    parser.add_argument('--self', dest='original_self', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True, help='New destination directory')
    args = parser.parse_args()
    try:
        make_overlay(Path(__file__).resolve().parent, args.game, args.original_self, args.output)
    except (OSError, ValueError, struct.error, zlib.error) as exc:
        parser.exit(1, f'{exc}\n')
    print(f'Verified Vita rePatch overlay generated at {args.output}')
