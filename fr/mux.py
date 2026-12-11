import subprocess
SEGS = [
 ('gta6_relationships', [('1_title', 2.3)]),
 ('gta6_strain', [('2_sexual', .2), ('2_strain', 4.8)]),
 ('gta6_breakup_mentions', [('3_breakup', .05)]),
 ('gta6_strip_club_realism', [('4_strip', .3)]),
 ('gta6_wgaa_statement', [('5_title', .27), ('5_quote', 6.0)]),
 ('gta6_bbl_map_chart', [('6_miami', 1.0), ('6_bbl', 7.8)]),
 ('gta6_chores', [('7_chores', .05)]),
]
for name, vos in SEGS:
    dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'out/{name}.mp4']))
    cmd = ['ffmpeg','-y','-v','error','-i',f'out/{name}.mp4']
    for k, _ in vos: cmd += ['-i', f'vo/{k}.mp3']
    fl = ''.join(f'[{i+1}:a]aresample=48000,adelay={int(t*1000)}:all=1[a{i}];' for i, (_, t) in enumerate(vos))
    fl += ''.join(f'[a{i}]' for i in range(len(vos))) + f'amix=inputs={len(vos)}:normalize=0,apad,atrim=0:{dur:.3f},volume=1.0[a]'
    cmd += ['-filter_complex', fl, '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2', f'out/{name}_fr.mp4']
    subprocess.run(cmd, check=True)
    print(name, round(dur, 2))
ins = sum((['-i', f'out/{n}_fr.mp4'] for n, _ in SEGS), [])
fc = ''.join(f'[{i}:v][{i}:a]' for i in range(len(SEGS))) + f'concat=n={len(SEGS)}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart','out/gta6_reel_fr.mp4'], check=True)
print('done')
