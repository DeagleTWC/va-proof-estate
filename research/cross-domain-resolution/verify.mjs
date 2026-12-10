function buildReceipt(){
 const masks=Array.from({length:16},(_,i)=>i), orders=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 let cases=0,consistent=0,orderIndependent=0,stable=0,orderEvaluations=0,strictlyDistinct=0;
 for(const s of masks)for(const a of masks)for(const b of masks)for(const c of masks){
  const m=[a,b,c], p=s&a&b&c;
  let expected=0;for(let i=0;i<4;i++){const bit=1<<i;if([s,a,b,c].every(x=>(x&bit)!==0))expected|=bit;}
  cases++;if(p===expected)consistent++;else throw Error("membership");
  const results=orders.map(order=>order.reduce((x,i)=>x&m[i],s));orderEvaluations+=results.length;
  if(results.every(x=>x===p))orderIndependent++;else throw Error("order");
  if((p&a&b&c)===p)stable++;else throw Error("idempotence");
  if(new Set(m).size===3)strictlyDistinct++;
 }
 if(cases!==65536||consistent!==cases||orderIndependent!==cases||stable!==cases||orderEvaluations!==393216)throw Error("coverage");
 const example={candidate_mask:15,domain_masks:[7,11,13],result:15&7&11&13};
 if(example.result!==1||new Set(example.domain_masks).size!==3)throw Error("distinct-domain control");
 const changed={candidate_mask:3,old_masks:[1,3,3],new_masks:[2,3,3],old_result:1,new_result:2,old_survivors_only:0};
 if((3&1&3&3)!==changed.old_result||(3&2&3&3)!==changed.new_result||(1&2&3&3)!==changed.old_survivors_only)throw Error("changed condition control");
 return {schema:"va-cross-domain-resolution/v1",record:"023-S1",date:"2026-12-10",candidate_atoms:4,domain_masks:3,cases,consistent,order_independent:orderIndependent,repeated_resolution_stable:stable,order_evaluations:orderEvaluations,distinct_three_mask_cases:strictlyDistinct,contradictions_observed:cases-consistent,controls:{distinct_domains:example,changed_conditions:changed},scope:"Public-safe finite set examination of Record 023 equation (15); no protected NEW K execution or physical unification proof."};
}
console.log(JSON.stringify(buildReceipt(),null,2));
