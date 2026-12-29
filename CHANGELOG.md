# Changelog

All notable changes to this project are documented here.
This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) style.

## [0.2.4] - 2026-12-29

### Fixed
- `docs/FREE-TIERS-CN.md`: corrected Turso Free tier against official pricing (5GB total storage / 100 databases / 500M monthly row reads + 10M writes + 3GB syncs; the previous 9GB / 500 databases / 1B reads figure was outdated), and Neon Free tier per-project Postgres storage (1GB, not 0.5GB; plus 10 branches/project noted).
- Refreshed upstream star snapshot to 146k+ (GitHub API: 146,666) and recorded the 2026-12-29 verification.

### Added
- Regression test in `tests/test_docs.py` guarding the corrected Turso and Neon free-tier figures.

## [0.2.3] - 2026-12-18

### Fixed
- `docs/FREE-TIERS-CN.md`: added the missing 16k input-tokens/minute cap for Google AI Studio's Gemma 4 free tier, matching the upstream free-for-dev entry (previously only request counts were listed, which overstated generation capacity for long-context use).
- Refreshed the upstream star-count snapshot to 145k+ (GitHub API: 145,855) and recorded the 2026-12-18 link recheck (61/61 links reachable; the one 429 was rate limiting, not a dead link).

### Added
- Two regression tests in `tests/test_docs.py` guarding the Gemini/Gemma free-tier limits and the upstream star snapshot against silent regressions.

## [0.2.2] - 2026-12-13

### Added
- `docs/SUPPORT.md` with validated public onchain receiving addresses (BTC Taproot, TRON TRC20, EVM multi-chain, Solana) and network-matching safety notes.
- `.github/FUNDING.yml` pointing the repository Sponsor button to the support page — no third-party payment processor or identity check.
- `tests/test_support.py`: checksum regression tests for all four addresses and the funding link.

## [0.2.1] - 2026-12-08

### Fixed
- `docs/FREE-TIERS-CN.md`: corrected Oracle Cloud Always Free figures against official OCI docs (Arm A1 1,500 OCPU-hours / 9,000 GB-hours monthly, about 2 OCPU + 12GB memory in 1-2 instances; 20GB object/archive storage, not 10GB; home-region and idle-reclamation notes). The earlier 4 OCPU / 24GB claim was stale.
- Corrected the 0.1.0 note that claimed unit tests existed in this docs-only repository.

### Added
- `SECURITY.md`, fixing the broken link in README.
- `tests/test_free_tiers_doc.py`: checks Markdown link structure and guards the corrected Oracle figures against regressions.

## [0.2.0] - 2026-11-29

### Added
- `docs/FREE-TIERS-CN.md`: curated Chinese guide to permanent free tiers for onchain development, RPC monitoring, AI experiments, tunneling and databases, sourced from ripienaar/free-for-dev with compliance notes.
- README and index links to the new guide.

## [0.1.0] - 2026-11-28

### Added
- Initial documentation and safety policy (EN/中文).
- Core framework skeleton with dry-run default.
- Example configuration and `.env.example`.
- MIT license and `.gitignore`.
- Documentation-only skeleton; no executable code or tests in this release.

### Notes
- No network adapter, no signing code, no private key handling.
- Testnet and authorized environments only.
