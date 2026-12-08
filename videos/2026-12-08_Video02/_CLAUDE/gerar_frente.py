#!/usr/bin/env python3
"""Preenche o template da sobreposição deste vídeo com os tempos das palavras e da tela dividida.
Uso: python3 videos/2026-12-08_Video02/_CLAUDE/gerar_frente.py"""
import json
V='videos/2026-12-08_Video02'; M=V+'/_CLAUDE/motion/frente'
d=json.load(open(V+'/_CLAUDE/projeto.json')); b=json.load(open(V+'/_CLAUDE/legendas/blocos.json'))
W=[p for x in b['blocos'] for p in x['palavras']]
def t(w, n=0):
    r=[p['ini'] for p in W if p['t'].strip('?,.').lower()==w]; return r[n]
J=d['tela_seq']['janelas']; N=d['cortes']['duracao_quadros'] if 'duracao_quadros' in d['cortes'] else sum(s['frame_fim']-s['frame_ini'] for s in d['cortes']['segmentos'])
dur=(N-0.5)/30
K={'ia':t('ia'),'clientes':t('clientes'),'mensagem':t('mensagem'),'c1fim':t('o')-0.25,'muse':t('muse'),'instagram':t('instagram'),'conversa':t('conversa'),
   'tarefas':t('tarefas'),'tarde':t('tarde'),'segredo':t('segredo'),'ia2':t('ia',1),'pedir':t('pedir'),'chama':t('chama'),'direct':t('direct')}
h=open(V+'/_CLAUDE/motion/frente_template.html').read()
h=h.replace('__DADOS__',json.dumps({'duracao':dur,'janelas':J,'t':K})).replace('__DUR__',f'{dur:.4f}').replace('__T0__',f'{J[0]:.3f}').replace('__TD__',f'{J[4]-J[0]:.3f}')
open(M+'/index.html','w').write(h); print('ok', round(dur,2), K)
