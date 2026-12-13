# web3-toolkit

**Central index and documentation hub for open-source onchain tooling.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Docs](https://img.shields.io/badge/Docs-index-blue.svg) ![Status](https://img.shields.io/badge/Status-active-green.svg)

> ⚠️ **Safety first / 安全声明**
> Testnet, owned funds or explicitly authorized environments only. Never commit private keys, mnemonics or API keys.
> 仅限测试网、自有资金或获授权环境。绝不提交私钥、助记词或 API Key。不用于攻击、盗取或规避监管。


## What lives here

This repository is the entry point for the tooling index. Each tool has its own repository so it can be reviewed, forked and audited independently.

| Repository | Purpose | Status |
| --- | --- | --- |
| [faucet-claimer](https://github.com/zhunai347890/faucet-claimer) | Testnet faucet integration framework | active |
| [onchain-interactor](https://github.com/zhunai347890/onchain-interactor) | Authorized onchain interaction task queue | active |
| [airdrop-tracker](https://github.com/zhunai347890/airdrop-tracker) | Public onchain campaign research journal | active |
| [bridge-monitor](https://github.com/zhunai347890/bridge-monitor) | Cross-chain bridge status monitoring | active |
| [defi-automation](https://github.com/zhunai347890/defi-automation) | DeFi strategy automation framework | active |
| flashloan-lab | Flash loan simulation and research | planned - local scaffolding ready, repo creation rate-limited |
| [wallet-toolkit](https://github.com/zhunai347890/wallet-toolkit) | Read-only wallet address analytics | active |
| gas-guardian | Gas sampling and cost optimization | planned - local scaffolding ready, repo creation rate-limited |
| [rpc-healthcheck](https://github.com/zhunai347890/rpc-healthcheck) | Multi-chain RPC health checks | active |

## Support
If these tools are useful, voluntary onchain contributions are welcome at [docs/SUPPORT.md](docs/SUPPORT.md). Public receiving addresses only — no signing, no approval, no custody.

## Curated resources
- [免费开发者资源精选（中文）](docs/FREE-TIERS-CN.md) — curated free tiers for RPC monitoring, AI experiments, tunneling, databases and dev utilities, distilled from [free-for-dev](https://github.com/ripienaar/free-for-dev). Compliance-first: no bulk account farming, no mining, no ToS evasion.

## Principles
1. **Testnet first.** Every tool defaults to dry-run or testnet.
2. **No custody.** No tool asks for a private key or mnemonic.
3. **Readable code.** Small, auditable modules over clever abstractions.
4. **Provider terms respected.** Automated faucet or task usage must follow each provider's rules.

## Quick start
```bash
git clone https://github.com/zhunai347890/web3-toolkit.git
cd web3-toolkit
# Browse the index above, then open the repository you need.
```

## Disclaimer
Software is provided as-is. You are responsible for compliance with local law and provider terms.


## Roadmap
- [ ] Core framework and documentation
- [ ] Community feedback and issue-driven improvements
- [ ] Optional provider adapters (testnet first)

## Contributing
Issues and pull requests are welcome. Keep changes small, documented and testnet-safe.
Read [SECURITY.md](SECURITY.md) before opening a PR.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs
