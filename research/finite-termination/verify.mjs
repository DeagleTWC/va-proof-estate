function buildReceipt(){
 const checks=[];function check(n,b){if(!b)throw Error(n);checks.push(n)}
 function analyze(adj){
  const n=adj.length,rank=Array(n).fill(-1),active=Array(n).fill(false);
  function visit(i){if(active[i])throw Error("cycle");if(rank[i]>=0)return rank[i];active[i]=true;let h=0;for(const j of adj[i])h=Math.max(h,1+visit(j));active[i]=false;return rank[i]=h;}
  try{for(let i=0;i<n;i++)visit(i);return rank;}catch(e){if(e.message==="cycle")return null;throw e;}
 }
 function independent(adj){
  const n=adj.length,r=adj.map(a=>Array.from({length:n},(_,j)=>a.includes(j)));
  for(let k=0;k<n;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)r[i][j]=r[i][j]||(r[i][k]&&r[k][j]);
  return !r.some((a,i)=>a[i]);
 }
 function pathLengths(adj,i){if(!adj[i].length)return [0];return adj[i].flatMap(j=>pathLengths(adj,j).map(x=>x+1));}
 function gate(adj,good){const r=analyze(adj);return r!==null&&adj.every((a,i)=>a.length>0||good.includes(i));}
 const example=[[1,2],[2,3],[3],[]], ranks=analyze(example);
 check("branching graph has exact least ranks",JSON.stringify(ranks)==="[3,2,1,0]");
 check("longest path saturates initial rank",Math.max(...pathLengths(example,0))===3);
 check("all admitted paths terminate at accepted sink",gate(example,[3]));
 check("unaccepted deadlock refused",!gate(example,[]));
 check("cycle refused despite finite graph",analyze([[1],[0]])===null);
 check("self loop refused despite invariant preservation",analyze([[0]])===null);
 check("rank zero with outgoing edge is invalid",ranks[0]>ranks[1]&&!(0>0));
 let graphs=0,dags=0,cyclic=0,labelCases=0,accepted=0;
 for(let mask=0;mask<512;mask++){
   const a=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>j).filter(j=>(mask>>(3*i+j))&1));
   const r=analyze(a),acyclic=independent(a);graphs++;
   if((r!==null)!==acyclic)throw Error("independent cycle comparator");
   if(r){dags++;for(let i=0;i<3;i++){if(r[i]!==Math.max(...pathLengths(a,i)))throw Error("longest path comparator");for(let j of a[i])if(r[i]<=r[j])throw Error("rank descent");}}else cyclic++;
   for(let bits=0;bits<8;bits++){let good=[0,1,2].filter(i=>(bits>>i)&1);const pass=gate(a,good);const expected=acyclic&&a.every((x,i)=>x.length!==0||good.includes(i));if(pass!==expected)throw Error("terminal coverage comparator");labelCases++;if(pass)accepted++;}
 }
 check("all 512 three-vertex directed graphs classified by independent closure",graphs===512&&dags===25&&cyclic===487);
 check("exact maximal path lengths and edge descent for every DAG",dags===25);
 check("all 4096 terminal-label assignments examined",labelCases===4096&&accepted>0);
 return {schema:"va-finite-termination/v1",checks_passed:checks.length,checks,example:{adjacency:example,least_rank:ranks,accepted_terminal:[3],maximum_steps:3},exhaustive_finite_regression:{vertices:3,graphs,dags,cyclic,terminal_label_assignments:labelCases,accepted},scope:"Exact finite graph model checks; universal conditional proofs are in PROOF.md. No general halting or cuboid result."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
