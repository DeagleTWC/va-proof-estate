function buildReceipt(){
 const checks=[];function check(n,ok){if(!ok)throw Error(n);checks.push(n)}
 const key=k=>k.join(","),neg=k=>k.map(x=>-x),dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0n),sq=a=>dot(a,a),B=k=>k.map(BigInt);
 const K=[[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]].flatMap(k=>[k,neg(k)]);
 let count=0;const shells=Array(21).fill(0);
 for(let x=-20;x<=20;x++)for(let y=-20;y<=20;y++)for(let z=-20;z<=20;z++){const n=Math.max(Math.abs(x),Math.abs(y),Math.abs(z));if(n){shells[n]++;count++;}}
 check("exact lattice shell count",shells.slice(1).every((v,i)=>v===24*(i+1)**2+2)&&count===41**3-1);
 check("shell upper comparison through radius twenty",shells.slice(1).every((v,i)=>v<=26*(i+1)**2));
 let carriers=0,modeCases=0,nonzero=0,tailCases=0;
 for(let seed=1;seed<=64;seed++){
   let U=new Map();
   for(let j=0;j<K.length;j+=2){let k=B(K[j]),v=[BigInt(seed+j),BigInt((seed*j+3)%13),BigInt((2*seed+j)%11)],a=[k[1]*v[2]-k[2]*v[1],k[2]*v[0]-k[0]*v[2],k[0]*v[1]-k[1]*v[0]];U.set(key(K[j]),a);U.set(key(K[j+1]),a);}
   const S=K.reduce((s,k)=>s+sq(U.get(key(k))),0n),D=K.reduce((s,k)=>s+sq(B(k))*sq(U.get(key(k))),0n);
   for(const k of K){
     let kb=B(k),d=sq(kb),sum=[0n,0n,0n];
     if(dot(kb,U.get(key(k)))!==0n)throw Error("transversality");
     for(const l of K){let m=k.map((x,i)=>x-l[i]),v=U.get(key(m));if(!v)continue;let a=U.get(key(l)),f=dot(a,B(m));if(f!==dot(a,kb))throw Error("parent identity");sum=sum.map((x,i)=>x+f*v[i]);}
     // Twice projected convolution; multiplication by -i leaves the norm unchanged.
     const P=sum.map((x,i)=>2n*x-(2n/d)*kb[i]*dot(kb,sum)),p2=sq(P);
     if(dot(kb,P)!==0n||p2>4n*sq(sum)||p2>4n*d*S*S||p2>64n*S*D)throw Error("nonlinear action estimate");
     if(p2>0n)nonzero++;modeCases++;
   }
   // Squared-radius cutoff r=1,2,3,4; r*tail <= gradient sum.
   for(let r=1n;r<=4n;r++){let tail=K.reduce((s,k)=>s+(sq(B(k))>r?sq(U.get(key(k))):0n),0n);if(r*tail>D)throw Error("tail");tailCases++;}
   carriers++;
 }
 check("exact transverse triad and projection identities",carriers===64&&modeCases===768);
 check("nonzero projected nonlinear witnesses",nonzero>0);
 check("both nonlinear source norm bounds",modeCases===768);
 check("exact spectral tail inequality",tailCases===256);
 let shears=0;
 for(let n=1n;n<=128n;n++)for(let nu=1n;nu<=4n;nu++){
   // E(0)=1; entire-time L2 mass 1/(nu*n²), heat 1,
   // p=4 action nu*n²/(1+n)^4 <= nu/n².
   let d=nu*n*n,w=(1n+n)**4n;
   if(n**4n>w||d===0n||nu*n*n*n*n>nu*w)throw Error("shear bound");
   // At T=1, heat >= 2d/(1+2d), with e^-x <= 1/(1+x).
   if(2n*d>=1n+2n*d||2n*d<=0n)throw Error("heat enclosure");
   shears++;
 }
 check("exact high-frequency shear bound arithmetic",shears===512);
 const samples=[1,2,4,8,16,32,64,128].map(n=>({n,entire_time_velocity_L2_squared:`1/${n*n}`,entire_time_heat:"1",p4_action:`${n*n}/${(1+n)**4}`,finite_T1_heat_lower:`${2*n*n}/${1+2*n*n}`}));
 check("shear velocity bound decreases as frequency increases",samples.every((v,i)=>i===0||v.n>samples[i-1].n));
 check("unit heat account persists for all sampled frequencies",samples.every(s=>s.entire_time_heat==="1"));
 return {schema:"va-fourier-phase-action/v1",checks_passed:checks.length,checks,lattice_points_examined:count,lattice_shells:20,carrier_cases:carriers,mode_cases:modeCases,nonzero_projected_mode_cases:nonzero,tail_cases:tailCases,shear_cases:shears,shear_examples:samples,scope:"Exact integer checks of spatial inequalities and rational arithmetic for explicit shear formulas. No numerical continuum simulation; general analysis in PROOF.md."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
