import {TOPICS,DISCOVERY_ORDER} from './knowledge.mjs?v=20261216-natural-order-33';

// Finite answers about the *public* record. This is a source navigator, not a
// general mathematical solver, proof validator, or private source index.
const source=(title,href)=>({title,href});
const mathSources=Object.freeze([
  source('Public mathematics and ongoing research','../mathematics.html'),
  source('Mathematics publication and status register','../research/mathematics/PUBLICATION-STATUS.md'),
  source('Machine-readable mathematics index','../research/mathematics/INDEX.json'),
  source('Mathematics independent-review crosswalk','../research/mathematics/REVIEW-CROSSWALK.md'),
]);

const custodyTopic=Object.freeze({
  id:'custody-compliance',number:'00',title:'Compliance and Native Consequence Custody',
  kicker:'Before power, not an after-the-fact compliance layer',grade:'PUBLIC ENGINEERING ACCOUNT',
  summary:'Human oversight and compliance can review, supervise or record activity. V.A. describes a different native consequence-custody objective: before power or consequential formation, proposed movement must have lawful standing under the governing conditions. Kernelization is presented as the way to make impermissible consequences non-forming, not as an extra policy check or post-event log.',
  connection:'Terry’s underwriting distinction is that the custody system itself is the proposed underwritable autonomous system. Bonding, insurance and underwriting concern the consequences that can actually form when a button is pressed; a technical design or published record is not, by itself, an insurer’s approval or guarantee.',
  question:'Which original, independently observable positive and negative controls, changed-condition runs, bypass tests and replay receipts would establish this custody boundary?',
  sources:[source('V.A. native foundation','../foundation.html'),
    source('Proof Before Power — examination requirements','../proofs/EXAMINATION-STANDARD.md'),
    source('Public claim-to-carrier evidence','../proofs/CLAIM-TO-CARRIER.json'),
    source('Evidence Hall — scope and witnessed status','../evidence-hall.html')],
});

const mathTopic=Object.freeze({
  id:'math-public',number:'00',title:'Mathematics — Public Answers and Ongoing Work',
  kicker:'The knowledge belongs to everyone; each answer has a scope',grade:'PUBLIC RESEARCH INDEX',
  summary:'The public mathematics section indexes source-preserved mathematical work, finite witnesses, proposed answers and ongoing examinations. It does not establish that every mathematical question has been solved, and a missing public link does not mean no one is working on the question.',
  connection:'We can examine the published version, assumptions, proof steps, bounded witnesses and remaining obligations. Protected native construction is not in this public Teacher.',
  question:'If your exact question is not answered here, you may send a voluntary message asking where its answer or current work can be found.',
  sources:mathSources,
});

const namedMath=Object.freeze([
  {
    terms:/\bp\s*[-–—]?\s*(?:vs\.?|versus|v\.?)\s*[-–—]?\s*np\b|\bp\s*(?:=|≠|!=)\s*np\b/i,
    summary:'The public P-versus-NP record includes bounded Boolean and source-custody examinations, including Native Examination 91 and a later author-proposed decision formulation. An unrestricted P-versus-NP resolution is not established by those public records.',
    sources:[source('P versus NP — public examination','../p-versus-np.html'),
      source('Examination 91 — scope and checks','../research/p-versus-np/EXAMINATION-91-PUBLIC-STATUS.md'),
      source('Later proposed native decision answer','../research/p-versus-np/PROPOSED-ANSWER-URK-DECISION-AND-PROOFS-2026-11-13.md')],
  },
  {
    terms:/\bnavier[-\s–—]*stokes\b/i,
    summary:'The published Navier–Stokes work provides bounded Fourier/harmonic-edge tests, preserved sources and formula-to-proof material. An unrestricted three-dimensional regularity theorem is not authenticated by the linked public companion.',
    sources:[source('Navier–Stokes research examination','../navier-stokes.html'),
      source('Exact public proof-chain status','../research/navier-stokes/URK_PROOF_CHAIN_STATUS_v1.1.json')],
  },
  {
    terms:/\byang[-\s–—]*mills\b/i,
    summary:'The Yang–Mills public research includes exact finite SU(2) constructions and bounded checks. A proposed continuum answer is under examination; an unrestricted continuum mass-gap result is not established by the linked public status.',
    sources:[source('Yang–Mills research examination','../yang-mills.html'),
      source('Yang–Mills public proof-chain status','../research/yang-mills/URK_PROOF_CHAIN_STATUS.json')],
  },
  {
    terms:/\briemann\s+hypothesis\b/i,
    summary:'The Riemann Hypothesis has a named public research track, but a complete authorized original proof carrier and its examination record are not yet linked or mirrored in this repository’s mathematics index. That is a publication-status statement, not a global verdict on the question.',
    sources:[source('Mathematics publication status','../research/mathematics/PUBLICATION-STATUS.md'),
      source('Research publication coverage','../research-publication.html')],
  },
  {
    terms:/\berd[őoö]s[-\s–—]*straus\b|\begyptian\s+(?:unit\s+)?fractions?\b/i,
    summary:'The public Egyptian-unit-fractions child witness gives exact formulas on a bounded set of residue classes, with unresolved corridors beyond those formulas. It is not an unrestricted resolution of the Erdős–Straus conjecture.',
    sources:[source('Egyptian fractions — interactive bounded witness','../math/egyptian-child/index.html'),
      source('Original child proof and limitations','../math/egyptian-child/PROOF.md')],
  },
  {
    terms:/\badmissibility[-\s–—]*debt\s+geometry\b/i,
    summary:'Admissibility–Debt Geometry has published conditional model theorems, exact rational witnesses and a public release manifest. This does not independently establish the model in unrestricted real-world operation or claim external peer review.',
    sources:[source('Admissibility–Debt Geometry examination','../admissibility-debt-geometry.html'),
      source('Exact public release and status manifest','../research/admissibility-debt-geometry/PUBLIC_RELEASE_MANIFEST.json')],
  },
  {
    terms:/\bgrid[-\s–—]*k1\b/i,
    summary:'GRID-K1 includes finite single-commodity network and conditional model theorems with synthetic proof receipts. The public release does not claim physical-grid deployment, certified cascade prevention or independent third-party review.',
    sources:[source('GRID-K1 infrastructure continuity geometry','../grid-k1-infrastructure-continuity.html'),
      source('GRID-K1 public release manifest','../research/grid-k1/PUBLIC_RELEASE_MANIFEST.json')],
  },
  {
    terms:/\bconsequence\s+signature\s+calculus\b/i,
    summary:'Consequence Signature Calculus has a public original mathematical formalization and source-custody manifest. Its published standing is a formal model, not an independently established unrestricted physical theorem.',
    sources:[source('Consequence Signature Calculus formalization','../consequence-signature-calculus.html'),
      source('Original formalization public release manifest','../research/consequence-signature-calculus/PUBLIC_RELEASE_MANIFEST.json')],
  },
]);

export const hasNamedPublicMathematics=input=>namedMath.some(item=>item.terms.test(String(input??'')));

const complianceQuestion=question=>/\b(?:compliance|human[- ]in[- ]the[- ]loop|human oversight|regulatory)\b/i.test(question) &&
  /\b(?:v\.?\s*a\.?|custody|autonom\w*|underwrit\w*|insur\w*|bond\w*)\b/i.test(question) ||
  /\b(?:custody\s+systems?|autonom\w+)\b.{0,90}\b(?:underwrit\w*|insur\w*|bond\w*)\b/i.test(question);
const pilotQuestion=question=>!/\b(?:airport|aircraft|airplane|airline|aviation|flight|runway|pilot\s+(?:light|holes?))\b/i.test(question) &&
  /\b(?:verify|reproduce|examine|find|where|show|inspect)\b/i.test(question) &&
  /\bpilots?\b/i.test(question) &&
  (/\b(?:v\.?\s*a\.?|natural order|proof estate|historical|hospital|seam|your)\b/i.test(question) ||
    /\bpilots?\s+(?:records?|reports?|evidence|tests?|runs?|carriers?)\b/i.test(question));
const evidenceQuestion=question=>!/^\s*what\s+is\s+proof\s+before\s+power\b/i.test(question) &&
  (/\b(?:where|show|find|inspect|verify|reproduce|independent(?:ly)?)\b.{0,130}\b(?:proof|evidence|claim|reproducible|reproduced|source|sources)\b/i.test(question) ||
    /\b(?:what|where)(?:'s| is)\s+the\s+(?:independent\s+|reproducible\s+)?(?:proof|evidence)\b/i.test(question));
const generalMathQuestion=question=>/\b(?:math(?:ematics|ematical)?|theorem|conjecture|equation|number theory|whole numbers?|integers?|prime numbers?|mathematical answer|solved problem)\b/i.test(question);
// Only route a physical-science question here when the visitor anchors it to
// the Natural Order account. Generic cosmology belongs to ordinary enquiry.
const basinQuestion=question=>(/\belements\s+basin\b/i.test(question) &&
    /\b(?:dark matter|field|earth|gravity|wave array|horizon|water)\b/i.test(question)) ||
  // "natural order of ..." is ordinary descriptive English, not a claim
  // that the visitor is asking about Terry's named Natural Order project.
  (/\bnatural\s+order\b(?!\s+of\b)/i.test(question) &&
    (/\b(?:dark matter|horizon|gravity.{0,35}wave array)\b/i.test(question) ||
      /\bnatural\s+order\s+water\b/i.test(question)));

function lesson(topic,question,{summary=topic.summary,connection=topic.connection,sources=topic.sources}={}){
  return {kind:'lesson',topic,originalQuestion:question,sources,
    conversation:{summary,connection,question:topic.question}};
}

// Match the named principle, not ordinary requests about discovery or dependencies.
const discoveryOrderQuestion=question=>/\border\s+of\s+discovery\b|\bdiscovery\s+reveals\s+order\b|\bdiscovery\s+chronology\b|\bfoundational\s+(?:order|relationships?)\b.{0,100}\b(?:discovery|chronology|dependenc(?:y|ies)|reading order|publication)\b|\b(?:discovery|chronology|reading order|publication order)\b.{0,100}\b(?:foundational\s+(?:order|relationships?)|engineering\s+dependenc(?:y|ies)|natural order)\b/i.test(question);

// Exact, subject-specific public exhibition entrances. The register and
// actual Teacher conversation are cross-checked by the regression suite.
const exhibitionLessons=Object.freeze([
  ['What is the V.A. Shift exhibition?',Object.freeze({id:'bridge-shift',number:'00',title:'V.A. / The Shift',
    kicker:'Digital consequence',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Imagine an authorization changes while a payment is being prepared. The question is not only whether the change is noticed, but whether an unsupported executable action can form. The declared native architecture resolves present standing before consequence-bearing formation, rather than adding a check to an already formed executable action.',
    connection:'Examine governing conditions, original records and the distinction between native execution, public examination and independent reproduction.',
    question:'Can a system prevent an unsupported action from forming?',
    sources:[source('V.A. / The Shift — public exhibition','../the-shift.html'),
      source('Public evidence and scope','../end-to-end.html')],
  })],
  ['What is the KCD public exhibition?',Object.freeze({id:'bridge-kcd',number:'00',title:'KCD',
    kicker:'Physical engineering',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Think about a delicate instrument that must stay protected as its surroundings change. Both the protected interior and the external relationship matter. KCD formalizes a protected-interior architecture and resolves candidate exterior relations under declared conditions.',
    connection:'Read the formalized physical witness classes and their evidence limits. A software refusal is not a measured physical non-effect.',
    question:'Can surroundings change while an interior stays protected?',
    sources:[source('KCD — public exhibition','../kcd/index.html'),
      source('Public evidence and scope','../kcd/KCD-PROOF-REGISTER.json')],
  })],
  ['What is the RSIF public exhibition?',Object.freeze({id:'bridge-rsif',number:'00',title:'RSIF',
    kicker:'Structural evidence',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'A photograph can be viewed in many ways. Repeated views may reveal a relationship, but they do not become independent photographs. RSIF preserves source identity, coordinates, deterministic witnesses, dependency correction, falsification and replay.',
    connection:'Examine the recorded same-source recurrence. Independent acquisition, physical mechanism, semantic claims and production approval are separate questions. The reported standing is REDUNDANT_SAME_SOURCE; cross-source and mechanism promotion remain paused. The v2.9 release record still refuses production approval because external approval evidence has not been supplied.',
    question:'Does a pattern survive a different way of examining it?',
    sources:[source('RSIF — public exhibition','../rsif/index.html'),
      source('Public evidence and scope','../rsif/RSIF-PUBLIC-REGISTER.json'),
      source('Fixed-source image examination','../natural-order/repair-evidence.html')],
  })],
  ['What does the Native Silicon exhibition examine?',Object.freeze({id:'bridge-silicon',number:'00',title:'Native Silicon',
    kicker:'Hardware research',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Two errors can cancel in a total while individual entries remain wrong. Explore why a matching sum is not always enough. The public exercise compares dimensionless accounting entries against required correspondences.',
    connection:'Inspect the synthetic carrier and recorded development lineage separately. The exercise is not a physical silicon measurement.',
    question:'Is the overall total enough?',
    sources:[source('Native Silicon — public exhibition','../native-silicon.html'),
      source('Public evidence and scope','../publications/native-silicon/README.md')],
  })],
  ['What is the V.A. mathematics research directory?',Object.freeze({id:'bridge-math',number:'00',title:'Mathematics',
    kicker:'Formal examination',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'A correct example is useful, but does not establish every possible case. Distinguish a bounded result from a general theorem. Find the declared assumptions, exact checks, source identities and reproducibility records.',
    connection:'Examine each named proof, domain, correspondence and remaining obligation without inferring unrestricted closure.',
    question:'When does an example become a proof?',
    sources:[source('Mathematics — public exhibition','../mathematics.html'),
      source('Public evidence and scope','../research-directory.html')],
  })],
  ['What is the V.A. digital currency testnet?',Object.freeze({id:'bridge-currency',number:'00',title:'Digital Currency',
    kicker:'Financial infrastructure',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Different participants need to agree about what moved. Agreement is not permission to create another transfer. The historical source describes authenticated movement, peer synchronization and ledger convergence on a private testnet.',
    connection:'Examine the reported June 2026 milestone and its scope, not a production currency or a new independent run.',
    question:'Can participants preserve a consistent transfer record?',
    sources:[source('Digital Currency — public exhibition','../digital-currency.html'),
      source('Public evidence and scope','../proofs/digital-currency/HISTORICAL-TESTNET-RECORD.md')],
  })],
  ['What is the Systemic Resilience observatory?',Object.freeze({id:'bridge-resilience',number:'00',title:'Systemic Resilience',
    kicker:'Shared infrastructure',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'One shared dependency can affect several organizations. Ask which relationships remain supported when that condition changes. The public observatory examines a bounded synthetic model of shared infrastructure, incentives and independent authority.',
    connection:'Inspect the declared inputs, exact synthetic results and limitations; real-world causal performance is not established by the model.',
    question:'What happens when a shared condition changes?',
    sources:[source('Systemic Resilience — public exhibition','../systemic-resilience.html'),
      source('Public evidence and scope','../publications/systemic-resilience/README.md')],
  })],
  ['What is the Global Discovery exhibition?',Object.freeze({id:'bridge-discovery',number:'00',title:'Global Discovery',
    kicker:'Interactive learning',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Change a condition in an interactive example and see what stays true. You need not begin by reading a paper. The exhibits connect public mathematical records to bounded interactive representations.',
    connection:'Follow each exhibit to its proof and receipt. The display illustrates a named result without extending its scope.',
    question:'Can I experience a mathematical relationship?',
    sources:[source('Global Discovery — public exhibition','../global-discovery.html'),
      source('Public evidence and scope','../publications/global-discovery/PUBLIC_RELEASE_MANIFEST.json')],
  })],
  ['What does the Natural Order foundation exhibition explain?',Object.freeze({id:'bridge-foundation',number:'00',title:'Foundation',
    kicker:'Common governing account',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Begin with the conditions that must hold before a proposed movement can continue. The public foundation distinguishes True Zero, Elements Basin, corrected NEW K, URK, AHMR and lawful continuation.',
    connection:'Read the declared relationships and source evidence separately. Discovery chronology is not a dependency graph.',
    question:'What is a foundation before movement?',
    sources:[source('Foundation — public exhibition','../foundation.html'),
      source('Public evidence and scope','../natural-order-principle.html')],
  })],
  ['What is the End-to-End Atlas?',Object.freeze({id:'bridge-atlas',number:'00',title:'End-to-End Atlas',
    kicker:'Complete examination',grade:'PUBLIC LEARNING ACCOUNT',
    summary:'Follow one proposed consequence from its governing conditions to the result and preserved record. The atlas connects mathematical basis, authority, continuity, admissibility, custody, replay and evidence.',
    connection:'Inspect each stage under its declared scope. The atlas is a reading route, not an inferred dependency sequence.',
    question:'How do the different parts fit together?',
    sources:[source('End-to-End Atlas — public exhibition','../end-to-end.html'),
      source('Public evidence and scope','../proofs/END-TO-END-ESTATE-REGISTER.json')],
  })],
]);
const normalizedPrompt=text=>String(text).trim().toLowerCase().replace(/[?.!]+$/,'').trim();

export function publicVisitorAnswer(input){
  const question=String(input??'').trim().slice(0,800);
  if(!question)return null;
  const exhibition=exhibitionLessons.find(([prompt])=>normalizedPrompt(prompt)===normalizedPrompt(question));
  if(exhibition)return lesson(exhibition[1],question);
  if(discoveryOrderQuestion(question))return lesson(DISCOVERY_ORDER,question);
  if(complianceQuestion(question))return lesson(custodyTopic,question);
  const named=namedMath.find(item=>item.terms.test(question));
  if(named)return lesson(mathTopic,question,{summary:named.summary,
    connection:'The links identify the published result and its current scope. Check the original hypotheses and source before treating a proposed or bounded result as a general theorem.',
    sources:[...named.sources,...mathSources]});
  if(basinQuestion(question)){
    const basin=TOPICS.find(item=>item.id==='basin');
    const waterOrHorizon=/\b(?:water|horizon)\b/i.test(question);
    return lesson(basin,question,{summary:waterOrHorizon
      ? `${basin.summary} Natural Order water names a Basin element, not H2O. A horizon is an access or observation boundary, not evidence of deletion or destruction. Claims of transfer, re-encoding or conservation need explicit accounting and independent physical measurement; the public KCD software does not establish a black-hole or cosmological consequence.`
      : basin.summary});
  }
  const proof=TOPICS.find(item=>item.id==='proof');
  const pilot=TOPICS.find(item=>item.id==='pilot');
  if(pilotQuestion(question))return lesson(pilot,question,{
    summary:'The public estate has historical pilot accounts and a release procedure, but original January pilot run carriers are not attached to this repository. These links alone cannot independently replay a specific claimed native pilot. Evidence must be checked at its exact recorded scope, not treated as unrestricted independent reproduction.',
    connection:'Begin with the pilot evidence release and historical crosswalk. Compare run identity, original witness, changed-condition controls and replay receipts. To examine originals that are not publicly attached, use the authorized reviewer route and its lawful disclosure boundaries.',
    sources:[source('Public pilot evidence release','../proofs/PILOT-EVIDENCE-RELEASE.md'),
      source('Historical evidence index','../proofs/HISTORICAL-EVIDENCE-INDEX.md'),
      source('Historical pilot-to-carrier crosswalk','../proofs/HISTORICAL-PILOT-CARRIER-CROSSWALK.md'),
      source('Independent examination route','../reviewer-route.html'),
      source('Evidence Hall — status and limits','../evidence-hall.html')],
  });
  if(evidenceQuestion(question))return lesson(proof,question,{
    summary:'Independent proof requires more than an assertion, an index or a refusal receipt. Begin with original bounded records, positive and negative controls, changed-condition runs, alternate-route checks, independent observation and replay. The public materials must be read at their exact evidenced scope.',
    connection:'Here are the public Proof Estate, pilot, claim-to-carrier and reviewer paths. The linked documents let you examine what is declared, observed and independently reproduced; a link alone does not upgrade a claim into physical proof.',
    sources:[source('Evidence Hall — claim and witness scope','../evidence-hall.html'),
      source('Independent examination standard','../proofs/EXAMINATION-STANDARD.md'),
      source('Public pilot evidence release','../proofs/PILOT-EVIDENCE-RELEASE.md'),
      source('Historical evidence index','../proofs/HISTORICAL-EVIDENCE-INDEX.md'),
      source('Public claim-to-carrier register','../proofs/CLAIM-TO-CARRIER.json'),
      source('Examiner route and repository sources','../reviewer-route.html')],
  });
  if(generalMathQuestion(question)&&!/(?:\bnew\s+k\b|\burk\b|\btrue\s+zero\b)/i.test(question)){
    return lesson(mathTopic,question,{summary:'I cannot locate a published answer to your exact question with this finite public question matcher. That is not a search of every published record: the mathematics register contains additional indexed research and ongoing work. Absence here does not prove the question is globally unsolved or that nobody is examining it.',
      connection:'Please check the mathematics publication register and current research. If the answer is not clear there, you can voluntarily ask where this specific answer or active examination can be found.',
      sources:mathSources});
  }
  return null;
}
