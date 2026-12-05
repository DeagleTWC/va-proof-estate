function buildReceipt(){
  const checks=[];
  const assert=(name,pass)=>{if(!pass)throw Error(name);checks.push(name)};
  const isqrt=n=>{if(n<0n)throw Error("negative");let a=0n,b=n+1n;while(b-a>1n){let m=(a+b)/2n;if(m*m<=n)a=m;else b=m;}return a};
  const sq=n=>n>=0n&&isqrt(n)**2n===n;
  const sf=n=>{let r=1n,N=n;for(let p=2n;p*p<=N;p++){while(N%(p*p)===0n){N/=p*p;r*=p;}}return [N,r]};
  const brick=[44n,117n,240n];
  const faces=[[44n,117n,125n],[44n,240n,244n],[117n,240n,267n]];
  const rows=faces.map(([u,v,w],i)=>{
    const label=`face ${i+1}: `,N=u*v/2n,x=u*(w+u)/2n,y=u*x;
    const [n,r]=sf(N);
    assert(label+"right triangle and exact area",u*u+v*v===w*w&&2n*N===u*v);
    assert(label+"canonical curve point",x>N&&y>0n&&y*y===x*x*x-N*N*x);
    assert(label+"inverse leg and hypotenuse identities",u*y===x*x-N*N&&v*y===2n*N*x&&w*y===x*x+N*N);
    assert(label+"squarefree scale",N===n*r*r&&sf(n)[1]===1n);
    assert(label+"normalized point on squarefree curve",y*y===x*x*x-n*n*x*r**4n);
    return {legs:[u,v,w].map(String),area:String(N),squarefree_area:String(n),scale:String(r),point:[String(x),String(y)],normalized_point:[`${x}/${r*r}`,`${y}/${r**3n}`]};
  });
  const [A,B,C]=rows.map(x=>BigInt(x.area));
  const [a,b,c]=brick;
  assert("area triple reconstructs shared edges",2n*A*B===a*a*C&&2n*A*C===b*b*B&&2n*B*C===c*c*A);
  const sum=a*a+b*b+c*c;
  assert("brick is not perfect",!sq(sum));
  assert("three congruent areas need not be compatible: 6,6,6",!sq(12n));
  assert("reject altered curve point",(BigInt(rows[0].point[1])+1n)**2n!==BigInt(rows[0].point[0])**3n-A*A*BigInt(rows[0].point[0]));
  return {schema:"va-congruent-face-correspondence/v1",checks_passed:checks.length,checks,brick:brick.map(String),faces:rows,body_diagonal_squared:String(sum),body_diagonal_integral:false,negative_control_area_triple:["6","6","6"],scope:"Exact example and negative controls; general correspondence is proved in PROOF.md, not by the tests."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
