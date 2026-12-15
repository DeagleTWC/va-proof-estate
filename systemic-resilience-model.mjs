// Public derivative of Records 023-S1/S2/S3/S4; no protected construction.
export const choices=["Hold","A · essential","B · essential","A · expanded","B · expanded"];
export const orgs=[{"name":"Care network","unit":[2,1,1],"benefit":[4,9]},{"name":"Energy operator","unit":[1,2,1],"benefit":[5,11]},{"name":"Logistics network","unit":[1,1,2],"benefit":[3,8]}];
export const presets={
  "balanced": {
    "title": "Balanced continuation",
    "plan": [
      1,
      2,
      1
    ],
    "capacity": [
      [
        8,
        7,
        7
      ],
      [
        8,
        7,
        7
      ]
    ],
    "available": [
      true,
      true
    ],
    "authority": [
      3,
      3,
      3
    ],
    "share": 75
  },
  "incentives": {
    "title": "Local incentives / shared overload",
    "plan": [
      3,
      3,
      3
    ],
    "capacity": [
      [
        8,
        7,
        7
      ],
      [
        8,
        7,
        7
      ]
    ],
    "available": [
      true,
      true
    ],
    "authority": [
      3,
      3,
      3
    ],
    "share": 100
  },
  "concentration": {
    "title": "Concentration without overload",
    "plan": [
      1,
      1,
      1
    ],
    "capacity": [
      [
        10,
        10,
        10
      ],
      [
        10,
        10,
        10
      ]
    ],
    "available": [
      true,
      true
    ],
    "authority": [
      3,
      3,
      3
    ],
    "share": 75
  },
  "cyber": {
    "title": "Evidence withdrawn",
    "plan": [
      1,
      2,
      1
    ],
    "capacity": [
      [
        8,
        7,
        7
      ],
      [
        8,
        7,
        7
      ]
    ],
    "available": [
      false,
      true
    ],
    "authority": [
      3,
      3,
      3
    ],
    "share": 100
  },
  "authority": {
    "title": "Independent authority removal",
    "plan": [
      1,
      2,
      1
    ],
    "capacity": [
      [
        8,
        7,
        7
      ],
      [
        8,
        7,
        7
      ]
    ],
    "available": [
      true,
      true
    ],
    "authority": [
      2,
      3,
      3
    ],
    "share": 75
  },
  "capacity": {
    "title": "Changed infrastructure capacity",
    "plan": [
      1,
      2,
      1
    ],
    "capacity": [
      [
        2,
        7,
        7
      ],
      [
        8,
        7,
        7
      ]
    ],
    "available": [
      true,
      true
    ],
    "authority": [
      3,
      3,
      3
    ],
    "share": 75
  }
};
export function evaluate(plan,c){
  if(!Array.isArray(plan)||plan.length!==3||plan.some(v=>!Number.isInteger(v)||v<0||v>4)||!c||!Array.isArray(c.capacity)||c.capacity.length!==2||c.capacity.some(row=>!Array.isArray(row)||row.length!==3||row.some(v=>!Number.isInteger(v)||v<0||v>20))||!Array.isArray(c.available)||c.available.length!==2||c.available.some(v=>typeof v!=="boolean")||!Array.isArray(c.authority)||c.authority.length!==3||c.authority.some(v=>!Number.isInteger(v)||v<0||v>3)||!Number.isInteger(c.share)||c.share<50||c.share>100)throw Error("Invalid fixture");
  const used=[[0,0,0],[0,0,0]],loads=[0,0],local=[],reasons=[];let benefit=0;
  plan.forEach((v,i)=>{
    if(v===0){local.push({org:i,pass:true,reasons:[]});return}
    const p=(v-1)%2,n=v<=2?1:2,why=[];
    if(!c.available[p])why.push("EVIDENCE");
    if(!(c.authority[i]&(1<<p)))why.push("AUTHORITY");
    orgs[i].unit.forEach((u,j)=>{used[p][j]+=u*n;if(u*n>c.capacity[p][j])why.push("LOCAL_CAPACITY_"+j)});
    loads[p]+=n;benefit+=orgs[i].benefit[n-1];
    local.push({org:i,pass:why.length===0,reasons:why});
    why.forEach(k=>reasons.push("ORG"+i+"_"+k));
  });
  const remaining=c.capacity.map((row,p)=>row.map((v,j)=>v-used[p][j]));
  remaining.forEach((row,p)=>row.forEach((v,j)=>{if(v<0)reasons.push("SHARED_CAPACITY_"+p+"_"+j)}));
  const total=loads[0]+loads[1];
  if(total&&100*Math.max(...loads)>c.share*total)reasons.push("CONCENTRATION");
  return {plan:[...plan],local,used,remaining,loads,benefit,localPass:local.every(x=>x.pass),admissible:reasons.length===0,reasons};
}

export function alternatives(c){
  const out=[];for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let d=0;d<5;d++){const r=evaluate([a,b,d],c);if(r.admissible)out.push(r)}
  return out.sort((a,b)=>b.benefit-a.benefit||a.plan.join("").localeCompare(b.plan.join("")));
}

export function continuation(previous,plan,c,fresh=false){
  const current=evaluate(plan,c);
  if(!current.admissible)return {status:"REFUSE",current};
  if(fresh)return {status:"NEW_CANDIDATE",current};
  if(!previous||previous.status!=="CONTINUE"||previous.current.plan.some((v,i)=>v!==plan[i]))return {status:"REQUIRES_NEW_FORMATION",current};
  return {status:"CONTINUE",current};
}

export function initial(plan,c){const current=evaluate(plan,c);return {status:current.admissible?"CONTINUE":"REFUSE",current}}

export function oracle(plan,c){
  const active=plan.map((v,i)=>({v,i,p:(v-1)%2,n:v>2?2:1})).filter(x=>x.v);
  if(active.some(x=>!c.available[x.p]||Math.floor(c.authority[x.i]/(2**x.p))%2===0))return false;
  for(let p=0;p<2;p++)for(let j=0;j<3;j++){
    if(active.filter(x=>x.p===p).reduce((sum,x)=>sum+orgs[x.i].unit[j]*x.n,0)>c.capacity[p][j])return false;
  }
  const all=active.reduce((s,x)=>s+x.n,0);
  for(let p=0;p<2;p++)if(active.filter(x=>x.p===p).reduce((s,x)=>s+x.n,0)*100>all*c.share)return false;
  return true;
}

export function verify(){
  let cases=0,admitted=0,localOnly=0,concentrationOnly=0,conservation=0;
  for(const caps of [[[8,7,7],[8,7,7]],[[3,4,5],[7,6,5]],[[10,10,10],[10,10,10]]])
  for(let live=0;live<4;live++)for(let auth=0;auth<64;auth++)for(const share of [50,75,100]){
    const c={capacity:caps,available:[!!(live&1),!!(live&2)],authority:[auth&3,(auth>>2)&3,(auth>>4)&3],share};
    let count=0;
    for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let d=0;d<5;d++){
      const p=[a,b,d],r=evaluate(p,c);cases++;
      if(r.admissible!==oracle(p,c))throw Error("Oracle disagreement");
      if(r.admissible){admitted++;count++}
      if(r.localPass&&!r.admissible)localOnly++;
      if(r.reasons.length===1&&r.reasons[0]==="CONCENTRATION")concentrationOnly++;
      for(let k=0;k<2;k++)for(let j=0;j<3;j++){if(r.remaining[k][j]+r.used[k][j]!==caps[k][j])throw Error("Accounting failure");conservation++}
    }
    const alt=alternatives(c);if(alt.length!==count||alt.some((x,i)=>!x.admissible||(i&&x.benefit>alt[i-1].benefit)))throw Error("Alternative enumeration");
  }
  const results={};
  for(const [k,c] of Object.entries(presets)){
    const r=evaluate(c.plan,c);results[k]={admissible:r.admissible,localPass:r.localPass,reasons:r.reasons,alternatives:alternatives(c).length};
    if(r.admissible!==(k==="balanced"))throw Error("Preset standing "+k);
  }
  const p=presets.balanced.plan,old=initial(p,presets.balanced),bad=continuation(old,p,presets.authority),restored=continuation(bad,p,presets.balanced),fresh=continuation(bad,p,presets.balanced,true);
  if(bad.status!=="REFUSE"||restored.status!=="REQUIRES_NEW_FORMATION"||fresh.status!=="NEW_CANDIDATE"||continuation(old,p,presets.balanced).status!=="CONTINUE"||continuation(old,[2,1,2],presets.balanced).status!=="REQUIRES_NEW_FORMATION")throw Error("Continuance");
  let invalid=0;for(const p of [[1,2,7],[1,2],["1",2,1]]){try{evaluate(p,presets.balanced)}catch(e){invalid++}}if(invalid!==3)throw Error("Invalid inputs");
  return {schema:"VA-SRO-1",scope:"exact synthetic public derivative; no native execution or external effect",configurations:3*4*64*3,candidates:cases,admitted,localOnly,concentrationOnly,conservationChecks:conservation,presets:results,continuanceControls:5,invalidControls:invalid,contradictions:0};
}
