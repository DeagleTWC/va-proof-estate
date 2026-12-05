function buildReceipt(){
 const checks=[];const check=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const subsets=Array.from({length:16},(_,i)=>i),C=(s,l)=>s&l,sub=(a,b)=>(a&b)===a;
 let fixed=0,changed=0,recovered=0,revoked=0;
 for(const s of subsets)for(const a of subsets)for(const b of subsets){
  const l=a&b,c=C(s,l);
  if(!sub(c,s)||C(c,l)!==c||C(C(s,a),b)!==C(C(s,b),a)||C(C(s,a),b)!==c)throw Error("fixed intersection");
  for(const t of subsets){
   if(sub(s,t)&&!sub(c,C(t,l)))throw Error("monotonicity");
   if(C(s|t,l)!==(c|C(t,l))||C(s&t,l)!==(c&C(t,l)))throw Error("distribution");
   if(sub(t,s)&&sub(t,l)&&!sub(t,c))throw Error("greatest subset");
  }
  fixed++;
  const old=C(s,a),fresh=C(s,b),retained=C(old,b);
  if(retained!==(old&fresh)||(fresh&~retained)!==(s&b&~a)||(old&~fresh)!==(s&a&~b))throw Error("changed snapshot");
  if((retained===fresh)!==sub(fresh,a))throw Error("fresh equality");
  if(sub(b,a)&&retained!==fresh)throw Error("tightening");
  changed++;if(fresh!==retained)recovered++;if(old&~fresh)revoked++;
 }
 check("all fixed masks: contraction, idempotence, commutation",fixed===4096);
 check("monotonicity and union/intersection distribution",fixed===4096);
 check("greatest admissible subset",fixed===4096);
 check("all changed-mask cases and exact loss/recovery identities",changed===4096);
 check("retained-only equality criterion and tightening implication",changed===4096);
 check("recovery and revocation both possible",recovered>0&&revoked>0);
 let mappings=0,qualified=0,represented=0;
 for(let n=0;n<256;n++){
  const f=Array.from({length:4},(_,i)=>(n>>(2*i))&3);mappings++;
  const law=f.every((v,s)=>sub(v,s))&&f.every((v,s)=>f.every((w,t)=>f[s|t]===(v|w)));
  const mask=f[3],repr=f.every((v,s)=>v===(s&mask));
  if(law!==repr)throw Error("representation");if(law)qualified++;if(repr)represented++;
 }
 check("fixed-mask characterization across all two-element set maps",mappings===256&&qualified===4&&represented===4);
 const topOnly=[0,0,0,3];check("idempotence alone does not characterize intersection",topOnly.every(v=>topOnly[v]===v)&&topOnly[1|2]!==(topOnly[1]|topOnly[2]));
 let capCases=0,allPass=0,aggregateFalsePass=0;
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++){
  const v=[a,b,c],pass=v.every(x=>x>=0),sum=v.reduce((x,y)=>x+y,0);if(pass&&sum<0)throw Error("sum necessity");capCases++;if(pass)allPass++;if(!pass&&sum>=0)aggregateFalsePass++;
 }
 check("nonnegative separate residuals imply nonnegative sum",capCases===125&&allPass===27);
 check("aggregate false passes exist",aggregateFalsePass>0);
 check("source counterexample 9 and -1",9-1>0&&![9,-1].every(x=>x>=0));
 const old=1,fresh=2,S=3;check("changed mask counterexample",C(C(S,old),fresh)===0&&C(S,fresh)===2);
 return {schema:"va-admissible-set-intersection/v1",checks_passed:checks.length,checks,fixed_snapshot_cases:fixed,changed_snapshot_cases:changed,changed_cases_with_recovery:recovered,changed_cases_with_revocation:revoked,two_element_set_maps:mappings,intersection_maps:represented,capacity_vector_cases:capCases,componentwise_passes:allPass,aggregate_false_passes:aggregateFalsePass,scope:"Exact finite set and integer residual witnesses; not a physical evolution or protected generator."};
}
console.log(JSON.stringify(buildReceipt(),null,2));
