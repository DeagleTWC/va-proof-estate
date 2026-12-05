function buildReceipt(){
 const checks=[];const check=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
 function q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<=0n)throw Error("denominator");let g=gcd(a,b);return[a/g,b/g]}
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>{let d=a[0]*b[1]-a[1]*b[0];return d<0n?-1:d>0n?1:0},str=a=>a[1]===1n?String(a[0]):a.join("/");
 // Six unit modes, amplitude 1/1000 each, rho=1/10, nu=1.
 // 1+x <= exp(x) <= 1/(1-x) for 0<=x<1, by nonnegative power series.
 const lo=mul(q(6,1000),q(11,10)),hi=mul(q(6,1000),q(10,9)),nu=q(1);
 check("exact analytic norm lower bound",str(lo)==="33/5000");
 check("exact analytic norm upper bound",str(hi)==="1/150");
 check("strict sufficient-class certificate",cmp(mul(q(8),hi),nu)<0);
 check("contraction factor bounded by 4/75",str(div(mul(q(8),hi),nu))==="4/75");
 check("pointwise ledger ceiling bounded by 1/5625",str(mul(q(4),mul(hi,hi)))==="1/5625");
 check("integrated supremum gradient bounded by 2/75",str(div(mul(q(4),hi),nu))==="2/75");
 let cases=0,admitted=0,boundary=0,outside=0;
 for(let v=1n;v<=12n;v++)for(let a=0n;a<=32n;a++)for(let b=1n;b<=16n;b++){
   const e=q(a,b),V=q(v),R=mul(q(2),e),factor=div(mul(q(8),e),V),image=add(e,div(mul(q(8),mul(e,e)),V));
   const c=cmp(factor,q(1));cases++;
   if(c<0){admitted++;if(cmp(image,R)>0||(a>0n&&cmp(image,R)>=0))throw Error("ball invariance");}
   else if(c===0){boundary++;if(cmp(image,R)!==0)throw Error("strict boundary");}
   else{outside++;if(cmp(image,R)<=0)throw Error("estimate classification");}
 }
 check("exact sufficient-bound arithmetic across parameter cases",cases===6336&&admitted+boundary+outside===cases);
 check("equality is not strict contraction",boundary>0&&cmp(div(mul(q(8),q(1,8)),q(1)),q(1))===0);
 check("zero data singleton ball invariant",cmp(add(q(0),mul(q(8),q(0))),q(0))===0);
 let responseCases=0;
 // squared form: r/(r^2-1/2)<=2 for r=sqrt(m), m>=1.
 for(let m=1n;m<=4096n;m++){if(m>(2n*m-1n)**2n)throw Error("heat response multiplier");responseCases++;}
 check("exact squared heat-response multiplier bound",responseCases===4096);
 // Rational Taylor enclosure of exp(1/10), 0..10 terms, tail bounded by geometric series.
 let partial=q(1),term=q(1),enclosures=[];
 for(let n=1;n<=10;n++){
  term=mul(term,q(1,10*n));partial=add(partial,term);
  let next=mul(term,q(1,10*(n+1))),tail=div(next,q(10*(n+2)-1,10*(n+2)));
  let upper=add(partial,tail);
  if(cmp(partial,q(11,10))<0||cmp(upper,q(10,9))>0||cmp(partial,upper)>=0)throw Error("Taylor enclosure");
  if(enclosures.length&&cmp(upper,enclosures[enclosures.length-1].upper)>0)throw Error("upper monotonicity");
  enclosures.push({lower:partial,upper});
 }
 check("ten exact Taylor enclosures refine the exponential certificate",enclosures.length===10);
 const eLast=enclosures[9];
 return {schema:"va-analytic-contraction/v1",checks_passed:checks.length,checks,parameter_cases:cases,parameter_class_counts:{admitted,boundary,outside},response_multiplier_cases:responseCases,taylor_enclosure_cases:10,example:{viscosity:"1",rho:"1/10",unit_modes:6,mode_amplitude:"1/1000",epsilon_lower:str(lo),epsilon_upper:str(hi),strict_threshold:"1/8",contraction_upper:"4/75",heat_ceiling_upper:"1/5625",integrated_gradient_upper:"2/75",refined_epsilon_lower:str(mul(q(6,1000),eLast.lower)),refined_epsilon_upper:str(mul(q(6,1000),eLast.upper))},scope:"Exact sufficient-condition arithmetic and exponential enclosures, not continuum simulation or proof by enumeration."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
