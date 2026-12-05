#!/usr/bin/env python3
"""Gera o plano de efeitos deste vídeo a partir dos tempos das palavras (refazer sempre que o corte mudar).
Uso: python3 videos/2026-12-05_Narrado/_CLAUDE/sfx_gerar.py <saida.json>"""
import json, sys
V='videos/2026-12-05_Narrado'
b=json.load(open(V+'/_CLAUDE/legendas/blocos.json')); W=[p for x in b['blocos'] for p in x['palavras']]; T=lambda i: W[i]['ini']
I=[]
def s(arq,t,db,al="inicio",ev=""): I.append({"id":f"sfx{len(I)+1:02d}","ev":ev,"arquivo":arq,"t":round(t,3),"alinha":al,"db":db})
trocas=[(17,-0.1),(27,-0.1),(33,-0.1),(45,-0.1),(61,-0.15),(62,-0.1),(64,-0.1),(66,-0.1),(70,-0.3),(75,-0.1),(90,-0.1),(102,-0.15),(114,-0.1),(129,-0.1),(138,-0.1),(150,-0.1),(164,-0.1),(171,-0.1),(183,-0.1),(194,-0.1)]
wh=["whoosh/whoosh_01.wav","whoosh/whoosh_04.wav","whoosh/whoosh_02.wav"]
for k,(i,d) in enumerate(trocas): s(wh[k%3],T(i)+d+0.25,-18,"pico",f"troca de tela ({W[i]['t']})")
s("interface/digitacao_01.wav",T(17)+0.3,-18,ev="digitando"); s("interface/digitacao_01.wav",T(17)+0.95,-19,ev="digitando")
for k in range(4): s("interface/tic_0%d.wav"%(k%3+1),T(21)+0.2+k*0.15,-20,ev="resultado")
s("whoosh/descida_02.wav",T(41)+0.25,-16,"pico","barra volta"); s("impacto/impacto_02.wav",T(51),-15,ev="maior erro")
for k in range(4): s(["pop/pop_01.wav","pop/pop_02.wav","pop/pop_03.wav","pop/pop_01.wav"][k],T(53)+k*0.3,-17,ev="notificação")
s("whoosh/descida_01.wav",T(72),-16,"pico","nível iniciante")
for k in range(4): s("interface/tic_0%d.wav"%(k%3+1),T(75)+0.2+k*0.18,-20,ev="item riscado")
s("ding/ding_01.wav",T(83),-16,ev="só começar"); s("interface/tic_01.wav",T(92),-15,ev="toque"); s("whoosh/subida_01.wav",T(97)+0.4,-17,"pico","praticando")
for i in [104,107,110,112]: s("whoosh/whoosh_04.wav",T(i)+0.15,-18,"pico","carrossel")
s("whoosh/descida_02.wav",T(117)+0.1,-17,"pico","0 visualizações"); s("pop/pop_02.wav",T(121),-17,ev="0 vendas")
for k in range(0,20,2): s("interface/tic_0%d.wav"%(k%3+1),T(129)+0.3+k*0.12,-21,ev="dia")
s("interface/carimbo_01.wav",T(148)+0.15,-12,ev="NÃO EXISTE")
s("whoosh/subida_02.wav",T(161),-17,"pico","avançado"); s("pop/pop_01.wav",T(163)-0.2,-14,ev="novo cliente"); s("ding/ding_02.wav",T(163)-0.15,-16,ev="novo cliente")
for k in range(7): s("interface/tic_0%d.wav"%(k%3+1),T(164)+0.15+k*0.25,-20,ev="dias")
s("clique/clique_01.wav",T(171)+0.2,-14,ev="gravar"); s("ding/ding_01.wav",T(171)+0.35,-19,ev="REC")
s("whoosh/subida_01.wav",T(183)+1.8,-16,"pico","gráfico sobe"); s("ding/ding_02.wav",T(193),-17,ev="chegar")
s("clique/clique_02.wav",T(206)+0.1,-13,ev="seguir"); s("pop/pop_03.wav",T(206)+0.5,-15,ev="notificações")
json.dump({"obs":"gerado por sfx_gerar.py a partir das palavras","itens":I},open(sys.argv[1],'w'),ensure_ascii=False,indent=1); print(len(I),'sons')
