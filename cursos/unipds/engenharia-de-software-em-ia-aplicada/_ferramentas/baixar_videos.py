#!/usr/bin/env python3
"""Baixa os vídeos das aulas. Pode ser interrompido e rodado de novo: pula os prontos e retoma o que parou.

Uso: python3 baixar_videos.py [--altura 480] [--disciplina d04] [--limite N] [--listar]
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser()
p.add_argument('--altura', type=int, default=480, choices=[240, 360, 480, 720, 1080])
p.add_argument('--disciplina', default='', help='prefixo da pasta, ex.: d04')
p.add_argument('--limite', type=int, default=0, help='para depois de N vídeos')
p.add_argument('--listar', action='store_true', help='só mostra o que falta')
a = p.parse_args()

fila = []
prontos = 0
for md in sorted(RAIZ.glob('d[0-9][0-9]-*/*/*.md')):
    if not md.relative_to(RAIZ).parts[0].startswith(a.disciplina):
        continue
    m = re.search(r'^video_id: "([0-9a-f]{24})"$', md.read_text(encoding='utf8')[:1500], re.M)
    if not m:
        continue
    destino = RAIZ / '_videos' / md.relative_to(RAIZ).with_suffix('.mp4')
    if destino.exists():
        prontos += 1
    else:
        fila.append((m[1], destino))
print(f'{prontos} prontos, {len(fila)} faltando')
if a.listar:
    for _, d in fila:
        print(' ', d.relative_to(RAIZ))
    sys.exit()

falhas = []
fila = fila[:a.limite] if a.limite else fila
for i, (vid, destino) in enumerate(fila, 1):
    print(f'\n[{i}/{len(fila)}] {destino.stem}', flush=True)
    destino.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = subprocess.run([
            'uvx', 'yt-dlp', '--no-config', '--no-warnings', '--continue',
            '--referer', 'https://infoprod.platosedu.io/',
            '-f', f'b[protocol^=m3u8][height<={a.altura}]/b[height<={a.altura}]/b',
            '--retries', '20', '--fragment-retries', '50', '--retry-sleep', 'fragment:exp=1:30',
            '--socket-timeout', '30', '--abort-on-unavailable-fragments',
            '--remux-video', 'mp4', '-o', str(destino.with_suffix('')).replace('%', '%%') + '.%(ext)s',
            f'https://mdstrm.com/embed/{vid}'])
    except KeyboardInterrupt:
        sys.exit('\nInterrompido. Rode de novo para continuar.')
    if r.returncode or not destino.exists():
        falhas.append(destino.stem)
print(f'\nBaixados agora: {len(fila) - len(falhas)}. Falhas: {len(falhas)}')
for f in falhas:
    print('  ', f)
sys.exit(bool(falhas))
