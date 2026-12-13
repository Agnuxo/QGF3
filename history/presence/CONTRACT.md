# QGF3-P1 v2 | Original observer and physical evidence

Francisco Angulo de Lafuente · https://orcid.org/0009-0001-1634-7063 · MIT

Experimental protocol, 13 December 2026. Parent [QGF3](../observer/CONTRACT.md). Version 2 is the only current extension. Version 1 is an archived control. **No production radio, live identity assessor, trusted hardware integration or quantum memory is supplied.** A complete deployment has to establish those physical trust boundaries first.

## Endpoints and trust

O is the individual independently enrolled with a supervised identity service. A is the sealing and requesting endpoint. B is a pre-enrolled recipient. C is a one-use logical opening key derived at both A and B. Two out of three witnesses independently sample fresh contributions. The eight reference stations are additional physical infrastructure. C has no surveyed position and cannot act as a range reference.

An attacker may know the PIN, passwords and all software signing material of O. Grant the attacker even the ability to get a new valid user-verified device assertion. Public commitments, past evidence and network messages may be copied or replayed. Each signature suite requires both components. Evidence about one enrolled subject must come from an independently trusted inspector. The inspector must check the person against the original protected record, check live voluntary approval of the exact intent on a trusted display, and directly supervise that same subject with the same identified instrument throughout capture. The signed verdict represents that decision. The software cannot establish whether the inspector told the truth.

Use an independent, commissioned terminal in the physical trust domain. Its non-delegable rapid-response capability and signing key must stay outside the copied observer credentials. The anchors must bind each authenticated unpredictable rapid exchange to that terminal, operation and reference time. Signatures attest to the resulting measurements after the fast phase. Their computation is outside the propagation interval. The fixed radio index is its physical position in a surveyed site record. The reference checks exactly eight distinct ordered radio identities. An arbitrary single compromised radio may deny service. At least seven truthful distance upper bounds to one responder are necessary for the spatial theorem. A session with multiple responders breaks the premise even if every signed local delay is correct.

The measured implementation has one process, disposable private keys and protected-journal logic. Separate policy, clocks, physical inspector, terminal, radio operators, custodians and enrollment domains are design assumptions. A real device must supply evidence for the claimed clock, ranging, firmware, key isolation, enrollment, anti-rollback and channel-binding properties. A signature on a client-reported RTT is inadequate. The optional FIELD API has no built-in producer. Never use MODEL keys for FIELD, expose the host adapters to a network, or use these scripts with real evidence.

## Order and protected object

1. Dedicate new issuer and policy keys to this installation. Pin O, the inspector, the terminal, the eight radios, a 32-byte opaque subject handle and a 32-byte digest of the surveyed site record. Bind their ordered digest to the policy key and enrolled WebAuthn credential. Domain separate the session nonce with this root before QGF3 starts. Session, object digest, recipient, selected pair and fresh return routes remain bound as specified in QGF3.
2. Run the fixed QGF3 suite and its encrypted record protocol. Keep ML-KEM-768, HQC-192, X25519, ML-DSA-65, SLH-DSA-SHA2-192f, HKDF-SHA384 and AES-256-GCM. Wrap the 60-byte QGF3 encrypted share W_U again. Sample an independent uniform 60-byte pad D. Store D and W_U XOR D under independent one-use AES-256-GCM keys with fresh IVs, different labels and identical bound object context. Remove W_U from A's active store. Only the event **P1 locked rest** denotes P1 rest. The previous QGF3 rest marker precedes the additional wrapping. Sealing must itself be trusted. Python clearing is best effort.
3. On the explicit dual-signed observer request, recompute the QGF3 release identifier z, verify the signature and check current lease and enrollment. Verify a fresh WebAuthn assertion for this exact intent at the pinned origin with user verification required and backup flags clear. Issue a new challenge with a uniform 32-byte nonce. The signed intent commits to the two ciphertexts, exact permit and observer signature. A copied O signature on another request cannot be reused.
4. Require the exact challenge at each anchor, one common pinned terminal ID, eight distinct 32-byte burst commitments, a terminal endorsement of all eight bodies and a positive inspector endorsement of the signed bundle. Check each range, chronology and the spatial certificate. Reject silent, expired, malformed or missing evidence. The 10 ms window covers acquisition timestamps, not later signatures. The inspector attests to the capture time within an already established supervised session. UTC and steady clocks bound the proof lifetime to 12 seconds. The session enrollment is bounded by 60 seconds and the original request by 30 seconds. The final deadline is conservatively rounded down to seconds. The claim concerns the capture interval only.
5. The policy and each single-use lock independently verify the same record inside the trusted adapter. Restore W_U only after both authenticated decryptions. Only then issue the ordinary QGF3 permit. The authorized operation is admitted once by the original journal owner. Revocation before admission destroys the locks and active role state. Once delivery has been admitted a concurrent revocation waits for its completion. A response cannot be recalled. No fallback is defined. A restart loses active state.
6. Only after admission can the two witnesses verify A and B, sample fresh secrets and return encrypted contributions. A must derive C to lock W_U for B. B must derive the same C to authenticate W_U before recovering the fixed object. Retire on completion or error. The copy of the object known to the original sender, copies retained after authorized delivery and an all-state breach are outside this property.

## Exact encoding at the evidence boundary

The executable definitions in [presence.py](presence.py) are normative for this laboratory. All concatenations are fixed-length byte fields. H is SHA-256, u64 unsigned big endian, i a single byte. P is ASCII `QGF3-P1/v2/`. The profile string fixes the budgets, geometry and version. The auxiliary signatures use the parent's dual signature routine over the whole domain-separated body. Every authorized public key has 2,000 bytes. Keep distinct component keys. Arrays use canonical index order 0 through 7.

~~~text
pins       = H(P, mode, PROFILE, subject, site, pkO, pkInspector, pkTerminal, pk0,...,pk7)
root       = H(P, "policy", pins, pkPolicy, H(enrolledCredential))
nonce      = H(P, "session", root, random32)
ad         = H(P, "escrow", root, domain, tx, objectDigest, manifest, pair)
locks      = Box(k0, D, P || "site" || ad), Box(k1, W_U XOR D, P || "subject" || ad)
intent     = H(P, "intent", ad, H(lock0,lock1), permitBody, H(signatureO))
challenge  = H(P, "capture", intent, u64(issuedNs), random32)
terminalId = H(P, "device", pkTerminal)
range_i    = P || "range" || challenge || i || u64(sampleNs) || u64(ps) || terminalId || burst32
terminal   = P || "instrument" || challenge || pins || H(P, "exchanges", H(range_0),...,H(range_7))
bundle     = H(P, "bundle", H(range_0,sig0),...,H(range_7,sig7))
inspector  = P || "supervised" || challenge || pins || subject || u64(seenNs) || 0x01
             || bundle || H(sigTerminal)
~~~

The two independent locks model separately held keys. The Python process can inspect both and has internal access to credentials. Its protected call path stands in for separately authenticated custody services. No secure transport for moving these secrets among administrative domains is implemented. A production verifier would require independent enforcement at each boundary, trusted intent resolution from the commitment and authenticated protected transport. Use uniform external denial and discard failed operations. No raw sensor measurements or signatures of a real person are collected.

## Clock and region calculation

The design uses an upper bound. Let c = 299,792,458 m/s, t the measured round-trip interval in ps, e = 1,000 ps the allowed early timestamp error, and rho = 20 ppm the maximum fractional rate error. The survey uncertainty is 50 mm. The separation of any two true capture times is bounded by 10 ms plus twice 1 ms clock uncertainty. Allow 12 mm of movement at 1 m/s. No nominal software, modem or responder latency is subtracted. These are engineering targets, uncalibrated on this computer.

~~~text
u_i [mm] = ceil(c (t_i + e) / (2 * 10^9 * (1 - rho))) + 50 + 12
||x - a_i|| <= u_i
~~~

Offsets cancel in a single clock's RTT. Drift and early-detection errors remain. A rapid phase must resist distance reduction, early guesses and delegating the response. A delay can only increase an honest bound under these assumptions. Accuracy at one nanosecond corresponds to 149.896229 mm of round-trip range, or 299.792458 mm for one-way timing. Variable scheduling, routing and multipath make ordinary ping unsuitable. A trusted physical layer must justify each budget. If any is unavailable the field decision is refusal.

### Cube and certificate

Put the site origin at the authorized center. The surveyed coordinates a_i are the lexicographically ordered corners of the cube with signs minus then plus and L = 10,000 mm. The allowed radius R is 3,000 mm. Require one point satisfying all eight balls. [vertex.py](vertex.py) first tries integer candidates and uses at most twelve projection passes. The final exact check is mandatory. A failed search can reject a feasible set. A feasible set can still be fabricated by multiple devices.

For any hypothetical point outside R, each honest bound implies

~~~text
2 a_i dot x > 3 L^2 + R^2 - u_i^2 .
~~~

Conservatively close the strict inequalities. For the four tetrahedral corners with indices 1, 2, 4 and 7, let v_j = 2 a_j dot x. Their opposite corners have indices 7 - j. Direct expansion gives sum(v_j) = 0 and sum(v_j^2) = 16 L^2 ||x||^2. The eight faces become four pairs of coordinate limits. Remove any one bad inequality. Three full intervals and the zero sum bound all four coordinates. Every vertex of a nonempty resulting polytope fixes three coordinates at endpoints. An inconsistent interval is handled by explicitly counting the violated constraint.

Enumerate four choices of free coordinate times eight endpoint choices. Skip points violating more than one inequality. If any surviving vector has sum(v_j^2) > 16 L^2 R^2, refuse. The squared norm is convex so every feasible polytope is in the convex hull of checked vertices. An exterior point would be in at least one such polytope and would violate the norm bound. This proves conditional containment. The independent all-balls witness prevents accepting an impossible input merely because the relaxed exterior sets are empty.

The [first bound](ranging.py) uses the second furthest projection of a cube corner along any direction. For sorted absolute unit components a >= b >= d, this is L(a+b-d) >= L/sqrt(3). At least one of the two extremes is honest. The simple certificate requires max(u_i)^2 <= 3L^2 + R^2 + 2LR/sqrt(3). Its common upper limit is 18,537 mm. The [shifted calculation](FOLLOWUP.md) removes some conservatism. Neither historical rule is a selectable fallback for version 2.
