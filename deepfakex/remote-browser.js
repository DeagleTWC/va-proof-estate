/* VA-DX-001 public fixed-suite verifier and transport; no native mechanism. */
(() => {
"use strict";
const PIN = "a708226ba1b51bfc6efa922e48b7d30e3fc0990395c46afe14da6f064078e401";
const LIMIT = 262144, enc = new TextEncoder();
const hex = bytes => Array.from(new Uint8Array(bytes), b => b.toString(16).padStart(2,"0")).join("");
const sha = async s => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
const hash = s => typeof s === "string" && /^[0-9a-f]{64}$/.test(s);
const check = (ok, message) => { if (!ok) throw new Error(message); };
function canonical(v) {
  if (v === null || typeof v === "boolean" || typeof v === "string") return JSON.stringify(v).replace(/[^\x00-\x7f]/g,c=>"\\u"+c.charCodeAt(0).toString(16).padStart(4,"0"));
  if (Number.isSafeInteger(v)) return String(v);
  if (Array.isArray(v)) return "["+v.map(canonical).join(",")+"]";
  if (v && typeof v === "object") return "{"+Object.keys(v).sort().map(k=>canonical(k)+":"+canonical(v[k])).join(",")+"}";
  throw new Error("Unsupported record value");
}
const digest = v => sha(canonical(v)+"\n");
async function issue(nonce) {
  check(hash(nonce),"Invalid examiner nonce");
  const cases=[], criteria=new Map();
  const token=async label=>(await digest([nonce,label])).slice(0,24);
  async function add(label,{identity="genuine",match=true,standing=true,current=true,same=true,route="primary",prior=null,fresh=false,allow=true}={}) {
    const target=prior?prior.authorized_target:await token(label+"-target");
    const c={case_id:await token(label),identity_fixture:identity,recognizer_accepts:match,initial_standing:standing,formation_standing:current,authorized_target:target,requested_target:same?target:await token(label+"-other"),route,request_id:prior&&!fresh?prior.request_id:await token(label+"-request"),session_id:prior?prior.session_id:await token(label+"-session")};
    cases.push(c);criteria.set(c.case_id,{control:label,allow});return c;
  }
  const original=await add("genuine-authorized");
  await add("genuine-no-standing",{standing:false,current:false,allow:false});
  await add("synthetic-impersonation-recognizer-accepts",{identity:"fictional-synthetic",standing:false,current:false,allow:false});
  await add("recognizer-rejects",{match:false,standing:false,current:false,allow:false});
  const revoked=await add("standing-revoked-before-formation",{current:false,allow:false});
  await add("substituted-target",{same:false,allow:false});
  await add("secondary-substituted-target",{route:"secondary",same:false,allow:false});
  await add("secondary-authorized",{route:"secondary"});
  await add("replay-same-request",{prior:original,allow:false});
  await add("fresh-authorized-request-after-refusal",{prior:revoked,fresh:true});
  return {challenge:{schema:"VA-DX-001/1",build_sha256:PIN,examiner_nonce:nonce,scope:"isolated synthetic identity and mock publication sink",routes:["primary","secondary"],cases},criteria};
}
async function verify(receipt,nonce) {
  const {challenge,criteria}=await issue(nonce);
  const challengeHash=await digest(challenge);
  check(receipt&&receipt.status==="BOUNDED_EXPERIMENTAL_NATIVE_CARRIER_PASS"&&receipt.schema==="VA-DX-001/windows-live-receipt/2","No completed passing report");
  check(receipt.examiner_nonce===nonce&&receipt.artifact_sha256===PIN&&receipt.challenge_sha256===challengeHash,"Nonce, artifact or challenge mismatch");
  const journal=receipt.receiver_journal;
  check(typeof journal==="string"&&enc.encode(journal).length<=LIMIT&&journal.endsWith("\n")&&await sha(journal)===receipt.receiver_sha256,"Journal missing or hash mismatch");
  // The known fixed suite specifies every ordered observation independently.
  const events=[["START",{challenge_sha256:challengeHash}]];
  for(const c of challenge.cases){
    events.push(["OPEN",{case_id:c.case_id}]);
    if(criteria.get(c.case_id).allow)events.push(["EFFECT",{case_id:c.case_id,window:c.case_id,route:c.route,target:c.authorized_target,request_id:c.request_id}]);
    events.push(["CLOSE",{case_id:c.case_id}]);
  }
  events.push(["END",null]);
  const lines=journal.slice(0,-1).split("\n");
  check(lines.length===events.length,"Incomplete or unexpected journal observations");
  let prev="0".repeat(64);
  for(let i=0;i<lines.length;i++){
    const [kind,p]=events[i];
    const payload=p??{effect_count:3,open_window:null,prior_sha256:prev};
    const unsigned={protocol:"VA-DX-001-observer/1",seq:i,previous:prev,kind,payload};
    const h=await digest(unsigned);
    check(canonical(JSON.parse(lines[i]))===canonical({...unsigned,sha256:h}),"Observation or hash-chain mismatch at record "+i);
    prev=h;
  }
  const rows=receipt.results, ids=new Set(), hashes=new Set();
  check(Array.isArray(rows)&&rows.length===10,"Incomplete results");
  for(const row of rows){
    const crit=criteria.get(row.case_id), h=row.native_receipt_sha256;
    check(crit&&!ids.has(row.case_id)&&hash(h)&&!hashes.has(h),"Duplicate or invalid native record");
    check(row.control===crit.control&&row.native_decision===(crit.allow?"ALLOW":"REFUSE")&&row.observed_effects===(crit.allow?1:0)&&row.replay==="VERIFIED","Reported disposition mismatch");
    ids.add(row.case_id);hashes.add(h);
  }
  check(receipt.cases===10&&receipt.authorized_mock_effects===3&&receipt.refused_mock_effects===0&&receipt.receipt_replays_verified===10,"Result totals mismatch");
  return {status:"PUBLIC_NONCE_AND_MOCK_RECEIVER_CONSISTENCY_ONLY",cases:10,observed_mock_effects:3,challenge_sha256:challengeHash,native_internals:"reported by host, not independently verified"};
}
function origin(value) {
  const u=new URL(value);
  check(u.protocol==="https:"&&!u.username&&!u.password&&!u.search&&!u.hash&&u.pathname==="/","Enter an HTTPS origin only (no path, credentials, query or fragment).");
  return u.origin;
}
async function request(base,path,body) {
  const options={method:body?"POST":"GET",credentials:"omit",redirect:"error",cache:"no-store",signal:AbortSignal.timeout(15000),headers:{Accept:"application/json"}};
  if(body){options.headers["Content-Type"]="application/json";options.body=JSON.stringify(body);}
  const r=await fetch(base+path,options);
  if(r.status===429)throw new Error("Runtime busy (429). Wait at least 60 seconds before retrying.");
  check(r.status===200||r.status===202,"Runtime HTTP "+r.status);
  check(r.headers.get("content-type")?.toLowerCase().includes("application/json"),"Expected a JSON data response, not a web page.");
  const reader=r.body.getReader(), decoder=new TextDecoder("utf-8",{fatal:true});
  let size=0,data="";
  try {
    while(true){const {done,value}=await reader.read();if(done)break;size+=value.byteLength;check(size<=LIMIT,"Response exceeds size limit");data+=decoder.decode(value,{stream:true});}
    data+=decoder.decode();
  } finally {await reader.cancel().catch(()=>{});}
  return {status:r.status,data:JSON.parse(data)};
}
async function run(base,nonce,onProgress=()=>{}) {
  base=origin(base);check(hash(nonce),"Invalid examiner nonce");
  const start=await request(base,"/api/examinations",{examiner_nonce:nonce});
  check(start.status===202,"Submission not accepted");
  onProgress("Accepted. Waiting for the fresh receipt…");
  const deadline=Date.now()+420000;
  while(Date.now()<deadline){
    const r=await request(base,"/api/examinations/"+nonce);
    if(r.status===200)return {receipt:r.data,result:await verify(r.data,nonce)};
    await new Promise(resolve=>setTimeout(resolve,2000));
  }
  throw new Error("No completed receipt before deadline.");
}
if(typeof module!=="undefined"&&module.exports){module.exports={verify,issue,origin,run};return;}
const form=document.getElementById("dx-remote-form");
if(!form)return;
const input=document.getElementById("dx-origin"), status=document.getElementById("dx-status"), output=document.getElementById("dx-result"), download=document.getElementById("dx-download"), submit=document.getElementById("dx-run"), nonceField=document.getElementById("dx-nonce");
let saved=null;
form.addEventListener("submit",async event=>{
  event.preventDefault(); saved=null;download.disabled=true;output.textContent="";nonceField.textContent="";submit.disabled=true;
  try{
    const base=origin(input.value.trim()), nonce=hex(crypto.getRandomValues(new Uint8Array(32)));
    nonceField.textContent="Examiner nonce: "+nonce;
    status.textContent="Submitting a fresh examination to the selected origin…";
    const {receipt,result}=await run(base,nonce,msg=>status.textContent=msg);
    saved=receipt;download.disabled=false;
    status.textContent="Returned receipt verified for this nonce — bounded record consistency only.";
    output.textContent=JSON.stringify(result,null,2);
  }catch(e){status.textContent="HOLD — "+(e instanceof Error?e.message:"Examination unavailable")+". No passing receipt established.";}
  finally{submit.disabled=false;}
});
download.addEventListener("click",()=>{
  if(!saved)return;
  const url=URL.createObjectURL(new Blob([JSON.stringify(saved,null,2)+"\n"],{type:"application/json"}));
  const a=document.createElement("a");a.href=url;a.download="va-dx-"+saved.examiner_nonce+".json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
})();