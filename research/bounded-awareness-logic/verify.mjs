function buildReceipt(){
 const checks=[];function check(name,ok){if(!ok)throw Error(name);checks.push(name)}
 const p=["v",0],q=["v",1],T=["top"],F=["bot"],box=a=>["box",a],and=(a,b)=>["and",a,b],or=(a,b)=>["or",a,b],imp=(a,b)=>["imp",a,b],eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 function dep(a){switch(a[0]){case"v":case"top":case"bot":return 0;case"box":return 1+dep(a[1]);case"and":case"or":case"imp":return Math.max(dep(a[1]),dep(a[2]));default:throw Error("formula");}}
 const cap=(g,a,k)=>Number.isInteger(k)&&k>=0&&[...g,a].every(x=>dep(x)<=k);
 const iter=(a,d)=>{for(let i=0;i<d;i++)a=box(a);return a};
 function sat(m,w,a){switch(a[0]){case"v":return !!(m.val[a[1]]&(1<<w));case"top":return true;case"bot":return false;case"and":return sat(m,w,a[1])&&sat(m,w,a[2]);case"or":return sat(m,w,a[1])||sat(m,w,a[2]);case"imp":return !sat(m,w,a[1])||sat(m,w,a[2]);case"box":return m.R[w].every(u=>sat(m,u,a[1]));default:throw Error("formula");}}
 const ctx=(m,w,g)=>g.every(a=>sat(m,w,a));
 const persistent=(m,g)=>m.R.every((us,w)=>!ctx(m,w,g)||us.every(u=>ctx(m,u,g)));
 function node(r,g,a,...ps){return {r,g,a,ps}}
 function verify(n,k,guard){if(!cap(n.g,n.a,k)||!n.ps.every(s=>verify(s,k,guard)))return false;
  const {r,g,a,ps}=n;const same=s=>eq(s.g,g),one=ps.length===1&&same(ps[0]),two=ps.length===2&&ps.every(same),f=ps[0]?.a;
  switch(r){
   case"ax":return ps.length===0&&g.some(b=>eq(a,b));
   case"topI":return ps.length===0&&eq(a,T);
   case"andI":return two&&eq(a,and(ps[0].a,ps[1].a));
   case"andE1":case"andE2":return one&&f[0]==="and"&&eq(a,f[r==="andE1"?1:2]);
   case"orI1":case"orI2":return one&&a[0]==="or"&&eq(f,a[r==="orI1"?1:2]);
   case"impI":return ps.length===1&&a[0]==="imp"&&eq(ps[0].g,[a[1],...g])&&eq(ps[0].a,a[2]);
   case"impE":return two&&f[0]==="imp"&&eq(f[1],ps[1].a)&&eq(f[2],a);
   case"orE":return ps.length===3&&same(ps[0])&&f[0]==="or"&&eq(ps[1].g,[f[1],...g])&&eq(ps[2].g,[f[2],...g])&&eq(ps[1].a,a)&&eq(ps[2].a,a);
   case"boxI":return one&&eq(a,box(f))&&guard(g);
   case"boxE":return one&&eq(f,box(a));
   default:return false;
  }
 }
 const ax=(g,a)=>node("ax",g,a),top=g=>node("topI",g,T),yes=()=>true,no=()=>false;
 const deep=iter(p,3),badOr=node("orI1",[],or(T,deep),top([])),badImp=node("impI",[],imp(deep,T),top([deep]));
 check("over-cap disjunction refused",!verify(badOr,0,yes));
 check("over-cap implication refused",!verify(badImp,0,yes));
 check("unused over-cap context refused",!verify(top([deep]),0,yes));
 check("over-cap interior proof refused",!verify(node("boxE",[],T,node("boxI",[],box(T),top([]))),0,yes));
 check("guard false refuses introduction",!verify(node("boxI",[],box(T),top([])),1,no));
 let hierarchy=0;
 for(let d=1;d<=12;d++){let g=[p],pr=ax(g,p);for(let i=1;i<=d;i++)pr=node("boxI",g,iter(p,i),pr);
   if(dep(pr.a)!==d||!verify(pr,d,yes)||verify(pr,d-1,yes)||!verify(pr,d+2,yes))throw Error("hierarchy");hierarchy++;}
 check("exact cap boundary and monotonicity through depth twelve",hierarchy===12);
 let h=[T],a=top([]),b=node("boxI",h,box(T),ax(h,T)),g=h=>eq(h,[T]);
 let cut=node("impE",[],box(T),node("impI",[],imp(T,box(T)),b),a);
 check("cut derivability with nonmonotone guard via implication detour",verify(cut,1,g)&&!verify(node("boxI",[],box(T),top([])),1,g));
 const forms=[p,q,T,F,box(p),box(q),box(T),box(F),box(box(p)),and(p,q),or(p,q),imp(p,q),imp(box(p),q),and(box(p),box(q)),or(T,box(p))];
 const contexts=[[],...forms.map(a=>[a]),...forms.flatMap(a=>forms.map(b=>[a,b]))];
 let models=0,guardCases=0,worldChecks=0,proofChecks=0,equalityChecks=0;
 for(let x=0;x<2;x++)for(let y=0;y<2;y++)for(let v=0;v<4;v++)for(let z=0;z<4;z++){
  const m={R:[[0,...(x?[1]:[])],[1,...(y?[0]:[])]],val:[v,z]};models++;
  for(const a of forms)for(let w=0;w<2;w++){
    if(sat(m,w,box(a))&&!sat(m,w,a))throw Error("reflexivity soundness");
    if(!x&&!y){if(sat(m,w,box(a))!==sat(m,w,a))throw Error("equality modality");equalityChecks++;}
    worldChecks++;
  }
  const guard=g=>persistent(m,g);
  function test(pr){if(!verify(pr,3,guard))throw Error("valid generated proof refused");
    for(let w=0;w<2;w++)if(ctx(m,w,pr.g)&&!sat(m,w,pr.a))throw Error("unsound proof");proofChecks++;}
  for(const h of contexts){
    const ok=guard(h);guardCases++;
    test(top(h));
    for(const a of h){test(ax(h,a));test(node("andI",h,and(a,T),ax(h,a),top(h)));test(node("orI1",h,or(a,q),ax(h,a)));if(ok)test(node("boxI",h,box(a),ax(h,a)));if(a[0]==="box")test(node("boxE",h,a[1],ax(h,a)));}
    if(ok)test(node("boxI",h,box(T),top(h)));
  }
  const c=[and(p,q)],cp=ax(c,and(p,q));test(node("andE1",c,p,cp));test(node("andE2",c,q,cp));
  test(node("orI2",[q],or(p,q),ax([q],q)));
  const dis=[or(p,q)];test(node("orE",dis,T,ax(dis,or(p,q)),top([p,...dis]),top([q,...dis])));
  test(node("impI",[],imp(p,p),ax([p],p)));
  const h=[imp(p,q),p];test(node("impE",h,q,ax(h,imp(p,q)),ax(h,p)));
 }
 check("all two-world reflexive frames and two-atom valuations",models===64);
 check("reflexivity elimination across sample formulas",worldChecks===1920);
 check("equality modality collapses on equality frames",equalityChecks===480);
 check("all declared contexts evaluated for persistence",guardCases===15424);
 check("all generated rule witnesses pass semantic checks",proofChecks===156920);
 const m={R:[[0,1],[1]],val:[1,0]};
 check("reflexive frame without persistence refutes unguarded introduction",sat(m,0,p)&&!sat(m,0,box(p))&&!persistent(m,[p]));
 const nr={R:[[1],[1]],val:[2,0]};
 check("nonreflexive frame refutes elimination",sat(nr,0,box(p))&&!sat(nr,0,p));
 check("all-false guard refuses direct box-top witness",!verify(node("boxI",[],box(T),top([])),1,no));
 return {schema:"va-bal-corrected-depth/v1",checks_passed:checks.length,checks,hierarchy_cases:hierarchy,reflexive_models:models,context_persistence_checks:guardCases,formula_world_checks:worldChecks,generated_proof_checks:proofChecks,equality_frame_checks:equalityChecks,scope:"Exact finite proof-certificate and truth evaluation; general theorems and nonderivability argument in PROOF.md. One modal index in examples; no Lean compilation or full completeness claim."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
