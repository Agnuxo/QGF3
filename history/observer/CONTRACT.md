# QGF3 · Request-bound release

Francisco Angulo de Lafuente · [ORCID 0009-0001-1634-7063](https://orcid.org/0009-0001-1634-7063) · [MIT](../LICENSE) · Research profile 3, 13 December 2026

## Scope and trust boundary

A seals a fragment for B. A has a separately pinned observer signing identity O and a live factor store. A request requires O plus A's approval, B's approval, the policy authority and two of three witnesses. Every honest role runs a serialized state machine. A role consumes a single transaction. Here “original” means the enrolled signing identity bound to the sealing session. The experiment has one administrative owner. The enrollment, verifier, trusted intent display, clocks and journals would need independent protection in a deployment.

A sealed fragment rests only for the remaining session lease. Losing a required live state, changing profiles or restarting aborts this instance. This is a protocol for short-lived conditional release. It specifies neither durable archival recovery nor a physical identification method. The A and B references implement the same private release key C at different moments. No central service stores it.

## Conventions and unchanged layers

Read the [fixed-suite contract](../diversity/CONTRACT.md) and [grouped signature contract](../performance/CONTRACT.md) for the bootstrap, handshakes, record framing, commitments, signature, attachment and chunk formats. Replace the profile magic and **all** profile-specific labels with QGF3. The changes here supersede the earlier object and release procedures. All strings are ASCII. Concatenation is denoted by ||. Unsigned integers use big endian. D is SHA-256 and H is SHA-384. All sizes are in bytes.

~~~text
P = "QGF3"
S = "QGF3/ML-KEM-768+HQC-192-pqcrypto1+X25519/ML-DSA-65+SLH-DSA-SHA2-192f/HKDF-SHA384/AES256GCM"
K(label,salt,ikm) = HKDF-SHA384(ikm, salt48, info = S || "/" || label, length = 32)
M(L,HQ,X) = "L" || L32 || "H" || HQ32 || "X" || X32
Box(k,m,d) = fresh_iv12 || AES-256-GCM(k,iv,m,aad=d) including tag16
Dual(m) = p || SLH-DSA-SHA2-192f.Sign(P || "/second" || H(m || p))
p = ML-DSA-65.Sign(m)
~~~

Require both signatures in order, 3,309 and 35,664 bytes. Public key sizes are 1,952 and 48. A hybrid public key is 5,730 bytes and its ciphertext is 10,098. Use all three components each time. These are experimental combinations. Pin exact library variants, especially HQC. On any failure stop, discard working keys, close all actors and reject without negotiation, partial output or fallback. Bootstrap a new key set for migration.

The seven links AB, A1, A2, A3, B1, B2, B3 retain fresh independent exchanges, dual-authenticated ordered vectors, four-flight confirmation, transcript-bound traffic keys, direction and sequence checks, chain advancement and final flags. Signer groups and certificate lengths are unchanged. Each protected record includes P, one step byte, the body below and 78 bytes of record overhead. Keep the four-record per-direction limit, 40,000-byte plaintext limit and unique per-record keys. Generate and withhold the unused steps 4 and 5 for the third witness. Use one fresh transaction per 1 to 4,092 bytes. Chain stream identifiers, length, index and previous release into each transaction nonce. Buffer output until the stream commits.

## Enrollment and persistent factors

Independently pin issuer I, operator T and observer O. Use ten unique transport and approval identities in AB123 order. Reject repeated components, prior role keys, untrusted observer pins, old epochs, missing leases and backward clocks. Define keys as all ten concatenated public keys, transport before approval for each role. Sign enroll with I. Store only public bootstrap hashes, spent markers, role-key fingerprints and epoch floors in the protected journals.

~~~text
enroll = P || "/roster" || epoch32bits || expiry64bits || D(I) || D(T) || O || keys
domain = D(enroll)
root = D(P || "/roster" || epoch32bits || keys || O)
tx = D(P || "/session" || domain || nonce32)
scope = D(P || "/scope" || root || tx || manifest224)
~~~

Each role checks its own entries in the seven-link manifest. B supplies setup = Q32 || hybridPublicB. This message provides an encryption address. It carries no authority to release. A encapsulates once, producing ct and M. Use the QGF1 setup and share equations in the QGF3 domain.

~~~text
base = H(S || "/setup" || scope || setup || ct)
G, U, V = independent random 32-byte values
X1, X2, X3 = independent random 64-byte values
wrap(role,secret,x) = Box(K("share/" || role,base,secret), x, S || "/share/" || role || base)
wu = wrap(A,L,U)
wv = wrap(B,HQ,V)
wi = wrap(i,X,Xi)
commits = D(w1) || D(w2) || D(w3)
dij = H(S || "/capsule" || base || ij)
slotij = Box(K("pair",dij,U || V || Xi || Xj),G,dij)
caps = slot12 || slot13 || slot23
salt = H(S || "/fixed" || H(S || "/object" || base || wu || wv || commits) || caps)
key = K("object",salt,M || "G" || G)
envelope = Box(key,u32(n) || payload || zeroPadding,salt)
offer = ct || wv || commits || caps || envelope
digest = D(offer)
~~~

The three pair slots total 180 bytes. A retains only wu among the wrapped factors. B retains the offer, its decapsulation state and three tickets. Each witness keeps an independent random ticket key and the associated commitment. Tickets keep the QGF2 form with the new domain. The A deposit to witness i carries Q, digest and wi. Each witness sends D(ticket) to A and ticket to B. B commits the ordered ticket hashes and an exact selection ij in 12, 13, 23. Setup requires all three deposits. The third witness may go offline after both acknowledgments. No release draw or C enters these equations.

## Explicit request and approval

A verifies the setup proof and all acknowledgments against the saved intent. On invocation of the request interface, A generates two fresh hybrid return key pairs in the selected order. A proposal grants no permission. A trusted signer compares the enrollment including O and B, object digest, nonce, manifest, Q, ticket hashes and selection to independently trusted expected values, recomputes z and signs the exact statement. The test harness uses the frozen sealing record as the expected intent.

~~~text
a = new_random32 || pubAi || pubAj
z = D(P || "/release" || scope || Q || digest || ticketHashes || ij || a)
observation = Dual_O(P || "/observe" || z)
permission = Dual_T(P || "/allow" || domain || tx || z || u64(limit))
approvalA = Dual_A(P || "/voteA" || z)
b = pubBi || pubBj
beta = D(P || "/recipient" || z || b)
approvalB = Dual_B(P || "/voteB" || z || beta)
~~~

T verifies O before issuing a permit. The primary and secondary approval custodians check the local view, selection, observation, permit and deadlines. The A journal atomically consumes the domain before countersigning. Every peer requires O's signature. B generates b only after authenticating the A attachment. The A attachment encrypts approvalA || observation and is 77,974 bytes. The B attachment encrypts approvalB and is 39,001 bytes. Each reference is 80 bytes, with a SHA-384 location and a secret key sent only in a protected record. Both use the QGF2 attachment equations with QGF3 labels.

## Witness return and materialization

A selected witness verifies the matching ticket and commitment, O, both endpoint votes, its membership and its live lease. It opens the ticket and samples a new 32-byte Ri. An honest witness only releases after its own countersignature. For each endpoint E in A,B encapsulate to that endpoint's new public key for i, yielding an independent ciphertext ctEi and three secrets MEi. Include only the encrypted return for that endpoint and a hash of the other. The same witness endorsement travels in a separate protected record on each link.

~~~text
dEi = H(S || "/return" || E || i || z || beta || ctEi)
LAi = ctAi || Box(K("return",dAi,MAi),Ri,dAi)
LBi = ctBi || Box(K("return",dBi,MBi),Ri || wi,dBi)
ti = D(P || "/receipt" || i || Ri || D(LAi) || D(LBi))
votei = Dual_i(P || "/vote" || i || z || beta || ti)
ad = H(S || "/live" || z || beta || ij || ti || tj)
C = K("gate",ad,Ri || Rj)
locked = Box(C,wu,ad)
~~~

Both endpoints require the two independent selected identities and the same beta. B also compares beta to its locally generated value. Each endpoint verifies its own return encryption, reconstructs the receipt from its own letter and the peer-letter hash and verifies both signatures on each vote. Neither endpoint sees the other letter directly. A encrypts wu under C once. B independently derives C, authenticates locked, decapsulates ct, checks both witness commitments, opens all required wraps, decrypts the corresponding slot and the original envelope, then validates the encoded length and every padding byte. The authenticated release of wu is the only path by which the honest B receives it.

| Step | Sender to recipient | Body | Size | Last from sender |
|---|---|---|---:|---|
| 0 | B to A | setup | 5,762 | no |
| 1 | A to B | offer | 14,558 | no |
| 1 | A to each W | Q, digest, wi | 156 | no |
| 2 | W to A | ticket hash | 32 | no |
| 2 | W to B | ticket | 152 | no |
| 3 | B to A | digest, hashes, ij | 130 | yes |
| 4 | A to B | a, refA | 11,572 | no |
| 4 | A to W | hashes, ij, a, refA | 11,670 | yes |
| 5 | B to W | ticket, b, refB | 11,692 | yes |
| 6 | W to A | beta, LAi, D(LBi) | 10,222 | no |
| 6 | W to B | beta, LBi, D(LAi) | 10,314 | no |
| 7 | W to A and B separately | votei | 38,973 | yes |
| 8 | A to B | locked | 88 | yes |

## Lifetimes and failure handling

The enrolled reference sets an exclusive 60-second maximum lease and a permit cutoff bounded by enrollment expiry and 30 seconds from proposal, with integer Unix seconds. After permit issuance the trusted host enforces the earlier limit on all participating roles, including A's materialization and B's return. The wire API delegates liveness, authority checks, storage and revocation to the host. A deployment must securely provision the signed policy and cutoff to each independent role. A grant in transit cannot recover an expired local lease. A signed retirement through an epoch ends local authority once applied. Delayed or suppressed notices remain a risk.

Reject simultaneous entry and discard an operation after any protocol failure. A busy call may reject a second caller while the accepted call finishes. Keep the non-rollback journal outside the copied state. Use fresh keys on any subsequent operation. Supplied code clears mutable buffers where practicable. It cannot guarantee erasure of immutable values, cryptographic library temporaries, crash images, operator logs or a plaintext copy retained by either endpoint.
