#!/usr/bin/env python3
"""Preenche as duas sobreposições (abertura atrás dele + logos na frente) com os tempos do corte.
Uso: python3 videos/2026-12-18_LaPrata/_CLAUDE/gerar_motion.py"""
import json
V='videos/2026-12-18_LaPrata'; M=V+'/_CLAUDE/motion'
d=json.load(open(V+'/_CLAUDE/projeto.json')); b=json.load(open(V+'/_CLAUDE/legendas/blocos.json'))
fps=d['cortes']['fps']; N=sum(s['frame_fim']-s['frame_ini'] for s in d['cortes']['segmentos']); dur=(N-0.5)/fps
W=[p for x in b['blocos'] for p in x['palavras']]
def t(w,k=0): return [p['ini'] for p in W if p['t'].strip(',.').lower()==w][k]
s1=d['cortes']['segmentos'][0]; fim1=(s1['frame_fim']-s1['frame_ini'])/fps
pal=json.load(open(V+'/_CLAUDE/transcricao/palavras.json'))['bruto01.mp4']; o=s1['frame_ini']/fps
pt=lambda i: max(0,pal[i]['ini']-o)
frases=[['f1',0,pt(3),[pt(0),pt(1),pt(2)]],['f2',pt(3),pt(6),[pt(3),pt(4),pt(5)]],['f3',pt(6),pt(12),[pt(7),pt(8),pt(9),pt(10)]],['f4',pt(12),fim1,[pt(13),pt(14),pt(15)]]]
h=open(M+'/tras_template.html').read().replace('__DADOS__',json.dumps({'duracao':dur,'fim':fim1,'frases':frases})).replace('__DUR__',f'{dur:.4f}')
open(M+'/tras/index.html','w').write(h)
K={'demo1':t('democrata'),'asics':t('asics'),'demo2':t('democrata',1),'prata':t('prata'),'fim':t('expansão'),'maior':t('maior')}
h=open(M+'/frente_template.html').read().replace('__DADOS__',json.dumps({'duracao':dur,'t':K})).replace('__DUR__',f'{dur:.4f}')
open(M+'/frente/index.html','w').write(h)
print('ok',round(dur,2),round(fim1,2),frases,K)
