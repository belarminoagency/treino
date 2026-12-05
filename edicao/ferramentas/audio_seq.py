#!/usr/bin/env python3
"""Monta o áudio da sequência (vídeo narrado, só voz) a partir dos segmentos do corte.
Uso: audio_seq.py <pasta_do_video> [saida.wav]   (padrão: _CLAUDE/midia/voz_seq.wav, 48 kHz estéreo)
Fade de 2 quadros em cada borda (sem estalo). Também grava cortes.duracao_quadros."""
import sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).parent)); import estado


def main(pasta, saida=None):
    pasta = Path(pasta); d = estado.ler(pasta); fps = d["cortes"]["fps"]
    trab = {i["arquivo"]: str(pasta / i["trabalho"]) for i in d["midia"]["itens"]}
    partes, sr = [], 48000
    for s in d["cortes"]["segmentos"]:
        x, sr = sf.read(trab[s["arquivo"]], dtype="float32")
        if x.ndim == 1: x = np.stack([x, x], 1)
        a, b = s["frame_ini"] / fps, s["frame_fim"] / fps
        y = x[int(round(a * sr)):int(round(b * sr))].copy()
        f = int(2 * sr / fps); r = np.linspace(0, 1, f)[:, None]; y[:f] *= r; y[-f:] *= r[::-1]
        partes.append(y)
    voz = np.concatenate(partes)
    out = Path(saida) if saida else pasta / "_CLAUDE/midia/voz_seq.wav"
    sf.write(out, voz, sr, subtype="FLOAT")
    d = estado.ler(pasta)
    d["cortes"]["duracao_quadros"] = sum(s["frame_fim"] - s["frame_ini"] for s in d["cortes"]["segmentos"])
    estado.gravar(pasta, d)
    print(out, round(len(voz) / sr, 2), "s")


if __name__ == "__main__":
    main(*sys.argv[1:])
