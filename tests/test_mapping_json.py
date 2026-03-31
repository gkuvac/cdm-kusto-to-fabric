import json
from pathlib import Path

def test_mapping_json_valid():
    p = Path(__file__).resolve().parents[1] / 'fabric' / 'semantic-model.mapping.json'
    data = json.loads(p.read_text(encoding='utf-8'))
    assert data.get('workspace') == 'PDX DS Commerce [DEV]'
    assert len(data.get('models', [])) == 3
