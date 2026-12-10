"""Build a Windows patch-only release from verified local translation outputs.

python tools/release_patch.py --version 0.1.0-preview.1
No original game files, keys, emulator, or complete translated binaries ship.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import zlib

ROOT = Path(__file__).resolve().parents[1]
MAGIC = b'SRWDIF01'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def delta(source, target, block=32):
    index = {}
    for pos in range(0, len(source)-block+1, block):
        index.setdefault(source[pos:pos+block], pos)
    out, literal = bytearray(MAGIC+struct.pack('<Q',len(target))), bytearray()
    def flush():
        if literal:
            out.extend(b'A'+struct.pack('<I',len(literal))+literal)
            literal.clear()
    pos = 0
    while pos < len(target):
        match = index.get(target[pos:pos+block]) if pos+block<=len(target) else None
        if match is None:
            literal.append(target[pos])
            pos += 1
            continue
        flush()
        size = block
        limit = min(len(source)-match,len(target)-pos)
        while size+block<=limit and source[match+size:match+size+block]==target[pos+size:pos+size+block]:
            size += block
        while size<limit and source[match+size]==target[pos+size]:
            size += 1
        out.extend(b'C'+struct.pack('<II',match,size))
        pos += size
    flush()
    out.extend(b'E')
    compressor = zlib.compressobj(9,zlib.DEFLATED,-15)
    return compressor.compress(out)+compressor.flush()


def apply(source, patch):
    data = zlib.decompress(patch,-15)
    assert data[:8]==MAGIC
    size, = struct.unpack_from('<Q',data,8)
    pos, out = 16, bytearray()
    while data[pos:pos+1]!=b'E':
        kind, pos = data[pos:pos+1], pos+1
        if kind==b'C':
            off,n = struct.unpack_from('<II',data,pos)
            pos += 8
            assert off+n<=len(source)
            out.extend(source[off:off+n])
        else:
            assert kind==b'A'
            n, = struct.unpack_from('<I',data,pos)
            pos += 4
            out.extend(data[pos:pos+n])
            pos += n
        assert len(out)<=size
    assert pos+1==len(data) and len(out)==size
    return bytes(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--version',required=True)
    ap.add_argument('--channel',choices=('preview','public'),default='preview')
    ap.add_argument('--original',type=Path,default=Path('C:/NPJB00514'))
    ap.add_argument('--output',type=Path,default=ROOT/'release')
    ap.add_argument('--ui-archive',type=Path,default=ROOT/'build/KDATAPS3.level_up.CPK')
    ap.add_argument('--unit-archive',type=Path,default=ROOT/'build/PIECE_recomp.CPK')
    from title_version import FONT
    ap.add_argument('--label-font',type=Path,default=FONT)
    args = ap.parse_args()
    import re
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,60}',args.version):
        ap.error('Version must be a simple filename-safe label.')
    from title_version import number
    number(args.version)
    import sys
    for command in (
            [str(ROOT/'tools/build.py'),'--proportional'],
            ['-m','unittest','discover','-s','tools','-p','test_battle_pages.py'],
            ['-m','unittest','discover','-s','tools','-p','test_text_import.py'],
            [str(ROOT/'tools/verify_build.py')]):
        subprocess.run([sys.executable]+command,check=True,cwd=ROOT)
    from title_version import archive as stamp_title
    from cpk import Cpk, crilayla_decompress
    from gcm_texture import decode, encode
    from status_tabs import command_labels, reletter, report_and_level, spirit_panel_labels, upgrade_labels
    from unit_list_banner import patch as unit_list_banner
    original_ui=args.original/'USRDIR/DATA/KURODATA/KDATAPS3.CPK'
    archive=Cpk(str(original_ui))
    row=next(r for r in archive.files if int(r['FileName'].split('.')[0])==134)
    tabs=archive.payload(row)
    if tabs.startswith(b'CRILAYLA'):tabs=crilayla_decompress(tabs)
    tabs=encode(tabs,reletter(decode(tabs),args.label_font))
    ui=Cpk(str(args.ui_archive))
    row=next(r for r in ui.files if int(r['FileName'].split('.')[0])==133)
    menus=ui.payload(row)
    if menus.startswith(b'CRILAYLA'):menus=crilayla_decompress(menus)
    menu_atlas=decode(menus)
    for box, label in upgrade_labels(args.label_font):
        menu_atlas.paste(label,box)
    for box, label in command_labels(args.label_font):
        menu_atlas.paste(label,box)
    menus=encode(menus,menu_atlas)
    row=next(r for r in ui.files if int(r['FileName'].split('.')[0])==138)
    notifications=ui.payload(row)
    if notifications.startswith(b'CRILAYLA'):
        notifications=crilayla_decompress(notifications)
    notifications=encode(notifications,report_and_level(decode(notifications),args.label_font))
    row=next(r for r in ui.files if int(r['FileName'].split('.')[0])==53)
    unit_list=ui.payload(row)
    if unit_list.startswith(b'CRILAYLA'):unit_list=crilayla_decompress(unit_list)
    unit_list=unit_list_banner(unit_list)
    row=next(r for r in ui.files if int(r['FileName'].split('.')[0])==127)
    spirit=ui.payload(row)
    if spirit.startswith(b'CRILAYLA'):spirit=crilayla_decompress(spirit)
    spirit_atlas=decode(spirit)
    for box, label in spirit_panel_labels(args.label_font):
        spirit_atlas.paste(label,box)
    spirit=encode(spirit,spirit_atlas)
    stamped_ui=ROOT/'build/KDATAPS3.title-version.CPK'
    title_label=stamp_title(args.ui_archive,stamped_ui,'ps3',args.version,args.label_font,
                           original_ui,extra={53:unit_list,127:spirit,133:menus,134:tabs,138:notifications})
    folder = args.output/f'SRWT1-HD-English-{args.version}'
    if folder.exists():
        ap.error('Release folder exists; use a new version or output folder.')
    folder.mkdir(parents=True)
    (folder/'patches').mkdir()
    files = []
    for rel,target in (
            ('EBOOT.BIN',ROOT/'build/EBOOT.BIN'),
            ('DATA/KURODATA/KDATAPS3.CPK',stamped_ui),
            ('DATA/PIECE/PIECE1STPS3.CPK',args.unit_archive)):
        original = args.original/'USRDIR'/rel
        source_path = original.with_suffix('.elf') if rel=='EBOOT.BIN' else original
        source, translated = source_path.read_bytes(),target.read_bytes()
        patch = delta(source,translated)
        assert apply(source,patch)==translated,rel
        patch_name = 'patches/'+Path(rel).name+'.srwdiff'
        (folder/patch_name).write_bytes(patch)
        item = dict(path=rel,patch=patch_name,source_sha256=sha(source),
                    original_sha256=sha(original.read_bytes()),target_sha256=sha(translated),
                    target_size=len(translated),patch_sha256=sha(patch),decrypt=rel=='EBOOT.BIN')
        files.append(item)
        print(f'{rel}: {len(translated):,} target bytes -> {len(patch):,} patch bytes')
    manifest = dict(format=1,title_id='NPJB00514',name='Super Robot Wars HD English',
                    version=args.version,channel=args.channel,files=files)
    manifest['title_label']=title_label
    (folder/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    shutil.copy2(ROOT/'installer/README.txt',folder/'README.txt')
    compiler = Path('C:/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe')
    subprocess.run([str(compiler),'/nologo','/target:winexe','/platform:anycpu','/optimize+',
                    '/reference:System.Windows.Forms.dll','/reference:System.Drawing.dll',
                    '/reference:System.Web.Extensions.dll',
                    '/out:'+str(folder/'SRW English Patcher.exe'),str(ROOT/'installer/Program.cs')],check=True)
    subprocess.run([sys.executable,str(ROOT/'tools/test_release.py'),str(folder),str(args.original)],check=True,cwd=ROOT)
    hashes = '\n'.join(sha(p.read_bytes())+'  '+p.relative_to(folder).as_posix()
                       for p in sorted(folder.rglob('*')) if p.is_file())+'\n'
    (folder/'SHA256SUMS.txt').write_text(hashes,encoding='utf-8')
    zip_path = shutil.make_archive(str(folder),'zip',root_dir=folder)
    Path(zip_path+'.sha256').write_text(sha(Path(zip_path).read_bytes())+'  '+Path(zip_path).name+'\n',encoding='utf-8')
    print('Release:',zip_path)


if __name__=='__main__':
    main()
