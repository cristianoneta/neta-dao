# crypto-bigint applicability review — 24 October 2026

## Finding and scope

Manual release [40073942022](https://github.com/cristianoneta/neta-dao/actions/runs/40073942022)
of source `789aa2195a42a68b181e73a5ba9ca6373a349863` stopped at the contract
dependency audit. No publication occurred. RustSec advisory
[RUSTSEC-2026-0387](https://rustsec.org/advisories/RUSTSEC-2026-0387.html)
describes secret-dependent timing in big-integer operations. Exploitability
requires affected operations on secret values and an observable side channel.
The upstream patched range is >=0.7.6. Our 0.5.5 dependency remains unpatched.

All seven contract lockfiles contain the same path: cosmwasm-std 1.5.11,
cosmwasm-crypto 1.5.11, k256 0.13.4, elliptic-curve 0.13.8, crypto-bigint 0.5.5.
The profiles contract additionally uses k256 as a dev-dependency. This assessment
covers these repository contracts and their local/CI tests. It does not certify
Juno validator/node binaries, external wallets or unrelated cryptographic packages.

## Why the shipped contract path is not affected by this finding

- CosmWasm 1.5.11 declares cosmwasm-crypto under
  `cfg(not(target_arch = "wasm32"))`, not its WASM dependencies. The seven locked
  `wasm32-unknown-unknown` normal/build graphs are checked before every audit.
  crypto-bigint, cosmwasm-crypto, k256 and elliptic-curve must all be absent.
- Native CosmWasm mocks verify signatures/recover public keys using public inputs.
  In our Rust source, direct k256 signing is confined to
  `contracts/neta-validator-profiles/src/tests.rs`, loaded under `#[cfg(test)]`.
  Keys are public, deterministic fixtures (`SigningKey::from_slice(&[n; 32])`).
  No production signing key is processed by this Rust test path.
- Production profiles call `Api::secp256k1_verify`; Names calls
  `Api::ed25519_verify`. The WASM implementation imports the chain host API.
  The chain host implementation/version is a separate scope, not replaced or
  certified by a website release.
- The backend Dockerfile installs npm packages and Node service files. The Pages
  build packages JavaScript and reviewed static assets. These contract Cargo
  lockfiles do not install a native Rust signing service in either deployment.

This establishes non-applicability to the reviewed shipped contract dependency
path, not a repair of the library or a general absence of vulnerabilities.

## Enforced, temporary exception

`scripts/check-contracts.mjs audit` still audits all seven complete Cargo.lock
files with current RustSec data. It grants the additional advisory ID only after:

1. The complete contract inventory matches the reviewed seven entries.
2. A SHA-256 fingerprint matches all contract Rust sources, manifests, lockfiles,
   local Cargo configuration, the pinned Rust toolchain and WASM build script.
   Changes require a new source and dependency assessment, not automatic repinning.
3. Cargo successfully resolves every locked WASM normal/build graph and confirms
   the four packages are absent. Missing, malformed or failed evidence blocks.
4. The assessment has not expired: **24 November 2026 at 00:00 UTC**.

The audit prints the exception and its expiry visibly. Every other security
advisory remains blocking, subject to the already documented, unchanged
RUSTSEC-2024-0344 exception. A new production dependency, Rust source change,
inventory change or expiry restores the block. Weekly security audits remain
enabled. This is not a global `continue-on-error` or a blanket advisory disable.

The guard has regressions for production-graph exposure, failed evidence,
changed source/lock/build inputs, incomplete inventory, symlinks and expiry.
Existing required CI still rebuilds contracts, compares shipped artifact bytes,
executes the real Juno governance regression and exercises the browser flows.
No contract source, lockfile, compiler, shipped WASM or on-chain state is changed.

During this CI run the local Juno test exposed a separate startup race: RPC
reported block 1 before the REST bank query was ready (HTTP 500, before any
transaction). The harness now waits for its initial balance/delegation snapshot
within its existing bounded startup poll. All later queries and execution
assertions retain their strict behavior.

## Upstream follow-up

elliptic-curve 0.13.8 requires crypto-bigint 0.5; 0.7.6 is not a compatible
lockfile-only update. Do not relabel an old version, apply an unreviewed local
cryptographic patch or migrate CosmWasm/compiler versions merely to silence the
scanner. Reassess a supported compatible upstream fix before the expiry; any
upgrade needs the existing contract/artifact compatibility checks. Remove this
exception when the old dependency is removed or upgraded safely.

Primary implementation references:

- [CosmWasm 1.5.11 dependencies](https://github.com/CosmWasm/cosmwasm/blob/v1.5.11/packages/std/Cargo.toml)
- [Native mock API](https://github.com/CosmWasm/cosmwasm/blob/v1.5.11/packages/std/src/testing/mock.rs)
- [WASM host imports](https://github.com/CosmWasm/cosmwasm/blob/v1.5.11/packages/std/src/imports.rs)
- [Crypto API](https://github.com/CosmWasm/cosmwasm/blob/v1.5.11/packages/crypto/src/lib.rs)
- [Upstream 0.7.6 changes](https://github.com/RustCrypto/crypto-bigint/pull/1365)

## Additive workshop review — 3 November 2026

Reassessed the workshop 0.4.0 attachment candidate. It adds bounded byte storage,
SHA-256 manifest/chunk checks using the existing `sha2` dependency, queries and
migration-state preservation. No cryptographic dependency, signing operation,
compiler, WASM target flag or host-service path was added. The only lockfile
change is this contract's package version. All seven locked WASM normal/build
graphs were checked again and exclude the four affected host crypto packages.
The input fingerprint is updated for these reviewed Rust changes; expiry and
all advisory gates remain unchanged. The mainnet 0.3.1 artifact remains pinned;
0.4.0 is a separate, undeployed upgrade candidate.

## Static Gno demo release reassessment — 24 November 2026

The scheduled assessment expired on 24 November. The Gno prototype introduces
only browser code, static assets and publication configuration; it makes no
network calls, signs no transactions and adds no package dependencies. Rechecked
the complete contract input fingerprint against the previously reviewed value:
`98e71e2e25d57fa59ef48a38138148026b2282fc5d72dec215d9ec1c00a973d6`.
No Rust source, Cargo lockfile, target, compiler or WASM build input changed.

Re-read the current RustSec advisory: the fixed range remains >=0.7.6. The locked
elliptic-curve 0.13.8 requires crypto-bigint 0.5; replacing it with 0.7.6 is not a
compatible lockfile-only update. Rechecked CosmWasm 1.5.11's target-gated manifest:
cosmwasm-crypto remains outside wasm32 builds. Repository signing-key uses remain
in test files with deterministic public fixture keys; production source continues
to call the chain's verification API. The Pages artifact adds no native Rust
service and does not change the separately scoped chain host.

The same applicability assessment is renewed until **24 December 2026 at 00:00
UTC**, with the exact fingerprint, inventory and four-package exclusion unchanged.
The complete locked target graphs and current advisory audits must still pass in
required CI before merge and again before the manual release. This reassessment
does not establish those CI results in advance, patch crypto-bigint, alter any
advisory scope or waive another finding. The original 24 November expiry above is
retained as historical evidence. Remove this exception after a separately reviewed
compatible dependency migration.

Additional versioned dependency reference:
https://github.com/RustCrypto/traits/blob/elliptic-curve-v0.13.8/elliptic-curve/Cargo.toml

## Release maintenance — 3 December 2026

The Exodus route release exposed newly published dependency advisories. The
JavaScript lockfiles update `cross-spawn` to 7.1.2 and `ws` to 7.5.14, the patched
versions identified by GHSA-ghv9-86vm-4v8m and GHSA-37g9-w4hg-h9qr. No application
API or signing behavior is intentionally changed.

RUSTSEC-2026-0620 concerns the AVX-512 backend of `curve25519-dalek`. The upstream
advisory explicitly says versions 1.1.0–3.2.1 require the nightly-only
`simd_backend` feature and AVX-512 compilation flags. This repository's pinned
3.2.0 host graph uses the ordinary integer backend. The audit now checks every
contract's actual locked host feature graph, rejects `simd_backend`, `nightly`
and any different dalek version, and also rejects dalek or ed25519-zebra in the
shipped WASM normal/build graph. Only after those checks pass is this advisory
classified as inapplicable to the reviewed build. This is not a cryptography
upgrade or a general dismissal of the advisory. The existing input digest and
24 December 2026 expiry apply unchanged; changed contract inputs fail closed.

References:
- https://rustsec.org/advisories/RUSTSEC-2026-0620
- https://github.com/advisories/GHSA-ghv9-86vm-4v8m
- https://github.com/advisories/GHSA-37g9-w4hg-h9qr

## 27 December 2026 — reviewed build inputs and immutable deployments

The seven active lockfiles update serde_json 1.0.151 to 1.0.157 for
[RUSTSEC-2026-0649](https://rustsec.org/advisories/RUSTSEC-2026-0649),
[0650](https://rustsec.org/advisories/RUSTSEC-2026-0650) and
[0659](https://rustsec.org/advisories/RUSTSEC-2026-0659). The three yanked
Serde 1.0.229 packages move to 1.0.230. No other Cargo dependency changed.
The non-blocking derivative maintenance warning remains. No advisory was added
to the ignore list. ESLint 10.17.0 resolves the development minimatch findings.

Reassessed the two expired scoped findings against the RustSec database at
a2b2d223778c83426a56eee2f20ae3eb3127c50e. The CosmWasm 1.5.11 target guard
and elliptic-curve 0.13.8 dependency on crypto-bigint 0.5 are unchanged.
All seven locked WASM normal/build graphs exclude the guarded packages.
All seven native Linux graphs use dalek 3.2.0 without nightly or simd_backend.
Direct signing in the contracts remains confined to deterministic test fixtures.
The native, host-only applicability findings therefore remain limited to the
same paths through **26 January 2027 00:00 UTC**. The unchanged graph guards
and the exact input digest
`1ec89f2112c1d34110b8c00b2eec18426248eaa8bb9ed516694a1d85e705e8c3`
are mandatory. There is no automatic renewal. The native dependencies remain
unpatched and outside the deployed WASM path. No assessment of other hosts
or third-party applications is implied.

Changing serde_json alone changed all five compared WASM files. The original
five builds matched the frozen files before the update. The new builds have a
separate checksum list and CI artifact names. The isolated reproduction check
takes the current contract sources and the corresponding lock from the pinned
pre-update Git tree, compares the resulting bytes against the original asset,
then discards the temporary build. Full Git history is required for reproduction.
Historic builds retain the old dependencies. The active build audit cannot
establish that historic contracts are patched. An explicit migration review
is required before using any new binary. No released asset, contract version,
authority or on-chain state changed.
