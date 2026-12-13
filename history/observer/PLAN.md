# QGF3 · Pre-measurement protocol

Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT · 2026-12-13

## Question and contrasts

Can the original enrolled A initiate a one-use release for a sealed object so that two fresh witness secrets are cryptographically necessary on the honest path? Compare with unmodified QGF2 at 1d4e4d0061ab5dd15f9691211abc556937ad7ee7. Distinguish the fixed recovery relation from the late release key.

| Time | Persistent or live state | New event |
| --- | --- | --- |
| Setup | seven triple-exchange protected links, roster, session, observer pin | B supplies a setup key, never a release authorization |
| Seal | A factor U, B factor V, independent witness factors X1,X2,X3, three pair capsules for a single data secret G | store all tickets and the fixed envelope |
| Rest | no release key or release shares | no vote, witness draw or opening |
| Request | exact object, roster with A and B, tickets, pair, entire channel manifest, continuation, nonce and fresh A return keys | registered observer signs and policy permits |
| Response | B binds its fresh return keys, selected witnesses verify votes and spend tickets | each independently samples 32 fresh bytes and protects them for A and B |
| C | HKDF over both draws and authenticated release context | A must encrypt its necessary factor under C, B must authenticate that encryption |
| Retirement | single release or abort | no live lease restored on restart |

## Threat model

Synthetic local classical experiment with active network interference, arbitrary attachment store, reordering and duplication, copied public records, compromise of individual factors, delayed notices and attempts to fork a live operation. Assume authenticated bootstrap, honest non-exporting A custody including its factor, serialization, trustworthy clocks and non-rollback journal, fresh randomness, at least one honest witness in each active pair, sound primitives, honest setup and eventual disposal of transients. Endpoints and issuer may be compromised in explicit weakened experiments. No physical uniqueness, human-presence, everlasting security or erasure premise follows from software. Never collect host credentials. No actual user registration, purchases, publication or contact.

## Falsifiers and measurements

1. Replay the historical order probe on all three pairs, approve and deny. For QGF3 record monotonic relative times of seal, rest, request verification, authorization, witness generation, C derivation, opening and disposal without key bytes. Any release on absence or refusal, pre-request witness draw, successful altered scope, mismatched protected record, or opening before both fresh draws falsifies the corresponding claim.
2. Run actual unwrapping against all 32 subsets of the five custody factors on disposable data. Even grant the object KEM secrets to the subset tester. Expect A, B and any two witnesses. Demonstrate the full prior-state reconstruction directly without invoking a request. Separate copied observer credentials from copied custody. Replay exact signed inputs and compare conflicting continuations. Change or remove each fresh contribution inside valid transport and check authentication, including a direct cryptographic intervention after signature checks. A deliberately weakened early-release path must succeed with captured static inputs. Two hypothetical releases from the same frozen relation should have different C yet recover identical data. This is a causal test, not a statistical proof of entropy.
3. Exercise all three pairs with two implementations, approved and denied. Include seven Python/JS role assignments, boundary sizes 1, 1063, 4092 and malformed sizes, both signature families, all three exchange families, incomplete quorum, duplicate/reused grants, wrong identity, recipient, object, version, expiry, retirement, restart, concurrent calls, stream order and abort. Verify shared disposable vectors in both languages. Verify historical evidence, rerun QGF2 regressions and keep failures. Test platform capability without accessing keys. Label virtual verification explicitly.
4. Use ProVerif on a stated idealization for request correspondence, both contributions, opening and secrecy. Demand reachability, veto and failing weakened controls. Treat inconclusive results separately. No proof of the implementation or hybrid combiner follows.
5. On one CPU host, warm up once per arm, then 12 paired blocks per series, alternating which profile goes first. Pair order 12,13,23 repeated, byte length indexed by (i + floor(i/3)) mod 3 into [1,1063,4092], i from 0. Use four workers per arm, same native signing backend, synthetic explicit decision, fresh identities, no dwell, process startup or human delay. Time first handshake to authenticated return, also record enrollment-inclusive and release-only times. Count generated, one shared copy and per-recipient protocol bytes from records and attachment lengths. Show enrollment and permit separately. Report medians, paired differences and descriptive 95% resampling intervals (10,000 whole pairs with replacement, seed 7313). No speed threshold. Repeat from a fresh snapshot with isolated dependencies and verify raw observations, model and artifact hashes.
6. Retain the plan hash and any corrections. A single unexpected acceptance blocks the affected claim. Repair, disclose and repeat. No post hoc substitution of a physical claim for a credential test.
