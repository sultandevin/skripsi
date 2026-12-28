"""Apply a local image override without changing the preserved baseline config."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / '.research/otel-pilot'
config = json.loads((OUT / 'compose.json').read_text())
for name, service in config['services'].items():
    service.pop('logging', None)
    service['container_name'] = f'porv-otel-pilot-{name}-1'
config['services']['checkout']['image'] = 'porv-pilot-checkout:checkpoints-v3'
config['services']['checkout'].pop('deploy', None)
config['services']['accounting']['image'] = 'porv-pilot-accounting:checkpoints-v3'
for service in ['checkout', 'accounting']:
    config['services'][service]['environment']['porv_ACTION_JOURNAL'] = '/tmp/porv-actions.jsonl'
config['services']['accounting']['environment']['OTEL_DOTNET_AUTO_TRACES_ADDITIONAL_SOURCES'] = 'porv.Accounting'
config['services']['otel-collector']['stop_grace_period'] = '45s'
(OUT / 'compose.instrumented.json').write_text(json.dumps(config, indent=2) + '\n')
print(OUT / 'compose.instrumented.json')
