# Junta categorias.json, artistas/ y cerrados/ en el unico archivo que lee el mundo.
import json
from pathlib import Path

datos = json.loads(Path('categorias.json').read_text('utf-8'))
datos['artistas'] = []
for archivo in sorted(Path('artistas').glob('*.json')):
    artista = json.loads(archivo.read_text('utf-8'))
    artista['abierto'] = not Path('cerrados', archivo.stem).exists()
    datos['artistas'].append(artista)
Path('publico').mkdir(exist_ok=True)
Path('publico/datos.json').write_text(json.dumps(datos, ensure_ascii=False), 'utf-8')
