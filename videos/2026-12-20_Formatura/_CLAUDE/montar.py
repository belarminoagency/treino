#!/usr/bin/env python3
"""Minivlog da formatura: monta a base (cortes na batida, 1080x1920, cor), as duas camadas de texto e o vídeo final.
Uso: python3 montar.py base|motion|final   (rodar da raiz do repositório)"""
import json, subprocess, sys
from pathlib import Path

V = Path('videos/2026-12-20_Formatura'); C = V / '_CLAUDE'; M = C / 'midia'; R = V / 'Renders'
p = json.loads((C / 'plano.json').read_text(encoding='utf-8'))
FPS = 30; B = p['batida']

# tempos de saída em quadros (cada cena dura um número inteiro de batidas)
ini = []; t = 0.0
for c in p['cenas']:
    a = round(t * FPS); t += c['b'] * B; ini.append((a, round(t * FPS)))
N = ini[-1][1]; DUR = N / FPS
def run(cmd): print(' '.join(map(str, cmd))[:200]); subprocess.run(cmd, check=True)

def base():
    # uma cena por vez (pouca memória), depois junta sem recodificar
    T = M / 'cenas'; T.mkdir(exist_ok=True); lista = []
    for i, (c, (a, b)) in enumerate(zip(p['cenas'], ini)):
        cor = 'eq=contrast=1.06:saturation=1.12:gamma=1.0'
        if c.get('escuro'): cor = 'eq=contrast=1.04:saturation=1.08:gamma=1.25:brightness=0.02'
        vf = (f"fps={FPS},scale=1080:-2:flags=lanczos,crop=1080:1920,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.6,{cor},"
              "colorbalance=rm=0.03:bm=-0.03:rh=0.04:bh=-0.03,setsar=1,format=yuv420p")
        out = T / f'c{i:02d}.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{c['src']:.3f}", '-i', str(M / p['bruto']), '-vf', vf,
             '-frames:v', str(b - a), '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-r', str(FPS), str(out)])
        lista.append(f"file '{out.resolve()}'")
    (T / 'lista.txt').write_text('\n'.join(lista))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(T / 'lista.txt'), '-c', 'copy', str(M / 'base.mp4')])
    # trecho do título (para o recorte da pessoa)
    k = p['titulo']['cena']; a, b = ini[k]
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a/FPS:.4f}', '-i', str(M / 'base.mp4'), '-frames:v', str(b - a),
         '-c:v', 'libx264', '-crf', '12', str(M / 'titulo.mp4')])
    print('base ok', N, 'quadros', round(DUR, 2), 's')

def motion():
    k = p['titulo']['cena']; a, b = ini[k]
    rot = [{'t': ini[i][0] / FPS, 'f': ini[i][1] / FPS, 'txt': c['rot'], 'x': c.get('x', 50), 'y': c.get('y', 40)}
           for i, c in enumerate(p['cenas']) if c.get('rot')]
    ua, ub = ini[-1]; tfim = (ua + p['fim']['apos_batidas'] * B * FPS) / FPS
    rot[-1]['f'] = tfim  # a última legendinha sai quando entra o "seja bem-vindo(a)"
    dados = {'dur': DUR, 'titulo': {'t': a / FPS, 'f': b / FPS, **p['titulo']}, 'rot': rot,
             'fim': {'t': tfim, 'f': DUR, **p['fim']}}
    for d in ('tras', 'frente'):
        h = (C / 'motion' / f'{d}_template.html').read_text(encoding='utf-8')
        h = h.replace('__DADOS__', json.dumps(dados, ensure_ascii=False)).replace('__DUR__', f'{DUR:.4f}')
        (C / 'motion' / d / 'index.html').write_text(h, encoding='utf-8')
    print('motion ok', round(DUR, 2), dados['titulo'], tfim)

def final():
    k = p['titulo']['cena']; a = ini[k][0] / FPS
    fade = DUR - 1.6
    fc = (f"[1:v]format=rgba[tr];[0:v][tr]overlay=0:0[v1];"
          f"[2:v]format=rgba,setpts=PTS+{a:.4f}/TB[pe];[v1][pe]overlay=0:0:eof_action=pass[v2];"
          f"[3:v]format=rgba[fr];[v2][fr]overlay=0:0,format=yuv420p[v];"
          f"[4:a]atrim=start={p['musica_ini']}:duration={DUR:.3f},asetpts=PTS-STARTPTS,"
          f"afade=t=in:d=0.3,afade=t=out:st={fade:.3f}:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(M / 'base.mp4'), '-i', str(R / 'tras.mov'), '-i', str(M / 'pessoa_titulo.mov'),
         '-i', str(R / 'frente.mov'), '-i', str(M / p['musica']), '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
         '-t', f'{DUR:.4f}', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-profile:v', 'high',
         '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', str(R / sys.argv[2])])

{'base': base, 'motion': motion, 'final': final}[sys.argv[1]]()
