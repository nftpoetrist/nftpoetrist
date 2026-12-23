<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" alt="nftpoetrist. Writing poems in code. Open-source contributor and onchain builder. On the right, a poem in which every word is a change of mine that landed upstream." width="100%"></picture></p>

I read large codebases end to end, find the bugs that hide between their parts and send small, focused fixes upstream, nearly always with a test that fails without them. On my own time I build for AI agents.

## Open source

<p align="center"><a href="https://github.com/NousResearch/hermes-agent/graphs/contributors?all=1"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hermes-dark.svg"><img src="assets/hermes-light.svg" alt="Nous Research, Hermes Agent: 61 commits, 16 plugins in the official catalog, top 100 contributor by commits" width="100%"></picture></a></p>

My main work upstream. I keep profiles that share one gateway from leaking settings into each other, protect the session database, put time limits on waits that had none, and write offline, read-only plugins for the official catalog.

<details>
<summary><b>What I fixed and added in Hermes Agent</b></summary>
<br>

| Area | Work |
|---|---|
| **Plugin catalog** | Added sixteen plugins to the official catalog: a [UTCP bridge](https://github.com/NousResearch/hermes-agent/commit/556c5181d7) ([later with SSE and streamable HTTP tools](https://github.com/NousResearch/hermes-agent/commit/c9574ad852)) and offline, read-only tools for [ZIM libraries](https://github.com/NousResearch/hermes-agent/commit/a5d0c5d16a), [Dash/Zeal docsets](https://github.com/NousResearch/hermes-agent/commit/319c131998), [calibre e-book libraries](https://github.com/NousResearch/hermes-agent/commit/f61c0d54ee), [mbox and Maildir archives](https://github.com/NousResearch/hermes-agent/commit/e30bd26b3a), [Org mode files](https://github.com/NousResearch/hermes-agent/commit/b2b07aa6b6), [GNU Info manuals](https://github.com/NousResearch/hermes-agent/commit/9379a82cfb), [dictd/StarDict dictionaries](https://github.com/NousResearch/hermes-agent/commit/ef87951076), [GnuCash books](https://github.com/NousResearch/hermes-agent/commit/43dd6200ea), [Cooklang recipes](https://github.com/NousResearch/hermes-agent/commit/2ea27fd9a5), [Kindle and KOReader highlights](https://github.com/NousResearch/hermes-agent/commit/4ba60e27c9), [GTFS timetables](https://github.com/NousResearch/hermes-agent/commit/1137356a28), [Vim help](https://github.com/NousResearch/hermes-agent/commit/866ae949c0), [GEDCOM family trees](https://github.com/NousResearch/hermes-agent/commit/a5ef3ba8a6), [ADIF radio logs](https://github.com/NousResearch/hermes-agent/commit/99e2fd6c52) and [gettext translations](https://github.com/NousResearch/hermes-agent/commit/aadfbcd10e). |
| **Gateway: profile isolation** | Several profiles share one gateway process, and settings kept leaking between them. I scoped the OpenAI-compatible [Idempotency-Key cache](https://github.com/NousResearch/hermes-agent/commit/2b7eb97fbf) and [folded the route and caller into the key](https://github.com/NousResearch/hermes-agent/commit/3d59486a86), the [proxy URL](https://github.com/NousResearch/hermes-agent/commit/5725efaf09), and the adapter settings for [Mattermost](https://github.com/NousResearch/hermes-agent/commit/56d869d2d9), [IRC](https://github.com/NousResearch/hermes-agent/commit/05aa749977), [ntfy](https://github.com/NousResearch/hermes-agent/commit/327e9043e9), [WeCom](https://github.com/NousResearch/hermes-agent/commit/07ee457a21), [SMS](https://github.com/NousResearch/hermes-agent/commit/8099745a4e), [A2A](https://github.com/NousResearch/hermes-agent/commit/79732c6452) and more. Co-author of the fix that stopped [secondary profiles sending their credentials to the default profile's host](https://github.com/NousResearch/hermes-agent/commit/e253ea0233). |
| **Session database integrity** | Kept corrupt or replaced SQLite handles out of [`rebuild_fts()`](https://github.com/NousResearch/hermes-agent/commit/17b2768b86), [`vacuum()` and `optimize_fts()`](https://github.com/NousResearch/hermes-agent/commit/9e0dc4319a) and the [housekeeping retry](https://github.com/NousResearch/hermes-agent/commit/c79df9c4d9); closed a [blind spot in the lock gate](https://github.com/NousResearch/hermes-agent/commit/c7429f60ca). |
| **Desktop app reliability** | Put time bounds on every `getConnection()` / `resolveGatewayWsUrl()` wait in the Electron app ([boot path](https://github.com/NousResearch/hermes-agent/commit/31f3de1f06), [every remaining route](https://github.com/NousResearch/hermes-agent/commit/d81b801fb4), [fallback](https://github.com/NousResearch/hermes-agent/commit/fbe51fa734)) and [claim-guarded backend start-up](https://github.com/NousResearch/hermes-agent/commit/1e73281614). |
| **Runtime safety** | [Reap idle remote code-execution kernels and cap them per session](https://github.com/NousResearch/hermes-agent/commit/d4126c6f49), [write profile archives atomically](https://github.com/NousResearch/hermes-agent/commit/4d4cffd118), [stop a notice from mutating a persisted tool row](https://github.com/NousResearch/hermes-agent/commit/511633be90), [end zombie Slack Socket Mode connections](https://github.com/NousResearch/hermes-agent/commit/6c1322b9), [prevent a CLI start-up crash](https://github.com/NousResearch/hermes-agent/commit/429b8ece). |

</details>

<details>
<summary><b>Commits on <code>main</code></b></summary>
<br>

The maintainers often bring a contributor's commits in through a pull request of their own and keep the author, so there are more commits here than merged pull requests.

| Date | Commit | Change |
|---|---|---|
| 22&nbsp;Dec&nbsp;2026 | [`866ae94`](https://github.com/NousResearch/hermes-agent/commit/866ae949c0) | plugin-catalog: offline-vim-help (#164638) |
| 22&nbsp;Dec&nbsp;2026 | [`99e2fd6`](https://github.com/NousResearch/hermes-agent/commit/99e2fd6c52) | plugin-catalog: adif-logbook (#173381) |
| 22&nbsp;Dec&nbsp;2026 | [`a5ef3ba`](https://github.com/NousResearch/hermes-agent/commit/a5ef3ba8a6) | plugin-catalog: gedcom-family-tree (#173377) |
| 22&nbsp;Dec&nbsp;2026 | [`aadfbcd`](https://github.com/NousResearch/hermes-agent/commit/aadfbcd10e) | plugin-catalog: po-translations (#173372) |
| 7&nbsp;Dec&nbsp;2026 | [`4ba60e2`](https://github.com/NousResearch/hermes-agent/commit/4ba60e27c9) | feat(plugin-catalog): add ereader-highlights (Kindle and KOReader highlights, notes and bookmarks, offline and read-only) |
| 7&nbsp;Dec&nbsp;2026 | [`2ea27fd`](https://github.com/NousResearch/hermes-agent/commit/2ea27fd9a5) | feat(plugin-catalog): add cooklang-recipes (Cooklang recipes and meal plans, offline and read-only) |
| 7&nbsp;Dec&nbsp;2026 | [`1137356`](https://github.com/NousResearch/hermes-agent/commit/1137356a28) | feat(plugin-catalog): add gtfs-timetables (public transport timetables from GTFS feeds, offline and read-only) |
| 5&nbsp;Dec&nbsp;2026 | [`43dd620`](https://github.com/NousResearch/hermes-agent/commit/43dd6200ea) | feat(plugin-catalog): add gnucash-books (read GnuCash books offline and read-only, with GnuCash's balances) |
| 1&nbsp;Dec&nbsp;2026 | [`ef87951`](https://github.com/NousResearch/hermes-agent/commit/ef87951076) | feat(plugin-catalog): add offline-dict (look words up in local dictd and StarDict dictionaries, no network) |
| 1&nbsp;Dec&nbsp;2026 | [`9379a82`](https://github.com/NousResearch/hermes-agent/commit/9379a82cfb) | feat(plugin-catalog): add offline-info (search and read the GNU Info manuals on this machine, no network) |
| 28&nbsp;Nov&nbsp;2026 | [`b2b07aa`](https://github.com/NousResearch/hermes-agent/commit/b2b07aa6b6) | feat(plugin-catalog): add org-files (search Org mode files and see their agenda, read-only) |
| 28&nbsp;Nov&nbsp;2026 | [`e30bd26`](https://github.com/NousResearch/hermes-agent/commit/e30bd26b3a) | feat(plugin-catalog): add offline-mail (search and read local mbox and Maildir archives, read-only) |
| 25&nbsp;Nov&nbsp;2026 | [`f61c0d5`](https://github.com/NousResearch/hermes-agent/commit/f61c0d54ee) | feat(plugin-catalog): add calibre-library (search calibre e-book libraries, read EPUB and TXT, read-only) |
| 25&nbsp;Nov&nbsp;2026 | [`319c131`](https://github.com/NousResearch/hermes-agent/commit/319c131998) | feat(plugin-catalog): add offline-docsets (search and read local Dash/Zeal docsets, no network) |
| 23&nbsp;Nov&nbsp;2026 | [`a5d0c5d`](https://github.com/NousResearch/hermes-agent/commit/a5d0c5d16a) | plugin-catalog: add offline-zim (search and read local ZIM libraries) |
| 23&nbsp;Nov&nbsp;2026 | [`c9574ad`](https://github.com/NousResearch/hermes-agent/commit/c9574ad852) | plugin-catalog: bump utcp-bridge to 0.2.0 (sse and streamable_http tools) |
| 21&nbsp;Nov&nbsp;2026 | [`556c518`](https://github.com/NousResearch/hermes-agent/commit/556c5181d7) | feat(plugin-catalog): add utcp-bridge |
| 10&nbsp;Sep&nbsp;2026 | [`17b2768`](https://github.com/NousResearch/hermes-agent/commit/17b2768b86) | fix(state): quarantine a corrupt/replaced handle out of rebuild_fts() too |
| 9&nbsp;Sep&nbsp;2026 | [`511633b`](https://github.com/NousResearch/hermes-agent/commit/511633be90) | fix(agent): stop the run-budget wrap-up notice from mutating a persisted tool row |
| 9&nbsp;Sep&nbsp;2026 | [`9e0dc43`](https://github.com/NousResearch/hermes-agent/commit/9e0dc4319a) | fix(state): guard vacuum() and optimize_fts() against quarantined SessionDB handles |
| 7&nbsp;Sep&nbsp;2026 | [`3d59486`](https://github.com/NousResearch/hermes-agent/commit/3d59486a86) | fix(gateway): fold route + authenticated principal into idempotency key |
| 6&nbsp;Sep&nbsp;2026 | [`29b3907`](https://github.com/NousResearch/hermes-agent/commit/29b3907408) | fix(skills-guard): scope the docstring exemption to python_os_environ |
| 6&nbsp;Sep&nbsp;2026 | [`5725efa`](https://github.com/NousResearch/hermes-agent/commit/5725efaf09) | fix(gateway): scope resolve_proxy_url()'s platform_env_var read by multiplex profile |
| 5&nbsp;Sep&nbsp;2026 | [`2b7eb97`](https://github.com/NousResearch/hermes-agent/commit/2b7eb97fbf) | fix(gateway): scope the OpenAI-compat Idempotency-Key cache by profile |
| 2&nbsp;Sep&nbsp;2026 | [`c79df9c`](https://github.com/NousResearch/hermes-agent/commit/c79df9c4d9) | fix(state): stop the housekeeping FTS retry from running on a quarantined SessionDB |
| 2&nbsp;Sep&nbsp;2026 | [`79732c6`](https://github.com/NousResearch/hermes-agent/commit/79732c6452) | fix(a2a): scope multiplex secondary-profile construction, not shared env |
| 2&nbsp;Sep&nbsp;2026 | [`504dd1f`](https://github.com/NousResearch/hermes-agent/commit/504dd1f24f) | fix(raft): scope RAFT_PROFILE resolution to the active multiplex profile |
| 1&nbsp;Sep&nbsp;2026 | [`8099745`](https://github.com/NousResearch/hermes-agent/commit/8099745a4e) | fix(sms): scope TWILIO_PHONE_NUMBER per profile |
| 1&nbsp;Sep&nbsp;2026 | [`07ee457`](https://github.com/NousResearch/hermes-agent/commit/07ee457a21) | fix(wecom): scope WECOM_BOT_ID reads to the active profile under multiplexing |
| 1&nbsp;Sep&nbsp;2026 | [`56d869d`](https://github.com/NousResearch/hermes-agent/commit/56d869d2d9) | fix(mattermost): scope url/reply_mode/require_mention/free_response_channels/allowed_channels to the active profile under multiplexing |
| 1&nbsp;Sep&nbsp;2026 | [`c36def6`](https://github.com/NousResearch/hermes-agent/commit/c36def6aea) | fix(photon): scope project_id/node_bin/require_mention/reactions/sidecar config to the active profile under multiplexing |
| 1&nbsp;Sep&nbsp;2026 | [`327e904`](https://github.com/NousResearch/hermes-agent/commit/327e9043e9) | fix(ntfy): scope server/topic/publish_topic reads to the active profile under multiplexing |
| 1&nbsp;Sep&nbsp;2026 | [`05aa749`](https://github.com/NousResearch/hermes-agent/commit/05aa749977) | fix(irc): scope server/port/nickname/channel/use_tls reads to the active profile under multiplexing |
| 30&nbsp;Aug&nbsp;2026 | [`0610291`](https://github.com/NousResearch/hermes-agent/commit/0610291b5a) | fix(prompt): sync DEFAULT_SOUL_MD with the #95681 identity rewrite |
| 30&nbsp;Aug&nbsp;2026 | [`d6a6d87`](https://github.com/NousResearch/hermes-agent/commit/d6a6d87c4a) | fix(tools): restore setup_mcp's never-hand-edit instruction |
| 30&nbsp;Aug&nbsp;2026 | [`bc81d0a`](https://github.com/NousResearch/hermes-agent/commit/bc81d0a665) | docs: sync stale /background references with the /bg + /btw split |
| 30&nbsp;Aug&nbsp;2026 | [`8142494`](https://github.com/NousResearch/hermes-agent/commit/8142494401) | fix(tui): render nested todo subtasks via the parent field |
| 29&nbsp;Aug&nbsp;2026 | [`c7429f6`](https://github.com/NousResearch/hermes-agent/commit/c7429f60ca) | fix(state): close the SessionDB lock gate's blind spot on its own mixin files |
| 29&nbsp;Aug&nbsp;2026 | [`4d4cffd`](https://github.com/NousResearch/hermes-agent/commit/4d4cffd118) | fix(profiles): make_targz writes to a temp file and renames, not the destination directly |
| 28&nbsp;Aug&nbsp;2026 | [`d4126c6`](https://github.com/NousResearch/hermes-agent/commit/d4126c6f49) | fix(code-execution): reap idle and cap remote session kernels |
| 27&nbsp;Aug&nbsp;2026 | [`d6ace97`](https://github.com/NousResearch/hermes-agent/commit/d6ace971d4) | docs(computer-use): remove the deleted typed browser-page route |
| 26&nbsp;Aug&nbsp;2026 | [`08b4875`](https://github.com/NousResearch/hermes-agent/commit/08b4875f4a) | fix(deadline): remove the dead second SuspectableBackend class shadowing the Phase 3a Protocol |
| 26&nbsp;Aug&nbsp;2026 | [`1e73281`](https://github.com/NousResearch/hermes-agent/commit/1e73281614) | fix(desktop): claim-guard every remaining ensureRegistryBackend()/ensureBackend() call in Electron main |
| 26&nbsp;Aug&nbsp;2026 | [`fbe51fa`](https://github.com/NousResearch/hermes-agent/commit/fbe51fa734) | fix(desktop): bound the onActiveConnectionInvalidated fallback getConnection() call |
| 26&nbsp;Aug&nbsp;2026 | [`d81b801`](https://github.com/NousResearch/hermes-agent/commit/d81b801fb4) | fix(desktop): bound getConnection()/resolveGatewayWsUrl() on every remaining route |
| 25&nbsp;Aug&nbsp;2026 | [`31f3de1`](https://github.com/NousResearch/hermes-agent/commit/31f3de1f06) | fix(desktop): bound getConnection() on the boot and soft-switch paths (#93454) |
| 14&nbsp;May&nbsp;2026 | [`4b6d35b`](https://github.com/NousResearch/hermes-agent/commit/4b6d35bed2) | fix(telegram): escape send_slash_confirm preview with format_message |
| 5&nbsp;May&nbsp;2026 | [`429b8ec`](https://github.com/NousResearch/hermes-agent/commit/429b8eceb4) | fix(cli): guard c-S-c key binding with try/except to prevent startup crash (#19895) |
| 4&nbsp;May&nbsp;2026 | [`808fee1`](https://github.com/NousResearch/hermes-agent/commit/808fee151d) | fix(auxiliary): propagate explicit_api_key to _try_anthropic() |
| 3&nbsp;May&nbsp;2026 | [`9faaa29`](https://github.com/NousResearch/hermes-agent/commit/9faaa292b4) | fix(delegate): inherit parent fallback_chain in _build_child_agent |
| 3&nbsp;May&nbsp;2026 | [`e89376d`](https://github.com/NousResearch/hermes-agent/commit/e89376d66f) | fix(setup): add missing SLACK_HOME_CHANNEL prompt to _setup_slack() |
| 3&nbsp;May&nbsp;2026 | [`6c1322b`](https://github.com/NousResearch/hermes-agent/commit/6c1322b997) | fix(slack): close previous handler in connect() to prevent zombie Socket Mode connections |
| 25&nbsp;Apr&nbsp;2026 | [`4e2b20b`](https://github.com/NousResearch/hermes-agent/commit/4e2b20b705) | fix(cli): sync use_gateway in _reconfigure_provider for tts, browser, and web |
| 25&nbsp;Apr&nbsp;2026 | [`e2211b2`](https://github.com/NousResearch/hermes-agent/commit/e2211b2683) | fix(compressor): reset _summary_failure_cooldown_until in on_session_reset() |

</details>

<br>

<p align="center">
<a href="https://github.com/0xMiden/web-sdk/graphs/contributors?all=1"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/miden-dark.svg"><img src="assets/miden-light.svg" alt="Miden: 39 commits. Web SDK, wallet and virtual machine" width="50%"></picture></a><a href="https://github.com/FhenixProtocol/cofhesdk/graphs/contributors?all=1"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/fhenix-dark.svg"><img src="assets/fhenix-light.svg" alt="Fhenix: 10 commits. Encrypted computing on EVM chains" width="50%"></picture></a><a href="https://github.com/nadohq/nado-typescript-sdk/graphs/contributors?all=1"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nado-dark.svg"><img src="assets/nado-light.svg" alt="Nado: 8 commits. TypeScript SDK of the exchange" width="50%"></picture></a><a href="https://github.com/ProjectOpenSea/seaport-js/graphs/contributors?all=1"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/opensea-dark.svg"><img src="assets/opensea-light.svg" alt="OpenSea: 6 commits. Seaport.js, the marketplace library" width="50%"></picture></a>
</p>

<details>
<summary><b>Miden</b> · web SDK, wallet and virtual machine</summary>
<br>

Second most commits of all contributors to the [web SDK](https://github.com/0xMiden/web-sdk/graphs/contributors?all=1).

- **React hooks:** state stays cleared after a reset and only the latest call publishes its result ([#675](https://github.com/0xMiden/web-sdk/pull/675), [#682](https://github.com/0xMiden/web-sdk/pull/682), [#705](https://github.com/0xMiden/web-sdk/pull/705), [#709](https://github.com/0xMiden/web-sdk/pull/709)); state is keyed by its argument ([#704](https://github.com/0xMiden/web-sdk/pull/704), [#707](https://github.com/0xMiden/web-sdk/pull/707))
- **Web client:** absent keys and optional values come back as `null` / `undefined` instead of failing ([#695](https://github.com/0xMiden/web-sdk/pull/695), [#697](https://github.com/0xMiden/web-sdk/pull/697), [#708](https://github.com/0xMiden/web-sdk/pull/708), [#710](https://github.com/0xMiden/web-sdk/pull/710), [#514](https://github.com/0xMiden/web-sdk/pull/514)); calls borrow the caller's objects instead of freeing them ([#676](https://github.com/0xMiden/web-sdk/pull/676), [#717](https://github.com/0xMiden/web-sdk/pull/717), [#718](https://github.com/0xMiden/web-sdk/pull/718), [#716](https://github.com/0xMiden/web-sdk/pull/716), [#720](https://github.com/0xMiden/web-sdk/pull/720), [#721](https://github.com/0xMiden/web-sdk/pull/721))
- **Store and transactions:** sent notes filtered by script root ([#694](https://github.com/0xMiden/web-sdk/pull/694)), consumed notes returned in on-chain execution order ([#685](https://github.com/0xMiden/web-sdk/pull/685)), `waitForConfirmation` waits for every transaction in a batch ([#545](https://github.com/0xMiden/web-sdk/pull/545)), every failed keystore callback reported with a configurable timeout ([#512](https://github.com/0xMiden/web-sdk/pull/512)), a signing request awaiting review rejected with `TransactionReviewRequired` ([#687](https://github.com/0xMiden/web-sdk/pull/687))
- **Mainnet:** mainnet is a network the SDK and its packages can name ([#544](https://github.com/0xMiden/web-sdk/pull/544)), with `Endpoint.mainnet()` ([#719](https://github.com/0xMiden/web-sdk/pull/719))
- **Types, exports and docs:** [#553](https://github.com/0xMiden/web-sdk/pull/553), [#511](https://github.com/0xMiden/web-sdk/pull/511), [#688](https://github.com/0xMiden/web-sdk/pull/688), [#519](https://github.com/0xMiden/web-sdk/pull/519), [#711](https://github.com/0xMiden/web-sdk/pull/711), [#712](https://github.com/0xMiden/web-sdk/pull/712), [#722](https://github.com/0xMiden/web-sdk/pull/722), [#749](https://github.com/0xMiden/web-sdk/pull/749)
- **Wallet:** the USDCx withdrawal mapping read through native HTTP on Android ([#2742](https://github.com/0xMiden/wallet/pull/2742)), a comma accepted as the decimal separator ([#2747](https://github.com/0xMiden/wallet/pull/2747)), keyboard suggestions off on visible passwords ([#2749](https://github.com/0xMiden/wallet/pull/2749)), missing translations and a check that finds them ([#2551](https://github.com/0xMiden/wallet/pull/2551), [#2743](https://github.com/0xMiden/wallet/pull/2743)), two gaps in the desktop dApp provider ([#2550](https://github.com/0xMiden/wallet/pull/2550))
- **Virtual machine:** [#4159](https://github.com/0xMiden/miden-vm/pull/4159): return an error for an invalid replayed Merkle path

</details>

<details>
<summary><b>Fhenix</b> · CoFHE SDK</summary>
<br>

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

</details>

<details>
<summary><b>Nado</b> · TypeScript SDK</summary>
<br>

- [#493](https://github.com/nadohq/nado-typescript-sdk/pull/493) Liquidations are signed with the struct Nado expects
- [#503](https://github.com/nadohq/nado-typescript-sdk/pull/503) Spread and finalization liquidations stay in results filtered by product
- [#511](https://github.com/nadohq/nado-typescript-sdk/pull/511) A settlement transaction is not split across two pages
- [#507](https://github.com/nadohq/nado-typescript-sdk/pull/507) Funding rate results include the premium
- [#494](https://github.com/nadohq/nado-typescript-sdk/pull/494) Symbol queries include the trading status
- [#505](https://github.com/nadohq/nado-typescript-sdk/pull/505) Slow mode transactions are typed as what the indexer returns
- [#506](https://github.com/nadohq/nado-typescript-sdk/pull/506) A shared reference is printed, not reported as circular
- [#504](https://github.com/nadohq/nado-typescript-sdk/pull/504) The README and style guide examples follow the current API

</details>

<details>
<summary><b>OpenSea</b> · Seaport.js</summary>
<br>

Some of these reached `main` through a pull request of the maintainers, with credit.

- [#1077](https://github.com/ProjectOpenSea/seaport-js/pull/1077) Reject a partial `unitsToFill` on an order that does not allow partial fills, instead of sending a fill that reverts onchain
- [#1078](https://github.com/ProjectOpenSea/seaport-js/pull/1078) Catch orders cancelled by `bulkCancelOrders` before building a fill
- [#1061](https://github.com/ProjectOpenSea/seaport-js/pull/1061) Reject a bulk order signature Seaport cannot read as one, so multi-owner wallets do not sign orders that can never fill
- [#1056](https://github.com/ProjectOpenSea/seaport-js/pull/1056) Count a single-token ERC721 approval, not only approval for all: listings made with `exactApproval` were rejected although Seaport fills them onchain
- [#1053](https://github.com/ProjectOpenSea/seaport-js/pull/1053) Keep a contract wallet's 65-byte signature instead of compacting it, so Safe and other ERC-1271 wallets can fill their orders
- [#1054](https://github.com/ProjectOpenSea/seaport-js/pull/1054) Reject a zero `unitsToFill` instead of filling the whole order
- [#1112](https://github.com/ProjectOpenSea/seaport-js/pull/1112) and [#1113](https://github.com/ProjectOpenSea/seaport-js/pull/1113) Check a batch against the balances behind it: an offerer's across all of their conduits, the fulfiller's for every token (merged in [#1117](https://github.com/ProjectOpenSea/seaport-js/pull/1117))
- [#1118](https://github.com/ProjectOpenSea/seaport-js/pull/1118) Refuse a restricted order with no zone, which could be signed but never filled
- [#1119](https://github.com/ProjectOpenSea/seaport-js/pull/1119) Reject an address in an order's JSON that cannot be encoded, when it is read
- In review: [the Seaport 1.6 docs brought in line with the code](https://github.com/ProjectOpenSea/seaport/pull/1439)

</details>

## Projects

<p align="center">
<a href="https://github.com/nftpoetrist/pikamd"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pikamd-dark.svg"><img src="assets/pikamd-light.svg" alt="PikaMd: a public library of Markdown guidelines that any AI agent can read over MCP" width="50%"></picture></a><a href="https://github.com/nftpoetrist/quoridge"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/quoridge-dark.svg"><img src="assets/quoridge-light.svg" alt="Quoridge: a test bridge for Sepolia and QMS Testnet. Each transfer needs two kinds of signatures, ECDSA and ML-DSA-44" width="50%"></picture></a>
</p>

**[PikaMd](https://github.com/nftpoetrist/pikamd)** checks each guideline for secrets, pins it to IPFS and lets the author's wallet record it on Arc testnet. An agent connects once and reads your collection, every text checked against its hash onchain.

**[Quoridge](https://github.com/nftpoetrist/quoridge)** delivers a transfer only when a classical and a post-quantum group of signers both approve it. It runs on testnets, the code is open and not audited. Try it at [quoridge.xyz](https://quoridge.xyz).

<br>

<p align="center"><sub>TypeScript · Python · Solidity · React · Next.js · Electron · Foundry · viem · MCP</sub></p>
<p align="center"><sub><a href="https://x.com/NftPoetrist">@NftPoetrist on X</a> · Commits as shown on GitHub, 23 December 2026</sub></p>
