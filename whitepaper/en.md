# VE · The Truth of an Utterance

Veritas Enuntiationis · P. Wang · 1.1.0 · 2026-12-15

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

## Abstract

Two inspectors examine the same box. One looks through a hole and sees no red ball. The other opens the lid, removes the divider, checks every compartment and finds no red ball. Both can honestly say “I saw no red ball.” How much each report tells us about the contents of the box depends on what the inspection covered.

VE (Veritas Enuntiationis) proposes a procedure for adjudicating truth claims. Identify the referent of an assertion, test whether the object or relation exists in the specified domain at the specified time, and record the conditions of observation. If a test cannot be completed, report where it stopped.

> A proposition is true if and only if it is anchored to an entity that actually exists in the corresponding domain.

The axiom states the conditions for truth. VE asks what grounds a finite observer has for judging an assertion true. An object may exist long before anyone obtains evidence of it. VE distinguishes the times of existence, observation and judgment.

The four domains describe how finite minds understand existence. Reports give separate findings in the entity, symbolic and observational domains. The domain of the Real marks what those findings leave unexplored. Completing a measurement of an atom does not tell us everything about it.

The first engineering task is to accept a sentence, check atomic assertions, identify missing evidence and repeat a judgment when new observations arrive. Chapters 8–14 develop the theory and future design of a truth repository and a truth hypergraph. Neither is a prerequisite for a single judgment.

Keywords · truth assessment, anchoring, chains of phenomena, four domains, circularity, truth repository, truth hypergraph

## 1. Why does truth matter?

### 1.1 The vulnerability of human cognition

Someone who has always believed that everyone must marry may cite parental expectations, local customs and many happy marriages. Ask what “must” means and the claim needs to be reformulated.

“My parents expect me to marry” concerns particular people and their conduct. “In this community unmarried people face exclusion” describes a testable social relation. “Everyone ought to marry” proposes a norm. Even if both descriptions are true, they do not entail the norm. We need to identify its values or institutions and whom it governs.

Language lets us inherit experience we never had. We may inherit a conclusion and lose the conditions on which it depends. VE begins by recovering those conditions.

### 1.2 How AI hallucinations amplify the problem

A language model may change “locals usually do this” into “locals must do this” and supply a plausible history of the supposed rule. The causal story may look complete even when no such requirement can be found.

Fast generation facilitates the repetition of unchecked premises. A second article cites the first and a third cites the second. Readers may count three independent sources even though no new observation has been made.

### 1.3 From individual belief to public judgment

People mistake belief for knowledge. Researchers may count citations as replications. Institutions may confuse internal reports with the world they describe. Conclusions circulate while the paths by which they were tested become hard to reconstruct.

Who was involved, when and according to which observation? What could another person check by following the same path? Which parts can only the person concerned confirm?

## 2. What can existing tools answer?

### 2.1 The scope of fact-checking

A report says “A was present, so A chaired the meeting.” Finding A on the attendance list and confirming that the meeting took place still leaves the main relation untested. Who chaired it? We need records that identify the actual conduct of the meeting.

The value of a partial check depends on its target. After checking individual entities, verify predicates, direction, scope and implicit premises. VE lists these relations explicitly.

### 2.2 Search and retrieval-augmented generation

Retrieval-augmented generation (RAG) lets a model consult external material. Does a retrieved document concern this meeting? Does it record a plan or what actually happened? Do several documents share a source?

An agenda may name A as the intended chair while the minutes record that B took over. Both documents may be accurate. Distinguish the plan from the event before declaring a contradiction. Retrieval supplies material. Adjudication tests which claims it supports.

### 2.3 Valid inference and true premises

“Everyone present chaired the meeting” and “A was present” entail “A chaired the meeting.” One attendee who did not chair it refutes the first premise.

This argument can no longer establish the conclusion. A may still have chaired the meeting. Check what A did. A false premise, an invalid inference and a false conclusion are three different problems.

### 2.4 The limits of coherence

Mutually consistent statements may descend from a single mistaken draft. Coherence helps expose contradictions but cannot establish that the reported event occurred. VE traces dependencies to distinguish independent observation, repetition and circular proof.

## 3. Where VE begins

### 3.1 From coherence to anchoring

When you are sure a statement is true, what exactly have you established?

Consider “This seal is valid.” Inspect the physical seal to ascertain its existence. Consult the applicable rules, authorization and validity period to establish its legal effect. Only its user can confirm whether seeing it was reassuring. One sentence can prompt three different tests.

Anchoring is a traceable correspondence between an assertion and a particular object or relation. Identify the referent, give criteria for recognizing it and specify what evidence would support or rule out the assertion. A name alone supplies candidates.

### 3.2 What VE undertakes to do

Each judgment should leave a record that a reader can follow back to the proposition, its decomposition, its premises, its evidence and the interval for which it holds.

Public tests must state their methods and limits. A third party can verify someone's words but cannot confirm their feelings on their behalf. Chapter 7 describes the procedure. Appendix C gives a short checklist.

### 3.3 VE and theories of truth

These questions locate VE in relation to other approaches. They are not comprehensive accounts of those theories.

|Approach|Further question for VE|
|---|---|
|Correspondence|How can others locate the fact and check the correspondence?|
|Coherence|What evidence can be checked independently of mutually supporting beliefs?|
|Pragmatism|Which assertions does practical success support?|
|Redundancy|If “is true” can be omitted, what evidence does the remaining statement require?|
|Tarski’s Convention T|Once semantic conditions are specified, how can a judge obtain, record and review evidence?|

VE focuses on what the person making a judgment can do. What exactly has been tested?

## 4. Core axioms

### 4.1 The VE axiom

> A proposition is true if and only if it is anchored to an entity that actually exists in the corresponding domain.

The referent of “entity” depends on the domain. The entity domain comprises Wu and Li. Symbolic constructs and first-person experiences have their own criteria of existence.

“The cat is on the mat” involves three anchors. The cat and the mat each have physical existence and theoretical determinations identifiable through a chain of phenomena. We can point to this cat and explain the features by which we recognize it. These are two ways to identify one cat. The third anchor is the space occupied in this instance. A spatial attribute is a theoretical entity that refers to space itself.

Cover the cat with the mat. All three anchors remain, yet the sentence may change truth value. Who is on what? Here “on” requires support by the upper surface of the mat. Being higher in an image cannot establish support.

On(c,m,s,Te) binds cat c, mat m, space s and time Te. The anchors identify the participants. A relation record preserves roles, direction and test conditions. E denotes the particular spatial configuration so identified. Recording it requires no separate fourth entity.

The axiom concerns metaphysical truth. A procedure can report observed truth and other findings under stated conditions. An object may exist without a name. Our ability to justify a claim about it depends on how we name, observe and test it.

### 4.2 The truth function

Let P be an unambiguous assertion, R its domain, Te the time of existence and To the time of observation. After the circularity check, observed truth has the following condition.

`True_obs(P,R,Te,To) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te) ∧ Witnessed(E,R,Te,To)]`

Entity specifies the object or configuration and the criteria for identifying it. Exists states that it obtains at the target time. Witnessed requires evidence obtained at To that supports this assertion about Te. Both times must be recoverable from the record.

A photograph can be examined later. Explain how it bears on the scene at the time of exposure. Viewing it today cannot establish that the scene persists today. T_judge records when the judgment was made and is outside the truth condition.

#### Three results and their grounds

Evaluate one reading at a time. The results for atomic assertions are true, false and undetermined. A compact display can separate confirmed assertions from all others. The details must distinguish refutation from insufficient evidence so users know whether to withdraw the claim or observe further.

|Evidence|Result|Required detail|
|---|---|---|
|Identified referent and sufficient positive evidence|True|Observation path and scope|
|Identified referent and sufficient exclusion|False|Method, scope and time of exclusion|
|Unclear referent|Undetermined|Identification attempts|
|Existence neither established nor excluded|Undetermined|Why the existence test is incomplete|
|Checkable derivation awaiting observation|Undetermined|Flag as suspended. Give the derivation and proposed test.|

Record both reasons when the last two rows apply. Suspension preserves a prediction worth pursuing without assigning a probability. One genuine observation can suffice when it fully answers the question.

Start with the positive atom. For “There is no red ball in the box,” test for a red ball in that box at the same time. Finding one makes the original false. Adequate exclusion makes it true. Uncertainty leaves the negation undetermined as well.

### 4.3 The anti-circularity axiom

#### 4.3.1 What invalidates a circular argument?

If A rests only on B and B only on A, following the dependencies returns us to the start. A hundred intervening retellings add no independent support.

VE examines grounds for proof. Recursion, periodic motion and mutual interaction are legitimate subjects. A fully closed chain with no independent anchor fails the preliminary check as logically invalid. That finding concerns the argument. It cannot by itself make the proposition false.

#### 4.3.2 How to check for circularity

Trace dependencies from the assertion to premises, sources and observations. At each cycle, inspect every node for branches leading to independent evidence. Check every cycle on which the conclusion depends.

|Check|Procedure|
|---|---|
|Traversal|Record the nodes on each path. Stop a branch on revisiting a node and examine the remaining branches.|
|Independence|An anchor must independently support the relevant premise. It cannot rely for its validity on the conclusion inside the cycle.|
|Domain and time|Public anchors must belong to the entity or symbolic domain. Check target time, observation time, version and validity. Private experience cannot replace a public record.|
|Invalidation|Incomplete, expired or logically invalid records cannot serve as grounds. Mark missing material explicitly.|

A depends on B, B on A, and B also cites X. If X leads through Y and Z back to A, the loop has merely grown. If X independently supports the relevant premise, the cycle can pass the preliminary check. Testing the assertion still remains.

#### 4.3.3 Testing a claim of legitimacy

“Institution X is legitimate because everyone accepts it.” “Everyone accepts it because it is legitimate.” If each is the sole basis for the other, the argument stops at the preliminary check.

An independent survey may establish that a proportion of a sample expressed approval during an interval. Extending this to everyone requires evidence of coverage. From approval to legitimacy we need a stated norm. An independent source resolves only the dependency it supports.

## 5. Time and truth

### 5.1 How truth can change

Objects change. The evidence available to us also changes. Record these changes separately.

At nine a box contains a red ball. At ten someone removes it. At noon an inspector retrieves both recordings. The judgments for nine and for the time after removal can differ because the claims concern different times.

Now hold nine fixed. A divider obscures the first view. The inspector reports “undetermined.” Another simultaneous recording reveals the ball. The available evidence changed. Reassessment has not caused a second change to the box at nine.

“Possibly invariant” marks a supported proposition that its theory suggests may continue to hold within stated limits. This adds no new verdict. Later tests may narrow its scope. A past finding does not guarantee future confirmation.

### 5.2 Three timestamps

|Time|Notation|Question|
|---|---|---|
|Existence|T_exist|At what instant or over what interval does the object or relation obtain?|
|Observation|T_observe|When was evidence about that interval obtained?|
|Judgment|T_judge|When was the decision made and with which versions of rules and material?|

For a recording made at nine and reviewed at noon, identify the observer. Record capture and inspection separately. Mark absent observations explicitly. Never substitute the time of report generation.

“What evidence did investigators have in 1880?” and “What can we verify about 1880 today?” permit different evidence. Later experiments can inform a retrospective test without becoming part of the historical evidence available then.

## 6. The four domains

> Finite observers belong to the very world they seek to understand.

We cannot step outside the universe to observe it. People use bodies and instruments to observe, language to describe and can feel pain directly. A future AI with these capacities would itself remain part of the physical world.

What can be tested publicly? What holds in a symbolic system? What can only the person experiencing it confirm? What remains unexplored after all three judgments? The four domains delimit these questions. The entity domain comprises Wu and Li. The symbolic and observational domains have their own criteria.

### 6.1 The entity domain

#### 6.1.1 Public testing

VE assumes that the universe exists and that we who observe it are part of it. Every actual observation presupposes this world. The existence of the universe alone cannot establish that a particular object exists. That question calls for observation.

Another suitably equipped observer should be able to identify the referent, examine the method, obtain or verify records and report whether the result agrees. Independent surviving records can support review of an unrepeatable event.

#### 6.1.2 Physical and theoretical entities

Wu is the totality of physical entities. Li is the totality of theoretical entities. The same apple exists physically and can be understood as a theoretical entity specified by testable attributes. The distinction lets us ask how the object exists and what grounds our theoretical account of it.

A theoretical entity must lead back through a chain of phenomena to physical properties or processes. For a gravitational field, explain how its theoretical description relates to measurable motion. Naming it does not establish the link.

#### 6.1.3 Chains of phenomena

A chain of phenomena connects a theoretical entity to independently checkable events and measurements. State expected observations, conditions, actual records and the deviations that would call for reconsideration.

Many explanations fit a falling apple. If two predict the same records, those records alone cannot decide between them. Keep that limitation visible.

#### 6.1.4 Where the symbolic domain begins

Write the Chinese word for apple on paper. The ink, the meaning of the word and the apple on the table are distinct targets. Erasing the ink leaves the apple intact. A dictionary entry proves nothing about the contents of the table.

#### 6.1.5 The other three domains

Someone lifts an apple, sees its color and says “This is red.” The act involves a physical process, an experience and a name. We can measure reflected light under controlled conditions and ask which color classification the person uses. Neither test grants access to that person's experience or exhausts the apple.

### 6.2 The symbolic domain

#### 6.2.1 Scope of a symbol system

Words, mathematical notation, institutional rules, fictional characters and plots can be examined here. Specify the language, rules, work or edition. Characters sharing a name may differ between works.

#### 6.2.2 Recognized position and consistency

Locate the object within the chosen system. Check definitions, rules and context. To establish that an event occurred in a story, find textual support. Freedom from contradiction alone cannot establish that the author wrote it.

#### 6.2.3 Independence of symbolic truth

In a story that defines unicorns as horses with one horn, the definition supports “Unicorns have one horn.” In a search for such animals in nature the definition merely helps set search criteria.

#### 6.2.4 Risks of symbolic construction

A symbol can have a history, a precise definition and many mutually consistent descriptions. Counting descriptions as independent observations confuses kinds of evidence.

#### 6.2.5 Procedure

Fix the system and version, identify the referent and check the rules and text. Assess any additional claims about physical objects or events separately in the entity domain.

### 6.3 The observational domain

#### 6.3.1 First-person experience

What is happening to me now? Pain, anger, dreams, memories and desires can all be experienced directly. “I dreamed that seawater flooded the room” may be accurate even if the room stayed dry.

#### 6.3.2 Confirmation

The person concerned judges the specified interval. Confirmation that the experience occurred gives true, confirmation of its absence gives false, and uncertainty gives undetermined. A later recollection is a new report. It does not erase an earlier one.

#### 6.3.3 Privacy

“A said they were in pain” and “A felt pain” differ in who can confirm them. An authorized recording may support the first. Neither recordings nor physiological indicators make a third party the subject of the experience. The public repository excludes private experience records.

#### 6.3.4 Procedure

Identify the subject, content and time of the experience. A third party reports “undetermined” for lack of first-person access. Subjects may confirm immediately or keep private records. First-person grammar is a clue. “I” inside a quotation may refer to someone else.

#### 6.3.5 Experience within a symbolic world

VE allows subjects of experience within a narrative. Suppose Gwen feels angry in the story but another character believes her calm. Both claims can hold. One concerns Gwen's experience and the other a judgment about her.

A public procedure can verify how the text depicts Gwen without occupying her first-person position. Empathy during reading belongs to the reader. Distinguish the character's experience, the author's account and the reader's experience.

#### 6.3.6 Observation and the observational domain

Observed truth can be reported in all three adjudicable domains. The observational domain concerns first-person experience alone. Recognizing a report of experience cannot establish that a model itself has that experience.

### 6.4 The domain of the Real

#### 6.4.1 What remains unexplored

Specify a measurement on an atom with an instrument, precision and error limits. Did we obtain enough evidence to answer the question? Could the atom have properties we have never thought to ask about?

The first answer may be yes. It does not settle the second question.

#### 6.4.2 A thought experiment about serial numbers

Imagine that God assigned each atom a serial number and that numbered and unnumbered atoms yield identical results under every observation currently available to us. Can present measurements rule out such numbers? If they cannot, what would warrant saying that the numbers exist?

Imagine a civilization with an unfamiliar language for atoms. Translation may reveal different terms for one property or an ability to distinguish states identical to our instruments. Compare what each civilization can actually discriminate.

#### 6.4.3 The status of inexhaustibility

VE takes the inexhaustibility of physical things as a premise concerning finite knowledge. The serial numbers illustrate limits of observation without establishing their existence. A new word need not name a new physical property.

The observer is responsible for the part covered by the evidence. Success in one test cannot establish that everything about the object has been exhausted.

#### 6.4.4 Limits of a report

Consider anger again. We can record bodily changes, analyze the word and let the subject confirm the experience. VE calls what remains unexhausted by these descriptions the domain of the Real.

There is no fourth verdict column. Identify missing evidence when it is absent. Specify the question answered when a test succeeds. Neither task requires assigning truth to everything that remains.

## 7. How VE works

The procedure starts with a proposition and ends with a reviewable report on its assertions. One example runs throughout.

> The present king of France is bald.

### 7.1 Preliminary circularity check

Preserve the sentence and its known grounds. Trace their dependencies. The title “king” cannot by itself establish a current officeholder. When a node repeats, check for independent anchors under 4.3.2 before deciding to stop.

### 7.2 Enter the proposition

Fix “present” to the intended time, here 2026. We ask about an actual holder of the office and separately about the title in language. A stage role or historical figure would require a different reading.

### 7.3 Decompose the assertion

|ID|Atomic assertion|Test and prerequisite|
|---|---|---|
|A1|France has a reigning king in 2026.|Check the role, country and period for an actual incumbent.|
|A2|That incumbent is bald.|Identify a particular person through A1 before testing this attribute.|
|A3|“King of France” is an identifiable historical title.|Locate it in historical and linguistic usage.|

A3 checks the language of the sentence. It establishes that the title is meaningful but cannot establish A1 or replace A2.

Preserve negation, quantifiers, conditions and direction. “Not everyone agrees” cannot be decomposed into “Everyone disagrees.” List alternative readings and give reasons for each.

### 7.4 Looking up anchors

For public assertions, look up identifiers, domains, times and versions. Check participant roles and direction for relations. For experiences follow 6.3 without consulting a public record of private experiences.

|Result|Next step|
|---|---|
|Valid record|Check whether its definition and test path apply here.|
|No match|Try a new anchor. Record a provisional identification or explain the failure.|
|Expired record|Retain the previous version and check anchoring and existence again.|

Where does the first record come from? Assume an observer free of hallucination in this case, a functioning camera and an identifiable view of Earth. One genuine image can support “Earth existed when the image was captured.” No previous entry for Earth or fresh proof of the universe is required.

These are explicit assumptions. If all we have is a picture labeled “Earth” and cannot distinguish a photograph from a simulation, record that gap. When there is a specific reason to doubt an observation, reopen the relevant step.

### 7.5 Testing existence

A title can identify a historical role. To test for an incumbent in 2026, examine the institution and its officeholders during that interval. Earlier incumbents help identify the role.

Distinguish establishment, sufficient exclusion and an inability to decide between them at the target time. Report the third as undetermined. State why the existence test remains incomplete and what material is missing.

Consider a forecast of an occultation based on a tested orbital model and observational data. We can check the model, initial conditions and derivation in advance. Whether this event actually occurred remains undetermined. Flag it as suspended and give the predicted time, location and observation required. Even a well-founded forecast awaits observation. Missing data cannot establish nonoccurrence.

### 7.6 Reporting the verdict

The calibration example assumes no incumbent in 2026 to illustrate how an existence premise works. An actual inquiry would require verifiable institutional and tenure records.

|Assertion|Domain|Finding|Grounds|
|---|---|---|---|
|A1 An incumbent exists|Entity|False|The role is identifiable but vacant in the target interval.|
|A2 The incumbent is bald|Entity|Inapplicable|A1 is false. No particular person's hair can be examined.|
|A3 The title exists|Symbolic|True|The title has a definite use in context.|

“Inapplicable” records a skipped test without assigning truth to A2. No assertion concerns first-person experience. On the reading that commits the sentence to a current officeholder, the sentence is false in the entity domain. Record other readings separately. The symbolic finding is consistent with this result.

#### Minimum report

Retain the sentence, source, reading, atoms and dependencies. For each item give its domain, anchor, identification criteria, method, evidence and limits. Record all three times, record and rule versions, reproducible steps and reasons for missing checks.

Report each domain separately. An interface can foreground the entity domain without overwriting the others.

#### Where records go

The first stage needs only the sentence, atoms, anchor records and history of judgments. Reassess when evidence arrives, retaining earlier records. Incomplete, suspended or invalid arguments cannot supply affirmative grounds. Subjects confirm experiences immediately or keep them private.

Mapping to VE Engine 0.1. The prototype retains detailed labels. Group failed anchoring, suspension and “outside the adjudication channel” under undetermined and keep their reasons. Pending review indicates progress, inapplicable marks a skipped test, and logically invalid describes an argument. None is an additional truth value.

## 8. Structure and openness of the truth repository

### 8.1 Purpose and limits

This is a future design. An initial judgment can start from raw observations. A shared repository becomes useful when anchors are reused and dependencies between judgments must be traced.

Does box A exist? How large is it? Is the red ball inside it? All three questions can reuse an identifier. Dimensions and the position of the ball still need separate tests.

Store tested entity and relation anchors in the repository. Store propositions, atoms, anchors and judgments separately, linked by identifiers. A sentence can yield several atoms and each atom multiple judgments. Preserve previous reports. Link external material and original observations by provenance.

### 8.2 Structured storage of anchors

|Fields|Contents|
|---|---|
|Identity|Unique EID, name, domain, type and criteria for distinguishing namesakes.|
|Definition|Recognition criteria. For relations include type, participants and role order.|
|Test|Method, scope, source, existence status, observational limits and independent review path.|
|Time and versions|Three timestamps, expiry, record version, rule version and predecessor.|

Search by name, time, domain or identifier. Even matching names require checks of definitions and times. Recording participants in a relation differs from performing inference over a multiway connection.

### 8.3 Version history

Append reviews under the existing identifier. Keep earlier evidence and findings, explaining changes. When the original record concerned a different object, create separate records instead of silently reassigning an identifier.

Stop automatic reuse on expiry. Expiry requires review without implying disappearance. If the latest record is invalid, never silently fall back to an earlier positive record.

### 8.4 Openness and portability

When readers can see only the verdict, without knowing who judged what, when and on which grounds, the repository risks becoming an authority. Public records require four capabilities.

|Capability|What an independent reviewer can do|
|---|---|
|Query|Read public anchors, test paths and history without designated membership.|
|Mirror|Copy all or part of the records for offline review.|
|Migrate|Parse published formats and exchange records between implementations.|
|Verify|Trace updates and explain agreement or disagreement.|

Separate defining an object from establishing its existence. Theoretical entities require chains of phenomena. Check every supporting structure for circularity. Document incomplete tests. State the limits of public review if material cannot be published.

### 8.5 Distributed nodes and consensus without a central authority

Individuals and organizations can run their own nodes. A node can work independently in its chosen scope if it supports judgments, queries and reports.

If two nodes disagree about a red ball, first check the box and time. Then compare coverage, occlusion, changes in contents and recording versions. Votes cannot fill any of these gaps.

Record when the discrepancy arose, the versions and both paths. Append a resolution while retaining the disagreement. Nodes can align asynchronously.

At minimum, each party must know how to check the other's judgment. Even when disagreement remains, they should be able to locate the step at which it arose.

## 9. Evolution and recalibration

### 9.1 Estimating storage

Define the entities, relations and versions maintained by a node. With N active records averaging B bytes, raw active storage is N × B.

A billion records at 2 KB each require about 2 TB in decimal units, excluding indexes, historical versions, backups, replicas and original evidence. This example estimates capacity without claiming to measure all human knowledge. Relation counts can grow faster than entity counts.

### 9.2 Three layers of verification

|Layer|Trigger and responsibility|
|---|---|
|Frequent access cache|Reuse unexpired records when object, relation, domain, time and version match.|
|Deep verification|Repeat the test on a miss, expiry, changed conditions or dispute.|
|Continuous verification|Recheck on expiry or external changes, append versions and invalidate affected caches.|

A cache hit reduces retrieval cost without extending validity. Measure latency, reuse of expired records and retesting costs separately.

### 9.3 Revising the limits of a procedure

Review rules when an object defies classification, changes in reality cannot explain incompatible findings over time or the same path repeatedly fails. If isolated notes lose the temporal structure identifying a melody, revisit the representation.

Record the anomaly and reproduction conditions, propose a local correction, retain both versions for independent review and archive the former rule once the change is validated. Nodes may amend procedures within this scope without acquiring authority to rewrite the axioms.

### 9.4 Timestamps and rule changes

Version judgments separately from rules. Preserving both the evidence and rules in use at the time lets reviewers distinguish changes in the object, the evidence and the method.

## 10. The truth hypergraph

### 10.1 Why use a graph?

Retrieving entries about Mars and life together does not establish life on Mars. Define how to recognize life, the area and period under investigation, and whether the records support the proposed spatial and temporal connection.

Suppose a new process displays some signs of life but lacks a feature required by an existing category. Should we revise it, create a category or defer membership? How are concepts formed, corrected and linked to judgments affected by a revision?

### 10.2 Repository and hypergraph

The repository retains checkable records. The hypergraph makes connections, membership, dependencies and derivations explicit. They can share identifiers and storage while serving different inquiries.

|Question|Where to look|
|---|---|
|Who tested this, when and using which version?|Anchor records and version history.|
|Which roles link these participants in one relation?|Hyperedges and templates linked to the relation record.|
|What should be retested if evidence fails?|Dependency paths to affected nodes and hyperedges.|

A relation record may list many participants. The hypergraph also supports traversal by role, links across dimensions and dependency checks. Field count alone does not explain the distinction between binary and multiway relations.

### 10.3 Definition

> A truth hypergraph is an extensible structure of mappings between Wu and Li, linked by hyperedges, generated through meta-mappers and constrained by truth assessment.

Anchor a mapping before relying on it in inference. A proposed link may precede the search for a test, but remains a candidate until checked. The link cannot serve as its own proof.

## 11. Ontological foundations

### 11.1 Wu

Is an unseen apple still on the tree? Can we judge “This apple is now on the tree” true? The first question concerns an object, the second an assertion and its grounds. Their answer conditions may differ.

Wu includes all physical entities, including observers' bodies, their instruments and ongoing physical processes. Things can precede both their names and theories about them.

> A thing itself needs no anchor. Every proposition about it does.

### 11.2 Li

Li is the totality of theoretical entities. Symbols express Li. Distinguish the sign from its referent. The words “gravitational field” can be misspelled or erased. Revising the theory requires identifying a problem in measurements, reasoning or conditions of application.

Purely symbolic constructs are excluded from Li. A fictional character's genealogy and coherent history can settle textual questions. A theoretical entity requires a separately verifiable link to physical phenomena. Retain insufficiently supported candidates outside Li.

“Validated Li” emphasizes that a determination has passed the tests required for inference under specified conditions. Withdraw an application when it exceeds that scope.

### 11.3 Observers

> In every observation, physical things observe physical things.

Observers use bodies, instruments and signs to extract Li from phenomena. They can study themselves. Investigating neural activity, explaining the word “pain” and confirming present pain are three different acts.

People can extract different determinations from the same phenomenon. One studies ripeness, another the trajectory of a falling apple. Neither has to exhaust every property to make a checkable judgment.

### 11.4 Testing a mapping between Wu and Li

An explanation may accommodate every known case without providing an independent test. To support inference in the entity domain a mapping must satisfy three conditions.

|Condition|Question for review|
|---|---|
|Anchoring|Which independently testable events or measurements support this mapping? What would differ if the explanation were wrong?|
|Anti-circularity|Can the grounds stand independently? Can we still identify the observations without the explanation?|
|Timestamps|When did the phenomenon occur, when was the evidence obtained and when was judgment made?|

Suppose someone says an angel guided the falling apple. Competing accounts may cite the fall. If the angel is defined solely by the fall and then used to explain that same event, it lacks independent support. A narrative may use this claim. This single record cannot sustain it in public inference.

### 11.5 Validity and nesting of subsets of Li

Subsets of Li organize nodes by stated criteria. Every assignment needs a dimension, membership conditions, a chain of phenomena and a version. Track which assignments change with a parent category.

Classifying surfaces as red requires lighting, measurements and thresholds. A result that changes under another light may expose incomplete conditions. Creating a new class immediately could conceal the measurement problem.

Flag failed assignments and dependent conclusions. If a defining condition fails, review the relevant subset. Retain the old structure to explain why earlier judgments held or needed correction.

## 12. Components of the hypergraph

### 12.1 Symbols and basic relations

Identify a particular apple, the class of apples and the class of fruits separately. Fix the dimension and version before reading the example notation.

|Notation|Meaning|Example|
|---|---|---|
|x ∈ S|A node belongs to a subset of Li|Sample a ∈ Apples|
|S ⊆ T|Every member of S belongs to T|Apples ⊆ Fruits|
|T ⊃ S|T properly contains S|Fruits ⊃ Apples|
|H(V, R)|Template R connects participants V|A picks apple a in orchard B|

From membership of a in Apples and inclusion of Apples in Fruits, infer that a belongs to Fruits. First verify that Apples belongs to the same classification in both uses. A food and a brand with the same name cannot license this inference.

### 12.2 Physical entity nodes

Each node marks an identifiable object or event. Record its identifier, recognition criteria, existence interval, observation source and anchor version. Different names can refer to one object and one name to different objects. Check identity in both directions before merging.

A list of notes loses order, intervals and duration in a melody. Use Flow to preserve the process interval, conditions for continuity of identity and the original sequence for review.

### 12.3 Theoretical entity nodes

Record source phenomena, rules, scope and potential falsifiers. Distinguish the first naming of a relation from the time it may have held. A later theory can guide a retrospective test.

### 12.4 Hyperedges and participant roles

“A picked apple a from tree C in orchard B” involves a person, location, tree and fruit. A visiting the orchard, the tree bearing fruit and A holding an apple could all be true of different occasions.

A hyperedge binds roles in one event. Swapping roles can change meaning while retaining identical nodes. Record HEID, participants and roles, template, three timestamps, anchor path, validity and version.

|Field|Example|
|---|---|
|Relation and roles|Picking. Agent A, location B, source tree C, object a.|
|Event window|09:00 to 09:01 on a specified date with a common clock.|
|Test path|Track the same apple continuously from branch to hand.|
|Invalidation|A camera gap permits substitution or location, person and time cannot be aligned.|

Missing anchors, an inapplicable template, time conflicts, untraceable grounds or a wholly closed dependency prevent use as an established relation.

### 12.5 Relation templates

The metalogical layer specifies conjunction, disjunction, negation and implication. Abstract relations cover membership, inclusion, contact, action and direction. Concrete behavior templates give necessary roles and tests for acts like picking. State how a new template is derived and what distinguishes nearby actions.

### 12.6 Nesting and orthogonal dimensions

Classify an apple by variety, harvest batch and ownership. The same object has distinct criteria on each dimension. Orthogonal means separately classifiable without assuming statistical independence. Variety cannot establish ownership. Link them through evidence such as sale and delivery.

## 13. Meta-mappers and generation rules

### 13.1 Eleven meta-mappers

Meta-mappers define elementary graph operations. Generated candidates must pass the checks in 13.2 before reuse in inference.

|Symbol|Operation|Check|
|---|---|---|
|1|Discrete counting|Can we distinguish objects and avoid double counting?|
|∈|Membership|Does the object meet the criteria in this version?|
|Abst|Abstraction|Can shared features be traced to examples and tested against counterexamples?|
|Flow|Process|When does it begin and end? What structure would discretization lose?|
|∧|Conjunction|Can the assertions hold together under the same conditions?|
|¬|Negation|Does evidence exclude the case or did we simply fail to observe it?|
|→|Directed mapping|What direction and conditions apply? Causation needs independent evidence.|
|∨|Disjunction|Which alternatives hold or remain untested? Can several hold?|
|=|Equivalence or merger|Do both identifiers lead to the same object in the same domain and time?|
|Timestamp|Binding time|Are existence, observation and judgment distinguished?|
|Anti-circularity|Dependency check|Is the path closed? Is there an independent anchor?|

These operations belong to the current version. If they cannot represent an object, log the failure, propose a correction and preserve versions under 9.3.

#### The scope of negation

“No red ball was found in the visible area” reports a local search. “There is no red ball in the box” excludes one anywhere inside. If a divider hides half the box, the first may be true while the second remains undetermined. Exclusion requires coverage of the relevant scope.

### 13.2 Conditions for valid generation

Check in this order at construction. Reuse results while valid and recheck affected paths when premises, versions or evidence change.

|Step|Action|On failure|
|---|---|---|
|1|Separate raw observations from extracted Li|Preserve observations without promoting them to laws.|
|2|Check required anchors|List missing objects and tests.|
|3|Check time|Simultaneous relations need an overlapping interval. Flag conflicts.|
|4|Verify dimensions and mediation|Retain a candidate when no chain connects the criteria.|
|5|Check for circularity|Mark fully closed arguments lacking independent support as logically invalid.|
|6|Check traceability|Suspend reliance if sources and versions cannot be recovered.|
|7|Seek counterexamples|Narrow, revise or withdraw the mapping if a counterexample holds.|

Consider “All revolutions involve resistance to oppression.” If resistance defines the selected revolutions, finding it in all examples merely repeats the definition. An empirical test needs independent selection criteria and ways of identifying oppression, response and resistance.

### 13.3 Generation across dimensions

An apple is a biological classification, worker a social role and picking an action. Seeing someone take fruit from a tree and put it into a container links person, object and action. Employment as a picker requires evidence of work arrangements or equivalent grounds.

A mediating chain of phenomena supports each additional link. The evidence for one layer cannot automatically fill a gap in the next.

### 13.4 Generation from first principles

When existing classes and mappings fail to represent a phenomenon, VE derives a new candidate explanation from the phenomenon itself.

Record an independently checkable chain, extract an explanation and specify its limits. Test it against the chain, checking self-dependence and time compatibility. Bind the three timestamps and create anchors and graph structures after validation.

For relations derived from validated Li, list premises, rules and steps. A derivation may propose an observation. Compatibility with existing knowledge alone cannot establish that the observation has been made.

### 13.5 Anchoring gaps and suspension

The most useful information in an incomplete assessment is what to test next.

|Stopping point|Missing element|When to retry|
|---|---|---|
|Failed anchoring|Criteria distinguishing the object or relation|New identification material or method.|
|Incomplete existence test|Evidence establishing or excluding existence|Wider coverage, removal of obstruction or independent records.|
|Missing observation|Insufficient evidence and no checkable derivation|Specify a time and method of observation.|
|Suspension|Checkable derivation awaiting observation|Observation window, revised premises or counterexample.|

All rows are undetermined and reasons may overlap. For suspension, report the derivation, scope, independent evidence, possible counterexamples and observations needed. Without a calibrated probability model “likely” cannot be converted to a number.

A conclusion derived conditionally from a suspended claim must retain that qualification. Test independent paths separately. A gap in one branch need not invalidate every branch.

### 13.6 When to form a new subset of Li

Check sample identity and method before deciding whether an old definition is too narrow, evidence is incomplete or a new category is necessary.

Suppose a classification requires live birth of all mammals. The platypus challenges this condition. Retaining its mammalian status requires revising the exclusion of egg layers. Monotremes may be placed within mammals. Placing them alongside mammals at the same level would contradict that membership.

#### Six conditions

Check that the object is anchored and existing classes fail to express a relevant distinction. Verify that new features can be tested independently and the definition is noncircular. Complete times and versions, then specify conditions for downgrading, merger and revision. A name change alone cannot create a class.

#### Submission and review

Include the previous definition, counterexample, proposed criteria, affected members and anchors. Complete preliminary checks and bind time before admitting a candidate. Acknowledgment by an independent node indicates receipt without agreement.

|Timing|Action|
|---|---|
|No independent acknowledgment within 30 days|Return to pending status without activation.|
|At least one independent acknowledgment|Start a second 30-day review period on first receipt.|
|Active independent review succeeds|Mark reviewed and publish test path and scope.|
|Window expires without a valid counterexample or a positive review|Allow provisional use while awaiting active review.|
|Valid counterexample at any stage|Pause affected applications, publish the counterexample and return for revision.|

Both paths can operate together. Provisional use never automatically confers reviewed status. Reviewed versions remain open to counterexamples. Trial use is a collaboration rule. Evidence determines individual claims. Keep versions, objections and grounds open to independent inspection.

## 14. Distributed knowledge

### 14.1 Emergence

Two independent nodes study the same apples. One records variety and ripeness, another transport and damage. Once their batches, times and identifiers match, they can ask how ripeness relates to losses without having designed a complete graph in advance.

VE calls this formation of shared structures from local operations emergence. Nodes share initial rules for mapping, generation, first principles, classification, circularity and time. Whether this produces stable and useful structures requires testing.

### 14.2 Root and VEAI nodes

VEAI nodes observe, propose, test and maintain local versions. A root node receives, aggregates, compiles and distributes records and answers queries. It has no special authority to decide facts for others. Nodes can work offline and compare differences after reconnection.

### 14.3 Roundtables and external databases

Nodes may convene a temporary roundtable to reconcile definitions or examine disagreement. Exchange paths and repeat each other's tests. Record the conditions of agreement or retain both results and the first point of divergence.

Keep images, logs, archives and sensor readings in external databases. Nodes can extract candidate chains. Collection alone cannot qualify raw material as an anchor.

### 14.4 Aggregation, compilation and distribution

Recipients may decline incremental updates, defer them or keep forks. Compare manifests, compilation rules and distribution versions when mirrors disagree. Append corrections while retaining disputed records. Independent mirroring, verification and replacement guard against a single authority.

## 15. Construction, integration and limits

### 15.1 Implementation priorities

Build a standalone procedure first. With small test sets, can we reproduce a result, locate missing support after removing key evidence and correct a judgment while preserving its history when a counterexample arrives?

Store original propositions, atoms, anchors and successive judgments separately. Shared repositories, hypergraphs and cross-node cooperation come later. Once the process is checkable, language models can suggest classifications and links across dimensions.

### 15.2 Integration with large language models

|Layer|Responsibility|Test|
|---|---|---|
|Output screening|Separate factual assertions, hypotheses and unknowns.|Does occlusion turn “unseen” into “absent”?|
|Neurosymbolic cooperation|The model suggests candidates. A symbolic procedure traces premises, anchors and versions.|Can removal of crucial evidence restore an undetermined verdict?|
|Vector representations|Explore representations of nodes, hyperedges and versions for models.|Does a model persist in citing a superseded finding?|

These proposals can be tested separately. Withdraw or correct false factual assertions. Unknowns can appear as qualified questions or hypotheses. Quoting a false proposition for discussion differs from asserting it.

### 15.3 System limits

Limits concerning physical things. The graph retains Li already extracted. Broader coverage cannot establish exhaustive knowledge of Wu.

Self-assessment. What does “VE is true” claim? If the sole reason is “VE judges itself true,” the conclusion already serves as its own ground. Self-reference need not be paradoxical, but this loop has no independent anchor and cannot establish its own validity.

If the claim means that every definite verdict is correct for every applicable proposition, it is universal. Verification by individual cases alone requires exhaustive coverage. One independently verified error satisfying the assumptions refutes the claim. A general proof would require a formal system, assumptions and correctness criterion. No such proof is offered here.

Distinguish correctness from coverage. A procedure that always returns undetermined might never issue an incorrect verdict while serving no practical purpose. Report correct, incorrect and undetermined counts and their reasons.

Limits of first-person access. AI can recognize reports of experience and test associated public facts. “I am in pain” cannot give it the speaker's first-person perspective.

> A judgment can be complete while inquiry into its object continues.

## Appendix A. Formulas and execution conditions

### A.1 Identity in anchoring

> Because A, therefore A. / A, because A. / A, therefore A.

The first A initiates identification. The second denotes what a successful identification returns. The operation fails without a referent. Reading this as proof of proposition A by A would lead to the circularity discussed in 4.3.

“A is what A is” also means that the features used to identify an object on one occasion do not exhaust it.

### A.2 The anchoring formula

`True(P,R,Te) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te)]`

P is a disambiguated assertion, R the domain and E the object or configuration identified under all its conditions. Te, To and Tj abbreviate T_exist, T_observe and T_judge. Keep the referent fixed throughout a judgment.

### A.3 Observed truth

`True_obs(P,R,Te,To) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te) ∧ Witnessed(E,R,Te,To)]`

The observation must match the object, time and test requirements. The mere existence of an observation record cannot guarantee this.

### A.4 Anti-circularity

`True_obs(P,R,Te,To) ⇒ ¬Closed(Dep(P),R,Te)`

Dep(P) denotes the grounds of judgment. Closed refers to necessary dependencies that remain fully closed without an effective independent anchor after external checks. Check anchors when a cycle appears. Absence of cycles alone cannot establish truth.

### A.5 Decision table

Distinguish “the object does not exist” from “we cannot establish whether it exists.” The first is a negative finding, the second a state of evidence. Record the evidence before applying the table.

After preliminary and access checks, record identification K, sufficient support S and sufficient grounds for exclusion D for the same reading. Both support and exclusion must cover the target scope and time and meet the observation criteria of the domain. No means that the check found no sufficient grounds.

|K|S|D|Verdict|Reason or action|
|---|---|---|---|---|
|Failed|—|—|Undetermined|Explain why anchoring failed.|
|Successful|Yes|No|True|Give the supporting path.|
|Successful|No|Yes|False|Give the exclusion path.|
|Successful|No|No|Undetermined|List gaps. Flag suspension where 13.5 applies.|
|Successful|Yes|Yes|Undetermined|Conflicting records. Review identity, time, method and version.|

Unchecked items await review and cannot default to No. Mark a wholly unsupported circular argument as logically invalid and seek independent grounds. Report undetermined if no path is available or first-person access is lacking. Mark an attribute test skipped because its premise was excluded as inapplicable.

### A.6 Repository versioning

`Version(E, n + 1) = Version(E, n) + 1`

n counts completed appends in one series. Retain original timestamps. Forks require node identifiers and parent versions. Matching integers alone cannot establish identity across nodes.

### A.7 Chains required for theoretical entities

`Admitted(E,R_E,Te) ⇒ PhenomenonChain(E,Te)`

This applies to theoretical entities. Admitted means eligible for inference in the entity domain. A chain of phenomena is necessary. The other generation and assessment checks must also pass.

### A.8 Time

`True(P,R,t1) ⇏ True(P,R,t2)    [t1 ≠ t2]`

Truth at one time alone cannot establish truth at another. Evidence covering an interval may support judgments within it if the grounds for coverage are stated.

### A.9 Domain separation

R_E, R_S and R_O denote the entity, symbolic and observational domains. P_E, P_S and P_O denote readings of an expression in each.

`True(P_E,R_E,Te) ⇏ True(P_S,R_S,Te)`

`True(P_S,R_S,Te) ⇏ True(P_O,R_O,Te)`

`True(P_O,R_O,Te) ⇏ True(P_E,R_E,Te)`

Truth in one domain cannot by itself confer truth in another. Explain how cross-domain evidence connects a source record to a target assertion and test it in the target domain.

### A.10 Generating a process entity

`Flow(σ) → ProcessNode(σ)`

σ denotes a publicly observable process extended in time. Use a process node when isolated nodes lose essential temporal relations. Record interval, method, recognition criteria and chain of phenomena. Check circularity. The arrow here denotes generation.

#### Notation and scope

⇔ denotes equivalence, ⇒ implication, ⇏ lack of inference from the left alone, ¬ negation, ∧ conjunction and ∃ existential quantification. Specify the meaning of graph arrows in each template. Distinguish temporal order, evidential dependence and implication.

## Appendix B. Key terms

### B.1 Judgment and domains

|Term|Meaning in VE|
|---|---|
|Truth value|Whether an assertion holds for its referent, domain and time.|
|Metaphysical truth|The condition in the axiom, independent of a particular judge obtaining evidence.|
|Observed truth|Truth reportable after anchoring, existence and observation checks in the relevant domain.|
|Possibly invariant|A true proposition may continue to hold within its theoretical scope.|
|Entity domain|Wu and Li. Physical and theoretical entities are publicly testable.|
|Symbolic domain|Signs, institutions, formal rules and narratives within a specified system.|
|Observational domain|Experience directly given to its subject.|
|Domain of the Real|What remains unexhausted by judgments in the three domains.|
|Anchoring|Identifying an object or relation by explicit criteria and a traceable path.|
|Existence test|Checking whether an identified object or relation obtains in the target interval.|
|Chain of phenomena|Independently checkable events, measurements and links grounding a theoretical entity.|
|External anchor|A valid independent record supporting the relevant premise outside the loop.|
|Suspension|A reason for an undetermined verdict. A checkable prediction awaits observation.|
|Three timestamps|Times of existence, observation and judgment.|

### B.2 Terminological boundaries

Observation describes how evidence is obtained. The observational domain restricts who can confirm experience. A domain determines test criteria. A dimension typically classifies within the graph. Multiple classifications of an apple do not add domains.

### B.3 Wu, Li and generation

|Term|Meaning in VE|
|---|---|
|Wu|All physical entities including observers and instruments.|
|Li|All theoretical entities. Purely symbolic constructs are excluded.|
|Validated Li|Li with a checkable chain of phenomena meeting applicable constraints.|
|Purely symbolic construct|A construct holding only in a symbol system, with no corresponding physical chain of phenomena.|
|Subset of Li|A collection organized by a dimension and membership criteria.|
|Node|An entity identifier in the graph. Process nodes preserve duration.|
|Hyperedge|A structure linking participants in one relation by role.|
|Relation template|Rules for type, roles, direction, conditions and testing.|
|Meta-mapper|An operation generating or constraining graph structures under 13.1.|
|Mediating chain|Phenomena independently supporting a cross-dimensional link.|

### B.4 Storage and collaboration

|Term|Meaning in VE|
|---|---|
|Truth repository|Versioned entity and relation anchors in the entity and symbolic domains.|
|Truth hypergraph|An extensible structure of Wu–Li mappings, membership and hyperedges constrained by anchoring.|
|VEAI node|An independent local computing node with assessment and generation rules.|
|Root node|A shared node receiving, aggregating, compiling and distributing records.|
|Roundtable|A temporary protocol for exchanging paths, independent review and flagging differences.|
|Emergence|Local generation under shared initial rules gradually producing larger mappings.|
|Version alignment|Comparison of versions and sources across nodes with traceable differences retained.|

## Appendix C. Quick procedure

### C.1 From sentence to report

|Step|Action|If conditions fail|
|---|---|---|
|1 Register|Save text, source, target time and context.|List alternative readings of ambiguous references.|
|2 Precheck|Trace dependencies and check cycles for external anchors.|Mark a fully closed argument without independent grounds logically invalid.|
|3 Decompose|Preserve quantifiers, negation and necessary premises when identifying atoms.|Return new dependencies to precheck.|
|4 Identify|Establish domain, access, object, relation and roles.|Respect first-person limits. Try new anchors after a lookup miss.|
|5 Existence|Check coverage and evidence at the target time.|Explain any incomplete existence test.|
|6 Observation|Apply A.5 to support and exclusion. Return true, false or undetermined.|List conflicts and flag predictions awaiting observation under 13.5.|
|7 Report|List results by domain with grounds, versions and review paths.|Never fill a gap using another domain's verdict.|

### C.2 Review exercise

“At nine there was a red ball in box A.” A photograph through a hole at nine shows the front half without a red ball. A complete view at five past nine shows no red ball.

The first view misses part of the box. The second cannot settle its contents five minutes earlier. Without evidence ruling out intervening changes the result for nine remains undetermined because the existence test is incomplete.

If another synchronized view at nine shows a red ball behind the divider, append a new judgment. Preserve the old report so reviewers can see why the conclusion changed.

## Authorship and copyright

### Origins and author statement

P. Wang proposed the axioms, procedure and architecture of VE. The author used AI models to examine arguments and refine the structure. AI assisted with editing, rewriting and translation. The Simplified Chinese text governs all translations.

The author acknowledges the influence of Lacan's three registers. The four domains and criteria used here follow the definitions in this paper.

Chapter 3 locates the questions under study. Hypothetical examples illustrate procedural tests and do not constitute independent empirical findings.

### Version record

Author · P. Wang

Revised from the Chinese 1.0.4 manuscript.

Whitepaper 1.1.0 · 2026-12-15

Project · https://github.com/PingWang-1984/ve-whitepaper

### Copyright and permissions

© 2026 P. Wang. Some rights reserved. The following applies to the text. The respective agreements govern.

Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) permits copying, sharing and adaptation, including commercial use, subject to its terms.

License · https://creativecommons.org/licenses/by-sa/4.0/

For additional permissions for research, teaching and publication see [Academic-Use-Agreement.md](../Academic-Use-Agreement.md). For uses outside the general license see [COMMERCIAL.md](../COMMERCIAL.md) and contact the author.

Discussion · https://github.com/PingWang-1984/ve-whitepaper/issues

Contact · 198914151+PingWang-1984@users.noreply.github.com
