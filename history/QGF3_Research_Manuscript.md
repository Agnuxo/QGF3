# QGF3: Request-Gated Release and the Limits of Original-Observer Authentication

Francisco Angulo de Lafuente · Independent researcher · ORCID 0009-0001-1634-7063

Research manuscript · 13 December 2026 · Not peer reviewed

## Abstract

QGF3 asks whether a third contribution to a sealed object's release can be created only after the original observer explicitly requests it. We distinguish two claims: that a fresh contribution is causally necessary on a specified release path, and that only one physical person could ever cause that path to succeed. The first is testable; the second does not follow from software credentials, sampled position or quantum correlations. In QGF2, all six recorded control traces computed and split the third contribution before consent. QGF3 moves the request-specific contribution after the authenticated request and approval; two amended software series each recorded 21 mixed-implementation deliveries and 258 expected adverse outcomes. The total local median increased from 864.4 to 1,243.5 ms in the first series and from 869.7 to 1,278.5 ms in the repeat. A simulated presence extension rejected distant substitutions yet accepted locally equivalent endpoints when its external identity evidence accepted them. A continuity pilot preserved this limitation. Finally, an ideal Bell-state calculation shows that joint measurement can detect some changes to a shared resource but does not bind that resource to its original holder. The result is a research prototype for conditional release, not evidence of physical identity or a security certification.

Keywords: conditional release; threshold authorization; transcript indistinguishability; sampled continuity; quantum correlations; post-quantum primitives

## 1. Research question and contributions

The motivating analogy is three cities: information jointly supplied by A and B reveals a third quantity, C, which is not independently delivered. In QGF3, A is the enrolled requester, B is the designated recipient, and C denotes a logical contribution to release rather than a third party or an object in another physical dimension. The stronger proposal is dynamic: ordered exchanges between A and B should change what can be reconstructed at the next step. A space-time coordinate, a clock reading and a history of exchanged messages are candidate observations, not definitions of personal identity.

We study three questions. Q1: does the implementation require post-request evidence before issuing its release contribution? Q2: which additional observations discriminate an enrolled endpoint from a substitute, under which trust assumptions? Q3: can coherent quantum correlations rescue the stronger identity claim? Contributions are a paired comparison against the archived QGF2 control, a conditional limit stated directly in terms of verifier observations, and a synthesis of presence and continuity results with a separate ideal quantum calculation.

## 2. System model and acceptance criteria

A seals a fixed encrypted object for B. QGF3 distinguishes persistent recovery state from a request-specific value used by the authorized release procedure. The first must survive sealing if the same object is to remain recoverable. The second is issued for the current authenticated request, not stored as that request's pre-built release. A request is scoped to the enrolled requester, object, recipient and session. A policy check and two of three eligible witnesses gate release. B verifies the resulting evidence before opening. The configured release path rejects incomplete authorization and expired or inconsistent evidence. This is a description of the experimental architecture, not a normative wire specification.

Sealing → authenticated request → witness authorization → fresh contribution and recipient release.

A distinction in notation is useful. Let S₀ be the state retained at sealing; let R be the authenticated, scoped request. Let C_R denote the fresh release contribution issued for R, and M the recovered plaintext. The empirical statement is that the implemented path emits C_R only after the required events and does not complete without it. It is not the universal statement that M cannot be recovered from any possible complete view of S₀. A already has M at sealing; an authorized B can retain it. Complete access to the relevant custody state is outside the guarantee.

The original event-order test was defined at the request boundary. A positive trace must show successful delivery and a fresh release contribution after the request and its approval. A refusal must stop the approved release path. At a separate layer, P1 asks whether independent, freshly bound evidence improves discrimination in a specified model. S1 tests the stronger proposal of successive A/B exchanges with two sampled sites and a continuity rule. An identity claim fails if otherwise-equivalent endpoints can obtain the same observable decisions. No claim is made about all attacks, arbitrary failures or real devices.

## 3. A conditional limit on original-observer verification

Let T be the complete transcript accessible to the verifier, including fresh challenges, replies, externally signed judgments, timing observations and its relevant random choices. Let P and Q be the laws of T for the original and a substitute under a declared model. For any acceptance rule a(T) in [0,1],

> |E_P[a(T)] − E_Q[a(T)]| ≤ TV(P,Q).

This follows from the variational characterization of total variation; randomized acceptance can also be represented by an independent uniform draw. In an interactive procedure, if the conditional law of every next observable event is the same after each reachable history, the joint laws are the same by induction. Hence P = Q and the acceptance probabilities coincide. The statement does not assert that every substitute can produce the same observations. It specifies what an identity claim must rule out.

A fresh challenge constrains the response; it does not identify which person generated it if two entities can satisfy the same check. Likewise, a clock and a bounded region can improve observability under physical assumptions without identifying a person. Samples constrain the sampled times, not an unsampled trajectory. A cryptographic continuity check can bind a history to a session without proving uninterrupted physical presence. For a position-only quantum credential there are further known limitations when colluding adversaries can share arbitrarily large entanglement [4]; that result concerns its own adversarial model and is not a reduction for QGF3.

## 4. Experimental method

The QGF2 control was frozen at the public research.5 reference [1]. QGF3 results are taken from the final amended primary and isolated dependency-environment series, not pooled with early tests. Three witness pair choices were covered. Tests used disposable software fixtures, with mixed Python and JavaScript implementations on Windows. The record distinguishes successful deliveries from expected refusal paths. Counts are test-case coverage, not independent samples of real-world risk. The isolated run is a local repeat, not an external audit. The original timing pilot uncovered a mismatch between the intended and implemented cutoff; both its results and the amendment were preserved. Only the amended series enter Table 1.

Benchmarks used 12 alternating-order matched blocks per series and excluded one warm-up per arm. Total elapsed time spans the first handshake to authenticated return; it does not include physical travel, network provisioning, human latency or the deliberately imposed rest period. The statistic shown as a paired change is median_i(t_QGF3,i − t_QGF2,i), not the difference between two marginal medians. Intervals are the archived empirical 95% resampling intervals for that paired statistic (10,000 resampled blocks). They characterize the measured schedule, not the distribution of internet or human response times.

P1 adds signed checks from independent roles and a modeled ranging gate; version 2 requires joint feasibility rather than relying on pairwise geometric consistency. The spatial result is conditional on valid distance bounds and the stipulated one-fault model. QGF3-S1 is a subsequent pilot: four bidirectional turns of fixed-size test data for a 1,024-byte object, simulated spatial samples at both sites, ordered authenticated session evidence, the inherited release policy, and a bound on displacement between samples. Its comparator is P1 rather than QGF2. The prespecified independent S1 repeat was not present in the inspected artifacts, so we treat these numbers as exploratory.

## 5. Results

### 5.1 Request order and cost

The six QGF2 control traces cover all three witness pairs, one approval and one refusal per pair. All six computed and split the third contribution before consent; all three refusals still blocked delivery. Thus a refusal by itself did not prove that the contribution had not already been constructed. The amended QGF3 archive distinguishes construction of per-request evidence from the persistent sealed object's recoverability. Across both software series, 21 mixed-implementation deliveries and 258 expected adverse outcomes were recorded in each series. Local source and archive checks support this narrower event-order conclusion; they do not prove physical exclusivity.

| Amended series | Blocks | QGF2 median (ms) | QGF3 median (ms) | Median paired change (ms) | 95% resampling interval (ms) |
|---|---:|---:|---:|---:|---:|
| Primary | 12 | 864.40 | 1243.45 | +400.51 | [331.93, 453.01] |
| Isolated repeat | 12 | 869.74 | 1278.54 | +406.99 | [377.75, 459.12] |

The final QGF3 median was higher in both series. The increase occurs predominantly after the release decision rather than in the handshake: the primary median release-only paired increase was 397.1 ms, while the handshake paired increase was 0.45 ms. These are different paired summaries and are not additive. The virtual WebAuthn fixture checked the software handling of user-verification outcomes. It did not enroll an attested physical authenticator or establish the presence of a real person [5].

### 5.2 Presence and spatial evidence

The P1 v2 receipt records 40 transaction scenarios, six timed pairs and 58 evidence-refusal checks per series. The archived report gives zero openings in six simulated remote-substitution attempts and six openings in six locally equivalent attempts with accepting simulated inspector evidence. These contrasting cases support the view that the independent evidence is necessary under the model, while showing the limit of relying on its verdict. They are not measurements of impersonation in a real environment.

The geometry archive reports zero exterior admissions for 40,000 sampled positions under the stipulated model; correlated perturbations of those points are not additional independent draws. For a fixed 10,000-draw stratum, zero events corresponds to an illustrative one-sided 95% binomial bound of 1 − 0.05^(1/10000) ≈ 0.030% under independent, identically distributed draws. It is not a bound for field equipment, adaptive behavior or an unmodeled deployment. The same study recorded rejection of about 39.7% in a noisy honest-shell condition. As a calibration sanity check, the primary software loopback median was 83.65 microseconds; applying c·RTT/2 naively implies about 12.54 km on a single host. Application latency is therefore not a usable ranging measurement here. Distance bounding requires a purpose-built timing layer and measured error budgets [6].

### 5.3 Continuity pilot

The recovered S1 records contain six matched timing blocks, two per witness pair, and 24 prespecified or supplementary fixture paths in total. Recomputing the medians of the six stored paired differences gives +6,720.31 ms end to end and +763.19 ms in the release phase, each relative to P1. Recorded differences are positive in all six blocks; sample size and incomplete independent replication preclude a general performance claim.

In the midpoint subset using all witness pairs, none of the three distant cases opened and all three equivalent-local cases with accepting fresh external evidence opened. Equivalent-local cases also opened at the two supplementary cut positions tested for one witness pair. This is evidence against the stronger claim that message history alone binds release to the original physical observer. It is not evidence that arbitrary substituting devices can acquire the external evidence. The continuity condition certifies bounds between observations only; it cannot resolve an excursion entirely between two observations.

## 6. Quantum interpretation and analytical control

A physically meaningful interpretation of a “latent” contribution is a property of a joint state or an intervenable quantum process, not a missing file. Consider an ideal pair |Φ+⟩ = (|00⟩ + |11⟩)/√2, with density operator ρ. For any trace-preserving map E on the first half, the second-half marginal satisfies

> Tr_A[(E ⊗ I)(ρ)] = Tr_A(ρ) = I/2.

For an arbitrary second-half observable, this follows by moving the channel to its adjoint in the trace and using E†(I)=I. A local selected outcome may change a conditional ensemble; identifying the selection requires communicating the classical outcome. Thus the original requester cannot make a readable remote marginal change through an unannounced local operation alone.

Use Π = |Φ+⟩⟨Φ+| as an ideal joint measurement. The effect probability is Tr(Πρ). In the intact case it equals 1. Complete phase dephasing gives the equal mixture of |00⟩ and |11⟩, so the probability is 1/2. Independent replacement of one half gives I/4, so it is 1/4. An intact resource tested under the same measurement gives 1 regardless of who presents it. Therefore this test can characterize the presence of certain correlations under trusted preparation and readout. It does not certify identity or demonstrate that any quantum state was used in QGF3. The four results are algebraic checks, not shot counts.

| Joint Bell projector control | Acceptance probability |
|---|---:|
| Intact pair | 1 |
| Intact, different holder | 1 |
| Completely dephased | 0.5 |
| Independent replacement | 0.25 |

A future quantum experiment would require an explicit process hypothesis, interventions at fixed boundaries, controls for classical memory, and predeclared loss handling. A causal break (measurement and re-preparation at the interface) can test history dependence when the experimenter controls the preparation and later measurement [7]. Detecting dependence alone does not establish specifically quantum memory; the relevant classical alternatives and measurement assumptions must be tested separately. The present software studies contain no hardware experiment of this kind.

## 7. Assurance, limits and next experiment

The archived symbolic checks establish scoped correspondences, secrecy and reachability under idealized primitives and modeled authorities; they are not computational proofs for the full program [8]. QGF3 uses a classical implementation with post-quantum components. NIST's standards for ML-KEM and ML-DSA describe individual primitives [2,3], not the security of their composition, the custody architecture, or its enrollment. This study does not demonstrate resistance to a cryptographically relevant quantum computer. Neither the Riemann hypothesis nor relativistic clock variation is used as a security assumption or evidence.

A defensible next experiment would use calibrated rapid ranging, independently administered evidence providers, consented subjects, and a protected verifier. Preregister a displacement and timing budget, define who can observe each measurement, and report false acceptance and false refusal together, with separate missing-evidence cases. A blinded study should compare different people holding the same allowed device and the same person holding different enrolled devices; this separates person verification from device recognition. If the results cannot discriminate those cases, report a device-and-policy authorization result. No production deployment is justified by the present measurements.

Conclusion. QGF3 makes a fresh, authorized release contribution testable on its intended path and measures the price of adding policy, presence and continuity checks. The stronger physical-exclusivity hypothesis does not survive the equivalent-observation model. That negative result identifies what must be independently measured, rather than adding another software assertion to the same transcript.

## Data availability and study status

The public QGF2 control is version v1.0.0-research.5 [1]. The QGF3 and P1 archives are local research snapshots. Their ZIP digests were independently recalculated for this manuscript and matched project receipts. The S1 JSON files were read in place and hashed; no missing S1 replication was inferred. The supplementary evidence ledger lists source identities, aggregates, analysis assumptions and the six timing differences. No live system, real credential, human-subject data or network-facing security test was used in the manuscript verification. AI assisted synthesis and editing; the author should review the final text before external submission. No new code, experiment archive or paper was published or sent externally.

## References

[1] Angulo de Lafuente, F. Quantum Ghost Live, research.5. GitLab, 2026. https://gitlab.com/lareliquia.angulo/quantum-ghost-live/-/releases/v1.0.0-research.5

[2] NIST. Module-Lattice-Based Key-Encapsulation Mechanism Standard. FIPS 203, 2024. https://doi.org/10.6028/NIST.FIPS.203

[3] NIST. Module-Lattice-Based Digital Signature Standard. FIPS 204, 2024. https://doi.org/10.6028/NIST.FIPS.204

[4] Buhrman, H., Chandran, N., Fehr, S., Gelles, R., Goyal, V., Ostrovsky, R., and Schaffner, C. Position-Based Quantum Cryptography: Impossibility and Constructions. 2011. https://arxiv.org/abs/1009.2490

[5] W3C. Web Authentication: An API for Accessing Public Key Credentials, Level 2. Recommendation, 2021. https://www.w3.org/TR/webauthn-2/

[6] Brands, S., and Chaum, D. Distance-Bounding Protocols. EUROCRYPT ’93, LNCS 765, pp. 344–359, 1994. https://doi.org/10.1007/3-540-48285-7_30

[7] Pollock, F. A., Rodríguez-Rosario, C., Frauenheim, T., Paternostro, M., and Modi, K. Operational Markov Condition for Quantum Processes. Phys. Rev. Lett. 120, 040405, 2018. https://doi.org/10.1103/PhysRevLett.120.040405

[8] Blanchet, B. Modeling and Verifying Security Protocols with the Applied Pi Calculus and ProVerif. Foundations and Trends in Privacy and Security 1(1–2), 1–135, 2016. https://doi.org/10.1561/3300000004
