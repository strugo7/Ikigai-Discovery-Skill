import {readFile} from 'node:fs/promises';
const template=await readFile(new URL('../skills/ikigai-discovery/assets/control-center/worker-template.js',import.meta.url),'utf8');
const source=template.replace('__PAGE__',JSON.stringify('<html></html>'));
const {default:worker}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
import assert from 'node:assert/strict';
const store=new Map();
const bucket={
 async get(k){let o=store.get(k);return o?{...o,body:o.value,json:async()=>JSON.parse(o.value)}:null},
 async put(k,value,opts={}){let old=store.get(k);let h=opts.onlyIf;if(h&&(h.get('if-none-match')==='*'&&old||h.get('if-match')&&h.get('if-match')!==old?.httpEtag))return null;let o={value,customMetadata:opts.customMetadata,httpEtag:'"'+Math.random()+'"'};store.set(k,o);return o}
};
const env={BUCKET:bucket};
async function req(path,body,owner='alice'){let headers=owner?{'oai-authenticated-user-id':owner}:{};return worker.fetch(new Request('https://example.test'+path,{method:body?'POST':'GET',headers,body:body?JSON.stringify(body):undefined}),env)}
async function call(name,args,owner){let r=await req('/mcp',{jsonrpc:'2.0',id:1,method:'tools/call',params:{name,arguments:args}},owner);return (await r.json()).result}
assert.equal((await req('/',null,'')).status,403);
assert.equal((await req('/')).status,200);
let a={masterUrl:'https://docs.google.com/document/d/example',expectedRevision:0,data:{language:'he',applications:[]}};
assert.equal((await call('sync_dashboard',a)).isError,false);
assert.equal((await call('sync_dashboard',a)).isError,true);
assert.equal((await call('sync_dashboard',{...a,expectedRevision:1,masterUrl:'https://example.org/other'})).isError,true);
assert.equal((await (await req('/api/dashboard',null,'bob')).json()).revision,0);
let cv=await call('put_cv',{filename:'test.pdf',base64:Buffer.from('%PDF-test').toString('base64')});
let id=JSON.parse(cv.content[0].text).fileId;
assert.match(id,/^[a-f0-9]{64}$/);
assert.equal((await req('/api/file/'+id)).status,200);
assert.equal((await req('/api/file/'+id,null,'bob')).status,404);
console.log('Worker authentication, isolation, revisions and CV transfer tests passed');
