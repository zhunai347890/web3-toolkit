# Support this project / 支持本项目

These tools are free and open source under the MIT license. If they saved you time, you can support ongoing maintenance with a voluntary onchain contribution. There is no paywall, no subscription and no service obligation attached to any contribution.

这些工具以 MIT 协议免费开源。如果它们帮您省了时间，可以通过自愿的链上转账支持持续维护。没有任何付费墙、订阅或服务承诺与捐助挂钩。

## Addresses / 收款地址

| Asset / 资产 | Network / 网络 | Address / 地址 |
| --- | --- | --- |
| BTC | Bitcoin (Taproot / bech32m) | `bc1pzknvmsfdmcqk6t33g75s9rp8sj5t9unugpjp9zr9me75lmaa3ctqsjhpyy` |
| USDT, TRX | TRON (TRC20 / TRX) | `TBvunvpPibMkAgwFRduAj1VrhiWS4Mz4rm` |
| ETH, USDC, USDT | EVM: Ethereum, Polygon, BNB Chain, Arbitrum, Optimism | `0x9d23e1266c1cc2137402a7581889f4e7e3babc30` |
| SOL, SPL tokens | Solana | `DHdKRUxY8B9onnBrL5WA6zrXbXCvBzNqU55wbroXCd2s` |

## Before you send / 转账前必读

1. **Match the network.** Sending an asset on the wrong network is irreversible. The EVM address above works on Ethereum, Polygon, BNB Chain, Arbitrum and Optimism — select the network your wallet and the recipient chain both support.
2. **Copy the full address.** Verify the first and last six characters in your wallet before confirming. All four addresses are validated with their network checksum (bech32m / base58check / EIP-55 format); see `tests/test_support.py`.
3. **Small amounts are fine.** Layer-2 and Solana transfers cost a fraction of a cent. TRON TRC20 and Bitcoin mainnet charge more; check your wallet's fee quote first.
4. **No signature, no approval.** A contribution is a plain wallet-to-wallet transfer. This project will never ask you to sign a message, approve a token allowance, connect a wallet to a site, or reveal a seed phrase.

**网络必须匹配。** 转错链不可撤回。上面的 EVM 地址在 Ethereum、Polygon、BNB Chain、Arbitrum 和 Optimism 上通用，但请在钱包里选对网络。

**请复制完整地址**，确认首尾各 6 位无误后再发送。四个地址均已通过网络 checksum 校验（bech32m / base58check / EIP-55 格式）。

**金额不限。** Layer-2 与 Solana 转账手续费极低；TRON TRC20 与 Bitcoin 主网成本较高，发送前请看钱包报价。

**不需要签名或授权。** 捐助只是普通转账。本项目绝不会要求您签名、授权 token、连接钱包到网站，或提供助记词。

## Safety / 安全声明

- These are **public receiving addresses only**. Never send a private key, seed phrase or API key to any repository, issue or email claiming to represent this project.
- No team member will ever DM you first to request a contribution or ask you to verify a wallet.
- Contributions are not a purchase and do not create any support SLA, refund right or governance claim.

以上仅为**公开收款地址**。任何仓库、Issue 或邮件若索要私钥、助记词或 API Key，均非本项目行为。捐助不构成购买行为，不产生任何服务等级承诺、退款权或治理权利。

## Why onchain / 为什么用链上方式

Community funding goes directly from your wallet to the maintainer, with no intermediary payment processor holding funds and no identity verification required. This matches the project's no-custody principle: the tooling never touches keys, and neither does its funding path.

社区支持资金从您的钱包直达维护者，不经过任何代持支付机构，也不需要身份验证。这与项目"不托管"的原则一致：工具不碰私钥，捐助路径同样不碰私钥。
