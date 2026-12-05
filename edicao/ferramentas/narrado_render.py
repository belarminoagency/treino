#!/usr/bin/env python3
"""Vídeo NARRADO: gera o projeto HyperFrames (ícones 3D + legenda) a partir de _CLAUDE/cenas.json e da legenda, e renderiza.
Uso: narrado_render.py <pasta_do_video> <v|h> [--tpl template.html] [--check] [--snapshot t1,t2] [--render]
--tpl: template próprio do vídeo (ex.: _CLAUDE/motion/app/template.html); vendor/ e fonts/ vêm da peça-base.
cenas.json: {"chaves":[índices de palavra em destaque], "cenas":[{"de":idx, "titulo":"…", "icones":[{"ico":"compass","w":idx,"rot":"…","cor":"cinza|alerta","x":idx,"apaga":idx}]}]}
Índices = palavras na ordem da legenda (blocos.json). Saída: Renders/motion_<fmt>_vNN.mp4 (sem áudio)."""
import json, shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import estado
BASE = Path(__file__).parent / "narrado_render"
FMT = {"v": (1080, 1920, "portrait"), "h": (1920, 1080, "landscape")}

def main(pasta, fmt, *args):
    pasta = Path(pasta).resolve(); d = estado.ler(pasta); W, H, res = FMT[fmt]
    blocos = json.loads((pasta / "_CLAUDE/legendas/blocos.json").read_text())
    cen = json.loads((pasta / "_CLAUDE/cenas.json").read_text())
    chaves = set(cen.get("chaves", []))
    palavras, i = [], 0
    for b in blocos["blocos"]:
        for p in b["palavras"]:
            p["chave"] = i in chaves; palavras.append({"t": p["t"], "ini": p["ini"], "fim": p["fim"]}); i += 1
    N = d["cortes"].get("duracao_quadros") or round(blocos["duracao"] * 30)
    dur = (N - 0.5) / 30
    tpl = Path(args[args.index("--tpl") + 1]).resolve() if "--tpl" in args else BASE / "template.html"
    proj = pasta / "_CLAUDE/motion" / (fmt + ("_" + tpl.parent.name if "--tpl" in args else ""))
    if proj.exists(): shutil.rmtree(proj)
    shutil.copytree(BASE, proj, ignore=shutil.ignore_patterns("template.html"))
    if "--tpl" in args and (tpl.parent / "assets").exists():
        shutil.copytree(tpl.parent / "assets", proj / "assets", dirs_exist_ok=True)
    dados = {"duracao": dur, "palavras": palavras, "blocos": blocos["blocos"], "cenas": cen["cenas"]}
    html = tpl.read_text()
    for a, b in {"__DADOS__": json.dumps(dados, ensure_ascii=False), "__FMT__": fmt, "__W__": str(W), "__H__": str(H), "__RES__": res, "__DUR__": f"{dur:.4f}"}.items():
        html = html.replace(a, b)
    (proj / "index.html").write_text(html)
    (proj / "meta.json").write_text(json.dumps({"id": f"narrado-{fmt}", "name": f"narrado-{fmt}"}))
    hf = ["npx", "--yes", f"hyperframes@{d.get('ferramentas', {}).get('hyperframes', '0.9.46')}"]
    if "--check" in args: subprocess.run(hf + ["check"], cwd=proj)
    if "--snapshot" in args: subprocess.run(hf + ["snapshot", "--at", args[args.index("--snapshot") + 1]], cwd=proj)
    if "--render" in args:
        v = len(list((pasta / "Renders").glob(f"motion_{fmt}_v*.mp4"))) + 1
        out = pasta / "Renders" / f"motion_{fmt}_v{v:02d}.mp4"
        subprocess.run(hf + ["render", "--fps", "30", "-o", str(out), "--quiet"], cwd=proj, check=True); print(out)

if __name__ == "__main__":
    main(*sys.argv[1:])
