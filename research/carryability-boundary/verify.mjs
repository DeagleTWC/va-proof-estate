function buildReceipt(){
 const checks=[];const check=(name,ok)=>{if(!ok)throw Error(name);checks.push(name)};
 const sig=x=>x<0?-1:x>0?1:0;
 const bind=(g,c)=>g.every(Boolean)&&c>0;
 const decide=(g,c)=>{
   const first=g.slice(0,5).findIndex(x=>!x);
   if(first!==-1)return ["receipt","invariant","standing","local-margin","capacity"][first];
   if(c<0)return "collapse";
   if(c===0)return "boundary";
   return g[5]?"bindable":"replay";
 };
 let cases=0,positive=0,nonpositive=0,signChecks=0,capacityOnlyCounterexamples=0,counts={};
 for(let mask=0;mask<64;mask++){
   const g=Array.from({length:6},(_,j)=>Boolean(mask&(1<<j)));
   for(const c of [-1,0,1]){
     const decision=decide(g,c),b=bind(g,c);cases++;
     counts[decision]=(counts[decision]||0)+1;
     if((decision==="bindable")!==b)throw Error("conjunction discrepancy");
     if(b)positive++;
     if(c<=0){if(b)throw Error("nonpositive carryability");nonpositive++;}
     if(g[4]&&c<=0&&!b)capacityOnlyCounterexamples++;
     for(const v of [-8,-2,-1,0,1,2,8]){
       if(decide(g,v)!==decide(g,sig(v))||bind(g,v)!==bind(g,sig(v)))throw Error("sign factorization");
       signChecks++;
     }
   }
 }
 check("all seven-gate truth/sign cases examined",cases===192);
 check("only the all-pass positive case binds",positive===1);
 check("all nonpositive carryability cases refused",nonpositive===128);
 check("positive capacity with nonpositive carryability never binds",capacityOnlyCounterexamples===64);
 check("sign quotient preserves every tested magnitude",signChecks===1344);
 const g=Array(6).fill(true);
 check("negative zero positive are distinct diagnostics under all other gates",new Set([-1,0,1].map(c=>decide(g,c))).size===3);
 check("zero and negative are equivalent only for binary binding",!bind(g,0)&&!bind(g,-1)&&bind(g,1));
 check("each non-carryability gate is independently necessary",g.every((_,i)=>!bind(g.map((v,j)=>j!==i),1)));
 check("zero boundary distinct from collapse",decide(g,0)==="boundary"&&decide(g,-1)==="collapse");
 check("earlier failed receipt takes precedence",decide([false,false,true,true,true,true],-1)==="receipt");
 check("capacity failure takes precedence over carryability",decide([true,true,true,true,false,true],-1)==="capacity");
 check("changed evidence can invalidate prior binding",bind(g,1)&&!bind(g,0)&&!bind(g.map((v,j)=>j!==2),1));
 return {schema:"va-carryability-boundary/v1",checks_passed:checks.length,checks,truth_sign_cases:cases,sign_factorization_checks:signChecks,positive_binding_cases:positive,nonpositive_refusals:nonpositive,positive_capacity_nonpositive_cases:capacityOnlyCounterexamples,diagnostic_counts:counts,scope:"Exact abstract public consequence predicate. Synthetic signs; no computation of protected carryability."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
