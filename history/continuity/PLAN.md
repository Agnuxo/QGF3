# QGF3-S1 | Experiment registered before measurement
Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT

13 December 2026. Local research record. Parent QGF3-P1 v2 at da0b33255b53adb10cb3c6f05cb7b73420ebe374. Preserve that implementation, its signed-evidence experiments and the QGF3 controls. No production service, real user, radio, external account, public test target or quantum channel. An internal dated commit does not constitute public preregistration.

## State diagram

    protected enrollment -> bilateral genesis -> P1 seal + extra B lock
    -> encrypted A/B turns 1,2 -> full synthetic A copy at a quiet boundary
    -> turns 3,4 -> exact observer request -> final bilateral evidence
    -> consume B head and restore locks -> permit -> 2/3 draws -> C -> open only at B
    missing, swapped, inconsistent, stale, changed or revoked evidence -> no delivery

## Hypotheses

1. A hash chain within a copied endpoint is reproducible. Even with an honest B, two equivalent successor candidates can race. With independently protected, single-writer B state, at most one continuation commits per parent. It need not be the original. Expect both branches to progress if B and its protected state are themselves forked.
2. With the full current A software state, an active clone lacking fresh external evidence must not get an accepted message or C. Test a valid copied observer credential, off-site and on-site substitution, and grant the same UV capability. A co-located equivalent clone with all external checks falsely positive should be able to win from the midpoint without reconstructing the earlier timeline. Keep this as a decisive negative result. Do not equate opening at B with data theft by A.
3. After the copy, a passive reader of the public record cannot decrypt new protected messages by using the stolen state and the recorded headers if fresh private KEM inputs are unavailable. Attempt actual AEAD decryption, compare with the true keys and a deliberately deterministic successor. Test exposure of the new secrets separately. Old keys should not be retained at the application checkpoint. No claim about residual process memory or deleted files.
4. Every committed exchange including genesis and release requires fresh ordered contributions from both endpoints, two sets of eight independent signed reference records and binding to one conversation. Require both the P1 v2 absolute test and a conservative 2 m upper bound on the displacement between successive certified samples at each site. Require an initial and inter-sample deadline of 12 seconds by independent receiver wall and monotonic checks, plus inherited leases. Compare valid samples with discontinuities, wrong station, altered times, missing measurements and a hidden out-and-back between samples. No inference of continuous human presence from discrete events.
5. The final key requires an explicit observer request, both original P1 locks, fresh B participation and the selected QGF3 witnesses. C must be absent at rest and through conversation. Perturb each new dependency. Require no late or duplicate release. Complete custody including B and both locks must permit recovery offline. Physical continuity, non-rollback authority and entropy remain assumptions.

## Protocol and experiments

Use fixed distinct S1 domains. One synthetic object of 1,024 bytes per matched run. Four bidirectional turns of fixed-size test data for the main experiments. Each side encrypts its own data. New traffic keys include all three original exchange families. Use both original signature families. Keep the 2-of-3 choice, P1 terminal, inspection, virtual WebAuthn and all actor leases. P1 without the continuity layer is the paired control. Alternate the order across two blocks for each of 12, 13 and 23. Report median paired local cost, logical traffic and raw event offsets without secrets. Do not interpret workstation timing as propagation.

For all three witness pairs, run originals, distant clones, equivalent local clones, negative identity assessments and passive-copy controls. At the midpoint copy the complete modeled A endpoint including observer keys, session and channel state, actor signing capabilities and local journal. Grant access to fresh virtual UV in the strong attack. Keep B, witnesses, independent issuers, policy, inspector, terminals, radios and escrow distinct. Verify clone independence by substituting the copy into the actual continuation and release path. Test missing and altered records, cross-session substitution, rollback, message replay, branch races, clock failures, restart, refusal, changed recipient, lock corruption, incomplete quorum and a final replay. Add a control where a protected external decision alone is relaxed. Test more than one cut position or compare against multiple quiet boundaries. No harvesting or persistence of private keys.

Check the spatial inequality using at least 10,000 seeded bounded pairs plus a one-fault variant. Check the acceptance limits at and across clock boundaries. Enumerate competing transitions on a short finite model and use symbolic negative controls if available. Repeat in an isolated source and dependency environment. Verify parent hashes, previous evidence, fresh outputs and the final extracted archive. Flag all deviations, failures, negative controls and unresolved hardware tests. Keep results as descriptive case counts with fixed denominators.
