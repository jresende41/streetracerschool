"""Validate and replace an owner-supplied Centrix snapshot locally. No web requests or deploy."""
import argparse,datetime,json,pathlib,math
p=argparse.ArgumentParser();p.add_argument('snapshot',type=pathlib.Path);p.add_argument('--confirmed-by-school',action='store_true');args=p.parse_args(); data=json.loads(args.snapshot.read_text());root=pathlib.Path(__file__).resolve().parents[1]
assert data['source']=='https://streetracer.centrix.app.br/'
seen=set(); now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
for x in data['events']:
 assert x['id'] not in seen;seen.add(x['id']);assert x['kind'] in ('curso','clinica');assert datetime.date.fromisoformat(x['date'])>=now.date();assert datetime.time.fromisoformat(x['start'])<datetime.time.fromisoformat(x['end']);assert isinstance(x['price'],(int,float)) and math.isfinite(x['price']) and x['price']>=0;assert x['url']=='https://streetracer.centrix.app.br/';assert all(isinstance(x[k],str) and 0<len(x[k])<=120 for k in ('id','title','city'))
data['consultedAt']=now.isoformat();data['verifiedLive']=args.confirmed_by_school;(root/'data/events.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');print('Snapshot local atualizado; nenhum deploy efetuado. Execute npm run build para regenerar o site.')
