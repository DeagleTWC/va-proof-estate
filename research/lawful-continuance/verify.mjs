// Public-safe abstract continuation examination. No native execution.
function examine() {
  const counts={cases:0,exact_reachability:0,invariant_preservation:0,prefix_preservation:0,empty_history_absorption:0,endpoint_only_false_pass_cases:0,endpoint_only_false_pass_states:0,complete_paths_examined:0,complete_paths_admitted:0};
  const has=(m,x)=>Boolean(m&(1<<x));
  const edge=(r,x,y)=>has(r,2*x+y);
  const image=(r,s)=>{let t=0;for(let x=0;x<2;x++)for(let y=0;y<2;y++)if(has(s,x)&&edge(r,x,y))t|=1<<y;return t;};
  const check=(condition,label)=>{if(!condition)throw Error(label);};
  for(let S=0;S<4;S++)for(let G=0;G<4;G++)for(let A=0;A<4;A++)for(let B=0;B<4;B++)for(let C=0;C<4;C++)for(let R=0;R<16;R++)for(let T=0;T<16;T++){
    const V0=S&G&A,V1=image(R,V0)&G&B,V2=image(T,V1)&G&C;
    let O0=0,O1=0,O2=0,prefixes=0,completePrefixes=0,paths=0;
    for(let x=0;x<2;x++){
      const ok0=has(S,x)&&has(G,x)&&has(A,x);if(ok0)O0|=1<<x;
      for(let y=0;y<2;y++){
        const ok1=ok0&&edge(R,x,y)&&has(G,y)&&has(B,y);
        if(ok1){O1|=1<<y;prefixes|=1<<(2*x+y);}
        for(let z=0;z<2;z++){
          counts.complete_paths_examined++;
          if(ok1&&edge(T,y,z)&&has(G,z)&&has(C,z)){
            O2|=1<<z;paths|=1<<(4*x+2*y+z);completePrefixes|=1<<(2*x+y);counts.complete_paths_admitted++;
          }
        }
      }
    }
    counts.cases++;
    check(V0===O0&&V1===O1&&V2===O2,'reachability');counts.exact_reachability++;
    check(((V0|V1|V2)&~G)===0,'invariant');counts.invariant_preservation++;
    check((completePrefixes&~prefixes)===0&&((paths!==0)===(V2!==0)),'prefix');counts.prefix_preservation++;
    check((V0!==0||(!V1&&!V2))&&(V1!==0||!V2),'empty history');counts.empty_history_absorption++;
    const falsePass=G&C&~V2;
    if(falsePass){counts.endpoint_only_false_pass_cases++;counts.endpoint_only_false_pass_states+=Number(has(falsePass,0))+Number(has(falsePass,1));}
  }
  check(counts.cases===262144,'coverage');
  // Changed conditions: a→b continues through a declared connecting edge.
  const moved=image(2,1)&2;check(moved===2,'lawful change');
  // Same admissible endpoints but no connecting transition: not continuance.
  const disconnected=image(0,1)&2;check(disconnected===0,'disconnected');
  // An empty history cannot be revived just by reopening current standing.
  check((image(15,0)&3)===0,'no revival');
  return {schema:'va-lawful-continuance/v1',record:'023-S2',date:'2026-12-10',...counts,contradictions_to_tested_identities:0,controls:{changed_state_with_connection:moved,changed_state_without_connection:disconnected,empty_history_remains_empty:true},scope:'Exhaustive two-state, three-snapshot abstract examination; transition relations and invariant predicates supplied as hypotheses. Not protected native execution or a physical law.'};
}
console.log(JSON.stringify(examine(),null,2));
