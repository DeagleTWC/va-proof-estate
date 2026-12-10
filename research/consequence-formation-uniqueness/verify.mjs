// Public mathematical witness model: finite acyclic relations, no native execution.
import assert from 'node:assert/strict';
const n=5, edges=[];
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
const counts={graphs:0,label_configurations:0,start_cases:0,exact_outcome_equivalence:0,local_to_global_equivalence:0,successful_uniqueness_equivalence:0,join_sufficient_checks:0,unique_success:0,refusal_only:0,ambiguous_outcome:0,mixed_refusal_and_success:0,multiple_histories_same_success:0,distinct_terminal_states_same_success:0,root_only_false_pass:0,terminal_paths_examined:0};
const bitcount=x=>{let c=0;while(x){x&=x-1;c++;}return c;};
function evaluate(adj, labels, paths){
 const masks=Array(n).fill(0), reach=Array(n).fill(0), local=Array(n).fill(true), actualJoin=Array(n).fill(true);
 for(let i=n-1;i>=0;i--){
   reach[i]=1<<i;
   if(!adj[i].length)masks[i]=1<<labels[i];
   for(const j of adj[i]){masks[i]|=masks[j];reach[i]|=reach[j];}
   for(let j=0;j<adj[i].length;j++)for(let k=j+1;k<adj[i].length;k++){
     const a=adj[i][j],b=adj[i][k];
     if(!(masks[a]&masks[b]))local[i]=false;
     if(!(reach[a]&reach[b]))actualJoin[i]=false;
   }
 }
 for(let i=0;i<n;i++){
   counts.start_cases++;
   const oracle=new Set(paths[i].map(p=>labels[p.at(-1)]));
   const terminalSet=new Set(paths[i].map(p=>p.at(-1)));
   const om=[...oracle].reduce((s,x)=>s|(1<<x),0);
   assert.equal(masks[i],om);counts.exact_outcome_equivalence++;
   const reachable=Array.from({length:n},(_,j)=>j).filter(j=>reach[i]&(1<<j));
   const hereditary=reachable.every(j=>local[j]);
   const unique=oracle.size===1;
   assert.equal(hereditary,unique);counts.local_to_global_equivalence++;
   const success=om===2||om===4; // 0 is refusal, 1 and 2 are distinct consequence labels.
   assert.equal(hereditary&&!(masks[i]&1),success);counts.successful_uniqueness_equivalence++;
   if(reachable.every(j=>actualJoin[j])){assert.equal(terminalSet.size,1);counts.join_sufficient_checks++;}
   if(success){counts.unique_success++;if(paths[i].length>1)counts.multiple_histories_same_success++;if(terminalSet.size>1)counts.distinct_terminal_states_same_success++;}
   else if(om===1)counts.refusal_only++;
   else {counts.ambiguous_outcome++;if(om&1)counts.mixed_refusal_and_success++;}
   if(adj[i].length>=2&&local[i]&&!unique)counts.root_only_false_pass++;
   counts.terminal_paths_examined+=paths[i].length;
 }
}
for(let g=0;g<2**edges.length;g++){
 const adj=Array.from({length:n},()=>[]);
 edges.forEach(([a,b],k)=>{if(g&(1<<k))adj[a].push(b);});
 // Independent explicit path enumeration; no reuse of outcome recurrence.
 const walk=i=>adj[i].length?adj[i].flatMap(j=>walk(j).map(p=>[i,...p])):[[i]];
 const paths=Array.from({length:n},(_,i)=>walk(i));
 counts.graphs++;
 for(let k=0;k<3**n;k++){
   const labels=Array.from({length:n},(_,i)=>Math.floor(k/3**i)%3);
   counts.label_configurations++;
   evaluate(adj,labels,paths);
 }
}
assert.equal(counts.start_cases,1024*243*5);
assert.equal(counts.unique_success+counts.refusal_only+counts.ambiguous_outcome,counts.start_cases);
assert.ok(counts.root_only_false_pass>0&&counts.distinct_terminal_states_same_success>0);
// Named controls: distinct terminal states same outcome, divergent consequences,
// refusal versus success, root-level overlap with disagreement deeper in a branch.
const controls=[
 {name:'distinct_terminal_states_same_consequence',edges:[[0,1],[0,2]],labels:[0,1,1,0,0],expected:[1]},
 {name:'distinct_consequences',edges:[[0,1],[0,2]],labels:[0,1,2,0,0],expected:[1,2]},
 {name:'refusal_and_success',edges:[[0,1],[0,2]],labels:[0,0,1,0,0],expected:[0,1]},
 {name:'root_overlap_not_enough',edges:[[0,1],[0,2],[1,3],[1,4]],labels:[0,0,1,1,2],expected:[1,2]},
 {name:'joined_history_diamond',edges:[[0,1],[0,2],[1,3],[2,3]],labels:[0,0,0,1,0],expected:[1]}
].map(c=>{const walk=i=>{const ns=c.edges.filter(e=>e[0]===i).map(e=>e[1]);return ns.length?ns.flatMap(j=>walk(j).map(p=>[i,...p])):[[i]];};const paths=walk(0);const observed=[...new Set(paths.map(p=>c.labels[p.at(-1)]))].sort();assert.deepEqual(observed,c.expected);return {name:c.name,paths,observed};});
console.log(JSON.stringify({schema:'va-consequence-formation-uniqueness/v1',record:'023-S5',date:'2026-12-10',...counts,contradictions_to_tested_identities:0,controls,scope:'All forward-edge graphs on five ordered states; all three labels per state, read only at terminals. Abstract well-founded outcome model, refusal is a separate terminal label. No protected native execution or physical validation.'},null,2));
