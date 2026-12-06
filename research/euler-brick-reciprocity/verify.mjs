function buildReceipt(){
  const checks=[];
  function check(name,pass){if(!pass)throw Error(name);checks.push(name);}
  function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
  const gcd3=([a,b,c])=>gcd(gcd(a,b),c), eq=(a,b)=>a.every((x,i)=>x===b[i]), T=([a,b,c])=>[b*c,a*c,a*b], P=a=>{const g=gcd3(a);return a.map(x=>x/g);};
  const sq=([a,b,c])=>a*a+b*b+c*c;
  function faceSquares([a,b,c]){return [a*a+b*b,a*a+c*c,b*b+c*c];}
  const a=[44n,117n,240n],d=[125n,244n,267n],raw=T(a),g=gcd3(raw),b=P(raw),e=[a[2]*d[0]/g,a[1]*d[1]/g,a[0]*d[2]/g];
  check("original primitive",gcd3(a)===1n);
  check("original three face squares",eq(faceSquares(a),d.map(x=>x*x)));
  check("product transform",eq(raw,[28080n,10560n,5148n]));
  check("normalization divisor",g===12n);
  check("pairwise gcd identity",g===gcd(a[0],a[1])*gcd(a[0],a[2])*gcd(a[1],a[2]));
  check("derived primitive edges",eq(b,[2340n,880n,429n])&&gcd3(b)===1n);
  check("derived three face squares",eq(faceSquares(b),e.map(x=>x*x)));
  check("raw double transform",eq(T(raw),a.map(x=>x*a[0]*a[1]*a[2])));
  check("primitive double transform",eq(P(T(b)),a));
  check("original space square bracket",270n**2n<sq(a)&&sq(a)<271n**2n);
  check("derived space square bracket",2536n**2n<sq(b)&&sq(b)<2537n**2n);
  check("derived body criterion",sq(raw)===g*g*sq(b));
  check("altered diagonal rejected",!eq(faceSquares(b),[e[0]**2n,e[1]**2n,(e[2]+1n)**2n]));
  for(const k of [2n,7n,31n])check("scale invariance "+k,eq(P(T(a.map(x=>k*x))),b));
  for(const p of [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]])check("permutation "+p.join(""),eq(P(T(p.map(i=>a[i]))),p.map(i=>b[i])));
  let tested=0;
  for(let i=1n;i<=20n;i++)for(let j=1n;j<=20n;j++)for(let k=1n;k<=20n;k++){let v=[i,j,k];if(gcd3(v)!==1n)continue;tested++;if(gcd3(T(v))!==gcd(i,j)*gcd(i,k)*gcd(j,k)||!eq(P(T(P(T(v)))),v))throw Error("primitive regression");}
  check("all primitive triples in [1,20]^3: gcd and involution",tested>0);
  return {schema:"va-euler-brick-reciprocity/v1",checks_passed:checks.length,checks,primitive_triples_regression:tested,original:{edges:a.map(String),face_diagonals:d.map(String),space_square:String(sq(a)),space_square_bracket:["270","271"]},derived:{raw_edges:raw.map(String),normalization_divisor:String(g),edges:b.map(String),face_diagonals:e.map(String),space_square:String(sq(b)),space_square_bracket:["2536","2537"]},scope:"Exact example and bounded regression; the general theorems follow from PROOF.md."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
