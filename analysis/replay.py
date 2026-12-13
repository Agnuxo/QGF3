"""QGF3 | Francisco Angulo de Lafuente | ORCID 0009-0001-1634-7063.
Recompute the original offline P1 model outputs and compare JSON values.
"""
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / 'analysis' / 'models'
FILES = {'vertices_test':'vertices', 'coverage_check':'coverage',
         'shifted':'shifted', 'geometry':'geometry', 'quantum':'quantum'}


def compare(a, b, path=''):
    if type(a) is not type(b):
        raise ValueError(f'Type mismatch at {path}')
    if isinstance(a, dict):
        if a.keys() != b.keys():
            raise ValueError(f'Fields differ at {path}')
        for k in a:
            compare(a[k], b[k], f'{path}/{k}')
    elif isinstance(a, list):
        if len(a) != len(b):
            raise ValueError(f'Lengths differ at {path}')
        for i, (x, y) in enumerate(zip(a,b)):
            compare(x,y,f'{path}/{i}')
    elif isinstance(a, float):
        if not math.isclose(a,b,abs_tol=1e-12,rel_tol=1e-12):
            raise ValueError(f'Value mismatch at {path}')
    elif a != b:
        raise ValueError(f'Value mismatch at {path}')


def run():
    with tempfile.TemporaryDirectory() as tmp:
        for module, name in FILES.items():
            dest = Path(tmp) / (name + '.json')
            subprocess.run([sys.executable,'-B',str(MODELS/(module+'.py')),str(dest)],
                           cwd=tmp,check=True,stdout=subprocess.DEVNULL)
            data = json.loads(dest.read_bytes())
            for which in ['results','replication']:
                archived=ROOT/'evidence'/'presence'/which/dest.name
                compare(data,json.loads(archived.read_bytes()),name)
            print(f'PASS {name} reproduced both archived outputs',flush=True)


if __name__ == '__main__':
    run()
