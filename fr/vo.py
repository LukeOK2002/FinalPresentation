import ssl, asyncio, json, subprocess, sys
import edge_tts.network as n, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt'); n.SSL_CTX = ctx; c.SSL_CTX = ctx
import edge_tts
H, D = 'fr-FR-HenriNeural', 'fr-FR-DeniseNeural'
LINES = {
 '1_title':  (H, '+0%',  "GTA 6 détruit les couples."),
 '2_sexual': (H, '+12%', "Le jeu contient des représentations hautement sexualisées des femmes, impossibles à éviter."),
 '2_strain': (H, '+0%',  "Cela a mis à rude épreuve de nombreux couples."),
 '3_breakup':(H, '+12%', "Les mentions de ruptures sur X, ex-Twitter, ont été multipliées par 2,3 depuis la sortie du jeu."),
 '4_strip':  (H, '+5%',  "GTA 6 possède les clubs de strip-tease les plus réalistes de tous les jeux de la série à ce jour."),
 '5_title':  (H, '-10%',  "L'Association des épouses et petites amies d'Amérique a publié un communiqué."),
 '5_quote':  (D, '+0%',  "Votre homme ne devrait pas accorder plus d'importance à GTA 6 qu'à vous. Vous méritez une relation honnête et bienveillante, sans interférence extérieure."),
 '6_miami':  (H, '+0%',  "Le jeu se déroule à Miami, la capitale américaine du BBL."),
 '6_bbl':    (H, '+5%',  "Par conséquent, il y a plus de personnages avec un BBL que dans tout autre jeu de la série."),
 '7_chores': (H, '-8%',  "Les hommes passent plus de temps à faire le ménage dans le jeu que dans la vraie vie."),
}
only = sys.argv[1:]
async def main():
    for k, (v, r, s) in LINES.items():
        if only and k not in only: continue
        await edge_tts.Communicate(s, v, rate=r).save(f'vo/{k}.mp3')
asyncio.run(main())
out = {}
for k in LINES:
    d = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vo/{k}.mp3']))
    # measure actual speech span (trim silence)
    log = subprocess.run(['ffmpeg','-i',f'vo/{k}.mp3','-af','silencedetect=n=-40dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
    out[k] = d
    print(k, round(d,2), [l.split('silence_')[1].strip() for l in log.splitlines() if 'silence_' in l][:4])
json.dump(out, open('vo/durs.json','w'), indent=1)
