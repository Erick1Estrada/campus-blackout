from pathlib import Path
from html import escape
import json
from data.storage import ROOT

def export(run,lang='es'):
    catalogue={k:json.loads((ROOT/'locales'/f'{k}.json').read_text(encoding='utf8')) for k in ('es','en')}
    payload=json.dumps({'run':run,'words':catalogue,'lang':lang},ensure_ascii=False).replace('<','\\u003c')
    template=(Path(__file__).with_name('template.html')).read_text(encoding='utf8')
    directory=ROOT/'reports'/'generated'
    directory.mkdir(exist_ok=True)
    target=directory/(Path(run['id']).name+'.html')
    target.write_text(template.replace('PAYLOAD_HERE',payload),encoding='utf8')
    return target
