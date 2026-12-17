// Public dimensionless quarter-unit arithmetic explorer, not native V.A.O.S. execution.
export function examine(values) {
  const { origin, receiver, movement, capacity, discrepancy } = values;
  for (const [name, value] of Object.entries({origin, receiver, movement, capacity, discrepancy})) {
    if (!Number.isSafeInteger(value) || value > 400 || value < (name === 'discrepancy' ? -400 : 0))
      throw new RangeError('Use whole quarter-unit counts within the displayed input limits.');
  }
  const computed = [origin - movement, receiver + movement];
  const reported = [computed[0] + discrepancy, computed[1] - discrepancy];
  const totalBefore = origin + receiver, totalReported = reported[0] + reported[1];
  const marginBefore = capacity - receiver, marginAfter = capacity - computed[1];
  const checks = {
    nonnegativeAccounts: computed.every(v => v >= 0) && reported.every(v => v >= 0),
    exactCorrespondence: computed.every((v,i) => v === reported[i]),
    aggregateConservation: totalBefore === totalReported,
    positiveCapacity: marginBefore > 0 && marginAfter > 0
  };
  return {computed, reported, totalBefore, totalReported, marginAfter, checks,
    mathematicalMatch: Object.values(checks).every(Boolean)};
}

function render(result, output) {
  output.replaceChildren();
  const heading = document.createElement('h3');
  heading.className = result.mathematicalMatch ? 'label-good' : 'label-bad';
  heading.textContent = result.mathematicalMatch ? 'Arithmetic conditions satisfied' : 'Arithmetic conditions not satisfied';
  output.append(heading);
  const table = document.createElement('table');
  const head = table.createTHead().insertRow();
  for (const h of ['Quantity (quarter units)', 'Calculated', 'Reported']) {
    const th = document.createElement('th'); th.scope='col'; th.textContent=h; head.append(th);
  }
  const body=table.createTBody();
  for (const [label,a,b] of [
    ['Origin after',result.computed[0],result.reported[0]],
    ['Receiver after',result.computed[1],result.reported[1]],
    ['Total',result.totalBefore,result.totalReported],
    ['Computed receiver capacity margin',result.marginAfter,'—']
  ]) {
    const row = body.insertRow(), th = document.createElement('th');
    th.scope='row'; th.textContent=label; row.append(th);
    row.insertCell().textContent=String(a);row.insertCell().textContent=String(b);
  }
  output.append(table);
  const list=document.createElement('ul');
  const explanations = {
    nonnegativeAccounts:'Nonnegative accounts',exactCorrespondence:'Exact local correspondence',
    aggregateConservation:'Aggregate conservation',positiveCapacity:'Positive initial and remaining receiver capacity'
  };
  for (const [key,value] of Object.entries(result.checks)) {
    const li=document.createElement('li'); li.textContent=explanations[key]+': '+(value?'match':'mismatch');
    li.className=value?'label-good':'label-bad'; list.append(li);
  }
  output.append(list);
}

if(typeof document !== 'undefined') {
  const form=document.getElementById('examiner-form'), output=document.getElementById('examiner-output');
  if(form && output) {
    const run=()=> {
      if(!form.reportValidity())return;
      try {
        const get=id=>document.getElementById(id).valueAsNumber;
        render(examine({origin:get('origin'),receiver:get('receiver'),movement:get('movement'),
          capacity:get('capacity-limit'),discrepancy:get('discrepancy')}),output);
      } catch(error){ output.textContent=error.message; }
    };
    form.addEventListener('submit',event=>{event.preventDefault();run();});
    document.getElementById('reset-examiner').addEventListener('click',()=>{form.reset();run();});
    form.addEventListener('input',()=>{output.textContent='Inputs changed. Examine to calculate the new relationship.';});
    run();
  }
}
