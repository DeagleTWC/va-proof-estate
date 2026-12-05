function buildReceipt(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),neg=a=>[-a[0],a[1]],zero=()=>Q(0),sign=a=>a[0]>0n?1:a[0]<0n?-1:0,str=a=>a[1]===1n?String(a[0]):a.join("/");
 const mom=(j,e)=>Q(2,BigInt(2*j+e+1)*BigInt(2*j+e+3));
 const moment=(p,j,e)=>p.reduce((s,a,i)=>add(s,mul(a,mom(i+j,e))),zero());
 const inner=(p,q,e)=>q.reduce((s,a,j)=>add(s,mul(a,moment(p,j,e))),zero());
 const evalP=(p,x)=>p.reduceRight((s,a)=>add(mul(s,x),a),zero());
 const combine=(p,q,c)=>Array.from({length:Math.max(p.length,q.length)},(_,i)=>add(p[i]||zero(),mul(c,q[i]||zero())));
 const cases=[],checks=[];function check(n,v){if(!v)throw Error(n);checks.push(n)}
 for(const e of [0,1]){
  const ps=[];
  for(let m=0;m<=4;m++){
   let p=Array.from({length:m+1},(_,i)=>Q(i===m?1:0));
   for(const q of ps)p=combine(p,q,neg(div(inner(p,q,e),inner(q,q,e))));
   ps.push(p);
   check(`parity ${e}, degree ${m}: monic orthogonal polynomial`,p.length===m+1&&str(p[m])==="1"&&Array.from({length:m},(_,j)=>sign(moment(p,j,e))===0).every(Boolean)&&sign(moment(p,m,e))===1);
   // Find m+1 increasing rational X points with alternating signs, all in (0,1).
   const pts=[];let last=0;
   for(let i=1;i<2048;i++){const x=Q(i,2048),s=sign(evalP(p,x));if(s&&s!==last){pts.push(x);last=s;}if(pts.length===m+1)break}
   if(pts.length!==m+1)throw Error("insufficient sign samples");
   for(let k=0;k<=m;k++){
    let eps=zero(),r=p;
    if(k<m){eps=Q(1);for(let a=0;a<128;a++){r=combine(p,ps[k],eps);if(pts.every(x=>sign(evalP(r,x))===sign(evalP(p,x))))break;eps=div(eps,Q(2));}}
    const ms=Array.from({length:m+1},(_,j)=>moment(r,j,e));
    check(`parity ${e}, ${m} sign changes, first moment ${k}`,r.length===m+1&&str(r[m])==="1"&&pts.every((x,i)=>sign(evalP(r,x))===sign(evalP(p,x))&&(i===0||sign(evalP(r,x))!==sign(evalP(r,pts[i-1]))))&&ms.slice(0,k).every(x=>sign(x)===0)&&sign(ms[k])===1);
    cases.push({parity:e,sign_changes:m,first_nonzero_moment:k,transform_order:2*k+e,coefficients_low_to_high:r.map(str),perturbation:str(eps),sign_sample_X:pts.map(str),signs:pts.map(x=>sign(evalP(r,x))),moments:ms.map(str)});
   }
  }
 }
 check("every permitted order represented",cases.length===30);
 check("same sign count can have distinct first moments",cases.some(c=>c.parity===0&&c.sign_changes===4&&c.first_nonzero_moment===0)&&cases.some(c=>c.parity===0&&c.sign_changes===4&&c.first_nonzero_moment===4));
 check("altered moment claim refused",sign(moment([Q(1)],0,0))!==0);
 return {schema:"va-moment-cancellation/v1",checks_passed:checks.length,checks,exact_model_cases:cases.length,cases,scope:"Exact rational polynomial model witnesses, not elliptic newforms. General theorem and sharpness proof in PROOF.md."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
