#!/usr/bin/env python3
"""Prevent ungated Python training entry points and assert guard execution order."""
from pathlib import Path
import sys, subprocess
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from training_gate_guard import ENTRYPOINT_TASKS, BLOCKED_ENTRYPOINTS

def main():
    candidates=list((ROOT/'scripts').glob('train_*.py'))
    candidates += [p for p in (ROOT/'scripts'/'research').glob('*.py') if p.name.startswith(('train_','cv_grape_finetune','finetune_grape_existing_teacher'))]
    candidates += list((ROOT/'results').glob('*/train_*.py'))
    names={p.relative_to(ROOT).as_posix() for p in candidates}
    registry=set(ENTRYPOINT_TASKS)|set(BLOCKED_ENTRYPOINTS)
    if names != registry:
        raise SystemExit(f'registry mismatch: unregistered={sorted(names-registry)} stale={sorted(registry-names)}')
    guard_source=(ROOT/'scripts'/'training_gate_guard.py').read_text(encoding='utf-8')
    if "'--training-trusted-public-key'" in guard_source or "config'/'training-gate'/'trusted-ed25519-public.pem" not in guard_source:
        raise SystemExit('trust anchor must be fixed in the repository; caller-selected public keys are forbidden')
    for path in candidates:
        source=path.read_text(encoding='utf-8')
        guard=source.find('_DRPLANT_GATE_ARGS = extract_training_gate_args()')
        if guard < 0:
            raise SystemExit(f'missing executable gate preflight: {path.relative_to(ROOT)}')
        heavy=[i for i in (source.find('import torch'),source.find('from PIL import'),source.find('from torchvision')) if i >= 0]
        if heavy and guard > min(heavy):
            raise SystemExit(f'gate must execute before model/image imports: {path.relative_to(ROOT)}')
        name=path.relative_to(ROOT).as_posix()
        if name in BLOCKED_ENTRYPOINTS:
            continue
        parse=max(source.find('a=p.parse_args()'),source.find('a = p.parse_args()'))
        enforce=source.find('enforce_training_gate(_DRPLANT_GATE_ARGS')
        if parse < 0 or enforce < parse:
            raise SystemExit(f'missing data-root/split binding after parsing: {name}')
        reads=[source.find(token,parse) for token in ('load_manifest(', 'load_rows(', 'torch.load(')]
        reads=[i for i in reads if i >= 0]
        if reads and min(reads) < enforce:
            raise SystemExit(f'gate must execute before data/model loading: {name}')
    probe=("import sys; sys.path.insert(0, 'scripts'); "
           "from training_gate_guard import ENTRYPOINT_TASKS; "
           "assert ENTRYPOINT_TASKS['scripts/research/train_grape_morphology_fusion.py']=='mask_derived_shape'")
    result=subprocess.run(['python3','-c',probe],capture_output=True,text=True)
    if result.returncode: raise SystemExit('task binding failed: '+result.stderr+result.stdout)
    print(f'PASS: {len(candidates)} entry points are task-bound or explicitly blocked.')
if __name__=='__main__': main()
