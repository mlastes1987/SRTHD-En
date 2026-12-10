"""Build the first PCSG00260 text/UI port; never modifies an emulator install.

python tools/vita_build.py --game C:/PCSG00260 --self work/vita/eboot.original.self
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path
from PIL import Image
from cpk import Cpk, crilayla_decompress
from vita_gxt import encode, decode, encode_region
from vita_text import build
from vita_ui import MENU_REGIONS, network_banner, team_banner
from title_version import current,texture,load_font,FONT,number
from status_tabs import (command_labels, reletter, report_and_level, roster_label,
                         spirit_panel_labels, upgrade_labels, vita_remaining_labels)
from intermission import verify_rows
from unit_list_banner import UNIT_LIST_BOX, patch as unit_list_banner
from spirit_indicators import vita_overrides


def sha(data):return hashlib.sha256(data).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--game',type=Path,required=True)
    ap.add_argument('--self',dest='self_path',type=Path,required=True)
    ap.add_argument('--csv',type=Path,default=Path('work/text/translation.csv'))
    ap.add_argument('--art',type=Path,default=Path('work/ui_edit'))
    ap.add_argument('--output',type=Path,default=Path('build/vita'))
    ap.add_argument('--work',type=Path,default=Path('work/vita'))
    ap.add_argument('--basic',action='store_true',help='Rebuild the initial in-place text/UI port only')
    ap.add_argument('--version',default=current('vita'),help='Version baked into the title label and manifest')
    ap.add_argument('--label-font',type=Path,default=FONT,help='Original GCM bitmap font from the shared PS3 workspace')
    args=ap.parse_args()
    number(args.version)
    print("Intermission help / item rows verified:", verify_rows(args.csv))
    args.output.mkdir(parents=True,exist_ok=True)
    args.work.mkdir(parents=True,exist_ok=True)
    original=args.self_path.read_bytes()
    overrides={} if args.basic else json.loads(Path('tools/vita_text_overrides.json').read_text(encoding='utf8'))
    if not args.basic:
        overrides.update(vita_overrides())
    data,report=build(original,args.csv,relocate=not args.basic,overrides=overrides)
    if not args.basic:
        from vita_runtime import patch
        data=patch(data,original,args.work)
    previous=args.output/'manifest.json'
    if previous.exists():
        history=args.output/'history';history.mkdir(exist_ok=True)
        shutil.copy2(previous,history/(sha(previous.read_bytes())+'.json'))
        shutil.copy2(previous,args.output/'previous_manifest.json')
    (args.output/'eboot.bin').write_bytes(data)
    (args.work/'text_port_report.json').write_text(
        json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    archive_path=args.game/'DATA/kurodata/KDataVITA.cpk'
    archive=Cpk(str(archive_path))
    art={118:'title_menu_faithful_native.png',
         119:'super_robot_wars_title_texture_single_line.png',
         138:'level_up_atlas_138.png'}
    if not args.basic:
        art[133]='vita_menu_headers_133.png'
        art[135]='vita_battle_headers_135.png'
        art[138]='vita_level_up_atlas_138.png'
    replacements={}
    preview=args.work/'ui_preview';preview.mkdir(exist_ok=True)
    for fid,name in art.items():
        row=next(r for r in archive.files if int(r['FileName'])==fid)
        raw=archive.payload(row)
        if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
        with Image.open(args.art/name) as im:
            if fid==133:
                if im.size!=decode(raw).size:raise ValueError('Menu atlas dimensions changed')
                packed=raw
                for box in MENU_REGIONS:
                    packed=encode_region(packed,im.crop(box),box,use_region_palette=True)
                packed=encode_region(packed,roster_label(args.label_font),(0,384,280,448),
                                     use_region_palette=True)
                for box, label in upgrade_labels(args.label_font):
                    packed=encode_region(packed,label,box,use_region_palette=True)
                for box, label in command_labels(args.label_font):
                    packed=encode_region(packed,label,box,use_region_palette=box != UNIT_LIST_BOX)
                for box, label in vita_remaining_labels(args.label_font):
                    packed=encode_region(packed,label,box,use_region_palette=True)
                replacements[fid]=packed
            elif fid==138 and not args.basic:
                replacements[fid]=encode(raw,report_and_level(im,args.label_font))
            else:replacements[fid]=encode(raw,im)
        decode(replacements[fid]).save(preview/f'{fid:05}.png')
    if not args.basic:
        row=next(r for r in archive.files if int(r['FileName'])==127)
        raw=archive.payload(row)
        if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
        for box, label in spirit_panel_labels(args.label_font):
            raw=encode_region(raw,label,box,use_region_palette=True)
        replacements[127]=raw
        decode(raw).save(preview/'00127.png')
        row=next(r for r in archive.files if int(r['FileName'])==134)
        raw=archive.payload(row)
        if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
        replacements[134]=encode(raw,reletter(decode(raw),args.label_font))
        decode(replacements[134]).save(preview/'00134.png')
        row=next(r for r in archive.files if int(r['FileName'])==117)
        raw=archive.payload(row)
        if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
        replacements[117],title_preview,title_label=texture(raw,'vita',args.version,load_font(args.label_font))
        title_preview.save(preview/'title-version.png')
        row=next(r for r in archive.files if int(r['FileName'])==32)
        raw=archive.payload(row)
        if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
        replacements[32]=team_banner(raw)
        row=next(r for r in archive.files if int(r['FileName'])==53)
        raw=archive.payload(row)
        if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
        replacements[53]=unit_list_banner(raw)
        for file_id in (54, 55):
            row = next(r for r in archive.files if int(r['FileName']) == file_id)
            raw = archive.payload(row)
            if raw.startswith(b'CRILAYLA'):
                raw = crilayla_decompress(raw)
            replacements[file_id] = network_banner(raw, file_id)
    output_archive=args.output/'KDataVITA.cpk'
    archive.rebuild(replacements,str(output_archive))
    built=Cpk(str(output_archive))
    for row in built.files:
        fid=int(row['FileName']);raw=built.payload(row)
        if fid in replacements:
            if raw.startswith(b'CRILAYLA'):raw=crilayla_decompress(raw)
            if raw!=replacements[fid]:raise ValueError(f'Bad replacement {fid}')
        else:
            before=next(r for r in archive.files if int(r['FileName'])==fid)
            if raw!=archive.payload(before):raise ValueError(f'Untouched payload changed: {fid}')
    manifest={'title_id':'PCSG00260','stage':'initial text and UI port' if args.basic else 'proportional spacing and attack paging',
              'runtime_tested':False,'text_counts':report['counts'],
              'ui_entries':sorted(replacements),'files':[]}
    if not args.basic:manifest['runtime']=json.loads((args.work/'runtime_report.json').read_text())
    if not args.basic:manifest['title_label']=title_label
    if not args.basic:
        from vita_verify import verify
        validation=verify(original,data,report,manifest['runtime'])
        (args.work/'verification_report.json').write_text(json.dumps(validation,indent=2),encoding='utf8')
        manifest['validation']=validation
    for relative,output in [('eboot.bin',args.output/'eboot.bin'),
                            ('DATA/kurodata/KDataVITA.cpk',output_archive)]:
        manifest['files'].append(dict(path=relative,output=str(output.resolve()),
            source_sha256=sha((args.game/relative).read_bytes()),
            output_sha256=sha(output.read_bytes())))
    (args.output/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print('Text:',report['counts'])
    print(f'UI: {len(replacements)} replacements verified; {len(archive.files)-len(replacements)} untouched payloads identical')
    print('Staged build:',args.output)


if __name__=='__main__':main()
