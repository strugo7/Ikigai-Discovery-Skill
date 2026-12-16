// Deploy only with Sites owner-only access and an R2 binding named BUCKET.
// The Sites gateway must authenticate requests and supply the identity header.
const PAGE = __PAGE__;
const MAX = 6 * 1024 * 1024;
const json = (value, status = 200) => new Response(JSON.stringify(value), {
  status, headers: {"content-type":"application/json; charset=utf-8","cache-control":"no-store","x-content-type-options":"nosniff"}
});
const schema = {type:"object",properties:{},additionalProperties:true};
const tools = [
  {name:"get_dashboard",annotations:{"readOnlyHint":true,"openWorldHint":false,"destructiveHint":false},description:"Read the owner's dashboard and revision.",inputSchema:{type:"object",properties:{}}},
  {name:"sync_dashboard",annotations:{"readOnlyHint":false,"openWorldHint":false,"destructiveHint":true},description:"Replace the dashboard projection after the master record has been saved and verified.",inputSchema:{type:"object",properties:{masterUrl:{type:"string"},expectedRevision:{type:"integer"},data:schema},required:["masterUrl","expectedRevision","data"]}},
  {name:"put_cv",annotations:{"readOnlyHint":false,"openWorldHint":false,"destructiveHint":false},description:"Store an authorized PDF or DOCX resume for private download.",inputSchema:{type:"object",properties:{filename:{type:"string"},base64:{type:"string"}},required:["filename","base64"]}}
];
const result = (x, error=false) => ({content:[{type:"text",text:JSON.stringify(x)}],isError:error});
function validUrl(s) {try {const u=new URL(s);return u.protocol==="https:"&&!u.username&&!u.password;}catch{return false;}}
function validData(d) {return d && typeof d==="object" && !Array.isArray(d) && ["he","en"].includes(d.language) && JSON.stringify(d).length < 250000;}
export default {
  async fetch(request, env) {
    const url = new URL(request.url), path = url.pathname;
    const owner = request.headers.get("oai-authenticated-user-id");
    if (!owner || !env.BUCKET) return json({error:"Authenticated private storage required"},403);
    const prefix = "users/" + encodeURIComponent(owner) + "/";
    const key = prefix + "dashboard.json";
    if (request.method==="GET" && path==="/") return new Response(PAGE,{headers:{"content-type":"text/html; charset=utf-8","cache-control":"no-store","x-content-type-options":"nosniff"}});
    if (request.method==="GET" && path==="/api/dashboard") {
      const obj=await env.BUCKET.get(key);
      return json(obj ? await obj.json() : {revision:0,data:{language:"he"}});
    }
    if (request.method==="GET" && /^\/api\/file\/[a-f0-9]{64}$/.test(path)) {
      const obj=await env.BUCKET.get(prefix+"cv/"+path.split("/").pop());
      if(!obj) return json({error:"File not found"},404);
      const meta=obj.customMetadata||{};
      return new Response(obj.body,{headers:{"content-type":meta.mime||"application/octet-stream","content-disposition":(url.searchParams.get("preview")==="1" && meta.mime==="application/pdf"?"inline":"attachment")+"; filename=\""+(meta.filename||"resume.pdf").replace(/[^a-zA-Z0-9._-]/g,"_")+"\"","cache-control":"no-store","x-content-type-options":"nosniff"}});
    }
    if(path!=="/mcp" || request.method!=="POST") return json({error:"Not found"},404);
    if (Number(request.headers.get("content-length")||0)>MAX) return json({error:"Request too large"},413);
    let body;
    try {const raw=await request.text();if(raw.length>MAX)return json({error:"Request too large"},413);body=JSON.parse(raw);} catch {return json({error:"Invalid JSON"},400);}
    const reply = value => json({jsonrpc:"2.0",id:body.id,result:value});
    const fail = message => json({jsonrpc:"2.0",id:body.id,error:{code:-32601,message}});
    if(body.method==="server/discover") return reply({supportedVersions:["2026-07-28"],capabilities:{tools:{}}});
    if(body.method==="initialize") return reply({protocolVersion:"2025-03-26",capabilities:{tools:{}},serverInfo:{name:"ikigai-control-center",version:"1.3.0"}});
    if(body.method==="notifications/initialized") return new Response(null,{status:202});
    if(body.method==="ping") return reply({});
    if(body.method==="tools/list") return reply({tools});
    if(body.method!=="tools/call") return fail("Method not found");
    const args=body.params?.arguments||{}, name=body.params?.name;
    try {
      if(name==="get_dashboard") {
        const obj=await env.BUCKET.get(key);
        return reply(result(obj ? await obj.json() : {revision:0,data:null}));
      }
      if(name==="sync_dashboard") {
        if(!validUrl(args.masterUrl)||!validData(args.data)||!Number.isInteger(args.expectedRevision)) return reply(result({error:"Invalid snapshot or master URL"},true));
        const old=await env.BUCKET.get(key), current=old ? await old.json() : {revision:0};
        if(current.masterUrl && current.masterUrl!==args.masterUrl) return reply(result({error:"Master record mismatch"},true));
        if(current.revision!==args.expectedRevision) return reply(result({error:"Revision conflict",revision:current.revision},true));
        const next={revision:current.revision+1,masterUrl:args.masterUrl,updatedAt:new Date().toISOString(),data:{...args.data,masterUrl:args.masterUrl}};
        const condition=old ? {"If-Match":old.httpEtag} : {"If-None-Match":"*"};
        const saved=await env.BUCKET.put(key,JSON.stringify(next),{onlyIf:new Headers(condition),httpMetadata:{contentType:"application/json"}});
        if(!saved) return reply(result({error:"Concurrent update; read again"},true));
        return reply(result({revision:next.revision,updatedAt:next.updatedAt}));
      }
      if(name==="put_cv") {
        if(typeof args.filename!=="string" || !/\.(pdf|docx)$/i.test(args.filename) || typeof args.base64!=="string" || args.base64.length>5500000) return reply(result({error:"Expected PDF or DOCX up to 4 MB"},true));
        let bytes;try {bytes=Uint8Array.from(atob(args.base64),c=>c.charCodeAt(0));}catch{return reply(result({error:"Invalid base64"},true));}
        const pdf=/\.pdf$/i.test(args.filename), magic=pdf ? [37,80,68,70] : [80,75,3,4];
        if(bytes.length>4*1024*1024 || !magic.every((v,i)=>bytes[i]===v)) return reply(result({error:"File type mismatch or size exceeded"},true));
        const hash=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",bytes)),b=>b.toString(16).padStart(2,"0")).join("");
        const mime=pdf?"application/pdf":"application/vnd.openxmlformats-officedocument.wordprocessingml.document";
        await env.BUCKET.put(prefix+"cv/"+hash,bytes,{customMetadata:{filename:args.filename.split(/[\\/]/).pop().slice(0,120),mime}});
        return reply(result({fileId:hash}));
      }
      return reply(result({error:"Unknown tool"},true));
    } catch {return reply(result({error:"Storage operation failed"},true));}
  }
};
