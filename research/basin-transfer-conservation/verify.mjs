// Public-safe abstract integer accounting. No native runtime or physical mechanism.
function examine(){
  const out={schema:'va-basin-transfer-conservation/v1',record:'023-S4',date:'2026-12-10',candidate_cases:0,admitted:0,refused:0,capacity_or_source_refusals:0,local_balance_checks:0,global_balance_checks:0,cut_checks:0,omitted_credit_controls:0,balanced_misallocation_controls:0,contradictions:0};
  const check=(x,label)=>{if(!x)throw Error(label);};
  const sum=a=>a.reduce((s,x)=>s+x,0);
  const triples=n=>Array.from({length:n**3},(_,k)=>[k%n,Math.floor(k/n)%n,Math.floor(k/n**2)]);
  const stocks=triples(4), flows=triples(3), caps=triples(2).map(v=>v.map(x=>x+2));
  for(const u of stocks)for(const f of flows)for(const q of flows)for(const C of caps){
    out.candidate_cases++;
    // One directed three-node accounting ring, one abstract conserved unit.
    const next=u.map((v,i)=>v+f[(i+2)%3]-f[i]-q[i]);
    const admitted=u.every((v,i)=>v<=C[i]&&f[i]+q[i]<=v&&next[i]>=0&&next[i]<=C[i]);
    // Independent token-ledger construction: each source retains, transfers, or resolves its units.
    const ledger=[[],[],[]], resolved=[];let ok=true;
    for(let i=0;i<3;i++){
      if(u[i]>C[i]||f[i]+q[i]>u[i]){ok=false;break;}
      for(let k=0;k<u[i];k++){
        const token=4*i+k;
        if(k<f[i])ledger[(i+1)%3].push(token);
        else if(k<f[i]+q[i])resolved.push(token);
        else ledger[i].push(token);
      }
    }
    ok=ok&&ledger.every((v,i)=>v.length<=C[i]);
    check(admitted===ok,'admission oracle');
    if(!admitted){out.refused++;out.capacity_or_source_refusals++;continue;}
    out.admitted++;
    const seen=ledger.flat().concat(resolved);
    check(seen.length===sum(u)&&new Set(seen).size===sum(u),'unit custody');
    for(let i=0;i<3;i++){
      check(next[i]===ledger[i].length&&next[i]+q[i]-u[i]===f[(i+2)%3]-f[i],'local balance');out.local_balance_checks++;
    }
    check(sum(next)+sum(q)===sum(u)&&resolved.length===sum(q),'global balance');out.global_balance_checks++;
    for(let mask=0;mask<8;mask++){
      let delta=0, net=0;
      for(let i=0;i<3;i++){
        const inside=Boolean(mask&(1<<i)), dest=Boolean(mask&(1<<((i+1)%3)));
        if(inside)delta+=next[i]+q[i]-u[i];
        if(!inside&&dest)net+=f[i];if(inside&&!dest)net-=f[i];
      }
      check(delta===net,'cut balance');out.cut_checks++;
    }
    // Negative control: remove one actual transfer credit, leaving all else unchanged.
    const edge=f.findIndex(x=>x>0);
    if(edge>=0){const wrong=next.slice();wrong[(edge+1)%3]--;check(sum(wrong)+sum(q)!==sum(u),'omitted credit');out.omitted_credit_controls++;}
    // Negative control: reassign one final unit to another basin, keeping the total unchanged.
    const source=next.findIndex((v,i)=>v>0&&next[(i+1)%3]<C[(i+1)%3]);
    if(source>=0){const wrong=next.slice();wrong[source]--;wrong[(source+1)%3]++;check(sum(wrong)===sum(next)&&wrong.some((v,i)=>v+q[i]-u[i]!==f[(i+2)%3]-f[i]),'balanced wrong custody');out.balanced_misallocation_controls++;}
  }
  check(out.candidate_cases===4**3*3**6*2**3&&out.admitted+out.refused===out.candidate_cases,'coverage');
  check(out.local_balance_checks===3*out.admitted&&out.cut_checks===8*out.admitted,'check coverage');
  check(out.omitted_credit_controls>0&&out.balanced_misallocation_controls>0,'negative controls');
  return {...out,scope:'Closed three-basin abstract integer ledger; common additive unit, fixed per-case capacities, source-funded transfers and accounted resolution; not native NEW K execution or physical validation.'};
}
console.log(JSON.stringify(examine(),null,2));
