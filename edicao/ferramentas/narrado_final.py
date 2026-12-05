#!/usr/bin/env python3
"""Vídeo narrado: junta a imagem (motion_<fmt>.mp4) com a voz cortada + efeitos sonoros, -14 LUFS.
Uso: narrado_final.py <pasta> <motion.mp4> <plano_sfx.json> <saida.mp4>
Reaproveita o áudio do final_render (voz pelos segmentos do corte, efeitos nivelados pelo pico da voz)."""
import json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import estado, final_render

def main(pasta, motion, plano, saida):
    pasta = Path(pasta); d = estado.ler(pasta); tmp = tempfile.mkdtemp()
    wav, _ = final_render.audio(pasta, d, json.loads(Path(plano).read_text()), 0.0, tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", motion, "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", saida], check=True)
    print(saida)

if __name__ == "__main__":
    main(*sys.argv[1:])
