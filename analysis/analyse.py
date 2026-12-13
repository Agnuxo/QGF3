"""Observations and analytical controls for QGF3.
Francisco Angulo de Lafuente | ORCID 0009-0001-1634-7063 | research edition 1.0.
Uses only the Python standard library. Run without -O.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction as F
import hashlib
import io
import json
import math
from pathlib import Path
import random
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / 'evidence'
SERIES = ('results', 'replication')
METRICS = ('elapsed_ms','release_ms','handshake_ms','including_enrollment_ms')


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_sources():
    with (E/'sources.csv').open(encoding='utf8',newline='') as fh:
        rows = list(csv.DictReader(fh))
    for row in rows:
        path = ROOT/row['file']
        if not path.resolve().is_relative_to(ROOT) or digest(path) != row['sha256']:
            raise ValueError(f'Unexpected file or checksum for {path.name}')
    assert len({r['file'] for r in rows}) == len(rows)
    return len(rows)


def paired(left, right, resample=False):
    """Match within a run. Reproduce the archived order statistics exactly."""
    assert len(left)==len(right)>0
    delta = [y-x for x,y in zip(left,right)]
    result = dict(n=len(delta),left=median(left),right=median(right),
                  delta=median(delta),positive=sum(v>0 for v in delta),
                  differences=delta,minimum=min(delta),maximum=max(delta))
    if resample:
        rng=random.Random(7313)
        samples=sorted(median(rng.choices(delta,k=len(delta))) for _ in range(10000))
        result['interval']=[samples[249],samples[9749]]
        result['first_QGF2']=median(delta[::2])
        result['first_QGF3']=median(delta[1::2])
        omissions=[median(delta[:i]+delta[i+1:]) for i in range(len(delta))]
        result['leave_one_out']=[min(omissions),max(omissions)]
    return result


def chronology(events):
    names=[a for a,_ in events]
    times=[t for _,t in events]
    draws=[i for i,x in enumerate(names) if x.endswith(' drew secret')]
    assert times == sorted(times) and len(draws)==2
    indices=[names.index('observer request verified'),names.index('permit issued'),
             *draws,names.index('A derived C'),names.index('B derived C'),
             names.index('B opened')]
    assert all(times[b]>times[a] for a,b in zip(indices,indices[1:]))
    return [(times[i]-times[indices[0]])/1e6 for i in indices]


def observer(which,table):
    path=E/'observer'/which
    timings=load(path/'paired.json')
    assert digest(ROOT/'history/observer/PLAN.md')==timings['plan_sha256']
    assert len(timings['warmup'])==2
    blocks=timings['blocks']
    assert len(blocks)==12
    for i, arms in enumerate(blocks):
        a,b=arms['QGF2'],arms['QGF3']
        assert list(arms)[0]==('QGF2','QGF3')[i%2]
        assert a['pair']==b['pair']==('12','13','23')[i%3]
        assert a['n']==b['n']==(1,1063,4092)[(i+i//3)%3]
        assert a['digest']==b['digest']
        table.append([which,i+1,a['pair'],a['n'],list(arms)[0],
                      a['elapsed_ms'],b['elapsed_ms'],round(b['elapsed_ms']-a['elapsed_ms'],6),
                      round(b['release_ms']-a['release_ms'],6),round(b['handshake_ms']-a['handshake_ms'],6)])
    stats={}
    for metric in METRICS:
        result=paired(*[[b[a][metric] for b in blocks] for a in ('QGF2','QGF3')],True)
        saved=timings['summary'][metric]
        for key,source in [('delta','paired_difference'),('left','QGF2'),('right','QGF3')]:
            assert math.isclose(result[key],saved[source],abs_tol=1e-8)
        assert all(abs(a-b)<1e-8 for a,b in zip(result['interval'],saved['interval']))
        stats[metric]=result
    initial=load(E/'observer/initial/edge.json')
    final=load(path/'edge.json')
    def edge_count(data):
        return sum(row[f'expired_{actor}_opened'] for row in data['rows'] for actor in 'AB')
    assert not initial['strict'] and final['strict']
    assert edge_count(initial)==6 and edge_count(final)==0
    preselected=sum(v for row in final['rows'] for k,v in row.items() if k.startswith('preselected_'))
    assert preselected==6
    control=load(path/'order2.json')
    assert all(a['events'][0]=='A split C' and 'consent' in a['events'][1] for a in control)
    assert len(control)==6 and sum('operation refused' in a['events'] for a in control)==3
    cause=load(path/'causal.json')
    paths=cause['paths']
    assert Counter(row['mode'] for row in paths)=={k:3 for k in ['allow','clone','silent','decline','changed']}
    assert all(row['opened']==(row['mode'] in ['allow','clone']) for row in paths)
    chron=[chronology(row['events_ns']) for row in paths if row['opened']]
    assert all(not any(e.endswith(' drew secret') for e,_ in p['events_ns']) for p in paths if p['mode'] in ('silent','decline'))
    assert all(v['static_recovered'] and v['requests']==0 and v['distinct_keys'] for v in cause['prior'])
    assert len(cause['prior'])==3
    assert len(cause['interventions'])==6 and all(v['tag_failure'] and v['correct_key_authenticates'] for v in cause['interventions'])
    inter=load(path/'interop.json')
    assignments=Counter(x['js_roles'] for x in inter['positive'])
    assert len(assignments)==7 and set(assignments.values())=={3}
    assert all(x['expected']==x['observed'] for x in inter['negative'])
    assert len(inter['negative'])==258
    return dict(timing=stats,opened_chronologies_ms=chron,assignments=assignments,
                expected_adverse=len(inter['negative']),fixed_deadline_openings=edge_count(final),
                weakened_preselected_openings=preselected,pre_request_custody=len(cause['prior']))


def presence(which,grid):
    folder=E/'presence'/which
    result={}
    for release,key in [('release','v1'),('p1-v2','v2')]:
        p=load(folder/(release+'.json'))
        assert not p['physical']
        a=paired(*[[s[k]['elapsed_ms'] for s in p['timing']] for k in ('control','presence')])
        assert abs(a['delta']-p['median_delta_ms'])<1e-7
        result[key]=a
    counts={}
    for row in p['trials']:
        x=counts.setdefault(row['case'],[0,0])
        x[0]+=row['opened']
        x[1]+=1
    assert len(p['trials'])==40 and len(p['evidence_denials'])==58
    assert counts['remote copy']==counts['local copy']==[0,3]
    assert counts['fooled inspector']==[3,3]
    assert sum(x[0] for x in counts.values())==8
    rt=load(folder/'loopback.json')
    assert len(rt['samples'])==500
    result.update(trials=counts,rtt_ns=rt['baseline']['median_ns'],equivalent_m=rt['baseline']['median_ns']*299792458/2e9)
    assert abs(result['equivalent_m']-rt['baseline']['equivalent_m'])<1e-7
    z=load(folder/'vertices.json')
    c=z['controls']
    assert c['infeasible_v1'] and not c['infeasible_v2'] and c['compared']==1200
    assert c['two_fault_counts']==[[0,0,0],[0,0,1]]
    result['delayed_two_fault_control']=[c['two_fault_counts'][1][2],math.comb(8,2)]
    assert sum(v[2] for v in load(folder/'coverage.json')['counts'])==0
    if which==SERIES[0]:
        assert z==load(E/'presence'/SERIES[1]/'vertices.json')
        for s in z['sweeps']:
            for row in s['rows']:
                for k,nums in row['accepted'].items():
                    grid.append([s['seed'],row['stratum'],k,row['n'],*nums])
    return result


def continuity():
    path=E/'continuity/pilot'
    ledger=load(ROOT/'history/QGF3_Evidence_Ledger.json')['s1_pilot']
    assert digest(path/'copies.json')==ledger['scenarios_sha256']
    assert digest(path/'paired.json')==ledger['paired_sha256']
    S=load(path/'paired.json')
    C=load(path/'copies.json')
    assert not S['physical'] and not C['physical']
    table=S['rows']
    assert len(table)==6 and len(C['trials'])==24
    assert [x['pair'] for x in table]==ledger['pairs']
    for row in table:
        trial=row['arms']['S1']
        assert trial['opened'] and row['arms']['P1']['opened']
        assert sum(name=='S1 turn committed' for name,_ in trial['events'])==4
        chronology(trial['events'])
    out={}
    for phase in ['elapsed','release']:
        a=paired(*[[x['arms'][k][phase+'_ms'] for x in table] for k in ('P1','S1')])
        for x,y in zip(a['differences'],ledger[phase+'_differences_ms']):
            assert abs(x-y)<1e-6
        out[phase]=a
    counts=Counter((x['case'],x['cut'],x['at_b_opened']) for x in C['trials'])
    assert counts['remote',2,False]==counts['equivalent',2,True]==3
    assert counts['equivalent',1,True]==counts['equivalent',3,True]==1
    out['openings']=[list(k)+[v] for k,v in sorted(counts.items())]
    out['bytes']={arm:sorted(set(x['arms'][arm]['logical_bytes'] for x in table)) for arm in ['P1','S1']}
    return out


def bell():
    # Order 00,01,10,11. Fractions make the four calculations exact.
    phi=[[F(int(i in (0,3) and j in (0,3)),2) for j in range(4)] for i in range(4)]
    diagonal=[[phi[i][j]*int(i==j) for j in range(4)] for i in range(4)]
    mixed=[[F(int(i==j),4) for j in range(4)] for i in range(4)]
    reset=[[F(int(i==j and i<2),2) for j in range(4)] for i in range(4)]
    purity=lambda x: sum(x[i][j]*x[j][i] for i in range(4) for j in range(4))
    assert purity(reset)==F(1,2) and purity(mixed)==F(1,4)
    models=load(E/'presence/results/quantum.json')['bell']['models']
    out={}
    for name,rho in [('intact',phi),('transferred',phi),('measured_no_result',diagonal),
                     ('independent_replacement',reset),('visibility_0.0',mixed)]:
        prob=sum(phi[i][j]*rho[j][i] for i in range(4) for j in range(4))
        marginal=[[rho[i][j]+rho[i+2][j+2] for j in range(2)] for i in range(2)]
        assert marginal==[[F(1,2),0],[0,F(1,2)]]
        assert abs(float(prob)-models[name]['bell_probability'])<1e-12
        out[name]=str(prob)
    return out


def compute():
    n=check_sources()
    table=[['series','block','pair','bytes','first','qgf2_ms','qgf3_ms','delta_ms','release_delta_ms','handshake_delta_ms']]
    grid=[['seed','stratum','condition','n','initial','shifted','v2']]
    obs={k:observer(k,table) for k in SERIES}
    pres={k:presence(k,grid) for k in SERIES}
    def total(labels,condition):
        rr=[v for v in grid[1:] if v[1] in labels and v[2]==condition]
        return [sum(r[i] for r in rr) for i in [3,4,5,6]]
    geo={label:total([label],'honest') for label in ('inner','shell','near','far')}
    geo['inner_one_short']=total(['inner'],'shortest')
    assert geo['near']==geo['far']==[20000,0,0,0]
    geo['shell_refused_fraction']=1-geo['shell'][-1]/geo['shell'][0]
    geo['upper_iid_10000']=-math.expm1(math.log(.05)/10000)
    report=dict(sources=n,observer=obs,presence=pres,geometry=geo,continuity=continuity(),bell=bell())
    results={'summary.json':json.dumps(report,indent=2,ensure_ascii=False)+'\n'}
    for key,rows in [('blocks.csv',table),('geometry.csv',grid)]:
        output=io.StringIO()
        csv.writer(output,lineterminator='\n').writerows(rows)
        results[key]=output.getvalue()
    return results


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--write',action='store_true',help='Regenerate the derived tables.')
    opt=args.parse_args()
    if not __debug__:
        raise SystemExit('Run without -O to retain validation assertions.')
    for name,content in compute().items():
        target=ROOT/'results'/name
        if opt.write:
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(content.encode('utf8'))
        if target.read_text(encoding='utf8')!=content:
            raise SystemExit(f'Different result in {name}. Reference environment is CPython 3.13 on Windows.')
        print('PASS', name)
