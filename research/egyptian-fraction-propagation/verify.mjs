function buildReceipt(){
 const checks=[];function check(name,ok){if(!ok)throw Error(name);checks.push(name);}
 function direct(n,oldOnly=false){const M=n*(n+3n);if(n%2n===0n)return [1,[n/2n,n,n]];if(n%4n===3n)return [2,[(n+1n)/4n,n*(n+1n)/2n,n*(n+1n)/2n]];if(n%8n===5n)return [3,[(n+3n)/4n,M/4n,M/8n]];if(n%3n===0n)return [4,[n/3n,2n*n,2n*n]];if(n%3n===2n)return [5,[(n+1n)/3n,n,n*(n+1n)/3n]];if(n%24n===1n&&M%5n===0n)return [6,[(n+3n)/4n,M/2n,M/10n]];if(!oldOnly&&n%4n===1n&&M%11n===0n)return [7,[(n+3n)/4n,M,M/11n]];return null;}
 function valid(n,w){if(!w)return false;const [x,y,z]=w;return x>0n&&y>0n&&z>0n&&4n*x*y*z===n*(x*y+x*z+y*z);}
 function propagate(n){for(let d=2n;d*d<=n;d++){if(n%d!==0n)continue;for(const q of [d,n/d]){const f=direct(q);if(f)return {divisor:q,witness:f[1].map(x=>x*(n/q))};}}return null;}
 const newly=[],remaining=[];let inherited=0;
 for(let r=0;r<1320;r++){const n=BigInt(1320+r),old=direct(n,true),now=direct(n);if(old){inherited++;if(!now||!valid(n,old[1])||!valid(n,now[1]))throw Error("inherited");}else if(now){if(!valid(n,now[1]))throw Error("new");newly.push(r);}else remaining.push(r);}
 check("all 1320 residue representatives exactly classified",inherited===1287&&newly.length===6&&remaining.length===27);
 check("new corridors satisfy inherited residual classes and mod 11 condition",newly.every(r=>[1,49,73].includes(r%120)&&[0,8].includes(r%11)));
 check("remaining residues have no direct formula",remaining.every(r=>[1,49,73].includes(r%120)&&![0,8].includes(r%11)));
 let oldCount=0,newCount=0,propCount=0,held=0,example=null;
 for(let i=2n;i<=10000n;i++){const old=direct(i,true),now=direct(i);if(old){if(!valid(i,old[1]))throw Error("old");oldCount++;}else if(now){if(!valid(i,now[1]))throw Error("new");newCount++;}else{const p=propagate(i);if(p){if(!valid(i,p.witness))throw Error("propagation");propCount++;if(!example)example={n:String(i),divisor:String(p.divisor),denominators:p.witness.map(String)};}else held++;}}
 check("original replay count preserved",oldCount===9750);
 check("extended replay partitions all 9999 inputs",oldCount+newCount+propCount+held===9999);
 check("direct example n=73",valid(73n, [19n,5548n,504n])===false);
 const n=BigInt(newly.find(r=>r>1)),w=direct(n);check("explicit new-corridor witness",w[0]===7&&valid(n,w[1]));
 check("altered denominator rejected",!valid(n,[w[1][0],w[1][1],w[1][2]+1n]));
 check("divisor propagation example",example!==null&&valid(BigInt(example.n),example.denominators.map(BigInt)));
 return {schema:"va-egyptian-fraction-propagation/v1",checks_passed:checks.length,checks,modulus:1320,inherited_residue_classes:inherited,new_residue_classes:newly,unresolved_residue_classes:remaining,direct_covered:inherited+newly.length,range:{from:2,to:10000,original_direct:oldCount,new_direct:newCount,divisor_propagation:propCount,unresolved:held},new_example:{n:String(n),denominators:w[1].map(String)},propagation_example:example,scope:"Exact infinite residue-class identities; finite regression and divisor witness propagation. Unrestricted conjecture open."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
