<p align="center">
  <img src="assets/banner.svg?v=5" alt="nftpoetrist: open-source contributor and onchain builder" width="100%">
</p>

<p align="center">
  <a href="https://github.com/NousResearch/hermes-agent/graphs/contributors?all=1"><img src="https://img.shields.io/badge/Hermes_Agent-53_commits_on_main-B57BFF?style=flat-square&labelColor=0E0518" alt="Hermes Agent: 53 commits on main"></a>
  <a href="https://github.com/0xMiden/web-sdk/commits/main/?author=nftpoetrist"><img src="https://img.shields.io/badge/Miden-29_commits_merged-B57BFF?style=flat-square&labelColor=0E0518" alt="Miden: 29 commits merged"></a>
  <a href="https://github.com/FhenixProtocol/cofhesdk/pulls?q=is%3Apr+author%3Anftpoetrist"><img src="https://img.shields.io/badge/Fhenix_CoFHE_SDK-10_merged-B57BFF?style=flat-square&labelColor=0E0518" alt="Fhenix CoFHE SDK: 10 merged"></a>
  <a href="https://github.com/ProjectOpenSea/seaport-js/pulls?q=is%3Apr+author%3Anftpoetrist"><img src="https://img.shields.io/badge/OpenSea_Seaport.js-6_fixes_shipped-B57BFF?style=flat-square&labelColor=0E0518" alt="OpenSea Seaport.js: 6 fixes shipped"></a>
  <a href="https://github.com/nftpoetrist/pikamd"><img src="https://img.shields.io/badge/Building-PikaMd-FFCB05?style=flat-square&labelColor=0E0518" alt="Building PikaMd"></a>
</p>

I read large codebases end to end, track down the bugs that hide between their parts (state leaking across profiles, races, unbounded waits, corrupted handles) and send small, focused fixes upstream. Nearly every fix ships with a regression test. On my own time I build onchain apps for AI agents; right now that is PikaMd, a public library of Markdown guidelines that any AI agent can read.

<p align="center">
  <img src="assets/impact.svg?v=6" alt="98 changes landed upstream, 252 pull requests opened, 4 upstream projects, 4 apps shipped" width="100%">
</p>

## Now building: PikaMd

<p align="center">
  <a href="https://github.com/nftpoetrist/pikamd"><img src="assets/pikamd.png?v=1" alt="PikaMd: rules that make agents better, shared by everyone. Share a guideline, record it on Arc, any agent reads it" width="100%"></a>
</p>

A public, non-profit library of Markdown guidelines for AI coding agents: `CLAUDE.md`-style rules, skills, prompt templates and subagent definitions, shared by the community. Authors publish from their own wallet: the site checks each file for secrets and personal data, pins it to IPFS, and the author's wallet records it on Arc (author, IPFS CID, sha256 of the text). Readers collect the guidelines they like and connect their agent once (Claude Code, Cursor, VS Code, Codex or any MCP client); it reads the collection over MCP and checks every text against its hash on Arc. Tips go in USDC straight from reader to author: PikaMd takes no fee and never holds funds. Reading is free and needs no account.

<p><a href="https://github.com/nftpoetrist/pikamd"><b>Code</b></a> · Next.js, MCP, Solidity, IPFS, Supabase, Arc</p>

<p align="center"><img src="assets/divider.svg?v=3" alt="" width="100%"></p>

## Open-source contributions

### [Hermes Agent](https://github.com/NousResearch/hermes-agent) · NousResearch

The open-source agent framework from Nous Research. Since February 2026 I've opened **190 pull requests**; **53 of my commits are on `main` under my name** ([contributors graph](https://github.com/NousResearch/hermes-agent/graphs/contributors?all=1)), from 15 pull requests merged directly and from the maintainers' salvage pull requests, which cherry-pick contributors' commits with authorship kept. Two more gateway fixes landed with `Co-authored-by` credit.

| Area | What I fixed |
|---|---|
| **Gateway: profile isolation** | Several profiles share one gateway process, and settings kept leaking between them. I scoped the OpenAI-compatible [Idempotency-Key cache](https://github.com/NousResearch/hermes-agent/commit/2b7eb97fbf) and [folded the route and caller into the key](https://github.com/NousResearch/hermes-agent/commit/3d59486a86), the [proxy URL](https://github.com/NousResearch/hermes-agent/commit/5725efaf09), and the adapter settings for [Mattermost](https://github.com/NousResearch/hermes-agent/commit/56d869d2d9), [IRC](https://github.com/NousResearch/hermes-agent/commit/05aa749977), [ntfy](https://github.com/NousResearch/hermes-agent/commit/327e9043e9), [WeCom](https://github.com/NousResearch/hermes-agent/commit/07ee457a21), [SMS](https://github.com/NousResearch/hermes-agent/commit/8099745a4e), [A2A](https://github.com/NousResearch/hermes-agent/commit/79732c6452) and more. Co-author of the fix that stopped [secondary profiles sending their credentials to the default profile's host](https://github.com/NousResearch/hermes-agent/commit/e253ea0233). |
| **Plugin catalog** | Added eight plugins to the official catalog: a [UTCP bridge](https://github.com/NousResearch/hermes-agent/commit/556c5181d7) ([later with SSE and streamable HTTP tools](https://github.com/NousResearch/hermes-agent/commit/c9574ad852)) and offline, read-only tools for [ZIM libraries](https://github.com/NousResearch/hermes-agent/commit/a5d0c5d16a), [Dash/Zeal docsets](https://github.com/NousResearch/hermes-agent/commit/319c131998), [calibre e-book libraries](https://github.com/NousResearch/hermes-agent/commit/f61c0d54ee), [mbox and Maildir archives](https://github.com/NousResearch/hermes-agent/commit/e30bd26b3a), [Org mode files](https://github.com/NousResearch/hermes-agent/commit/b2b07aa6b6), [GNU Info manuals](https://github.com/NousResearch/hermes-agent/commit/9379a82cfb) and [dictd/StarDict dictionaries](https://github.com/NousResearch/hermes-agent/commit/ef87951076). |
| **Session database integrity** | Kept corrupt or replaced SQLite handles out of [`rebuild_fts()`](https://github.com/NousResearch/hermes-agent/commit/17b2768b86), [`vacuum()` and `optimize_fts()`](https://github.com/NousResearch/hermes-agent/commit/9e0dc4319a) and the [housekeeping retry](https://github.com/NousResearch/hermes-agent/commit/c79df9c4d9); closed a [blind spot in the lock gate](https://github.com/NousResearch/hermes-agent/commit/c7429f60ca). |
| **Desktop app reliability** | Put time bounds on every `getConnection()` / `resolveGatewayWsUrl()` wait in the Electron app ([boot path](https://github.com/NousResearch/hermes-agent/commit/31f3de1f06), [every remaining route](https://github.com/NousResearch/hermes-agent/commit/d81b801fb4), [fallback](https://github.com/NousResearch/hermes-agent/commit/fbe51fa734)) and [claim-guarded backend start-up](https://github.com/NousResearch/hermes-agent/commit/1e73281614). |
| **Runtime safety** | [Reap idle remote code-execution kernels and cap them per session](https://github.com/NousResearch/hermes-agent/commit/d4126c6f49), [write profile archives atomically](https://github.com/NousResearch/hermes-agent/commit/4d4cffd118), [stop a notice from mutating a persisted tool row](https://github.com/NousResearch/hermes-agent/commit/511633be90), [end zombie Slack Socket Mode connections](https://github.com/NousResearch/hermes-agent/commit/6c1322b9), [prevent a CLI start-up crash](https://github.com/NousResearch/hermes-agent/commit/429b8ece). |

<details>
<summary><b>Commits on Hermes Agent <code>main</code></b></summary>

| Date | Commit | Change |
|---|---|---|
| 2026-12-01 | [`ef87951`](https://github.com/NousResearch/hermes-agent/commit/ef87951076) | feat(plugin-catalog): add offline-dict (look words up in local dictd and StarDict dictionaries, no network) |
| 2026-12-01 | [`9379a82`](https://github.com/NousResearch/hermes-agent/commit/9379a82cfb) | feat(plugin-catalog): add offline-info (search and read the GNU Info manuals on this machine, no network) |
| 2026-11-28 | [`b2b07aa`](https://github.com/NousResearch/hermes-agent/commit/b2b07aa6b6) | feat(plugin-catalog): add org-files (search Org mode files and see their agenda, read-only) |
| 2026-11-28 | [`e30bd26`](https://github.com/NousResearch/hermes-agent/commit/e30bd26b3a) | feat(plugin-catalog): add offline-mail (search and read local mbox and Maildir archives, read-only) |
| 2026-11-25 | [`f61c0d5`](https://github.com/NousResearch/hermes-agent/commit/f61c0d54ee) | feat(plugin-catalog): add calibre-library (search calibre e-book libraries, read EPUB and TXT, read-only) |
| 2026-11-25 | [`319c131`](https://github.com/NousResearch/hermes-agent/commit/319c131998) | feat(plugin-catalog): add offline-docsets (search and read local Dash/Zeal docsets, no network) |
| 2026-11-23 | [`a5d0c5d`](https://github.com/NousResearch/hermes-agent/commit/a5d0c5d16a) | plugin-catalog: add offline-zim (search and read local ZIM libraries) |
| 2026-11-23 | [`c9574ad`](https://github.com/NousResearch/hermes-agent/commit/c9574ad852) | plugin-catalog: bump utcp-bridge to 0.2.0 (sse and streamable_http tools) |
| 2026-11-21 | [`556c518`](https://github.com/NousResearch/hermes-agent/commit/556c5181d7) | feat(plugin-catalog): add utcp-bridge |
| 2026-09-10 | [`17b2768`](https://github.com/NousResearch/hermes-agent/commit/17b2768b86) | fix(state): quarantine a corrupt/replaced handle out of rebuild_fts() too |
| 2026-09-09 | [`511633b`](https://github.com/NousResearch/hermes-agent/commit/511633be90) | fix(agent): stop the run-budget wrap-up notice from mutating a persisted tool row |
| 2026-09-09 | [`9e0dc43`](https://github.com/NousResearch/hermes-agent/commit/9e0dc4319a) | fix(state): guard vacuum() and optimize_fts() against quarantined SessionDB handles |
| 2026-09-07 | [`3d59486`](https://github.com/NousResearch/hermes-agent/commit/3d59486a86) | fix(gateway): fold route + authenticated principal into idempotency key |
| 2026-09-06 | [`29b3907`](https://github.com/NousResearch/hermes-agent/commit/29b3907408) | fix(skills-guard): scope the docstring exemption to python_os_environ |
| 2026-09-06 | [`5725efa`](https://github.com/NousResearch/hermes-agent/commit/5725efaf09) | fix(gateway): scope resolve_proxy_url()'s platform_env_var read by multiplex profile |
| 2026-09-05 | [`2b7eb97`](https://github.com/NousResearch/hermes-agent/commit/2b7eb97fbf) | fix(gateway): scope the OpenAI-compat Idempotency-Key cache by profile |
| 2026-09-02 | [`c79df9c`](https://github.com/NousResearch/hermes-agent/commit/c79df9c4d9) | fix(state): stop the housekeeping FTS retry from running on a quarantined SessionDB |
| 2026-09-02 | [`79732c6`](https://github.com/NousResearch/hermes-agent/commit/79732c6452) | fix(a2a): scope multiplex secondary-profile construction, not shared env |
| 2026-09-02 | [`504dd1f`](https://github.com/NousResearch/hermes-agent/commit/504dd1f24f) | fix(raft): scope RAFT_PROFILE resolution to the active multiplex profile |
| 2026-09-01 | [`8099745`](https://github.com/NousResearch/hermes-agent/commit/8099745a4e) | fix(sms): scope TWILIO_PHONE_NUMBER per profile |
| 2026-09-01 | [`07ee457`](https://github.com/NousResearch/hermes-agent/commit/07ee457a21) | fix(wecom): scope WECOM_BOT_ID reads to the active profile under multiplexing |
| 2026-09-01 | [`56d869d`](https://github.com/NousResearch/hermes-agent/commit/56d869d2d9) | fix(mattermost): scope url/reply_mode/require_mention/free_response_channels/allowed_channels to the active profile under multiplexing |
| 2026-09-01 | [`c36def6`](https://github.com/NousResearch/hermes-agent/commit/c36def6aea) | fix(photon): scope project_id/node_bin/require_mention/reactions/sidecar config to the active profile under multiplexing |
| 2026-09-01 | [`327e904`](https://github.com/NousResearch/hermes-agent/commit/327e9043e9) | fix(ntfy): scope server/topic/publish_topic reads to the active profile under multiplexing |
| 2026-09-01 | [`05aa749`](https://github.com/NousResearch/hermes-agent/commit/05aa749977) | fix(irc): scope server/port/nickname/channel/use_tls reads to the active profile under multiplexing |
| 2026-08-30 | [`0610291`](https://github.com/NousResearch/hermes-agent/commit/0610291b5a) | fix(prompt): sync DEFAULT_SOUL_MD with the #95681 identity rewrite |
| 2026-08-30 | [`d6a6d87`](https://github.com/NousResearch/hermes-agent/commit/d6a6d87c4a) | fix(tools): restore setup_mcp's never-hand-edit instruction |
| 2026-08-30 | [`bc81d0a`](https://github.com/NousResearch/hermes-agent/commit/bc81d0a665) | docs: sync stale /background references with the /bg + /btw split |
| 2026-08-30 | [`8142494`](https://github.com/NousResearch/hermes-agent/commit/8142494401) | fix(tui): render nested todo subtasks via the parent field |
| 2026-08-29 | [`c7429f6`](https://github.com/NousResearch/hermes-agent/commit/c7429f60ca) | fix(state): close the SessionDB lock gate's blind spot on its own mixin files |
| 2026-08-29 | [`4d4cffd`](https://github.com/NousResearch/hermes-agent/commit/4d4cffd118) | fix(profiles): make_targz writes to a temp file and renames, not the destination directly |
| 2026-08-28 | [`d4126c6`](https://github.com/NousResearch/hermes-agent/commit/d4126c6f49) | fix(code-execution): reap idle and cap remote session kernels |
| 2026-08-27 | [`d6ace97`](https://github.com/NousResearch/hermes-agent/commit/d6ace971d4) | docs(computer-use): remove the deleted typed browser-page route |
| 2026-08-26 | [`08b4875`](https://github.com/NousResearch/hermes-agent/commit/08b4875f4a) | fix(deadline): remove the dead second SuspectableBackend class shadowing the Phase 3a Protocol |
| 2026-08-26 | [`1e73281`](https://github.com/NousResearch/hermes-agent/commit/1e73281614) | fix(desktop): claim-guard every remaining ensureRegistryBackend()/ensureBackend() call in Electron main |
| 2026-08-26 | [`fbe51fa`](https://github.com/NousResearch/hermes-agent/commit/fbe51fa734) | fix(desktop): bound the onActiveConnectionInvalidated fallback getConnection() call |
| 2026-08-26 | [`d81b801`](https://github.com/NousResearch/hermes-agent/commit/d81b801fb4) | fix(desktop): bound getConnection()/resolveGatewayWsUrl() on every remaining route |
| 2026-08-25 | [`31f3de1`](https://github.com/NousResearch/hermes-agent/commit/31f3de1f06) | fix(desktop): bound getConnection() on the boot and soft-switch paths (#93454) |
| 2026-05-14 | [`4b6d35b`](https://github.com/NousResearch/hermes-agent/commit/4b6d35bed2) | fix(telegram): escape send_slash_confirm preview with format_message |
| 2026-05-05 | [`429b8ec`](https://github.com/NousResearch/hermes-agent/commit/429b8eceb4) | fix(cli): guard c-S-c key binding with try/except to prevent startup crash (#19895) |
| 2026-05-04 | [`808fee1`](https://github.com/NousResearch/hermes-agent/commit/808fee151d) | fix(auxiliary): propagate explicit_api_key to _try_anthropic() |
| 2026-05-03 | [`9faaa29`](https://github.com/NousResearch/hermes-agent/commit/9faaa292b4) | fix(delegate): inherit parent fallback_chain in _build_child_agent |
| 2026-05-03 | [`e89376d`](https://github.com/NousResearch/hermes-agent/commit/e89376d66f) | fix(setup): add missing SLACK_HOME_CHANNEL prompt to _setup_slack() |
| 2026-05-03 | [`6c1322b`](https://github.com/NousResearch/hermes-agent/commit/6c1322b997) | fix(slack): close previous handler in connect() to prevent zombie Socket Mode connections |
| 2026-04-25 | [`4e2b20b`](https://github.com/NousResearch/hermes-agent/commit/4e2b20b705) | fix(cli): sync use_gateway in _reconfigure_provider for tts, browser, and web |
| 2026-04-25 | [`e2211b2`](https://github.com/NousResearch/hermes-agent/commit/e2211b2683) | fix(compressor): reset _summary_failure_cooldown_until in on_session_reset() |

</details>

### [Miden web SDK](https://github.com/0xMiden/web-sdk) · Miden

The SDK that browser and Node.js apps use to talk to the Miden network: the web client, React hooks, an IndexedDB store and wallet adapters. **33 pull requests, 27 merged; 28 of my commits are on `main`**, plus [one fix in the Miden VM](https://github.com/0xMiden/miden-vm/pull/4159).

- **React hooks:** state stays cleared after a reset and only the latest call publishes its result ([#675](https://github.com/0xMiden/web-sdk/pull/675), [#682](https://github.com/0xMiden/web-sdk/pull/682), [#705](https://github.com/0xMiden/web-sdk/pull/705), [#709](https://github.com/0xMiden/web-sdk/pull/709)); state is keyed by its argument ([#704](https://github.com/0xMiden/web-sdk/pull/704), [#707](https://github.com/0xMiden/web-sdk/pull/707))
- **Web client:** absent keys and optional values come back as `null` / `undefined` instead of failing ([#695](https://github.com/0xMiden/web-sdk/pull/695), [#697](https://github.com/0xMiden/web-sdk/pull/697), [#708](https://github.com/0xMiden/web-sdk/pull/708), [#710](https://github.com/0xMiden/web-sdk/pull/710), [#514](https://github.com/0xMiden/web-sdk/pull/514)); calls borrow the caller's objects instead of freeing them ([#676](https://github.com/0xMiden/web-sdk/pull/676), [#717](https://github.com/0xMiden/web-sdk/pull/717), [#718](https://github.com/0xMiden/web-sdk/pull/718))
- **Store and transactions:** sent notes filtered by script root ([#694](https://github.com/0xMiden/web-sdk/pull/694)), consumed notes returned in on-chain execution order ([#685](https://github.com/0xMiden/web-sdk/pull/685)), `waitForConfirmation` waits for every transaction in a batch ([#545](https://github.com/0xMiden/web-sdk/pull/545)), every failed keystore callback reported with a configurable timeout ([#512](https://github.com/0xMiden/web-sdk/pull/512)), a signing request awaiting review rejected with `TransactionReviewRequired` ([#687](https://github.com/0xMiden/web-sdk/pull/687))
- **Mainnet:** mainnet is a network the SDK and its packages can name ([#544](https://github.com/0xMiden/web-sdk/pull/544)), with `Endpoint.mainnet()` ([#719](https://github.com/0xMiden/web-sdk/pull/719))
- **Types, exports and docs:** [#553](https://github.com/0xMiden/web-sdk/pull/553), [#511](https://github.com/0xMiden/web-sdk/pull/511), [#688](https://github.com/0xMiden/web-sdk/pull/688), [#519](https://github.com/0xMiden/web-sdk/pull/519), [#711](https://github.com/0xMiden/web-sdk/pull/711), [#712](https://github.com/0xMiden/web-sdk/pull/712)
- Miden VM [#4159](https://github.com/0xMiden/miden-vm/pull/4159): return an error for an invalid replayed Merkle path

### [CoFHE SDK](https://github.com/FhenixProtocol/cofhesdk) · Fhenix

Tooling for fully homomorphic encryption (FHE) on EVM chains. **17 pull requests, 10 merged**, the other seven under review. Most of the work makes the local mocks behave exactly like the real network, so tests catch what production would.

- [#430](https://github.com/FhenixProtocol/cofhesdk/pull/430) MockTaskManager emits the TaskManager's events
- [#437](https://github.com/FhenixProtocol/cofhesdk/pull/437) Mock decrypts fail with the threshold network's error codes
- [#413](https://github.com/FhenixProtocol/cofhesdk/pull/413) Mock contracts reject an inverted security-zone range, like the TaskManager
- [#414](https://github.com/FhenixProtocol/cofhesdk/pull/414) Mock contracts match the TaskManager's batch decrypt-result functions
- [#417](https://github.com/FhenixProtocol/cofhesdk/pull/417) ACP expiration counted from the latest block, as the ACL does
- [#439](https://github.com/FhenixProtocol/cofhesdk/pull/439) Hardhat 3 plugin builds the mock contracts with the project
- [#438](https://github.com/FhenixProtocol/cofhesdk/pull/438) `cofhe.mocks.deployMocks()` falls back to the CoFHE config
- [#415](https://github.com/FhenixProtocol/cofhesdk/pull/415) React hooks keep their `enabled` gate when `queryOptions.enabled` is set
- [#416](https://github.com/FhenixProtocol/cofhesdk/pull/416) and [#436](https://github.com/FhenixProtocol/cofhesdk/pull/436) Docs: React encryption examples on the current API, the submit 404 retry described as the SDK runs it
- In review: [Hardhat 3 plugin opens the localcofhe and testnet presets](https://github.com/FhenixProtocol/cofhesdk/pull/519), [React token hook recognizes fhenix-confidential-contracts 1.0.0 wrappers](https://github.com/FhenixProtocol/cofhesdk/pull/552), [a bad input on the worker path is rejected, not retried on the main thread](https://github.com/FhenixProtocol/cofhesdk/pull/561), [plaintexts kept out of the ZK_PACK_FAILED error](https://github.com/FhenixProtocol/cofhesdk/pull/567), [a non-address account rejected before proving](https://github.com/FhenixProtocol/cofhesdk/pull/568), [Next.js 16 apps build with webpack until Turbopack can build the TFHE worker](https://github.com/FhenixProtocol/cofhesdk/pull/470), [Quick Start config created with `createCofheConfig`](https://github.com/FhenixProtocol/cofhesdk/pull/472)

### [Seaport.js](https://github.com/ProjectOpenSea/seaport-js) · OpenSea

The TypeScript library for Seaport, the marketplace protocol behind OpenSea. **6 fixes shipped in [v4.5.0](https://github.com/ProjectOpenSea/seaport-js/releases/tag/v4.5.0), [v4.6.0](https://github.com/ProjectOpenSea/seaport-js/releases/tag/v4.6.0) and [v4.7.0](https://github.com/ProjectOpenSea/seaport-js/releases/tag/v4.7.0).** Two were merged directly under my name, which put me on the contributors list; the maintainer stacked the other four into [#1058](https://github.com/ProjectOpenSea/seaport-js/pull/1058) and [#1069](https://github.com/ProjectOpenSea/seaport-js/pull/1069) with my commits kept and co-author credit.

- [#1077](https://github.com/ProjectOpenSea/seaport-js/pull/1077) Reject a partial `unitsToFill` on an order that does not allow partial fills, instead of sending a fill that reverts onchain
- [#1078](https://github.com/ProjectOpenSea/seaport-js/pull/1078) Catch orders cancelled by `bulkCancelOrders` before building a fill
- [#1061](https://github.com/ProjectOpenSea/seaport-js/pull/1061) Reject a bulk order signature Seaport cannot read as one, so multi-owner wallets do not sign orders that can never fill
- [#1056](https://github.com/ProjectOpenSea/seaport-js/pull/1056) Count a single-token ERC721 approval, not only approval for all: listings made with `exactApproval` were rejected although Seaport fills them onchain
- [#1053](https://github.com/ProjectOpenSea/seaport-js/pull/1053) Keep a contract wallet's 65-byte signature instead of compacting it, so Safe and other ERC-1271 wallets can fill their orders
- [#1054](https://github.com/ProjectOpenSea/seaport-js/pull/1054) Reject a zero `unitsToFill` instead of filling the whole order
- In review: [an offerer's balance checked across all of their conduits in a batch](https://github.com/ProjectOpenSea/seaport-js/pull/1112), [the fulfiller's batch total checked for every token](https://github.com/ProjectOpenSea/seaport-js/pull/1113), and in the Seaport contracts repo, [the 1.6 docs brought in line with the code, with a test for each claim](https://github.com/ProjectOpenSea/seaport/pull/1439)

<p align="center"><img src="assets/divider.svg?v=3" alt="" width="100%"></p>

## Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/nftpoetrist/PikaPay"><img src="assets/card-pikapay.svg?v=3" alt="PikaPay: USDC nanopayments per tool use on Arc" width="100%"></a>
      <p>Pay-per-use tools paid in USDC from a connected wallet, with auto-pay sessions and on-chain receipts decoded from each payment's memo.<br><a href="https://github.com/nftpoetrist/PikaPay"><b>Code</b></a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/nftpoetrist/PikaStake"><img src="assets/card-pikastake.svg?v=3" alt="PikaStake: staking and NFT dapp on Arc testnet" width="100%"></a>
      <p>Staking, NFT minting, loot boxes, user-created NFTs and a <code>.arc</code> name service, each its own Solidity contract.<br><a href="https://github.com/nftpoetrist/PikaStake"><b>Code</b></a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/nftpoetrist/ai-corpus"><img src="assets/card-aicorpus.svg?v=3" alt="AI Corpus: knowledge marketplace on Shelby Protocol" width="100%"></a>
      <p>The first take on a Markdown library for AI, on Shelby blob storage and Aptos; PikaMd grew out of it.<br><a href="https://github.com/nftpoetrist/ai-corpus"><b>Code</b></a></p>
    </td>
    <td width="50%" valign="top"></td>
  </tr>
</table>

## Toolbox

<p>
  <img src="https://img.shields.io/badge/TypeScript-0E0518?style=for-the-badge&logo=typescript&logoColor=C9A0FF" alt="TypeScript">
  <img src="https://img.shields.io/badge/Python-0E0518?style=for-the-badge&logo=python&logoColor=C9A0FF" alt="Python">
  <img src="https://img.shields.io/badge/Solidity-0E0518?style=for-the-badge&logo=solidity&logoColor=C9A0FF" alt="Solidity">
  <img src="https://img.shields.io/badge/SQL-0E0518?style=for-the-badge&logo=postgresql&logoColor=C9A0FF" alt="SQL">
  <br>
  <img src="https://img.shields.io/badge/Next.js-0E0518?style=for-the-badge&logo=nextdotjs&logoColor=C9A0FF" alt="Next.js">
  <img src="https://img.shields.io/badge/React-0E0518?style=for-the-badge&logo=react&logoColor=C9A0FF" alt="React">
  <img src="https://img.shields.io/badge/Tailwind_CSS-0E0518?style=for-the-badge&logo=tailwindcss&logoColor=C9A0FF" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/Electron-0E0518?style=for-the-badge&logo=electron&logoColor=C9A0FF" alt="Electron">
  <br>
  <img src="https://img.shields.io/badge/viem_·_wagmi-0E0518?style=for-the-badge&logo=ethereum&logoColor=C9A0FF" alt="viem and wagmi">
  <img src="https://img.shields.io/badge/ethers.js-0E0518?style=for-the-badge&logo=ethers&logoColor=C9A0FF" alt="ethers.js">
  <img src="https://img.shields.io/badge/Foundry-0E0518?style=for-the-badge&logo=ethereum&logoColor=C9A0FF" alt="Foundry">
  <img src="https://img.shields.io/badge/Hardhat-0E0518?style=for-the-badge" alt="Hardhat">
  <img src="https://img.shields.io/badge/IPFS-0E0518?style=for-the-badge&logo=ipfs&logoColor=C9A0FF" alt="IPFS">
  <br>
  <img src="https://img.shields.io/badge/MCP-0E0518?style=for-the-badge&logo=modelcontextprotocol&logoColor=C9A0FF" alt="Model Context Protocol">
  <img src="https://img.shields.io/badge/Supabase-0E0518?style=for-the-badge&logo=supabase&logoColor=C9A0FF" alt="Supabase">
  <img src="https://img.shields.io/badge/SQLite-0E0518?style=for-the-badge&logo=sqlite&logoColor=C9A0FF" alt="SQLite">
  <img src="https://img.shields.io/badge/Vercel-0E0518?style=for-the-badge&logo=vercel&logoColor=C9A0FF" alt="Vercel">
</p>

## How I work

- **Read the source, not the guess.** Library behaviour comes from the installed code and the official docs, then gets written down.
- **Fix the class, not the instance.** When one call site is wrong I check its siblings; many of my Hermes fixes are sweeps across every adapter or route with the same flaw.
- **Prove it.** A fix comes with the test that fails without it.
- **Small, reviewable pull requests**, one concern each, with a clear write-up of the cause.

<p align="center"><sub>Numbers counted from GitHub in December 2026. Pixel art is drawn in code.</sub></p>
