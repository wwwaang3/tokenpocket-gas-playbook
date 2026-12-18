# TokenPocket Holiday Creator Challenge — Verified Research Notes

**Challenge Listing:** [TokenPocket Holiday Creator Challenge](https://superteam.fun/earn/listing/tokenpocket-holiday-creator-challenge)  
**Sponsor:** TokenPocket (`@TokenPocket_TP`)  
**Prize Pool:** $1,000 USDC across 30 winners ($20–$150 USDC tiers)  
**Submission Deadline:** January 4, 2027, at 23:59 (UTC+8)  
**Winner Announcement:** January 8, 2027, at 15:00 (UTC+8)  
**Judging Split:** 50% Verified Organic Views + 50% TokenPocket Team Judging (accuracy, usefulness, originality, presentation)

---

## 1. Official Primary Sources Verified

1. **Superteam Earn Listing (Challenge Requirements & Official Resource Links)**  
   - URL: https://superteam.fun/earn/listing/tokenpocket-holiday-creator-challenge  
   - Lists the 3 mandatory coverage areas, required handles (`@TokenPocket_TP` on X, `@TokenPocketTP` on YouTube, `@tokenpocket_en` on TikTok), required hashtags (`#TokenPocket #StablecoinWallet`), and the 3 official blog guides below.
2. **Gas-Free Stablecoin Transfers Guide** (Published April 1, 2026)  
   - URL: https://www.tokenpocket.pro/en/blog/how-to-use-zero-gas-stablecoin-transfers-service
3. **Stablecoin Gas Payment Guide** (Published April 1, 2026)  
   - URL: https://www.tokenpocket.pro/en/blog/how-to-use-stablecoin-gas-payment-service
4. **TRON Daily Transfer Subsidy Guide** (Published October 21, 2026)  
   - URL: https://www.tokenpocket.pro/en/blog/how-to-claim-tron-transfer-subsidy
5. **TokenPocket Help Center Markdown Documentation (Supporting Technical Details)**  
   - Solana Gas-Free Service: https://help.tokenpocket.pro/en/wallet-faq-en/solana-wallet/gas-free-service-on-solana  
   - Stablecoin Gas Payment on EVM Chains: https://help.tokenpocket.pro/en/wallet-faq-en/multichain-wallet/how-to-use-stablecoins-as-network-fees-on-evm-chains  
   - BSC Zero-Gas Transfers: https://help.tokenpocket.pro/en/wallet-faq-en/bsc/zero-gas  
   - Polygon Zero-Gas Transfers: https://help.tokenpocket.pro/en/wallet-faq-en/polyon-wallet/polygon-usdc-free-transfer  
   - TRON Energy Rental Service: https://help.tokenpocket.pro/en/wallet-faq-en/tron-wallet/energy  
   - Using USDT as TRON Network Fee: https://help.tokenpocket.pro/en/wallet-faq-en/tron-wallet/usdt-as-network-fee  
   - Using USDD as TRON Network Fee: https://help.tokenpocket.pro/en/wallet-faq-en/tron-wallet/usdd-gas  
   - How to Save on TRON USDT Fees: https://help.tokenpocket.pro/en/wallet-faq-en/tron-wallet/save-gas  
   - EIP-7702 Safety Guide: https://help.tokenpocket.pro/en/security-knowledge/security-measure/eip-7702-guide  

---

## 2. Verified Facts for All 3 Mandatory Challenge Topics

### Topic A: Solana Network Fee Payments (Paying Gas with Supported Tokens & Gas-Free Flow)
- **What Problem It Solves:** Normally, sending SPL tokens (e.g., USDC or USDT) on Solana requires holding native `SOL` for transaction/priority fees and rent. Users holding only stablecoins get stuck.
- **How TokenPocket Handles It:**
  - Applies to SPL token transfers on Solana (excludes native `$SOL` transfers).
  - **Step-by-step on the Solana transfer screen:**
    1. Open TokenPocket -> enter your **Solana wallet** -> select an eligible SPL token (e.g., `USDC` or `USDT`) -> tap **`Send`**.
    2. Enter the recipient address and transfer amount.
    3. Under **`Network Fee`** (tap **`Payment Method`** / **`Pay With`**), switch from the default `SOL` to a supported token such as **`USDT`** or **`USDC`**.
    4. **Review the amount due** on the confirmation screen before tapping **`Confirm`** — if eligible within your daily free allowance, the fee displays as **`Gas-Free`** / **`0`**; otherwise the live token fee quote is shown prior to signing.
- **Verified Quotas & Caveats:**
  - The April 2026 Zero-Gas Stablecoin Transfers blog lists Solana (`USDT, USDC`) under **2 free transfers per day** (while the earlier Help Center Solana doc mentions **3 gas-free transfers per day** from Android v2.9.0 / iOS v2.11.0+).
  - Because promotional quotas and supported fee tokens update dynamically, **always check the live Solana transfer screen in the latest TokenPocket app** for supported fee tokens, daily free availability, and exact fee amount before confirming.

---

### Topic B: Alternative Network Fee Payments on EVM Networks & TRON
- **Supported Networks Covered (All 6 Required Chains Verified):**
  - **Ethereum (`ETH`), BNB Chain (`BSC`), Base, Polygon, Arbitrum (`ARB`), and TRON** (explicitly listed in the April 1, 2026 *Stablecoin Gas Payment Guide* and `gas-free-service.md`).
- **EVM Chains (`Ethereum`, `BNB Chain`, `Base`, `Polygon`, `Arbitrum`) — Powered by EIP-7702:**
  - Standard EVM EOAs require native `ETH`, `BNB`, or `POL` for gas.
  - TokenPocket integrates **EIP-7702 Smart Account** upgrades natively inside the wallet — **same wallet address**, no asset migration needed, and reversible anytime (`Wallet Details > Advanced Mode > Manage Smart Wallet > Reset to EOA`).
  - **Transfers:** Tap `Send` -> select token -> under `Network Fee`, tap `Payment Method` / `Pay With` -> choose a supported stablecoin (such as `USDT` or `USDC`).
  - **Swap & Cross-Chain (`Trade`):** Tap `Trade` -> enter swap/bridge details -> tap `Confirm Swap` -> approve the one-click EIP-7702 Smart Wallet upgrade (first time only) -> tap `Network Fee` -> `Payment Method` -> pay fees with stablecoins.
  - **Security Rule:** Only perform EIP-7702 upgrades natively inside TokenPocket (never via third-party websites or airdrop links). TokenPocket also detects known malicious EIP-7702 delegations.
- **TRON — Paying Network Fees with `USDT` or `USDD` + Energy Rental / Gas Station:**
  - Standard TRON smart contract calls (like TRC20-`USDT` transfers) consume **Bandwidth** (~345 for TRC20-USDT vs 600 free daily bandwidth) and **Energy**. Without sufficient Energy, TRON burns `TRX` (~13.74 TRX to ~27.6 TRX depending on whether the recipient address already holds USDT).
  - **Example (Paying TRON Fees with `USDT` or `USDD`, zero `TRX` needed):**
    1. Open your **TRON wallet** in TokenPocket -> select `USDT` or `USDD` -> tap **`Transfer`** (or **`Send`**).
    2. Enter the recipient address and amount.
    3. Under `Network Fee`, tap **`Pay With`** (or **`Payment Method`**) and switch from `TRX` to **`USDT`** or **`USDD`** (supported on iOS/Android v2.8.0+).
    4. TokenPocket automatically pairs **Energy Rental / Gas Station** leasing in the backend so you don't burn raw TRX (saving **up to 75%** on resource costs vs raw TRX burn, with an optional one-click prompt to purchase `20 TRX` for future use if desired).
    5. Verify the exact stablecoin fee quote on the confirmation screen and tap **`Confirm Payment`**.
  - *Best-practice note from TokenPocket docs:* If you already hold `TRX`, paying with `TRX` + enabling `Energy Rental` is usually cheapest overall; paying fees with `USDT` or `USDD` is designed for when you hold zero `TRX`.

---

### Topic C: Free Transfers & TRON Daily Subsidy
- **Distinction Between Two Services (Explicitly Highlighted in Official FAQ):**
  - **Gas-Free / Zero-Gas Transfer:** Waives the network fee completely (`Gas-Free`, `Free`, or `0`) for eligible same-network transfers within daily quotas.
  - **Stablecoin Gas Payment:** Lets you pay network fees in `USDT` / `USDC` / `USDD` when free quotas are exhausted or for swaps/cross-chain operations (a fee may still apply).
- **Eligible Free Transfers Across EVM Chains + Solana (April 1, 2026 Official Matrix):**
  - **Ethereum:** `EURC`
  - **BNB Chain (BSC):** `USDT`, `USDC`, `USD1`, `U` *(Note: Help Center BSC doc notes `USD1` has unlimited gas-free transfers and `USDT` 2/day, min $0.10–$1 depending on rule tier; April 2026 unified guide specifies 2 free transfers/day and ≥ $1 minimum on EVM zero-gas promos)*
  - **Polygon:** `USDT`, `USDC`, `DAI` *(Help Center Polygon doc: Android v2.17.3 / iOS v2.20.2+, 2 free transfers/day, min ≥ 1 USDC/USDT/DAI, one-click EIP-7702 upgrade)*
  - **Base:** `EURC`, `USDC`
  - **Solana:** `USDT`, `USDC` *(SPL token transfers, excludes native `$SOL`)*
  - **Strict Eligibility Checklist Before Sending:**
    1. Same-network transfer only (cross-chain bridging is NOT covered by zero-gas transfer quotas).
    2. Sending and receiving networks match and recipient supports that token/chain.
    3. Remaining daily quota available (typically **2 free transfers/day** in the unified April 2026 guide; check app for exact live quota & minimum amount).
    4. Fee line explicitly reads **`Gas-Free`**, **`Free`**, or **`0`** before you sign.
- **How to Claim & Use the TRON Daily Transfer Subsidy (October 21, 2026 Official Guide):**
  1. Open your **TRON wallet** in the latest TokenPocket app -> select an asset (e.g., `USDT`) -> tap **`Transfer`**.
  2. Tap **`Subsidy`** (or **`Daily Subsidy`**) on the transfer page -> tap **`Claim`**.
  3. Return to the transfer page, enter recipient address & amount, and check **Estimated Network Fee** and **Subsidy Deduction**.
  4. When eligible and within the daily pool, the subsidy offsets **up to 100%** of the TRON network fee (covering Bandwidth + Energy).
  - **Important Claim Conditions:**
    - Available globally with **no regional restriction**, distributed **daily on a first-come, first-served basis** (official Help Center pages reference limited daily pools between `1,500` and `3,240` subsidized transfers across updates; once exhausted, no further subsidy can be claimed that day).
    - Claimed subsidies/coupons have a **short active usage window** (Help Center notes ~10 minutes after activation/claim before expiry/reclaim).
    - Newly created, **unactivated TRON accounts** must complete on-chain activation first (TokenPocket supports gas-payment activation prompts where applicable).
    - **Network Fee Redemption Codes / Coupons:** Users can also enter official campaign voucher codes under `Subsidy / Coupon` (up to 3 uses/day, valid 7 days pre-activation / 10 min once redeemed).

---

## 3. Compliance Checklist for Superteam Submission
- [x] Covers **Solana network fee payments** (selecting supported token on Solana transfer screen & reviewing fee due before confirming).
- [x] Covers **Alternative network fee payments** across **Ethereum, BNB Chain, Base, Polygon, Arbitrum, and TRON**, with concrete TRON `USDT`/`USDD` demonstration.
- [x] Covers **Free transfers** on **Ethereum, BNB Chain, Polygon, and Base** (exact verified token matrix + caveats) AND **TRON Daily Subsidy** claim flow from the TRON transfer screen.
- [x] Includes `@TokenPocket_TP` + `#TokenPocket #StablecoinWallet` + official tutorial links (`tokenpocket.pro/en/blog/...`).
- [x] Zero fabricated limits, zero seed/private key exposure, original holiday-angle framing.
