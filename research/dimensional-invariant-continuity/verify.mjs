// Public mathematical examination: finite abstract representations, no native execution.
import assert from 'node:assert/strict';
const digits=(k,b,n)=>Array.from({length:n},(_,i)=>Math.floor(k/b**i)%b);
const bit=(k,i)=>(k>>i)&1;
const counts={configurations:0,completion_candidates_examined:0,exact_completion_count:0,existence_equivalence:0,uniqueness_equivalence:0,consistent_configurations:0,inconsistent_configurations:0,unique_completions:0,multiple_completions:0,first_map_obstruction:0,additional_composite_obstruction:0,endpoint_only_false_pass:0,valid_completion_assignments:0};
const fibersAgree=(map,q)=>map.every((v,i)=>map.every((w,j)=>v!==w||q[i]===q[j]));
for(let a=0;a<81;a++)for(let b=0;b<8;b++){
 const f=digits(a,3,4),g=digits(b,2,3),h=f.map(y=>g[y]);
 // Compute equality components of the disjoint union X+Y+Z using union-find.
 const parent=Array.from({length:9},(_,i)=>i);
 const find=i=>parent[i]===i?i:(parent[i]=find(parent[i]));
 const join=(i,j)=>{parent[find(i)]=find(j);};
 f.forEach((y,x)=>join(x,4+y));g.forEach((z,y)=>join(4+y,7+z));
 const comp=parent.map((_,i)=>find(i));const components=[...new Set(comp)];
 for(let m=0;m<16;m++){
  const q=digits(m,2,4),first=fibersAgree(f,q),end=fibersAgree(h,q);
  assert.ok(!end||first);
  for(let p=0;p<27;p++){
   // Partial intermediate anchors: 0 = unspecified, 1 = value 0, 2 = value 1.
   const anchors=digits(p,3,3),labels=new Map();let conflict=false;
   const add=(i,v)=>{const c=comp[i];if(labels.has(c)&&labels.get(c)!==v)conflict=true;else labels.set(c,v);};
   q.forEach((v,i)=>add(i,v));anchors.forEach((v,i)=>{if(v)add(4+i,v-1);});
   const unanchored=components.filter(c=>!labels.has(c)).length;
   const predicted=conflict?0:2**unanchored;
   // Independent exhaustive oracle: all q_Y and q_Z assignments, direct edge equalities.
   let actual=0,endpointOracle=false;
   for(let z=0;z<4;z++){
    if(q.every((v,i)=>v===bit(z,h[i])))endpointOracle=true;
    for(let y=0;y<8;y++){
     counts.completion_candidates_examined++;
     if(q.every((v,i)=>v===bit(y,f[i]))&&g.every((v,i)=>bit(y,i)===bit(z,v))&&anchors.every((v,i)=>!v||v-1===bit(y,i)))actual++;
    }
   }
   assert.equal(end,endpointOracle);
   assert.equal(predicted,actual);counts.exact_completion_count++;
   assert.equal(!conflict,actual>0);counts.existence_equivalence++;
   assert.equal(!conflict&&unanchored===0,actual===1);counts.uniqueness_equivalence++;
   counts.configurations++;counts.valid_completion_assignments+=actual;
   if(actual){counts.consistent_configurations++;if(actual===1)counts.unique_completions++;else counts.multiple_completions++;}else counts.inconsistent_configurations++;
   if(!first)counts.first_map_obstruction++;
   if(first&&!end)counts.additional_composite_obstruction++;
   if(end&&!actual)counts.endpoint_only_false_pass++;
  }
 }
}
assert.equal(counts.configurations,81*8*16*27);
assert.equal(counts.completion_candidates_examined,32*counts.configurations);
assert.equal(counts.consistent_configurations+counts.inconsistent_configurations,counts.configurations);
assert.equal(counts.unique_completions+counts.multiple_completions,counts.consistent_configurations);
assert.equal(counts.first_map_obstruction+counts.additional_composite_obstruction+counts.endpoint_only_false_pass,counts.inconsistent_configurations);
assert.ok(counts.endpoint_only_false_pass>0&&counts.multiple_completions>0);
// Exact controls, evaluated against the general relational component criterion.
function control(n,edges,anchors){const p=Array.from({length:n},(_,i)=>i);const root=i=>p[i]===i?i:(p[i]=root(p[i]));for(const [i,j] of edges)p[root(i)]=root(j);let count=0;for(let m=0;m<2**n;m++){if(edges.every(([i,j])=>bit(m,i)===bit(m,j))&&anchors.every(([i,v])=>bit(m,i)===v))count++;}let bad=false;const known=new Map();for(const [i,v] of anchors){const c=root(i);if(known.has(c)&&known.get(c)!==v)bad=true;known.set(c,v);}assert.equal(count,bad?0:2**([...new Set(p.map((_,i)=>root(i)))].filter(c=>!known.has(c)).length));return count;}
const controls={many_to_one_compatible:control(3,[[0,2],[1,2]],[[0,1],[1,1]]),many_to_one_conflict:control(3,[[0,2],[1,2]],[[0,0],[1,1]]),intermediate_anchor_conflict:control(3,[[0,1],[1,2]],[[0,0],[1,1],[2,0]]),unanchored_component:control(4,[[0,1],[2,3]],[[0,1]]),relation_not_function:control(4,[[0,2],[0,3],[1,3]],[[0,1],[1,1]]),transitive_conflict:control(4,[[0,2],[1,2],[1,3]],[[0,0],[3,1]])};
assert.deepEqual(Object.values(controls),[1,0,0,2,1,0]);
console.log(JSON.stringify({schema:'va-dimensional-invariant-continuity/v1',record:'023-S6',date:'2026-12-10',...counts,contradictions_to_tested_identities:0,controls,scope:'Abstract finite sets of sizes 4, 3, 2; all total maps, binary source labels and partial intermediate anchors; no physical dimension reduction, protected native execution or physical validation asserted.'},null,2));
