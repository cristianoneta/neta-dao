# Cosmoot public development handoff

## Collector and dependency maintenance — 27 December 2026

The Juno distribution collector uses a height-checked archive and verifies
retained block anchors before advancing. Staking reads require the original
height and withdrawal owner. Main and membership jobs can wait longer for the
same publication lock. A source change cannot repair a running host by itself.
Keep all checkpoints and verify their progress independently after installation.
The [dependency review](docs/SECURITY_REVIEW_2026-10-24.md) distinguishes new
builds from frozen artifacts. This work does not deploy contracts.

## NETA Exodus routing — prepared, 3 December 2026

The owner requested the existing NETA migration application at `/exodus/` on
cosmoot.com. A fixed proxy preserves that path for the six pages, assets and
registration API. Only bounded same-origin JSON registration requests may write;
the independent application verifies wallet signatures and preserves its records.
Visitor cookies and authorization headers are never forwarded. Unexpected app
markers, redirects, login responses and oversized bodies fail closed. Existing
`/demo/`, Markets and snapshot routes retain their behavior. The new route remains
unlinked from public navigation and excluded from search indexing.

This is a routing candidate, not confirmation of production activation. The
independent app must first support `/exodus/` and its identity marker. Required
repository checks and one deliberate Cloudflare release complete activation.
See [the routing contract](docs/NETA_EXODUS.md).

## Independent governance publication — routing candidate, 25 November 2026

The governance app has a separate public deployment with the same directory,
read-only chain adapters and browser-local prototype. The candidate changes only
`/demo` and `/demo/*` routing to a fixed public origin; the original demo source
and packaged assets remain available for an explicit rollback. The visitor keeps
the `cosmoot.com/demo/` URL and local draft storage. The proxy checks the expected
application marker, strips credentials, rejects redirects and reports unavailable
responses as 503 rather than showing login content or an older app silently.

The independent app is published and browser-verified with 44 proposals and all
three sources connected. The same-origin routing is not live yet: it still needs
review, required repository checks and one deliberate Cloudflare release. Later
app updates can publish independently without changing the main release policy.

## Governance directory and live proposal reader — live, 25 November 2026

The unlinked `/demo/` landing now selects AtomOne, Gno.land and GnoSwap. GnoSwap
has deployed protocol governance and is clickable. Read-only mainnet adapters load
retained proposal history, discover new proposals on visible-page refresh and
preserve each source's voting and execution semantics. Source failures and partial
coverage remain explicit; this is not a durable proposal archive. The original
People, Treasury and discussion concept remains a labelled browser-local
simulation at its existing links. No wallet, name or social-provider write is added.
PR #355 merged as `cd7ea42`; the deliberate Cloudflare release
[45705384284](https://github.com/cristianoneta/neta-dao/actions/runs/45705384284)
succeeded on 25 November at 21:40:32 UTC. Public verification found all three
sources connected and 44 retained proposals (21 AtomOne, 21 GovDAO, two GnoSwap).
See the [source and verification record](docs/GOVERNANCE_DEMO_2026-11-25.md).

## Markets collector source reconciliation — 25 November 2026

The combined market-history and pool-collector changes from PRs #351 and #352
were absent from main despite their documented host activation. PR #352 has now
merged after successful required checks and includes #351's source; GitHub also
marked #351 merged through that ancestry.
The merge preserves the Gno demo and the current contract-audit applicability
review from main. Collector scripts, configurations and systemd units are byte
identical to the previously reviewed #352 head; this reconciliation does not
install services, restart collectors or replace production data. Required checks
passed before integration. The next encrypted archive backup remains a
separate operational acceptance item.

## Gno demo candidate — 24 November 2026

An isolated, unlinked `/demo/` concept provides Proposals, Treasury and People in
the owner-requested grayscale Cosmoot Markets style. Wallet connections, names,
fees, social-account confirmations, votes and payments are explicitly simulated;
comments and profile changes persist only in the current browser. There are no
Gno, GNS or social-provider writes. The route carries noindex directives and is
public to anyone with its URL. The original concept was observed live on 25 November; the existing public
navigation is unchanged. The newer live directory is described above.

## Osmosis inventory normalization — active, 24 November 2026

Filtered SQS bank balances omitted tiny GAMM holdings and both assets of empty
concentrated pools. The former target-denomination check stopped the remaining
inventory at the first such pool. Native pool models now establish constituent
identity; GAMM reserves come from their explicit model amounts, and absent CL
amounts remain unknown. Wrong or malformed pool rows are reported as partial
without hiding later valid rows. Redemption/backing exclusions remain intact.

A retained native pool can gain only model-proven missing constituents; removed
or substituted denominations still fail validation. Earlier observations,
first-seen times, trade valuations, archive offsets and scanner cursors are
preserved. The already activated known-USD-subtotal fields are included in source.

A live read-only check completed all five inventories with 961 unique Osmosis
trading pools after the existing exclusions. All 799 matching published token/pool
views passed retained-identity checks, including nine verified completions.
Nineteen inventory regressions and the existing pool/history/indexer checks pass.
The owner confirmed successful installation with 25 deterministic checks and all
five live inventories complete. Independent public verification of the 24 November
11:35:53 UTC scheduled publication confirms all inventories complete, 1,041 of
1,041 pools observed (previously 841 registered), and no index errors. The asset
views contain BTC 271, ETH 105, SOL 47, ATOM 541 and JUNO 128 pools; each reports
partial=false. Osmosis indexing reached its target at height 75,993,133. The
known-USD-subtotal fields remain present; new pools build history from their real
discovery time and incomplete older trade valuations remain visible.

The source revision passed 60 focused collector tests and the private installer
passed 13 failure and preservation tests. Its general repository checks passed;
the separate contract dependency audit remains blocked because the existing
RUSTSEC-2026-0387 applicability review expired on 24 November. No security
exception was extended. Host access and backup receipts remain private.

## USD reference repair and ROAR archive — active, 23 November 2026

ROAR activation stopped during its read-only preflight before any host changes.
A live diagnostic verified its Terra pool, factory registration and simulation,
then received HTTP 403 from the shared Osmosis CoinGecko proxy. Existing LUNA,
SOLID, CAPA, BTC and ATOM price observations had also stopped updating.

The adapter now reads CoinGecko directly, with the previous proxy as fallback.
It retains exact asset IDs, positive finite prices, dated source timestamps and
freshness checks. Parallel assets share one batch per provider per minute;
failures are cached too, avoiding repeated requests to a rejected endpoint.
Errors retain bounded provider/status context without response bodies or headers.
No fixed dollar price or fabricated observation fills the interruption.

The owner confirmed successful installation and a successful price-service cycle.
The repaired adapter, two ROAR configurations and six archive routes are active;
the installed Osmosis scanner, service units and histories are preserved.
Independent public checks confirm ROAR price and dated CW20 supply, all six archive
routes, and later automatic observations at 16:24:19 and 16:25:18 UTC. Its one-day
history contains the installation observation and both subsequent samples.
LUNA, CAPA, SOLID, ASTRO, PAXG, BTC and ATOM also have fresh price observations.
Eighty-one focused collector/source tests and eleven installer tests passed.
The source repair passed [repository checks](https://github.com/cristianoneta/neta-dao/actions/runs/45213854381).
The next scheduled encrypted backup remains unverified. Earlier price gaps and
incomplete trade USD valuations are retained rather than filled with later prices;
the independent BTC pool-inventory error remains a separate limitation.

## Osmosis volume catch-up — active, 23 November 2026

The Osmosis pilot stalled after a short block range exceeded its 600-result
pagination ceiling. Public chain blocks continued advancing while the retained
volume cursor stopped. The source repair processes bounded block ranges, divides
oversized ranges before collecting full pages, and retains each completely
validated checkpoint before requesting the next range. A later provider failure
or request-budget expiry preserves earlier progress. Delayed coverage remains
unavailable until the index actually catches up; no cursor reset or fabricated
zero is used. Detailed, bounded provider errors identify the failed operation.
The repair is scoped to Osmosis; the other chain scanners and collection schedule
retain their behavior. All 94 focused market, pool and catch-up tests passed.
The owner confirmed installation. Osmosis caught up by 5,801 blocks, and later
public cycles advanced beyond the installation target with no index errors.
A 15:30 UTC snapshot contained 228 tracked Osmosis pools: 224 had USD volume;
186 had complete 24-hour coverage and 42 were still building their own history.
Four lacked complete USD valuation. The separate BTC inventory check still
reported unavailable, so the aggregate service exit status can remain nonzero.
The next scheduled encrypted backup remains a separate acceptance check. See [the pool pilot](docs/MARKET_POOL_PILOT.md).

## Market archive lock coordination and Terra archives — active, 22 November 2026

Terra archive activation rolled back when another archive writer held the shared
lock. The existing collectors subsequently completed successfully. Both market
collectors now wait up to 60 seconds for that same exclusive lock; their service
start budgets include the wait. A timeout remains a failure and preserves collected
observations for the next export. Process contention and collector recovery tests
verify exclusion, retained observations, unchanged storage baseline and no duplicate
trades. The owner confirmed corrected activation; public observations after installer
completion include all five new minute-price feeds and a 267-of-267 pool cycle with
complete inventories and no index errors. The collector now covers 21 price assets
plus the separate NETA collector, and publishes the current Astroport Terra inventory.
Repair commit `454dcfed18cc4cb2ac62c8231bcaed78c218dd23` passed
[repository checks](https://github.com/cristianoneta/neta-dao/actions/runs/45041539003).
The next encrypted backup after activation and next-day storage comparison remain
separate acceptance items. See [the pool pilot](docs/MARKET_POOL_PILOT.md).

## Direct market sources and five-asset pool pilot — active, 22 November 2026

The sixteen-asset price collector now reads its original chain/provider sources directly and reuses dated supply references. The existing NETA collector remains direct. Existing price identities and archives are preserved, including numeric compatibility with earlier external observations.

A separate five-minute pilot covers BTC, ETH, SOL, ATOM and JUNO. Shared pools and repeated trade receipts are deduplicated. The follow-up source exports recorded volume during the first day, retaining a building status and the actual coverage boundary; after a full fresh day it becomes a rolling 24-hour window. Incomplete or delayed evidence remains unavailable. The activated follow-up freezes each trade’s USD estimate using a prior recorded reference, at most 30 minutes old; it is not an exact historical USD execution price. The existing NETA collector retains its separate valuation method. The pilot excludes alloy backing, native Ethereum/Solana venues, orderbooks and unregistered legacy JUNO contracts.

The owner confirmed successful direct-source and pilot installation. Subsequent public cycles advanced all three indexes and recorded all 261 pilot pools. The next encrypted backup after activation remains unverified. The owner confirmed the first-day-volume update succeeded. The further update is now installed for derived 24-hour/five-minute and seven-day/hourly pool charts, last-trade timestamps and frozen prior-reference USD valuations. It preserves the original baseline, data and five-minute schedule and reports derived public-history bytes separately. The corresponding Markets work adds a shared pool registry, searchable directory, provenance and read-only venue quotes; its publication is tracked separately from collector activation. See [the pool pilot](docs/MARKET_POOL_PILOT.md) for methodology and scope; exact operator evidence and continuation remain in the private operations record.

The first history-update installation rolled back at public HTTP acceptance;
observed data was retained. The corrected update is now operator-confirmed installed.
A subsequent public cycle at 2026-11-22T13:25:54Z recorded all 262 registered pools,
with complete inventory for all five assets and no errors in the three chain indexes.
A sampled 24-hour history for each pilot asset was publicly readable and identified
its frozen prior-reference USD basis. The publication fix makes only directories
below the public output root traversable under `UMask=0077`; private state/archive
permissions and collection schedules are unchanged. Verification of the next
scheduled encrypted backup and the next-day storage comparison remain pending.

## Interchain Markets expansion — 21 November 2026

The Markets expansion includes TIA, INJ, AXL, LINK, SOL, BABY and UNI alongside the original ten assets; AKT is excluded at the owner’s request.
Cosmos pool liquidity is separate from external USD price references and Injective orderbook depth. The price collector now validates explicitly identified external references without inventing chain blocks, and retains native-chain supply evidence, including finalized Solana slots and the UNI burn-address adjustment.
The operator subsequently confirmed installation of all sixteen additional price archives and an overnight encrypted backup/download verification. A full off-server application recovery remains untested. See [Interchain Markets](docs/INTERCHAIN_MARKETS.md) for identities and rollout boundaries.

## NETA pool coverage and swap volume — prepared, 21 November 2026

A separate five-minute collector adds the weighted NETA/OSMO pool 631 and rolling
24-hour indexed swap volume for both tracked pools. It retains native quote-token
volume, timestamps and completeness, and values USD at the current quote. Minute
series also carry their observed supply for the separate Markets valuation chart.
The existing Markets website/domain is active; these new host services still
require the private installation and subsequent timer/backup acceptance. See
[NETA Markets](docs/NETA_MARKETS.md) for methodology and limits.

## NETA Markets — prepared, 21 November 2026

The owner approved a separate NETA market page and minute reference-price collection.
The new collector reads only the known WYND pair, keeps block and USD-quote times
separate, preserves daily Treasury history as a different evidence class, and writes
its own SQLite history and public snapshots. The existing Treasury schedule and
wallet/governance code are unchanged. Source validation and a read-only live query
passed; production timer installation, DNS and subsequent scheduled observations
remain separate acceptance steps. See [NETA Markets](docs/NETA_MARKETS.md).

On 18 November, the collector installation completed and published staking coverage through 17 November with both payout controls verified. Operations refreshed both chains. After the targeted HTTP identity correction in PR #347, the public Treasury observation contains all eight WYND pools at its matching block height. The unchanged external freshness check passed all 50 observations across the three Cosmoot endpoints and the legacy NETA site at 20:22 UTC ([successful rerun](https://github.com/cristianoneta/neta-dao/actions/runs/44377522930)). Freshness limits and alerting remain enabled; the next unattended timer cycle is separate from this acceptance run.

The November 15 collector changes and acceptance boundaries are described in [Current state](docs/CURRENT_STATE.md). The host journal records publication byte counts after installation. The external freshness check also reads the legacy site's published economic ranking, map and recovery observations.

Updated 5 November 2026. Read [CURRENT_STATE](docs/CURRENT_STATE.md) for the single
current feature/release inventory and [AGENTS.md](AGENTS.md) before editing.
Private host access, backup locations and installation receipts remain outside Git.

## Delegation treasury payout reconciliation

Proposal #384 exercised the programme's treasury in EndBlock. The accounting reader and collector use matched block withdrawals alongside indexed transaction receipts. Replayed Juno block 43,312,101 and the 1 November closing reward state. See [current state](docs/CURRENT_STATE.md) for the amounts and rollout order.

## Juno voting participation — 5 November

PRs #339–342 were merged. [Manual release 42077505461](https://github.com/cristianoneta/neta-dao/actions/runs/42077505461) published `c34f5baee290460d05d4ec2cd46dfe6ddd388528` on 5 November with all 20 jobs successful. The live homepage opens the Juno rule editor, the distribution view loads its real budget, and proposal #387 displayed 80 voting addresses at block 43,440,145. Collector and discussion service installation require separate host acceptance. The new vote archive retains native Juno voters and their latest weighted ballots for the two votes open at cutover (#387/#388) and subsequent voting periods. It uses Cosmoot's own accepted block events. The closing block includes its final successful transactions; reconciled historical staking power is shown only for the recorded block. See the [collector and display contract](docs/JUNO_VOTE_ARCHIVE.md).

## Homepage and flexible rule editor — source prepared, 4 November

The approved homepage now leads directly into the real Delegation Programme.
Schema 11 gives each criterion one editable role: Eligibility, Bonus or Unused,
with drag/drop and keyboard controls, thresholds, bonus curves and real allocation
impact. Frozen reviews and approved-rule Rebalance use those same semantics;
historical policy and calculation hashes remain unchanged. Inactive recipients
retain verified on-chain consensus identities when the selected rules permit them.
See [rule contract, validation and limits](docs/DELEGATION_RULE_COMPOSER_2026-11-04.md).
This builds on the pending proposal-size and code-review work. Website release
remains manual; no published rule, contract or live delegation has been changed.

## Code review — fixes prepared, 3 November

The review adds independent native-signature verification, strict proposal-history
pagination, discussion admission checks, truthful collector exit statuses and
visibility-aware Treasury polling. Names uses the shared bounded signing loader;
runtime linting now rejects undeclared references. Changes build on the pending
proposal-size work below. See [findings, validation and remaining work](docs/CODE_REVIEW_2026-11-03.md).
Website publication, discussion service installation and collector installation
are distinct steps; none has been performed by this review.

## Proposal size resilience — implementation prepared, 3 November

New referenced reviews use compact, lossless rule/action transport, early field
usage and separate native protobuf/gas budgets. Old review hashes and proposal
#387 are unchanged. The full isolated Juno test executes 45 movements and tests
an additive workshop 0.4.0 migration with immutable review-body chunks.
The attachment contract is a separate, undeployed candidate: upload/resume UI,
browser acceptance and explicit migration approval remain activation gates.
See [scope, limits and validation](docs/PROPOSAL_SIZE_RESILIENCE_2026-11-03.md).
Website publication remains manual; no mainnet contract or proposal changed.

## Direct voting-power cap — published, 2 November

[Manual release 41503784626](https://github.com/cristianoneta/neta-dao/actions/runs/41503784626)
published main `0949887ffdb07df86190694295cb40f85b66bc24`. Schema 10 accepts
0.01–100% without a hidden 30% ceiling. Review 4 revision 2 now has the 100%
cap and is finalized; native proposal #387 was observed in voting on 3 November
(block 43,376,015), ending 8 November at 06:05:43 UTC. Its messages are empty:
this is rule adoption only. An execution proposal still needs fresh allocation
and chain-state checks. [Semantics](docs/DIRECT_VOTING_CAP_2026-11-02.md).

## Proposal discussions — published; Juno-only follow-up, 1 November

The owner reconfirmed the separate forum idea and asked that it remain in the
handoff: automatic topics for public proposals, linked `.neta` identities, JUNO
stake at posting, Keplr sign-in, proposal history and the mint reading timeline
with position/dates/Back. [PR #335](https://github.com/cristianoneta/neta-dao/pull/335) implements this scope with
an independent SQLite service, safe migration from the original comments and
backup/restore support. No free topic creation. See the [full product contract,
architecture, validation and rollout gates](docs/PROPOSAL_DISCUSSIONS.md).
PR #335 is merged. The owner completed the separate service installation,
encrypted backup with a fresh download and isolated application restore, and
public API activation with an explicitly selected moderator. Existing services
and production data were preserved. Independent public requests confirm fresh
data from all five source groups, allowed website origins and foreign-origin
denial. The final runtime configuration is also backed up. Exact operational
receipts remain private.

[Manual release 41347463794](https://github.com/cristianoneta/neta-dao/actions/runs/41347463794)
published `54020bdb2eb3a4c38d4a358a921a47783de9a612` on 1 November, including
the Juno-only follow-up in PR #337 and the Rebalance correction below. The targeted
service update also completed: the selected allocation-rule discussion remains
visible, prior evidence is retained, backups are verified and the two scoped
source groups are current. A persistent cutoff prevents old imports returning;
a complete snapshot joins review/vote before becoming visible. The old proposal
comment form is removed, and sign-in renewal preserves visible drafts.
Real Keplr/Ledger and mobile acceptance remain separate. The isolated restore
exercised synthetic sign-in on the same host, not a real wallet or another-machine
recovery. Do not repeat the completed server rollout.

## Rebalance readiness correction — 1 November

New Rebalance proposals retain full staking messages in native governance and link
to an immutable on-chain review. Compact evidence preserves every observation and
hash; shared workshop limits are checked before publication. Native fixed-period
checks now receive the queried block time. The SDK redelegation response parser
also preserves real completion entries and locks. See [implementation, limits and
validation](docs/REBALANCE_READINESS_2026-11-01.md). A separate manual website
release published this correction; no contract or collector installation was involved.

## Referenced allocation-rule proposals — 31 October

New rule reviews prepare a readable initial-adoption or amendment summary. Native
governance receives that summary, a link to the exact finalized review and its
contract/ID/revision/content/rule/evidence hashes. Full frozen evidence remains in
the existing on-chain workshop; it is no longer duplicated in the native text.
Existing local drafts require the explicit **Prepare readable rule proposal**
action. Historical finalized/native payloads retain their original representation.
PR #332 was published at `b090eb21931739f275d1b561ffe276b626daa07a` by
[manual release 41224653138](https://github.com/cristianoneta/neta-dao/actions/runs/41224653138);
all checks and the exact-artifact publish step succeeded. No contract deployment
or wallet operation was included. See [format, limits and verification](docs/REFERENCED_RULE_PROPOSALS_2026-10-31.md).

The current navigation follow-up keeps those exact link/payload bytes unchanged,
but opens the matching native proposal after submission so readers can use its
existing voting controls. It verifies one exact submission against both sources;
ambiguous or disagreeing records stay in review. Explicit history remains separate.
PR #333 was published at `e7c767acb406dace44e955666fc87a04afdd4ad5` by
[manual release 41228430465](https://github.com/cristianoneta/neta-dao/actions/runs/41228430465)
on 31 October at 18:19 UTC. That navigation change left signing, gas, voting logic
and the generated signing bundle unchanged.

## Release gate correction — resolved 31 October

PR #330 is integrated at `f7632c80b173d4d721e79a31b6d39802d98fdcaf`.
[Manual release 41200786112](https://github.com/cristianoneta/neta-dao/actions/runs/41200786112)
failed before publication: the review-funding browser fixture held overlapping
author-name requests but released only the most recent request. Its name-display
assertion timed out; the release job was skipped. The follow-up uses one shared
barrier and deliberately overlaps two reads before wallet disconnect, retaining
the name, author-only withdrawal and no-republication assertions. It changes test
orchestration only. PR #331 integrated the correction at
`b89cb82ce2bb1162db76a4ee5145fd4cb99b9ef3`.
[Manual release 41217797680](https://github.com/cristianoneta/neta-dao/actions/runs/41217797680)
passed all required checks and its exact-artifact publication step on 31 October.

The preceding [release 41010288402](https://github.com/cristianoneta/neta-dao/actions/runs/41010288402)
published `bc53c8c467f1ccd9f1aa4f239b539e2a27f1e863` on 30 October, including fixed
allocations. The 31 October governance-points website changes are now published.
Collector installation is separate: fresh public Operations data retains all 57
earlier events, and the new own-history governance feed is accepted by the planner.

## Current operations repair — 31 October

The 31 October check found Operations receipt collection stalled at its 29 October success. Both
configured Osmosis providers have pruned its original accounting-floor block.
The source correction adds the official Osmosis archive, propagates child and
statement failures to the collector exit status, and checks Operations events and
accounting in the published-data health check. Existing evidence and all history
checks remain intact. See [cause, regression coverage and acceptance](docs/OPERATIONS_COLLECTOR_2026-10-31.md).
The owner confirmed the source installation; complete collector runs and live recovery
are being checked separately. The collector repair
itself needs no website release; private installation details remain outside Git.

The same PR #330 now implements governance-weighted allocation under new
schema 9, the single voting-power factor up to 3.0, and removal of duplicate
controls. Governance defaults to 100% of a configurable bonus; unavailable
criteria remain disabled at zero. Scores use only complete voting periods in our
own captured history. Fixed allocations are reserved first and remain exempt.
Schemas 2–8 and their frozen reviews retain their original meaning.

The source includes a read-only governance exporter, additive first-entry and
new-event integrity records, exact rational point weights, capped micro-unit
allocation, frozen evidence and compatible approval/Rebalance parsing. Larger
schema-9 envelopes refer to the exact policy already inside their verified frozen
comparison instead of duplicating its JSON. The complete sample stays embedded;
oversize evidence remains blocked. See [implementation and acceptance](docs/DELEGATION_GOVERNANCE_BONUS_2026-10-31.md).

The working validator history retains 180 days. Older blocks, events and integrity
records require verified archiving before deletion; first observed entries survive
exit/re-entry and pruning. Archive bundles and R2 backups gain no expiry.
Local checks cover 443 JavaScript tests and 242 Python tests (14 environment skips).
The points implementation and browser acceptance passed all 18 jobs in
[CI 41199076122](https://github.com/cristianoneta/neta-dao/actions/runs/41199076122),
feature head `ed0bac062b76b8a1b057d270a511064991630348`. This readiness update is
documentation-only. Collector installation and fresh feed acceptance are confirmed;
the successful manual website release is recorded above. Full host health and the
next scheduled cycle remain separate acceptance checks.

## Current continuation: Delegation Programme

The owner returned to the Delegation Programme on 29 October. The latest verified
website release is [41228430465](https://github.com/cristianoneta/neta-dao/actions/runs/41228430465),
source `e7c767acb406dace44e955666fc87a04afdd4ad5`, including pinned native voting links, referenced rule proposals, governance points and fixed allocations. Its publication
step succeeded; the earlier native-submission byte check remains dated evidence. Do not
repeat this release or either completed gas repair.

Read the [29 October evidence checkpoint](docs/DELEGATION_CHECKPOINT_2026-10-29.md):

- Corrected review 3 was successfully submitted as native **proposal #384** with
  a 5,000 JUNO deposit, fee 0.231942 JUNO and 2,255,995 of 3,092,554 gas consumed.
  Two independent RPC sources confirm the receipt and corrected 37-withdrawal
  envelope. It is still voting; scheduled end is **1 November, 21:53 UTC / 22:53
  Europe/Berlin**. Check the eventual outcome; submission is not reward execution.
- No native proposal matching Cosmoot's supported allocation-rule format exists
  in the complete current proposal enumeration. Historical programme decisions
  are not a new structured approval. Review/submit initial rules as the next
  product step; keep any private draft and frozen community review intact.
- The public planner now contains approximately **15.03 days** of continuous
  available history with reconciled participation counts, through 29 October
  20:06:37 UTC. Production evidence validation succeeds for that interval. It is
  still collecting toward 90 days and remains provider-observed evidence.
- Rebalance preparation is published but requires an actual approved rule revision
  and no pending programme treasury proposal. Resolve #384, then refresh balances,
  evidence and staking locks before preparing a separately voted redistribution.
- At this historical checkpoint, bonus scoring and historical no-jail evidence were unimplemented. The current source changes above add governance scoring; historical no-jail evidence remains unimplemented. Current
  jail exclusion and configurable observed commit-signature minimum are separate.

The checkpoint above was documentation-only. The owner subsequently approved
[fixed additional allocations](docs/FIXED_DELEGATIONS_2026-10-29.md): schema 7 reserves
explicit obligations-based targets before allocating the regular remainder. Fixed
portions bypass programme eligibility and cap rules, while technical execution
checks remain. No recipient is preconfigured. Source implementation and validation
are separate from the still-manual website release; no wallet action, custody
change or production-data mutation is involved.

## Resolved native vote transmission

PR #326 was published in release 40586044487 at source
`11b07d9958ffa486be8b38a456022cf624dbe9ef`. The owner confirmed the reviewed
higher-gas vote in Keplr; a read-only mainnet lookup verified code 0, the Yes ballot,
and the consumed account sequence. Preserve the separate vote gas floor, original
sequence binding, predecessor archives and pending journals. See
[scope, evidence and validation](docs/NATIVE_VOTE_TRANSMISSION_2026-10-27.md).
The exact original pre-#325 RPC error was not retained.

## Published five-pool WYND swap; live acceptance still open

The owner requested five pools with current USD liquidity, clickable asset menus,
the original flickering WYND mascot and a 50-USD cap. Continue from the
[scope and validation checkpoint](docs/WYND_SWAP_2026-10-25.md). Preserve the
existing transaction review, chain/asset checks and pending-broadcast journal.
PR #321 and the rule-approval correction below were published in release
40223522400 at source `71b0dd2d51cadebb51f6cef6294916a85b9d18e0`.
The owner's follow-up adds missing token logos, compatible receive-only choices,
individual pool token prices and a larger original mascot. Continue from the
refinement section of the same checkpoint; PR #322 was published in release
40225307377 at source `2f15eee46c2b6460788424ab62ab0747e794170a`.
The subsequent Keplr acceptance attempt stopped before broadcast because the
wallet returned a different fee. The follow-up passes the reviewed-fee/memo
preferences to the swap signer while preserving exact signed-byte validation.
PR #323's correction was published in release 40227248631 at source
`c573f21d7a304948197fd7eb29012cbac83a9683`; successful live wallet acceptance is
still unconfirmed. The requested `/wynd` short link is implemented. PR #324's
Pages redirects for `/wynd` and `/wynd/` were published in
release 40378998268 at source `8b7da376e5c942e7cdf3e2544e636b9d9fbef339`.

## Published rule-approval discovery

PR #319 is integrated and published in deliberate release 40219239387.
A subsequent lifecycle check found that compact rule proposal text omitted the
identity lines needed for approval discovery. PR #320, merged at
`de1fa55c5ada9848f09c933b61083eed25223db0` with all 18 checks passing, restores them in new
drafts and verifies immutable older compact envelopes through their frozen
comparison. See [correction and validation](docs/REBALANCE_EXECUTION_2026-10-25.md#compact-rule-approval-correction).
Do not equate a submitted rule proposal with an approved rulebook or a deployed
rule-enforcement contract. The correction is published in the subsequent five-pool release 40223522400.

## Published checked Rebalance preparation

The owner clarified that the Delegation Programme is an independent product,
integrated with Cosmoot and bringing users into it, not Cosmoot's product core.
Continue with the [checked execution specification](docs/REBALANCE_EXECUTION_2026-10-25.md).
Preserve rule approval versus fund execution and the exploratory status of bonus
points. PR #319's checked execution is live in manual release 40219239387 at
source ae29770b07bfa09b092b87bb69c6d336ae816e5e, retaining PR #318's compact
criteria, monetary sorting and unified Review. The rule-discovery correction above was subsequently published in the
five-pool release 40223522400.
No host installation, contract deployment or custody change is involved.

## Current delegation workspace refinement

The owner approved bringing the separate design lab into the real application.
PR #316 only partially transferred it; PR #317 restored its composition and was
published in release 40196047184. The current refinement responds to the owner's
remaining screenshot feedback: compact aligned criteria, sortable current/target/
change columns, and a single Review instead of duplicate Compare and Review pages.
The published navigation is Eligibility → Distribution → Review → Rebalance.
Programme overview remains a secondary link; legacy #simulation links reach Review.
See [scope, proposal capabilities and remaining boundaries](docs/DELEGATION_WORKSPACE_2026-10-25.md).
Preserve exact approved rule versions; local policy edits must never alter a
Rebalance calculation. Rule and reward-claim proposals keep their existing flow.
Verify required repository gates and use the deliberate manual website release;
no host installation or backup changes are required for this UI work.

## Completed maintenance

The owner requested the code-review improvements followed by a documentation
revision. They were implemented in [PR #304](https://github.com/cristianoneta/neta-dao/pull/304)
(`refactor/cosmoot-maintenance-20261024`):

- Explicit proxy trust and independent visitor admission, with spoofing and real
  Caddy integration regressions; existing payout quotas and databases remain intact.
- Separate governance editor/content, read adapters, review-context/receipt handling
  and typed review permission decisions. Native authority and execution checks remain.
- On-demand native/legacy signing bundles, shared concurrent loading and explicit retry.
- Behavior tests in place of misleading review-lock/code-discovery source searches;
  isolated Playwright cases and failure traces complement the full workflow tests.
- Automatic JavaScript formatting, correctness linting, incremental type checking and
  `npm run verify`; cached pinned WASM checker and no duplicated root suite in Rust CI.
- Lockfile/WASM inventory and an explicit dependency-upgrade work plan before the
  temporary crypto-bigint applicability exception expires.

See [implementation, validation and limits](docs/MAINTENANCE_2026-10-24.md) and
[deployment acceptance](docs/DEPLOYMENT_ACCEPTANCE_2026-10-24.md). PR #304 is
integrated. Its exact source was published in manual release 40086798887; the
owner separately installed the tested backend image and proxy configuration.
The current published source is recorded only in CURRENT_STATE.

## Next work

1. Do not repeat the completed host installation, export/import or website release.
   Exact installation and rollback records are in the private operator handoff.
   A future code rollback must preserve the latest production databases.
2. Complete the remaining manual desktop/mobile and wallet acceptance when needed.
   Existing browser CI is synthetic evidence; the fresh-browser encrypted-message
   restore remains deferred. No live quota-exhaustion test was performed.
3. The homepage/fallback correction and compact-header follow-up are published;
   the latest release is recorded in CURRENT_STATE. Controlled single-file failure
   exercises restored the original configuration, but both websites continued
   returning prior server bytes: packaged live fallback remains unproven.
   The snapshot proxy now adds bounded upstream status/cache/age diagnostics in
   the published website. Inspect normal
   responses first; do not repeat an unchanged failure exercise or infer origin
   freshness from a successful cached fetch. [Evidence and header contract](docs/HOME_FALLBACK_2026-10-24.md).
4. Finish the compatible dependency-upgrade work before the exception deadline.
   Keep the real Juno execution, artifact, audit and browser gates. Do not extend
   the exception automatically.
5. The owner confirmed infrastructure-backup installation, the first encrypted R2
   backup with verified fresh download, and a separate full repository data check
   on 24 October. The daily timer is enabled by explicit owner decision while
   another-machine application recovery is deferred. Do not repeat installation
   or repository initialization. Verify two unattended cycles and complete the
   deferred recovery drill; retention remains preview-only. Exact receipts stay
   in the private operator handoff. See [backup status and limits](docs/INFRASTRUCTURE_BACKUPS.md#operational-checkpoint--24-october-2026).
   Controlled live snapshot fallback remains open.
6. Collector archive installation and the manual collector/archive check were accepted
   by the owner on 24 October; do not repeat them. Private operational evidence is
   outside Git. Verify two regular scheduled cycles, multi-day archive growth and
   measured RPC savings; complete governance history remains separate work.

## Preservation and open product boundaries

- Read [governance execution semantics](docs/GOVERNANCE_EXECUTION_SEMANTICS.md)
  for every governance/staking/transaction change. A submitted or passed proposal
  does not guarantee later execution. Preserve old reviews and recovery paths.
- Programme rule approval and executable redistribution remain distinct. V2/V3
  scoring and allocation execution are not activated by this maintenance work.
- Do not enable public messaging, change custody, rotate keys, repeat uncertain
  transactions, initialize fresh production databases or revive Render.
- Keep GitHub primary, production collection on OVH and Cloudflare releases manual.
  Batch dependency maintenance; do not restart automatic version-update PR waves.
- The exception deadline is 26 January 2027 00:00 UTC. It is not a patch, and
  an expiry or changed Rust graph must remain a release failure.
- Follow [documentation privacy](docs/DOCUMENTATION_PRIVACY.md). Historical
  observations and synthetic tests do not establish current host health.

The previous long handoff is preserved in the
[24 October archive](docs/archive/HANDOFF_2026-10-24_before-maintenance.md).
It is historical evidence, not a second current task list.
