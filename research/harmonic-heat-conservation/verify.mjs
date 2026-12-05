function buildReceipt(){
 const checks=[];function check(n,b){if(!b)throw Error(n);checks.push(n)}
 const key=k=>k.join(","),neg=k=>k.map(x=>-x),k2=k=>BigInt(k.reduce((s,x)=>s+x*x,0));
 const z=(r=0n,i=0n)=>[r,i],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>z(a[0]-b[0],a[1]-b[1]),scale=(a,b)=>z(a[0]*b,a[1]*b),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),conj=a=>z(a[0],-a[1]),sq=a=>a[0]**2n+a[1]**2n,real=(a,b)=>a[0]*b[0]+a[1]*b[1],dot=(k,v)=>v.reduce((s,a,j)=>add(s,scale(a,BigInt(k[j]))),z()),zero=a=>a[0]===0n&&a[1]===0n;
 const K=[[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,0,1],[0,1,1]].flatMap(k=>[k,neg(k)]),L=2n;
 const cross=(k,v)=>[k[1]*v[2]-k[2]*v[1],k[2]*v[0]-k[0]*v[2],k[0]*v[1]-k[1]*v[0]];
 function carrier(seed){let M=new Map();for(let j=0;j<K.length;j+=2){const k=K[j],r=cross(k,[seed+j+1,(seed*j+3)%7,(seed+2*j)%5]),i=cross(k,[(seed+j)%5,seed+2*j+1,(seed*j+2)%9]),v=r.map((a,h)=>z(BigInt(a),BigInt(i[h])));M.set(key(k),v);M.set(key(neg(k)),v.map(conj));}return M}
 function valid(M){return K.every(k=>{let v=M.get(key(k)),w=M.get(key(neg(k)));return !!v&&!!w&&zero(dot(k,v))&&v.every((a,j)=>zero(sub(a,conj(w[j]))));});}
 function nonlinear(M){return new Map(K.map(k=>{let S=[z(),z(),z()];for(const l of K){let m=k.map((x,j)=>x-l[j]),v=M.get(key(m));if(!v)continue;let f=dot(m,M.get(key(l)));S=S.map((a,j)=>add(a,mul(f,v[j])));}let d=dot(k,S);return [key(k),S.map((a,j)=>{let p=sub(scale(a,L),scale(d,(L/k2(k))*BigInt(k[j])));return z(p[1],-p[0]);})]}));}
 const energyNumer=M=>K.reduce((s,k)=>s+M.get(key(k)).reduce((a,x)=>a+sq(x),0n),0n);
 const dissNumer=M=>K.reduce((s,k)=>s+k2(k)*M.get(key(k)).reduce((a,x)=>a+sq(x),0n),0n);
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};const frac=(a,b)=>{let g=gcd(a,b);return String(a/g)+(b/g===1n?"":"/"+String(b/g))};
 let cases=0,transfers=0,sample=null,tamper=false;
 for(let seed=1;seed<=32;seed++){const M=carrier(seed),N=nonlinear(M);if(!valid(M)||!valid(N))throw Error("carrier constraint");let pairings=K.map(k=>M.get(key(k)).reduce((s,a,j)=>s+real(a,N.get(key(k))[j]),0n));if(pairings.reduce((a,b)=>a+b,0n)!==0n)throw Error("nonlinear cancellation");if(pairings.some(x=>x!==0n))transfers++;
 for(let nu=1n;nu<=3n;nu++)for(let b=1n;b<=4n;b++){let a=1n,den=2n*L*b;let F=new Map(K.map(k=>[key(k),N.get(key(k)).map((v,j)=>sub(v,scale(M.get(key(k))[j],L*nu*k2(k))))]));let endpoints=[-1n,1n].map(sign=>new Map(K.map(k=>[key(k),M.get(key(k)).map((v,j)=>add(scale(v,den),scale(F.get(key(k))[j],sign*a)))])));let [before,after]=endpoints;
 if(!valid(before)||!valid(after))throw Error("endpoint constraints");
 for(const k of K){let kk=key(k);for(let j=0;j<3;j++){if(!zero(sub(add(before.get(kk)[j],after.get(kk)[j]),scale(M.get(kk)[j],2n*den))))throw Error("midpoint");if(!zero(sub(sub(after.get(kk)[j],before.get(kk)[j]),scale(F.get(kk)[j],2n*a))))throw Error("exact step");}}
 let e0=energyNumer(before),e1=energyNumer(after),d=nu*dissNumer(M);if((e0-e1)*b!==2n*den*den*a*d||d<0n||e1>e0)throw Error("energy identity");cases++;
 if(seed===1&&nu===1n&&b===4n){sample={modes:K.length,dt:"1/4",viscosity:"1",energy_before:frac(e0,2n*den*den),energy_after:frac(e1,2n*den*den),heat_increment:frac(a*d,b),closure_residual:"0",nonlinear_mode_pairings_scaled:pairings.map(String),projection_scale:String(L)};tamper=(e0-e1)*b!==2n*den*den*(a*d+b);}
 }}
 check("all midpoint and nonlinear carriers transverse and conjugate symmetric",cases===384);
 check("nonlinear energy cancellation exact in all 32 carriers",cases===384);
 check("nonzero per-mode nonlinear energy transfer",transfers===32);
 check("all 384 exact midpoint equations and endpoint energy balances",cases===384);
 check("nonnegative heat and nonincreasing kinetic energy",cases===384);
 let shear=0;
 for(let m=1n;m<=8n;m++)for(let a=1n;a<=5n;a++)for(let b=1n;b<=5n;b++){let p=2n*b-a*m*m,q=2n*b+a*m*m;if(q*q-p*p!==8n*a*b*m*m||p*p>q*q)throw Error("linear shear identity");shear++;}
 check("200 exact shear amplification identities",shear===200);
 const bad=carrier(1);bad.delete(key(K[1]));check("missing conjugate refused",!valid(bad));const bad2=carrier(1);bad2.set(key(K[0]),[z(1n),z(),z()]);check("longitudinal mode refused",!valid(bad2));
 check("altered heat receipt rejected",tamper);
 // Two opposite unit shear modes: scalar endpoints 2 and 1, nu=dt=1.
 // Midpoint 3/2; each equation residual 1/2. Both energy defect and pairing are 3/2.
 const eBefore=4n,eAfter=1n,m2=3n,r2=2n*(1n-2n)+m2;
 const defect4=4n*(eAfter-eBefore)+2n*m2*m2,pair4=2n*m2*r2;
 check("nonzero equation residual gives exact nonzero closure defect",defect4===pair4&&defect4===6n);
 return {schema:"va-harmonic-heat-conservation/v1",checks_passed:checks.length,checks,midpoint_cases:cases,carrier_cases:32,nontrivial_transfer_carriers:transfers,shear_cases:shear,example:sample,scope:"Exact rational synthetic Galerkin midpoint witnesses constructed from a prescribed midpoint; not arbitrary-initial-data solver existence or physical calorimetry."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
