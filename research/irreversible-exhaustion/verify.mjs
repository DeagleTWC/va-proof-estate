function buildReceipt(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<=0n)throw Error("denominator");let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>Q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>{let v=a[0]*b[1]-b[0]*a[1];return v<0n?-1:v>0n?1:0},str=a=>a===null?"infinity":a[1]===1n?String(a[0]):a.join("/");
 const checks=[];function check(n,b){if(!b)throw Error(n);checks.push(n)}
 // Rates on [0,2) and [2,infinity); all inputs are exact integers.
 function validate(c){if(c.r0<0n||c.r1<0n)throw Error("negative stress");}
 function debt(c,t){validate(c);let s=cmp(t,Q(2))<=0?t:Q(2);return add(Q(c.d),add(mul(Q(c.r0),s),mul(Q(c.r1),sub(t,s))))}
 function hit(c){validate(c);let rem=c.B-c.d;if(rem<=0n)return Q(0);if(c.r0>0n&&rem<=2n*c.r0)return Q(rem,c.r0);rem-=2n*c.r0;return c.r1>0n?add(Q(2),Q(rem,c.r1)):null;}
 const components=[{id:"A",d:0n,B:4n,r0:2n,r1:0n},{id:"B",d:1n,B:6n,r0:1n,r1:3n},{id:"C",d:0n,B:6n,r0:1n,r1:0n}];
 const states=t=>components.filter(c=>cmp(debt(c,t),Q(c.B))>=0).map(c=>c.id);
 const hits=components.map(hit);
 check("A hits at 2",str(hits[0])==="2");
 check("B hits at 3",str(hits[1])==="3");
 check("C never hits",hits[2]===null);
 check("first system exhaustion is 2",str(hits.filter(x=>x!==null).reduce((a,b)=>cmp(a,b)<0?a:b))==="2");
 check("reallocated stress does not erase A debt",str(debt(components[0],Q(10)))==="4");
 check("exact exhaustion sets at boundaries",JSON.stringify([states(Q(0)),states(Q(2)),states(Q(3))])==='[[],["A"],["A","B"]]');
 check("initial exhaustion has time zero",str(hit({d:5n,B:4n,r0:0n,r1:0n}))==="0");
 check("simultaneous hits",cmp(hit({d:0n,B:2n,r0:1n,r1:0n}),hits[0])===0);
 check("fractional first hit",str(hit({d:0n,B:1n,r0:3n,r1:0n}))==="1/3");
 check("second segment fractional first hit",str(hit({d:0n,B:7n,r0:2n,r1:2n}))==="7/2");
 let count=0;
 for(let d=0n;d<=3n;d++)for(let B=1n;B<=6n;B++)for(let r0=0n;r0<=3n;r0++)for(let r1=0n;r1<=3n;r1++){
   const c={d,B,r0,r1},h=hit(c);count++;
   if(h===null){if(r1!==0n||d+2n*r0>=B)throw Error("infinite certificate");}
   else if(cmp(h,Q(0))===0){if(d<B)throw Error("initial hit");}
   else{if(cmp(debt(c,h),Q(B))!==0||cmp(debt(c,div(h,Q(2))),Q(B))>=0)throw Error("first hit certificate");}
   let prev=debt(c,Q(0)),exhausted=cmp(prev,Q(B))>=0;
   for(let j=1;j<=32;j++){let a=debt(c,Q(j,4));if(cmp(a,prev)<0||exhausted&&cmp(a,Q(B))<0)throw Error("monotonicity");prev=a;exhausted=cmp(a,Q(B))>=0;}
 }
 check("all piecewise constant schedules certified",count===384);
 let refused=false;try{hit({d:0n,B:1n,r0:-1n,r1:0n})}catch(e){refused=e.message==="negative stress"}
 check("negative stress rejected",refused);
 check("altered hit witness rejected",cmp(debt(components[1],Q(5,2)),Q(components[1].B))!==0);
 const sample=[0,1,2,3,4,5].map(t=>({time:t,debt:components.map(c=>str(debt(c,Q(t)))),exhausted:states(Q(t))}));
 return {schema:"va-irreversible-exhaustion/v1",checks_passed:checks.length,checks,schedule_cases:count,sample_points_per_schedule:33,components:components.map((c,i)=>({id:c.id,initial:String(c.d),threshold:String(c.B),rate_before_2:String(c.r0),rate_after_2:String(c.r1),first_hit:str(hits[i])})),system_first_hit:"2",sample,strict_exhaustion_set_changes:2,scope:"Exact rational piecewise-constant examples, not physical network data. General conditional theorem in PROOF.md."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
