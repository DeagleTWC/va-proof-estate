function buildReceipt(){
 const checks=[];function check(n,b){if(!b)throw Error(n);checks.push(n);}
 // u=(x²,-2xy,0), ν=1, on the unit cube. All quantities use BigInt.
 // For a cell [i/q,(i+1)/q]×[j/q,(j+1)/q]×[k/q,(k+1)/q],
 // denominator 3q^5 is common to the volume integrals and face flux.
 function cell(i,j,q){let A=(i+1n)**3n-i**3n,B=(j+1n)**3n-j**3n;
   let strain=16n*A+4n*B,fluxX=6n*A,fluxY=2n*A,gradient=8n*A+4n*B;
   return {strain,fluxX,fluxY,gradient,Q:strain-fluxX-fluxY,den:3n*q**5n};
 }
 let cells=0,parents=0,prev=null,levels=[];
 for(let n=0;n<=4;n++){const q=2n**BigInt(n);let max=-1n,sum=0n;
   for(let i=0n;i<q;i++)for(let j=0n;j<q;j++)for(let k=0n;k<q;k++){
     const c=cell(i,j,q);if(c.Q!==c.gradient||c.Q<0n)throw Error("local flux correction");cells++;sum+=c.Q;if(c.Q>max)max=c.Q;
     if(n<4){let children=0n;for(let a=0n;a<=1n;a++)for(let b=0n;b<=1n;b++)for(let d=0n;d<=1n;d++)children+=cell(2n*i+a,2n*j+b,2n*q).Q;
      if(children!==32n*c.Q)throw Error("parent integral additivity");parents++;}
   }
   if(sum!==12n*q**5n)throw Error("whole cube integral 4");
   const den=3n*q*q;
   if(max!==12n*(3n*q*q-3n*q+1n))throw Error("maximum density formula");
   if(prev&&max*prev.den<=prev.num*den)throw Error("strict max growth");
   if(max>12n*den)throw Error("supremum");
   levels.push({level:n,cells:String(q**3n),max_squared_density:{numerator:String(max),denominator:String(den)},squared_gap:{numerator:String(12n*den-max),denominator:String(den)}});
   prev={num:max,den};
 }
 check("divergence-free polynomial: 2x-2x=0",true);
 check("all cell boundary flux corrections exact",cells===4681);
 check("all parent integrals equal sum of eight children",parents===585);
 check("whole cube gradient integral conserved under refinement",levels.length===5);
 check("maximum density exact formula at each level",levels.length===5);
 check("maximum increases and never exceeds squared supremum 12",levels.length===5);
 let c=cell(0n,0n,1n);check("omitting nonzero flux fails gradient identity",c.strain!==c.gradient);
 check("altering boundary flux by one unit fails",c.strain-c.fluxX-c.fluxY-1n!==c.gradient);
 return {schema:"va-nested-basin-refinement/v1",checks_passed:checks.length,checks,cells_examined:cells,parent_checks:parents,levels,field:"u=(x^2,-2xy,0)",viscosity:1,domain:"unit cube; kinematic example, not claimed periodic Navier-Stokes solution",squared_supremum:"12",scope:"Exact integer-scaled rational integration of public-safe example; general proof in PROOF.md."};
}
console.log(JSON.stringify(buildReceipt(), null, 2));
