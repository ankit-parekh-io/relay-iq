"""End-to-end behavioral contract review, including a terminal page."""
from api_agent import *
import uuid,base64,zlib
def run(*args):
    return json.loads(subprocess.check_output(args,text=True))
def review(actual):
    expected=[{'items':['Fix menu','Add docs'],'next':'p2','trace':'req-1'},
              {'items':[],'next':None,'trace':'req-2'}]
    return [f'page {i} / {k}' for i,row in enumerate(expected,1) for k,v in row.items()
            if k not in actual[i-1] or actual[i-1][k]!=v]
def main(live):
    pack='offline'
    if live:
        pack='relay-'+uuid.uuid4().hex[:9]
        subprocess.run(['meko-cli','create_datapack',pack],check=True)
        call(pack,'upload','DESIGN.md')
        call(pack,'add_memory','RelayIQ standards snake_case nullable_cursor request_identifier')
    baseline=run('node','sdk_agent.mts','baseline')
    api=run(sys.executable,'api_agent.py',pack)
    sdk=run('node','sdk_agent.mts',pack,*([] if live else [json.dumps(api['keys'])]))
    from server import page
    pages=[page(['Fix menu','Add docs'],'p2','req-1'),page([],None,'req-2')]
    def test(which):
        return json.loads(subprocess.check_output(['node','check.mts',which],input=json.dumps(pages),text=True))
    before,after=test('baseline'),test('integrated')
    failures=[review(before),review(after)]
    assert len(failures[0])==6 and not failures[1] and api['keys']==sdk['keys']
    ranks=[]
    if live:
        rank,note=recall(pack,PREFIX)
        sdk_rank,ack=recall(pack,'RelayIQ SDK17 generated ')
        assert json.loads(note)==api['keys'] and ack==' '.join(sdk['keys'])
        ranks=[rank,sdk_rank]
    report=dict(pack=pack,api=api,sdk=sdk,baseline=baseline,wire=pages,before=before,after=after,
                failures=failures,review_ranks=ranks,server=Path('server.py').read_text(),client=Path('client.mts').read_text())
    Path('live.json' if live else 'fixture.json').write_text(json.dumps(report,indent=2))
    print('RELAY='+base64.b64encode(zlib.compress(json.dumps(report).encode())).decode())
if __name__=='__main__':main('--live' in sys.argv)
