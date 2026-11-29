#!/usr/bin/env python3
"""Legacy Colab notebooks must fail closed until signed-gate cells are implemented."""
import json
from pathlib import Path
NOTEBOOKS=[
 'DrPlant_NGLD_Continual_SelfSupervised_Experiment.ipynb',
 'DrPlant_Lemon_Clean_Training_v1.ipynb',
 'DrPlant_Full_Multicrop_Training_v2.ipynb',
 'DrPlant_Lemon_V3_Exploratory_Training.ipynb',
 'DrPlant_Citrus_Field_V3_Training.ipynb',
 'DrPlant_Multicrop_PlantVillage_Training_v1.ipynb',
]
MARKER='DRPLANT_PHASE0_NO_GO_LEGACY_NOTEBOOK'
def main():
 root=Path(__file__).resolve().parents[2]/'notebooks'
 for name in NOTEBOOKS:
  data=json.loads((root/name).read_text(encoding='utf-8'))
  code=[c for c in data.get('cells',[]) if c.get('cell_type')=='code']
  if not code or MARKER not in ''.join(code[0].get('source',[])) or 'raise RuntimeError' not in ''.join(code[0].get('source',[])):
   raise SystemExit(f'legacy notebook is not blocked before acquisition/training: {name}')
 print(f'PASS: {len(NOTEBOOKS)} legacy Colab notebooks fail closed.')
if __name__=='__main__': main()
