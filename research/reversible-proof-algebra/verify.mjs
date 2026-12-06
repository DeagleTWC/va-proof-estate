function buildReceipt(){
 const checks=[];function check(n,b){if(!b)throw Error(n);checks.push(n)}
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const I=[],T=(a,b)=>[a,b];
 function flat(a){if(typeof a==="string")return [a];if(!Array.isArray(a))throw Error("type");if(a.length===0)return [];if(a.length!==2)throw Error("tensor");return [...flat(a[0]),...flat(a[1])];}
 const ids=n=>Array.from({length:n},(_,i)=>i);
 function canon(a){return flat(a).reduceRight((b,x)=>T(x,b),I);}
 function arrow(a,b,p){const s=flat(a),t=flat(b);if(s.length!==t.length||p.length!==s.length||!eq([...p].sort((a,b)=>a-b),ids(s.length))||p.some((j,i)=>s[i]!==t[j]))throw Error("invalid typed permutation");return {a,b,p};}
 const id=a=>arrow(a,a,ids(flat(a).length));
 const structural=(a,b)=>arrow(a,b,ids(flat(a).length));
 const swap=(a,b)=>{let m=flat(a).length,n=flat(b).length;return arrow(T(a,b),T(b,a),[...ids(m).map(i=>i+n),...ids(n)]);};
 const compose=(f,g)=>{if(!eq(f.b,g.a))throw Error("composition type");return arrow(f.a,g.b,f.p.map(i=>g.p[i]));};
 const tensor=(f,g)=>arrow(T(f.a,g.a),T(f.b,g.b),[...f.p,...g.p.map(i=>i+f.p.length)]);
 const dag=f=>{let q=ids(f.p.length);f.p.forEach((j,i)=>q[j]=i);return arrow(f.b,f.a,q);};
 const norm=f=>arrow(canon(f.a),canon(f.b),f.p.slice());
 function perms(n){if(n===0)return [[]];let out=[];for(const p of perms(n-1))for(let i=0;i<n;i++)out.push([...p.slice(0,i),n-1,...p.slice(i)]);return out;}
 const same=(f,g)=>eq(f,g);
 const a="A",b="B",c="C",X=T(a,T(I,T(b,a))),Y=canon(X),cp=structural(X,Y);
 check("context flatten preserves repeated occurrences and removes unit",eq(flat(X),["A","B","A"])&&eq(canon(Y),Y));
 check("canonicalization is reversible",same(compose(cp,dag(cp)),id(X))&&same(compose(dag(cp),cp),id(Y)));
 const s=swap(a,a);
 check("same-type swap is not identity",!same(s,id(T(a,a)))&&!same(norm(s),norm(id(T(a,a)))));
 check("swap is its own inverse on equal atoms",same(compose(s,s),id(T(a,a))));
 check("associator round trip",same(compose(structural(T(a,T(b,c)),T(T(a,b),c)),structural(T(T(a,b),c),T(a,T(b,c)))),id(T(a,T(b,c)))));
 check("left and right unit maps invert",same(compose(structural(T(I,a),a),structural(a,T(I,a))),id(T(I,a)))&&same(compose(structural(T(a,I),a),structural(a,T(a,I))),id(T(a,I))));
 check("tensor dagger compatibility",same(dag(tensor(s,cp)),tensor(dag(s),dag(cp))));
 let permutationCases=0,compositionCases=0;
 for(let n=0;n<=6;n++){let obj=Array.from({length:n},()=>"A").reduceRight((t,x)=>T(x,t),I);let ps=perms(n);
  for(const p of ps){let f=arrow(obj,obj,p);if(!same(dag(dag(f)),f)||!same(compose(f,dag(f)),id(obj))||!same(compose(dag(f),f),id(obj))||!same(norm(norm(f)),norm(f)))throw Error("permutation law");permutationCases++;}
  if(n<=4)for(const p of ps)for(const q of ps){const f=arrow(obj,obj,p),g=arrow(obj,obj,q);if(!same(dag(compose(f,g)),compose(dag(g),dag(f)))||!same(norm(compose(f,g)),compose(norm(f),norm(g))))throw Error("composition law");compositionCases++;}
 }
 check("all permutations through six occurrences satisfy dagger and normalization",permutationCases===874);
 check("all ordered composition pairs through four occurrences",compositionCases===618);
 let typedCases=0;
 for(let n=0;n<=5;n++)for(let mask=0;mask<(1<<n);mask++){let src=ids(n).map(i=>(mask>>i)&1?"B":"A"),A=src.reduceRight((t,x)=>T(x,t),I);
   for(const p of perms(n)){let target=ids(n);p.forEach((j,i)=>target[j]=i);let labels=target.map(i=>src[i]),B=labels.reduceRight((t,x)=>T(x,t),I);
     let seq=ids(n),swaps=0;
     for(let j=0;j<n;j++){let k=seq.indexOf(target[j]);while(k>j){[seq[k-1],seq[k]]=[seq[k],seq[k-1]];k--;swaps++;}}
     const actual=ids(n).map(i=>seq.indexOf(i));
     if(!eq(actual,p)||!eq(seq.map(i=>src[i]),labels)||swaps>n*(n-1)/2)throw Error("generation");
     const f=arrow(A,B,actual);if(!same(compose(f,dag(f)),id(A)))throw Error("typed inverse");typedCases++;
   }
 }
 check("constructive generation by adjacent swaps for binary labels",typedCases===4283);
 function refuses(fn){try{fn();return false}catch(e){return true}}
 check("duplicate occurrence rejected",refuses(()=>arrow(T(a,a),T(a,a),[0,0])));
 check("label-changing occurrence map rejected",refuses(()=>arrow(T(a,b),T(a,b),[1,0])));
 check("incompatible intermediate type rejected",refuses(()=>compose(id(a),id(b))));
 check("resource deletion refused",refuses(()=>arrow(T(a,b),a,[0])));
 return {schema:"va-rpa-tensor-fragment/v1",checks_passed:checks.length,checks,permutation_cases:permutationCases,composition_cases:compositionCases,typed_generation_cases:typedCases,negative_controls:4,example:{source:"A tensor A",identity:[0,1],swap:[1,0],swap_squared:[0,1]},scope:"Occurrence-permutation semantics of the tensor/unit/symmetry fragment. Not a Coq compilation or full right-closed RPA completeness proof."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
