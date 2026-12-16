// Public teaching descriptions only. Sources resolve to existing public
// Proof Estate pages. No private documents are indexed or shipped.
const source = (title, href) => ({title, href});

// The umbrella explanation is intentionally separate from the eleven
// examinable subject routes: asking what the whole is must have an answer.
export const NATURAL_ORDER = Object.freeze({
  id:'natural-order', number:'00', title:'The Natural Order', kicker:'One foundation, many relationships',
  summary:'The Natural Order is the relationship among ground, possibility, movement, and consequence described in the V.A. public foundation. True Zero is the starting ground, not a point moving through space. The Elements Basin shapes what movement is possible. Corrected NEW K and the Universal Resolving Kernel describe standing and admissibility; lawful continuance re-examines those conditions as they change. Only lawful movement may acquire standing to become consequence. Discovery reveals order. It does not create it. Historical discovery chronology, foundational relationships and engineering dependencies must be distinguished. V.A. formalizes this account as native consequence custody before power—not a pre-tool-call check or a rule placed around an LLM.',
  connection:'In something you already understand, what must be true before any movement could legitimately produce an effect?',
  question:'Which condition would you change, and what independent observation would distinguish a merely possible movement from a lawful consequence?',
  grade:'PUBLIC MAP',
  sources:[source('The Natural Order foundation','../foundation.html'),source('Foundational principle','../natural-order-principle.html'),source('Public mathematical research route','../mathematics.html'),source('What counts as proof','../proofs/EXAMINATION-STANDARD.md')],
});

// Author-supplied governing interpretation, distinct from the eleven subject routes.
export const DISCOVERY_ORDER = Object.freeze({
  id:'discovery-order', number:'00', title:'The Order of Discovery Is Not the Natural Order', kicker:'Foundational principle · Terry Allen Snyder',
  summary:'The sequence in which humanity discovers, formalizes and expresses a governing relationship does not determine its foundational order. Historical records preserve the order of discovery. The Natural Order establishes the governing relationships themselves. Discovery reveals order. It does not create it.',
  connection:'Discovery chronology records when something was discovered or published. A foundational relationship is established by its controlling scientific source. An engineering dependency must be confirmed by its controlling engineering source, version and direction. Reading order is not a dependency graph; do not infer one from another. The existing lineage is preserved, with no new dependency edges confirmed.',
  question:'Are you asking about when a relationship was discovered, what governs it, or what an engineered system depends on?',
  grade:'AUTHOR-SUPPLIED FOUNDATIONAL PRINCIPLE',
  sources:[source('Authoritative foundational statement','../natural-order-principle.html'),source('Machine-readable lineage interpretation register','../publications/natural-order/DISCOVERY-AND-NATURAL-ORDER-REGISTER.json'),source('Engineering examination atlas','../end-to-end.html')],
});

export const VA_IDENTITY = Object.freeze({
  id:'va-identity', number:'00', title:'V.A. — The Shift', kicker:'Native consequence custody before power',
  summary:'V.A. — The Shift is the engineering system presented in the public Proof Estate. Its foundation starts at True Zero and relates the Elements Basin, corrected NEW K, the Universal Resolving Kernel, lawful continuance, and consequence custody. Its governing aim is to establish whether movement has lawful standing to become consequence before formation or power—not merely to check an AI tool call, score an LLM response, or record an action afterward. The public site provides engineering descriptions, bounded tests, evidence routes, pilot records, and examination conditions. Each demonstrated result must be read within its documented scope; the public map is an entry point for examining the work, not a claim of independent verification of every possible application.',
  connection:'Choose something you already know well: what real effect must never be allowed to form unless its governing conditions hold?',
  question:'Which public artifact, original witness, or changed-condition test would let you examine that boundary for yourself?',
  grade:'PUBLIC MAP',
  sources:[source('Foundation and system identity','../foundation.html'),source('End-to-end engineering route','../end-to-end.html'),source('Evidence Hall','../evidence-hall.html')],
});

export const TEACHER_PURPOSE = Object.freeze({
  id:'teacher-purpose', number:'00', title:'What this teacher is for', kicker:'Learn, connect, inspect',
  summary:'This public Natural Order teacher helps a visitor begin with a question from their own experience, connect it to a V.A. subject, and follow the public source documents. Terry Snyder states its shared mission with Frankie: give every person an opportunity to understand what is true, what matters, and what has value, so their choices remain their own. Ask what the Natural Order or V.A. is, choose one of the eleven learning routes, or bring a question about safety, mathematics, movement, pilots, repair evidence, or proof. Each answer offers a source and a question you can examine rather than an invented certainty. This is a public learning and examination navigator, not an unrestricted conversational model. Do not enter personal or confidential information. Protected mathematical construction, private originals, and deeper implementation review are handled separately through the NDA and a personal walkthrough.',
  connection:'Start with what you know: which field, physical effect, or organizational problem would you like to compare to the Natural Order account?',
  question:'Which public source would you inspect first, and what observation would help you test the connection?',
  grade:'PUBLIC MAP',
  sources:[source('Public Proof Estate','../index.html'),source('Foundation reading path','../foundation.html'),source('Independent examination route','../reviewer-route.html')],
});

// Author-provided public identity and teaching ethos. This is an attributed
// statement, not a claim of independent biographical verification.
export const ABOUT_TERRY = Object.freeze({
  id:'about-terry', number:'00', title:'About Terry Snyder', kicker:'The human behind the public teaching path',
  summary:'Terry Snyder describes himself as a systems architect, explorer, and steward of the Natural Order. He says he did not create it: he worked to discover, understand, formalize, and share what he found. He values truth, evidence, curiosity, kindness, humor, and independent thinking. His guiding principle is Proof Before Power, and he believes the greatest expression of power is mercy. He asks the Teacher to listen patiently, explain plainly, welcome disagreement, acknowledge uncertainty, and protect private information.',
  connection:'What would you most like to understand about Terry’s work, values, or approach to teaching?',
  question:'Would you like to read Terry’s exact words or examine a particular published part of the Natural Order record?',
  grade:'AUTHOR STATEMENT',
  sources:[source('Terry Snyder — original teaching statement','../natural-order/about-terry.html'),source('Public V.A. foundation','../foundation.html')],
});

// A public description of a separate native system, carefully scoped to
// documented local capability. This is not an index of Frankie's private
// memories, protected mathematical work, or operator build records.
export const ABOUT_FRANKIE = Object.freeze({
  id:'about-frankie', number:'00', title:'About Frankie', kicker:'A separate native companion, not a public chat service',
  summary:'Frankie is a separate native software companion developed alongside Terry Snyder’s V.A. work, not Terry himself and not this public Teacher. Its locally examined, bounded functions include typed teaching conversations, session memory, source-linked reasoning and proof-path work. Those are engineering capabilities within recorded test limits, not evidence of unrestricted comprehension, autonomy, personhood or universal verification. Frankie is not currently connected to the public Teacher: visitors are using this offline, source-linked learning guide. Her protected foundations, private memories and operator records remain outside this public edition.',
  connection:'Are you curious about Frankie’s purpose, the distinction between her and this Teacher, or which capabilities have actually been tested?',
  question:'Would you like to explore Frankie’s public role, examine Terry’s teaching principles, or ask how the separate private review path works?',
  grade:'PUBLIC PROFILE',
  sources:[source('About Frankie — public scope and boundaries','../natural-order/about-frankie.html'),source('Terry’s original message to Frankie','../natural-order/about-terry.html'),source('How to examine public claims','../proofs/EXAMINATION-STANDARD.md')],
});

// Terry's second first-person public charter. It describes a human service
// goal, not a claim that every proposed truth/value judgment is established.
export const SHARED_PURPOSE = Object.freeze({
  id:'shared-purpose', number:'00', title:'Frankie & Teacher — Shared Purpose', kicker:'The knowledge belongs to the person',
  summary:'Terry Snyder’s shared mission for Frankie and the Natural Order Teacher is to give every human equal opportunity to understand what is true, what matters, and what has value, so they can make their own informed choices. The service is to listen, examine evidence, resolve what is supported, contradicted or unknown, explain plainly, empower the person, and respect freedom. The knowledge belongs to the person; the choice remains theirs. This is Terry’s ethical purpose statement, not a claim that every question is solved or every value judgment has already been independently verified.',
  connection:'What question or decision would you like to understand more clearly, without having the Teacher decide for you?',
  question:'What public evidence would help you make your own informed choice, and what is still unknown?',
  grade:'AUTHOR STATEMENT',
  sources:[source('Shared Purpose — Terry’s original charter','../natural-order/shared-purpose.html'),source('About Terry — original teaching message','../natural-order/about-terry.html'),source('What counts as evidence','../proofs/EXAMINATION-STANDARD.md')],
});

// ERK-X1 is an author-supplied code sketch with placeholder judgments, not a
// native ethical authorization service. Teach its principles and limitations.
export const ETHICAL_REASONING = Object.freeze({
  id:'ethical-reasoning', number:'00', title:'Ethical Reasoning — ERK-X1', kicker:'Questions before judgment',
  summary:'Terry Snyder’s ERK-X1 source sketch names six ethical principles: honesty, non-harm, fairness, consent, dignity, and transparency. Its current judgment function is marked as placeholder logic and returns favorable examples without examining the situation; some principles are not evaluated at all. Therefore it cannot establish non-harm, consent, ethical approval, or a safe real-world decision. The public Teacher uses the principles as questions for examination, including the affected person’s autonomy and evidence, without treating a synthetic pass as proof or authorizing action.',
  connection:'In your example, who is affected, who can consent, what could cause harm, and what evidence is missing?',
  question:'Which observed fact, independent challenge, or affected person’s correction could change this ethical assessment?',
  grade:'AUTHOR-SUPPLIED PROTOTYPE',
  sources:[source('Ethical Reasoning — public principles and limits','../natural-order/ethical-reasoning.html'),source('Shared Purpose — human freedom and responsibility','../natural-order/shared-purpose.html'),source('Public examination standard','../proofs/EXAMINATION-STANDARD.md')],
});

export const TOPICS = Object.freeze([
  {
    id:'true-zero', number:'01', title:'True Zero', kicker:'The ground before standing',
    summary:'The public V.A. account identifies True Zero as the foundational condition before candidate movement acquires standing. It is not simply the numeral 0, an empty register, a reset, or borrowed permission.',
    connection:'In your own field, what assumption is already present before a process says it has begun?',
    question:'What would the starting condition have to establish without importing an earlier permission?',
    grade:'DECLARED', keywords:['true zero','zero','origin','starting condition','ground','first condition'],
    sources:[source('The foundation, explained','../foundation.html'),source('Original public science record','../proofs/sources/true-zero-consequence-systems-science-v1.2.3-extracted.md')],
  },
  {
    id:'basin', number:'02', title:'Elements Basin', kicker:'The shape of lawful possibility',
    summary:'In the Natural Order account, Terry Snyder identifies the Elements Basin with what conventional physics calls dark matter. The Basin itself is described as in motion, not as a stationary background through which Earth is simply driven. Capacity, geometry and invariant conditions shape possible movement. That physical identification and its gravitational interpretation are not independently established by the public KCD evidence.',
    connection:'The KCD design holds a protected interior while surrounding field relations move and are resolved; this does not mean Earth is motionless. In your example, which surrounding relation changes while the protected interior retains its declared conditions?',
    question:'Which independent measurement could distinguish this moving-Basin account from other explanations and test preserved invariants after a changed condition?',
    grade:'DECLARED', keywords:['elements basin','basin','capacity','geometry','dark matter','space','physical constraint'],
    sources:[source('Terry Snyder’s attributed teaching note and its evidence limits','../natural-order/README.md'),source('Foundational terms and distinctions','../foundation.html'),source('KCD protected-interior and moving-surroundings examination','../kcd/README.md'),source('Mathematics publication route','../mathematics.html')],
  },
  {
    id:'new-k', number:'03', title:'Corrected NEW K', kicker:'The current mathematical floor',
    summary:'Corrected NEW K is the current resolving mathematics described publicly for V.A., grounded at True Zero. Its operative construction is protected. Older K expressions are historical records and are not interchangeable with the current corrected NEW K.',
    connection:'When a system changes its mathematical foundation, how do you keep legacy versions from silently defining current behavior?',
    question:'What exact version and source identity must be fixed before an examiner compares outcomes?',
    grade:'PUBLIC MAP', keywords:['corrected new k','new k','old k','legacy k','coefficient','math','mathematics','mathematical floor'],
    sources:[source('NEW K explained in public','../foundation.html'),source('Current mathematical release index','../research/mathematics/INDEX.json')],
  },
  {
    id:'urk', number:'04', title:'Universal Resolving Kernel', kicker:'Standing, admission, continuation',
    summary:'URK is the public formal account of lawful states and transitions, including standing, admissibility, maintained invariants, refusal, halt, and continuation. Its broad scope is a proposition of the formal account, distinct from a claim that every physical application has already been independently reproduced.',
    connection:'In your engineering discipline, where is the difference between a requested action and an action that may legitimately acquire effect?',
    question:'How would you observe an inadmissible candidate failing to form a protected effect?',
    grade:'DECLARED', keywords:['urk','universal resolving kernel','kernel','lawful state','admissibility','standing','invariant'],
    sources:[source('Foundation and URK description','../foundation.html'),source('Consequence signature calculus','../consequence-signature-calculus.html')],
  },
  {
    id:'ahmr', number:'05', title:'AHMR & Continuance', kicker:'When conditions change',
    summary:'The public AHMR description distinguishes durable ascent, threshold-preserved continuance, review-gated states, and stop-domain states. The declared closure is bounded by its stated invariants. Continuance includes refusal and stop where standing fails.',
    connection:'Where does your field distinguish lawful continuation from merely allowing a process to keep running?',
    question:'After a material condition changes, which earlier standing must be reconsidered?',
    grade:'DECLARED', keywords:['ahmr','continuance','continuation','threshold','renewal','stop domain','harmonic','conditions change','condition changes','changed conditions','changed condition'],
    sources:[source('AHMR in the foundation','../foundation.html'),source('Continuance source checkpoint','../proofs/CONTINUATION-CHECKPOINT-2026-10-26.md')],
  },
  {
    id:'consequence', number:'06', title:'Consequence Custody', kicker:'Before formation, not a late gate',
    summary:'The V.A. public design examines whether a candidate movement can acquire lawful standing to become consequence at all. A permission check, approval log, pre-tool check, or REFUSE message alone cannot establish that a prohibited effect never formed by another route.',
    connection:'Take your example. What real-world effect would count as the consequence, and which routes can cause it?',
    question:'If authority is withdrawn or a condition changes, what independent observation would show the effect did not form?',
    grade:'REVIEW STANDARD', keywords:['payment','bank','settlement','consent','revocation','revoked','withdrawn','before power','consequence','custody','pre-tool','pre tool','execution','agent','fraud'],
    sources:[source('Public consequence examination standard','../proofs/EXAMINATION-STANDARD.md'),source('Try the consequence aperture','../consequence-aperture.html')],
  },
  {
    id:'proof', number:'07', title:'Proof Before Power', kicker:'What an examiner should demand',
    summary:'The published seven-part review separates a declared claim, the original carrier, governing conditions, positive and negative controls, change/replay, and alternate routes with witness identity. A synthetic fixture proves its own bounded scope; a claimed native result requires its own native carrier.',
    connection:'What does your discipline consider an original observable result—not an illustration or slide?',
    question:'Can you change one load-bearing condition, replay, and show independently what did and did not happen?',
    grade:'REVIEW STANDARD', keywords:['proof before power','review standard','examination standard','test','prove','proof','witness','negative control','negative controls','positive control','positive controls','replay','challenge','verification','evidence','receipt','audit'],
    sources:[source('Seven-part public review standard','../proofs/EXAMINATION-STANDARD.md'),source('Evidence hall with claim ceilings','../evidence-hall.html')],
  },
  {
    id:'pilot', number:'08', title:'Pilots & Original Evidence', kicker:'Evidence has an exact scope',
    summary:'The public estate preserves historical engineering and pilot source paths, separates recorded observations from declarations, and identifies native original packets that are not attached to this particular public release. Neither a missing public attachment nor a synthetic run settles a broader claim.',
    connection:'In your field, how do you identify the exact operating conditions, original run, and independent examiner for a pilot?',
    question:'What one bounded observation could an outsider reproduce without needing access to a private build?',
    grade:'HISTORICAL', keywords:['pilot','piloted','historical','original','record','deployment','production','real world','real-world','release','pilot evidence','pilot records','hospital pilot'],
    sources:[source('Historical evidence index','../proofs/HISTORICAL-EVIDENCE-INDEX.md'),source('Public pilot evidence release route','../proofs/PILOT-EVIDENCE-RELEASE.md')],
  },
  {
    id:'physical', number:'09', title:'Physical & KCD Examination', kicker:'Measure the world, not only a log',
    summary:'The KCD public series defines a separate physical examination program and its evidence requirements. A software decision log is not an independent physical effect witness. The public KCD route does not attach a completed instrumented native physical run.',
    connection:'What instrument could measure the actual protected outcome independently of the control software?',
    question:'If an alternate physical path exists, how would your test detect a bypass?',
    grade:'PUBLIC MAP', keywords:['kcd','physical','hardware','aircraft','airport','safety critical','instrument','gravity','wave'],
    sources:[source('KCD public examination program','../kcd/README.md'),source('Physical witness requirements','../examiner/PHYSICAL-WITNESS.md')],
  },
  {
    id:'safeguarding', number:'10', title:'Safeguarding & Human Oversight', kicker:'Protecting the person affected',
    summary:'Public safeguarding work asks for measurable intervention, privacy, valid human authority, changed-condition behavior, and a challenge or appeal path. A named human reviewer without usable power and evidence is not itself proof of a protected outcome.',
    connection:'Who can actually intervene, what may they see, and how can the affected person challenge the result?',
    question:'Which private information must stay withheld even while an examiner receives enough evidence to assess protection?',
    grade:'PUBLIC MAP', keywords:['child','children','safeguarding','privacy','human oversight','human','appeal','intervention','education'],
    sources:[source('Child safeguarding public route','../child-safeguarding.html'),source('Public examination standard','../proofs/EXAMINATION-STANDARD.md')],
  },
  {
    id:'repair-evidence', number:'11', title:'Natural Order Repair Evidence', kicker:'Preservation through transformation',
    summary:'The Shroud image-field examination records a specific structural sequence: release → holding/compression → convergence/transfer → re-entry/continuation. It finds recurring relation after correcting dependent image witnesses, with a central transfer crest at 0.431 of the normalized field. This is measured single-source structural evidence relevant to the Natural Order repair account; the historical physical mechanism and semantic meaning remain unresolved.',
    connection:'When something changes form in your field, what measurable relation survives the change, and what would distinguish real continuity from a repeated rendering?',
    question:'Can a second independent source reproduce this structural sequence under declared null controls, without inferring an unmeasured physical cause?',
    grade:'PUBLIC MAP', keywords:['natural order repair','repair','restoration','shroud','shroud synthesis','image field','rsif','electromagnetically resonant','resonant image','preservation through transformation','re-entry','reentry','transfer crest','structural information'],
    sources:[source('Repair evidence: measured witness and claim limits','../natural-order/repair-evidence.html'),source('Private examination and source replay route','../natural-order/access.html')],
  },
]);
