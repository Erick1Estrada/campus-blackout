from pathlib import Path
from datetime import datetime
import os,json,uuid
from algorithms.search import benchmark,measure
ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT/'data'/'runs'

def save(game):
    ident = datetime.now().strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:6]
    snap = game.snapshot
    run = dict(id=ident,date=datetime.now().isoformat(timespec='seconds'),outcome=game.outcome,
               seconds=round(game.seconds,2),generators=len(game.active),snapshot=snap,
               metrics=measure(snap['grid'],snap['start'],snap['goal']),benchmark=benchmark())
    RUNS.mkdir(exist_ok=True,parents=True)
    tmp = RUNS/(ident+'.tmp')
    tmp.write_text(json.dumps(run),encoding='utf8')
    os.replace(tmp,RUNS/(ident+'.json'))
    return run

def history():
    records = []
    for path in sorted(RUNS.glob('*.json'),reverse=True):
        try:
            record=json.loads(path.read_text(encoding='utf8'))
            if all(k in record for k in ('id','date','outcome','seconds','generators','metrics','snapshot','benchmark')):
                records.append(record)
        except (ValueError,OSError,TypeError):
            continue
    return records
