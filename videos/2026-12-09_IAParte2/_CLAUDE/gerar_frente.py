#!/usr/bin/env python3
"""Preenche o template da sobreposição deste vídeo com os tempos das palavras e dos cortes.
Uso: python3 videos/2026-12-09_IAParte2/_CLAUDE/gerar_frente.py"""
import json, unicodedata
V='videos/2026-12-09_IAParte2'; M=V+'/_CLAUDE/motion/frente'
d=json.load(open(V+'/_CLAUDE/projeto.json')); b=json.load(open(V+'/_CLAUDE/legendas/blocos.json'))
W=[p for x in b['blocos'] for p in x['palavras']]
n=lambda s: unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().strip('?,."').lower()
def t(w, k=0): return [p['ini'] for p in W if n(p['t'])==w][k]
fps=d['cortes']['fps']; ini=[]; acc=0
for s in d['cortes']['segmentos']: ini.append(acc/fps); acc+=s['frame_fim']-s['frame_ini']
dur=(acc-0.5)/fps
K={'c2':ini[1],'c3':ini[2],'c4':ini[3],'c5':ini[4],'c6':ini[5],'c7':ini[7],
   'ganhando':t('ganhando'),'parte':t('parte'),'site':t('site'),'dias':t('dias'),'hoje':t('hoje'),'tarde':t('tarde'),'site2':t('site',1),
   'claude':t('claude'),'explica':t('explica'),'base':t('base'),'cardapio':t('cardapio'),'fotos':t('fotos'),'botao':t('botao'),'whatsapp':t('whatsapp'),
   'aqui':t('aqui'),'ai':t('ai'),'ar':t('ar'),'rapido':t('rapido'),'cliente':t('cliente'),'dinheiro':t('dinheiro',1),
   'comenta':t('comenta'),'quero':t('eu quero'),'segue':t('segue'),'parte3':t('parte',1)}
h=open(V+'/_CLAUDE/motion/frente_template.html').read()
J=d['tela_seq']['janelas']
K['envio']=J[0]+(9.6-2.0)*(J[1]-J[0])/9.5   # na gravação 1, o envio acontece aos 9,6 s (trecho 2,0–11,5 s)
h=h.replace('__DADOS__',json.dumps({'duracao':dur,'t':K,'janelas':J})).replace('__DUR__',f'{dur:.4f}').replace('__T0__',f'{J[0]:.3f}').replace('__TD__',f'{J[-1]-J[0]:.3f}')
open(M+'/index.html','w').write(h); print('ok', round(dur,2), {k:round(v,2) for k,v in K.items()})
