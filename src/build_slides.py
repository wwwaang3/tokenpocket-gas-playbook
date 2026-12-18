#!/usr/bin/env python3
"""Render 4 custom 1280x720 TokenPocket infographics via headless Chrome + ffmpeg."""

from pathlib import Path
import subprocess
import sys

ROOT = Path("/Users/wang/antigravity/考证/bounty-hunter/superteam-tokenpocket-creator")
SLIDES_DIR = ROOT / "slides"
SRC_DIR = ROOT / "src"
HTML_DIR = SRC_DIR / "html"
FONTS_DIR = Path("/Users/wang/antigravity/考证/bounty-hunter/fonts")

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

BASE_CSS = f"""
@font-face {{
  font-family: 'SpaceGrotesk';
  src: url('file://{FONTS_DIR}/SpaceGrotesk-Medium.ttf') format('truetype');
  font-weight: 500;
  font-style: normal;
}}
@font-face {{
  font-family: 'SpaceGrotesk';
  src: url('file://{FONTS_DIR}/SpaceGrotesk-Bold.ttf') format('truetype');
  font-weight: 700;
  font-style: normal;
}}
* {{
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}}
html, body {{
  width: 1280px;
  height: 720px;
  overflow: hidden;
  background: #070B14;
  color: #F8FAFC;
  font-family: 'SpaceGrotesk', -apple-system, BlinkMacSystemFont, sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{
  position: relative;
  width: 1280px;
  height: 720px;
  padding: 28px 40px 22px 40px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background:
    radial-gradient(circle at 12% 14%, rgba(41, 128, 255, 0.19), transparent 44%),
    radial-gradient(circle at 88% 86%, rgba(245, 158, 11, 0.13), transparent 42%),
    linear-gradient(180deg, #080D1A 0%, #060912 100%);
}}
.grid-overlay {{
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(148, 163, 184, 0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148, 163, 184, 0.045) 1px, transparent 1px);
  background-size: 40px 40px;
  pointer-events: none;
}}
.content-wrap {{
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  height: 100%;
  justify-content: space-between;
}}
.topbar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}}
.brand-pill {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 6px 14px;
  border-radius: 999px;
  background: rgba(41, 128, 255, 0.14);
  border: 1px solid rgba(56, 189, 248, 0.35);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #7DD3FC;
  text-transform: uppercase;
}}
.slide-tag {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 14px;
  border-radius: 999px;
  background: rgba(245, 158, 11, 0.13);
  border: 1px solid rgba(251, 191, 36, 0.36);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: #FCD34D;
}}
.headline-block {{
  margin-bottom: 14px;
}}
.headline {{
  font-size: 36px;
  line-height: 1.12;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #FFFFFF;
}}
.headline .accent-blue {{
  color: #38BDF8;
}}
.headline .accent-gold {{
  color: #FBBF24;
}}
.headline .accent-green {{
  color: #34D399;
}}
.subtitle {{
  margin-top: 6px;
  font-size: 16px;
  line-height: 1.35;
  color: #CBD5E1;
  font-weight: 500;
}}
.footer {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 10px;
  border-top: 1px solid rgba(148, 163, 184, 0.16);
  font-size: 13px;
  color: #94A3B8;
}}
.footer .tags {{
  color: #7DD3FC;
  font-weight: 700;
}}
.mono {{
  font-family: "SF Mono", Menlo, Monaco, Consolas, monospace;
}}
"""

TP_SVG = """
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="20" height="20" rx="6" fill="#2980FF"/>
  <path d="M7 8.5H17V10.8H13.2V17H10.8V10.8H7V8.5Z" fill="white"/>
  <circle cx="16.8" cy="15.4" r="1.7" fill="#FBBF24"/>
</svg>
"""


def slide_01_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><style>
{BASE_CSS}
.main-grid {{
  display: grid;
  grid-template-columns: 0.92fr 1.28fr;
  gap: 22px;
  flex: 1;
  min-height: 0;
  margin-bottom: 12px;
}}
.card {{
  border-radius: 18px;
  padding: 20px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.card-before {{
  background: linear-gradient(180deg, rgba(239, 68, 68, 0.09) 0%, rgba(15, 23, 42, 0.95) 100%);
  border: 1px solid rgba(239, 68, 68, 0.35);
}}
.card-after {{
  background: linear-gradient(180deg, rgba(41, 128, 255, 0.12) 0%, rgba(13, 21, 38, 0.96) 100%);
  border: 1px solid rgba(56, 189, 248, 0.42);
}}
.card-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}}
.pill-red {{
  padding: 4px 12px;
  border-radius: 999px;
  background: rgba(239, 68, 68, 0.18);
  border: 1px solid rgba(239, 68, 68, 0.45);
  color: #FCA5A5;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}}
.pill-green {{
  padding: 4px 12px;
  border-radius: 999px;
  background: rgba(16, 185, 129, 0.18);
  border: 1px solid rgba(52, 211, 153, 0.45);
  color: #6EE7B7;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}}
.card-title {{
  font-size: 20px;
  font-weight: 700;
  color: #FFFFFF;
}}
.wallet-box {{
  background: rgba(7, 11, 20, 0.72);
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 12px;
  padding: 13px 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.bal-label {{
  font-size: 12px;
  color: #94A3B8;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}}
.bal-val {{
  font-size: 21px;
  font-weight: 700;
  margin-top: 2px;
}}
.flow-list {{
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 12px 0;
}}
.flow-node {{
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 13px;
  border-radius: 11px;
  background: rgba(15, 23, 42, 0.85);
  border: 1px solid rgba(148, 163, 184, 0.18);
  font-size: 14px;
  color: #E2E8F0;
}}
.flow-node.blocked {{
  background: rgba(127, 29, 29, 0.35);
  border-color: rgba(239, 68, 68, 0.55);
  color: #FECACA;
}}
.flow-node.active {{
  background: rgba(30, 64, 175, 0.25);
  border-color: rgba(56, 189, 248, 0.45);
}}
.flow-node.ok {{
  background: rgba(6, 78, 59, 0.32);
  border-color: rgba(52, 211, 153, 0.48);
}}
.num {{
  width: 24px;
  height: 24px;
  border-radius: 7px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 700;
  flex-shrink: 0;
}}
.num-red {{ background: rgba(239, 68, 68, 0.25); color: #FCA5A5; }}
.num-blue {{ background: rgba(41, 128, 255, 0.32); color: #7DD3FC; }}
.num-green {{ background: rgba(16, 185, 129, 0.3); color: #6EE7B7; }}
.step-text strong {{ color: #FFFFFF; }}
.ui-chip {{
  display: inline-block;
  padding: 2px 7px;
  border-radius: 6px;
  background: rgba(56, 189, 248, 0.16);
  border: 1px solid rgba(56, 189, 248, 0.35);
  color: #BAE6FD;
  font-size: 12px;
  font-weight: 700;
}}
.ui-chip-gold {{
  background: rgba(245, 158, 11, 0.18);
  border-color: rgba(251, 191, 36, 0.4);
  color: #FDE68A;
}}
.bottom-note {{
  border-radius: 10px;
  padding: 10px 14px;
  font-size: 13px;
  line-height: 1.35;
}}
.note-red {{
  background: rgba(239, 68, 68, 0.11);
  border: 1px solid rgba(239, 68, 68, 0.28);
  color: #FECACA;
}}
.note-blue {{
  background: rgba(56, 189, 248, 0.11);
  border: 1px solid rgba(56, 189, 248, 0.28);
  color: #BAE6FD;
}}
.confirm-bar {{
  margin-left: auto;
  padding: 4px 10px;
  border-radius: 8px;
  background: rgba(16, 185, 129, 0.2);
  border: 1px solid rgba(52, 211, 153, 0.5);
  color: #6EE7B7;
  font-size: 12px;
  font-weight: 700;
  white-space: nowrap;
}}
</style></head>
<body>
<div class="canvas">
  <div class="grid-overlay"></div>
  <div class="content-wrap">
    <div>
      <div class="topbar">
        <div class="brand-pill">{TP_SVG} TokenPocket Playbook · Topic 1 / 3</div>
        <div class="slide-tag">SOLANA TOKEN GAS PAYMENTS</div>
      </div>
      <div class="headline-block">
        <div class="headline">No Native SOL? <span class="accent-blue">Pay Solana Fees in USDC / USDT</span></div>
        <div class="subtitle">Stop buying CEX gas dust—switch Network Fee payment tokens right inside the Solana transfer screen.</div>
      </div>
    </div>

    <div class="main-grid">
      <div class="card card-before">
        <div>
          <div class="card-head">
            <div class="card-title">Before: Stranded Stablecoins</div>
            <div class="pill-red">Blocked UX</div>
          </div>
          <div class="wallet-box">
            <div>
              <div class="bal-label">Solana SPL Balance</div>
              <div class="bal-val" style="color:#34D399;">500.00 USDC</div>
            </div>
            <div style="text-align:right;">
              <div class="bal-label">Native Gas Token</div>
              <div class="bal-val" style="color:#F87171;">0.000 SOL</div>
            </div>
          </div>
          <div class="flow-list">
            <div class="flow-node">
              <div class="num num-red">1</div>
              <div class="step-text">Select <strong>USDC</strong> & enter recipient + amount</div>
            </div>
            <div class="flow-node">
              <div class="num num-red">2</div>
              <div class="step-text">Wallet requires native <strong>SOL</strong> for base + priority fee</div>
            </div>
            <div class="flow-node blocked">
              <div class="num num-red">!</div>
              <div class="step-text"><strong>Transfer Blocked:</strong> Insufficient SOL for Gas &amp; Rent</div>
            </div>
          </div>
        </div>
        <div class="bottom-note note-red">
          <strong>Old Workaround:</strong> Log into an exchange, buy SOL, withdraw over minimum, wait—just to send $50 USDC.
        </div>
      </div>

      <div class="card card-after">
        <div>
          <div class="card-head">
            <div class="card-title">After: TokenPocket Solana Flow</div>
            <div class="pill-green">No SOL Needed</div>
          </div>
          <div class="wallet-box">
            <div>
              <div class="bal-label">Supported SPL Transfers</div>
              <div class="bal-val" style="color:#38BDF8;">USDC · USDT · SPL</div>
            </div>
            <div style="text-align:right;">
              <div class="bal-label">Fee Selector</div>
              <div class="bal-val" style="color:#FBBF24;">Pay With Token</div>
            </div>
          </div>
          <div class="flow-list">
            <div class="flow-node active">
              <div class="num num-blue">1</div>
              <div class="step-text">Open Solana Wallet → pick <strong>USDC / USDT</strong> → tap <span class="ui-chip">Send</span></div>
            </div>
            <div class="flow-node active">
              <div class="num num-blue">2</div>
              <div class="step-text">Enter recipient &amp; amount → tap <span class="ui-chip">Network Fee</span> → <span class="ui-chip ui-chip-gold">Pay With</span></div>
            </div>
            <div class="flow-node active">
              <div class="num num-blue">3</div>
              <div class="step-text">Switch default <strong>SOL</strong> to supported <strong>USDT</strong> or <strong>USDC</strong></div>
            </div>
            <div class="flow-node ok">
              <div class="num num-green">✓</div>
              <div class="step-text">Review <strong>live amount due</strong> (or Gas-Free) → tap <span class="ui-chip">Confirm</span></div>
              <div class="confirm-bar">Fee: Gas-Free / Quote</div>
            </div>
          </div>
        </div>
        <div class="bottom-note note-blue">
          <strong>Verify In-App:</strong> Applies to non-SOL SPL token transfers. Check live supported fee tokens, daily free quota &amp; exact fee due before signing.
        </div>
      </div>
    </div>

    <div class="footer">
      <div>Source: TokenPocket Gas-Free &amp; Stablecoin Gas Guides (tokenpocket.pro)</div>
      <div class="tags">@TokenPocket_TP &nbsp;·&nbsp; #TokenPocket #StablecoinWallet</div>
    </div>
  </div>
</div>
</body>
</html>"""


def slide_02_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><style>
{BASE_CSS}
.main-grid {{
  display: grid;
  grid-template-columns: 1.04fr 0.96fr;
  gap: 22px;
  flex: 1;
  min-height: 0;
  margin-bottom: 12px;
}}
.panel {{
  border-radius: 18px;
  padding: 20px 22px;
  background: linear-gradient(180deg, rgba(16, 25, 45, 0.95) 0%, rgba(10, 16, 30, 0.98) 100%);
  border: 1px solid rgba(56, 189, 248, 0.28);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.panel-tron {{
  border-color: rgba(251, 191, 36, 0.36);
  background: linear-gradient(180deg, rgba(30, 26, 18, 0.35) 0%, rgba(11, 16, 30, 0.98) 100%);
}}
.panel-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}}
.panel-title {{
  font-size: 20px;
  font-weight: 700;
  color: #FFFFFF;
}}
.badge-blue {{
  padding: 4px 11px;
  border-radius: 999px;
  background: rgba(41, 128, 255, 0.18);
  border: 1px solid rgba(56, 189, 248, 0.42);
  color: #7DD3FC;
  font-size: 12px;
  font-weight: 700;
}}
.badge-gold {{
  padding: 4px 11px;
  border-radius: 999px;
  background: rgba(245, 158, 11, 0.18);
  border: 1px solid rgba(251, 191, 36, 0.42);
  color: #FCD34D;
  font-size: 12px;
  font-weight: 700;
}}
.chain-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 12px;
}}
.chain-pill {{
  padding: 6px 11px;
  border-radius: 8px;
  background: rgba(30, 41, 59, 0.9);
  border: 1px solid rgba(56, 189, 248, 0.32);
  font-size: 13px;
  font-weight: 700;
  color: #E0F2FE;
}}
.arch-strip {{
  display: grid;
  grid-template-columns: 1fr auto 1fr auto 1fr;
  align-items: center;
  gap: 6px;
  background: rgba(7, 11, 20, 0.72);
  border: 1px solid rgba(56, 189, 248, 0.25);
  border-radius: 12px;
  padding: 11px 12px;
  margin-bottom: 12px;
  text-align: center;
}}
.arch-box {{
  background: rgba(30, 58, 138, 0.26);
  border: 1px solid rgba(56, 189, 248, 0.35);
  border-radius: 9px;
  padding: 8px 6px;
}}
.arch-k {{ font-size: 11px; color: #94A3B8; text-transform: uppercase; }}
.arch-v {{ font-size: 13px; font-weight: 700; color: #FFFFFF; margin-top: 2px; }}
.arrow {{ color: #38BDF8; font-weight: 700; font-size: 16px; }}
.step-cards {{
  display: flex;
  flex-direction: column;
  gap: 9px;
}}
.step-card {{
  padding: 10px 13px;
  border-radius: 10px;
  background: rgba(15, 23, 42, 0.85);
  border: 1px solid rgba(148, 163, 184, 0.18);
  font-size: 13.5px;
  line-height: 1.35;
  color: #E2E8F0;
}}
.step-card strong {{ color: #FFFFFF; }}
.step-card .hl {{ color: #38BDF8; font-weight: 700; }}
.step-card .hl-gold {{ color: #FCD34D; font-weight: 700; }}
.sec-note {{
  border-radius: 10px;
  padding: 10px 13px;
  background: rgba(16, 185, 129, 0.11);
  border: 1px solid rgba(52, 211, 153, 0.3);
  font-size: 12.5px;
  line-height: 1.35;
  color: #A7F3D0;
}}
.tron-warn {{
  background: rgba(245, 158, 11, 0.1);
  border: 1px solid rgba(251, 191, 36, 0.32);
  border-radius: 11px;
  padding: 10px 13px;
  font-size: 13px;
  line-height: 1.35;
  color: #FDE68A;
  margin-bottom: 10px;
}}
.tron-savings {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(7, 11, 20, 0.72);
  border: 1px solid rgba(251, 191, 36, 0.32);
  border-radius: 11px;
  padding: 10px 14px;
  margin-top: 10px;
}}
</style></head>
<body>
<div class="canvas">
  <div class="grid-overlay"></div>
  <div class="content-wrap">
    <div>
      <div class="topbar">
        <div class="brand-pill">{TP_SVG} TokenPocket Playbook · Topic 2 / 3</div>
        <div class="slide-tag">EVM &amp; TRON ALT-GAS PAYMENTS</div>
      </div>
      <div class="headline-block">
        <div class="headline">Pay Gas in Stablecoins Across <span class="accent-blue">5 EVM Chains</span> &amp; <span class="accent-gold">TRON</span></div>
        <div class="subtitle">Native ETH, BNB, POL, or TRX at $0? Use EIP-7702 smart accounts on EVM and USDT/USDD + Energy Rental on TRON.</div>
      </div>
    </div>

    <div class="main-grid">
      <div class="panel">
        <div>
          <div class="panel-head">
            <div class="panel-title">EVM Networks (EIP-7702)</div>
            <div class="badge-blue">Same Address · 1-Click</div>
          </div>
          <div class="chain-row">
            <div class="chain-pill">Ethereum</div>
            <div class="chain-pill">BNB Chain</div>
            <div class="chain-pill">Base</div>
            <div class="chain-pill">Polygon</div>
            <div class="chain-pill">Arbitrum</div>
          </div>
          <div class="arch-strip">
            <div class="arch-box">
              <div class="arch-k">Wallet</div>
              <div class="arch-v">Same EOA</div>
            </div>
            <div class="arrow">→</div>
            <div class="arch-box">
              <div class="arch-k">Upgrade</div>
              <div class="arch-v">EIP-7702</div>
            </div>
            <div class="arrow">→</div>
            <div class="arch-box">
              <div class="arch-k">Fee Asset</div>
              <div class="arch-v" style="color:#34D399;">USDT / USDC</div>
            </div>
          </div>
          <div class="step-cards">
            <div class="step-card">
              <strong>Transfers (<span class="hl">Send</span>):</strong> Pick token → tap <span class="hl">Network Fee → Payment Method / Pay With</span> → pay fee in USDT or USDC.
            </div>
            <div class="step-card">
              <strong>Swaps &amp; Bridges (<span class="hl">Trade</span>):</strong> Tap <span class="hl">Confirm Swap</span> → approve 1-click Smart Wallet upgrade (1st time) → select stablecoin fee.
            </div>
          </div>
          <div class="tron-savings" style="border-color:rgba(56,189,248,0.32);">
            <div>
              <div style="font-size:12px;color:#94A3B8;text-transform:uppercase;">Zero Wallet Migration</div>
              <div style="font-size:17px;font-weight:700;color:#7DD3FC;">Keep Exact Same Address &amp; History</div>
            </div>
            <div style="text-align:right;font-size:12px;color:#CBD5E1;">
              Works on Transfers, Swaps &amp; DApps<br>No extra seed phrase or new vault
            </div>
          </div>
        </div>
        <div class="sec-note">
          <strong>Safety &amp; Control:</strong> Upgrade ONLY inside TokenPocket (never via external links). Reversible anytime via <em>Manage Smart Wallet → Reset to EOA</em>.
        </div>
      </div>

      <div class="panel panel-tron">
        <div>
          <div class="panel-head">
            <div class="panel-title">TRON Demo: Pay With USDT / USDD</div>
            <div class="badge-gold">Zero TRX Needed</div>
          </div>
          <div class="tron-warn">
            <strong>Why TRC20 Fails Without TRX:</strong> USDT/USDD transfers consume Bandwidth &amp; Energy—shortfalls burn ~13.74 to ~27.6 TRX.
          </div>
          <div class="step-cards">
            <div class="step-card">
              <strong>Step 1:</strong> Open TRON wallet → select <span class="hl-gold">USDT</span> or <span class="hl-gold">USDD</span> → tap <strong>Transfer</strong>.
            </div>
            <div class="step-card">
              <strong>Step 2:</strong> Under Network Fee, tap <span class="hl-gold">Pay With</span> → switch default TRX to <strong>USDT</strong> or <strong>USDD</strong>.
            </div>
            <div class="step-card">
              <strong>Step 3:</strong> TokenPocket pairs <span class="hl-gold">Energy Rental / Gas Station</span> automatically—review quote &amp; tap <strong>Confirm Payment</strong>.
            </div>
          </div>
          <div class="tron-savings">
            <div>
              <div style="font-size:12px;color:#94A3B8;text-transform:uppercase;">Energy Rental Impact</div>
              <div style="font-size:18px;font-weight:700;color:#FCD34D;">Save Up to 75% vs Raw TRX Burn</div>
            </div>
            <div style="text-align:right;font-size:12px;color:#CBD5E1;">
              TRX + Energy Rental = lowest cost<br>USDT / USDD = zero-TRX backup
            </div>
          </div>
        </div>
        <div class="sec-note" style="background:rgba(245,158,11,0.1);border-color:rgba(251,191,36,0.3);color:#FDE68A;">
          <strong>App Requirement:</strong> Stablecoin gas on TRON supported on iOS/Android v2.8.0+. Always confirm live quote on screen.
        </div>
      </div>
    </div>

    <div class="footer">
      <div>Source: TokenPocket Stablecoin Gas Payment &amp; TRON Energy Rental Docs (tokenpocket.pro)</div>
      <div class="tags">@TokenPocket_TP &nbsp;·&nbsp; #TokenPocket #StablecoinWallet</div>
    </div>
  </div>
</div>
</body>
</html>"""


def slide_03_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><style>
{BASE_CSS}
.compare-bar {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
  margin-bottom: 16px;
}}
.cmp-card {{
  border-radius: 14px;
  padding: 14px 18px;
  background: rgba(15, 23, 42, 0.88);
  border: 1px solid rgba(148, 163, 184, 0.22);
}}
.cmp-card.gold {{
  background: linear-gradient(135deg, rgba(245, 158, 11, 0.16), rgba(15, 23, 42, 0.94));
  border-color: rgba(251, 191, 36, 0.45);
}}
.cmp-card.green {{
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.18), rgba(15, 23, 42, 0.94));
  border-color: rgba(52, 211, 153, 0.55);
}}
.cmp-label {{ font-size: 12px; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.05em; }}
.cmp-metric {{ font-size: 24px; font-weight: 700; margin-top: 3px; }}
.cmp-sub {{ font-size: 13px; color: #CBD5E1; margin-top: 3px; }}

.steps-grid {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin-bottom: 16px;
  flex: 1;
}}
.step-box {{
  border-radius: 16px;
  padding: 18px 16px;
  background: rgba(14, 21, 37, 0.95);
  border: 1px solid rgba(56, 189, 248, 0.28);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.step-num {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  border-radius: 10px;
  background: rgba(41, 128, 255, 0.22);
  border: 1px solid rgba(56, 189, 248, 0.45);
  color: #7DD3FC;
  font-weight: 700;
  font-size: 16px;
  margin-bottom: 10px;
}}
.step-title {{
  font-size: 17px;
  font-weight: 700;
  color: #FFFFFF;
  margin-bottom: 6px;
}}
.step-desc {{
  font-size: 13.5px;
  line-height: 1.4;
  color: #CBD5E1;
}}
.ui-pill {{
  margin-top: 12px;
  padding: 7px 10px;
  border-radius: 9px;
  background: rgba(7, 11, 20, 0.8);
  border: 1px solid rgba(56, 189, 248, 0.35);
  font-size: 12.5px;
  font-weight: 700;
  color: #7DD3FC;
  text-align: center;
}}
.ui-pill.gold {{
  border-color: rgba(251, 191, 36, 0.5);
  color: #FCD34D;
  background: rgba(245, 158, 11, 0.14);
}}
.ui-pill.green {{
  border-color: rgba(52, 211, 153, 0.5);
  color: #6EE7B7;
  background: rgba(16, 185, 129, 0.14);
}}

.rules-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  margin-bottom: 12px;
}}
.rule-card {{
  border-radius: 12px;
  padding: 12px 14px;
  background: rgba(15, 23, 42, 0.85);
  border: 1px solid rgba(148, 163, 184, 0.2);
  font-size: 13px;
  line-height: 1.35;
  color: #CBD5E1;
}}
.rule-card strong {{
  display: block;
  color: #FCD34D;
  margin-bottom: 3px;
  font-size: 13.5px;
}}
</style></head>
<body>
<div class="canvas">
  <div class="grid-overlay"></div>
  <div class="content-wrap">
    <div>
      <div class="topbar">
        <div class="brand-pill">{TP_SVG} TokenPocket Playbook · Topic 3A / 3</div>
        <div class="slide-tag">TRON DAILY TRANSFER SUBSIDY</div>
      </div>
      <div class="headline-block">
        <div class="headline">TRON Daily Subsidy: <span class="accent-green">Save Up to 100%</span> on TRC20 Fees</div>
        <div class="subtitle">Claim directly from the TRON transfer screen before sending USDT—no TRX staking lockups required.</div>
      </div>
    </div>

    <div class="compare-bar">
      <div class="cmp-card">
        <div class="cmp-label">Standard TRX Burn (No Energy)</div>
        <div class="cmp-metric" style="color:#F87171;">~13.74 – 27.6 TRX</div>
        <div class="cmp-sub">Full Bandwidth + Energy burned per USDT transfer</div>
      </div>
      <div class="cmp-card gold">
        <div class="cmp-label">TokenPocket Energy Rental</div>
        <div class="cmp-metric" style="color:#FCD34D;">Up to 75% Cheaper</div>
        <div class="cmp-sub">On-demand lease paid in TRX, USDT, or USDD</div>
      </div>
      <div class="cmp-card green">
        <div class="cmp-label">TRON Daily Transfer Subsidy</div>
        <div class="cmp-metric" style="color:#34D399;">Up to 100% Off</div>
        <div class="cmp-sub">Limited daily FCFS pool—offsets fee up to $0</div>
      </div>
    </div>

    <div class="steps-grid">
      <div class="step-box">
        <div>
          <div class="step-num">1</div>
          <div class="step-title">Open TRON Wallet</div>
          <div class="step-desc">Update TokenPocket, open your TRON wallet, pick <strong>USDT</strong> (or target TRC20 token), and tap <strong>Transfer</strong>.</div>
        </div>
        <div class="ui-pill">TRON → USDT → Transfer</div>
      </div>
      <div class="step-box">
        <div>
          <div class="step-num">2</div>
          <div class="step-title">Claim Daily Subsidy</div>
          <div class="step-desc">On the transfer page, tap <strong>Subsidy</strong> (or Subsidy/Coupon) and press <strong>Claim</strong> to lock your slot.</div>
        </div>
        <div class="ui-pill gold">Subsidy → Claim (FCFS)</div>
      </div>
      <div class="step-box">
        <div>
          <div class="step-num">3</div>
          <div class="step-title">Check Deduction</div>
          <div class="step-desc">Return to Transfer, enter recipient &amp; amount, and inspect <strong>Estimated Network Fee</strong> + <strong>Subsidy Deduction</strong>.</div>
        </div>
        <div class="ui-pill">Verify Fee &amp; Net Cost</div>
      </div>
      <div class="step-box">
        <div>
          <div class="step-num">4</div>
          <div class="step-title">Confirm &amp; Send</div>
          <div class="step-desc">Verify TRON network, recipient address, and zero/reduced fee, then tap <strong>Confirm</strong>. Campaign codes work here too.</div>
        </div>
        <div class="ui-pill green">Fee Offset → Confirm</div>
      </div>
    </div>

    <div class="rules-grid">
      <div class="rule-card">
        <strong>1. Daily FCFS Global Pool</strong>
        No regional restriction, but daily pool is capped first-come, first-served. If depleted, check back next reset or use Energy Rental.
      </div>
      <div class="rule-card">
        <strong>2. Short Usage Window</strong>
        Claimed subsidies &amp; redeemed fee coupons expire quickly if unused (typically ~10 minutes), so claim right before transferring.
      </div>
      <div class="rule-card">
        <strong>3. Check Live Eligibility</strong>
        Actual savings depend on recipient USDT status, account resources &amp; app rules. Unactivated addresses must activate on-chain first.
      </div>
    </div>

    <div class="footer">
      <div>Source: TokenPocket TRON Daily Transfer Subsidy Guide (Oct 2026) &amp; Energy FAQ</div>
      <div class="tags">@TokenPocket_TP &nbsp;·&nbsp; #TokenPocket #StablecoinWallet</div>
    </div>
  </div>
</div>
</body>
</html>"""


def slide_04_html() -> str:
    rows = [
        ("Ethereum", "ETH", "EURC", "USDT / USDC", "EIP-7702 Smart Account · Same-chain only · Check min &amp; quota"),
        ("BNB Chain", "BSC", "USDT, USDC, USD1, U", "USDT / USDC", "EIP-7702 / BEP-414 · Min ≥ $0.10–$1 · USD1 unlimited tier in FAQ"),
        ("Base", "BASE", "EURC, USDC", "USDT / USDC", "EIP-7702 · Same-chain free · Alt-gas on Swaps/Bridges"),
        ("Polygon", "POL", "USDT, USDC, DAI", "USDT / USDC", "EIP-7702 Smart Account · Min ≥ 1 token · Same-chain only"),
        ("Arbitrum", "ARB", "Check live app", "USDT / USDC", "EIP-7702 Smart Account · Pay Transfer &amp; Swap gas in stablecoins"),
        ("Solana", "SOL", "USDT, USDC (SPL)", "USDT / USDC", "Excludes native $SOL · Review live fee or Gas-Free before Confirm"),
        ("TRON", "TRX", "Daily Subsidy (≤100%)", "USDT / USDD", "Transfer → Subsidy → Claim (FCFS) · Energy Rental up to 75% off"),
    ]
    rows_html = ""
    for chain, ticker, free_toks, alt_toks, notes in rows:
        is_free_badge = "badge-check" if "Check" in free_toks else "badge-free"
        rows_html += f"""
        <tr>
          <td>
            <div class="chain-cell">
              <span class="ticker">{ticker}</span>
              <span class="cname">{chain}</span>
            </div>
          </td>
          <td><span class="{is_free_badge}">{free_toks}</span></td>
          <td><span class="badge-alt">{alt_toks}</span></td>
          <td class="notes-cell">{notes}</td>
        </tr>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><style>
{BASE_CSS}
.table-wrap {{
  flex: 1;
  min-height: 0;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid rgba(56, 189, 248, 0.32);
  background: rgba(12, 19, 36, 0.96);
  margin-bottom: 12px;
  display: flex;
  flex-direction: column;
}}
table {{
  width: 100%;
  height: 100%;
  border-collapse: collapse;
  table-layout: fixed;
}}
thead th {{
  background: rgba(41, 128, 255, 0.16);
  color: #7DD3FC;
  font-size: 12.5px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 11px 16px;
  text-align: left;
  border-bottom: 1px solid rgba(56, 189, 248, 0.28);
}}
tbody td {{
  padding: 9px 16px;
  border-bottom: 1px solid rgba(148, 163, 184, 0.12);
  vertical-align: middle;
  font-size: 13.5px;
}}
tbody tr:last-child td {{
  border-bottom: none;
}}
tbody tr:nth-child(even) {{
  background: rgba(15, 23, 42, 0.55);
}}
.chain-cell {{
  display: flex;
  align-items: center;
  gap: 10px;
}}
.ticker {{
  display: inline-block;
  min-width: 48px;
  text-align: center;
  padding: 3px 7px;
  border-radius: 6px;
  background: rgba(56, 189, 248, 0.16);
  border: 1px solid rgba(56, 189, 248, 0.35);
  color: #BAE6FD;
  font-size: 11.5px;
  font-weight: 700;
}}
.cname {{
  font-weight: 700;
  color: #FFFFFF;
  font-size: 15px;
}}
.badge-free {{
  display: inline-block;
  padding: 4px 10px;
  border-radius: 7px;
  background: rgba(16, 185, 129, 0.16);
  border: 1px solid rgba(52, 211, 153, 0.38);
  color: #6EE7B7;
  font-weight: 700;
  font-size: 12.5px;
}}
.badge-check {{
  display: inline-block;
  padding: 4px 10px;
  border-radius: 7px;
  background: rgba(148, 163, 184, 0.15);
  border: 1px solid rgba(148, 163, 184, 0.3);
  color: #CBD5E1;
  font-weight: 700;
  font-size: 12.5px;
}}
.badge-alt {{
  display: inline-block;
  padding: 4px 10px;
  border-radius: 7px;
  background: rgba(245, 158, 11, 0.15);
  border: 1px solid rgba(251, 191, 36, 0.38);
  color: #FCD34D;
  font-weight: 700;
  font-size: 12.5px;
}}
.notes-cell {{
  color: #CBD5E1;
  font-size: 13px;
  line-height: 1.3;
}}
.guardrail-strip {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-bottom: 10px;
}}
.g-item {{
  background: rgba(15, 23, 42, 0.85);
  border: 1px solid rgba(56, 189, 248, 0.22);
  border-radius: 10px;
  padding: 9px 13px;
  font-size: 12.5px;
  color: #E2E8F0;
}}
.g-item strong {{ color: #38BDF8; }}
</style></head>
<body>
<div class="canvas">
  <div class="grid-overlay"></div>
  <div class="content-wrap">
    <div>
      <div class="topbar">
        <div class="brand-pill">{TP_SVG} TokenPocket Playbook · Topic 3B / 3</div>
        <div class="slide-tag">ALL-CHAINS CHEAT SHEET</div>
      </div>
      <div class="headline-block">
        <div class="headline">Cross-Chain <span class="accent-green">Free Transfers</span> &amp; <span class="accent-gold">Alt-Gas</span> Matrix</div>
        <div class="subtitle">Verified TokenPocket support across Ethereum, BNB Chain, Base, Polygon, Arbitrum, Solana &amp; TRON.</div>
      </div>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th style="width:19%;">Network</th>
            <th style="width:23%;">Free Transfers / Subsidy</th>
            <th style="width:17%;">Alt Gas Payment</th>
            <th style="width:41%;">Mechanism &amp; Verification Rules</th>
          </tr>
        </thead>
        <tbody>{rows_html}</tbody>
      </table>
    </div>

    <div class="guardrail-strip">
      <div class="g-item"><strong>1. Daily Free Quotas:</strong> Unified promos grant up to 2 free same-chain transfers/day (check live quota in-app).</div>
      <div class="g-item"><strong>2. Free vs Paid Gas:</strong> "Gas-Free / Free / 0" waives fees; outside quota, stablecoin gas still charges a live quote.</div>
      <div class="g-item"><strong>3. Download &amp; Security:</strong> Update only at tokenpocket.pro; never share seed phrases or sign external EIP-7702 links.</div>
    </div>

    <div class="footer">
      <div>Sources: Zero-Gas Transfers Guide · Stablecoin Gas Guide · TRON Subsidy Guide (tokenpocket.pro)</div>
      <div class="tags">@TokenPocket_TP &nbsp;·&nbsp; #TokenPocket #StablecoinWallet</div>
    </div>
  </div>
</div>
</body>
</html>"""


SLIDES = [
    ("01-hero-no-native-gas", slide_01_html()),
    ("02-evm-tron-alt-gas", slide_02_html()),
    ("03-tron-daily-subsidy", slide_03_html()),
    ("04-cheat-sheet-all-chains", slide_04_html()),
]


def main() -> None:
    SLIDES_DIR.mkdir(parents=True, exist_ok=True)
    HTML_DIR.mkdir(parents=True, exist_ok=True)

    for name, html in SLIDES:
        html_path = HTML_DIR / f"{name}.html"
        png_path = HTML_DIR / f"{name}.png"
        jpg_path = SLIDES_DIR / f"{name}.jpg"
        html_path.write_text(html, encoding="utf-8")

        # Render at 2x DPI (2560x1440) then Lanczos downscale to 1280x720 for ultra-crisp edges
        cmd_chrome = [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1280,720",
            "--virtual-time-budget=1500",
            f"--screenshot={png_path}",
            f"file://{html_path}",
        ]
        subprocess.run(cmd_chrome, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        cmd_jpg = [
            FFMPEG,
            "-y",
            "-i",
            str(png_path),
            "-vf",
            "scale=1280:720:flags=lanczos",
            "-q:v",
            "2",
            str(jpg_path),
        ]
        subprocess.run(cmd_jpg, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        probe = subprocess.check_output(
            [
                FFPROBE,
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=width,height",
                "-of",
                "csv=p=0",
                str(jpg_path),
            ],
            text=True,
        ).strip()
        size_kb = jpg_path.stat().st_size / 1024
        print(f"Rendered {jpg_path.name}: {probe} ({size_kb:.1f} KB)")
        if probe != "1280,720":
            sys.exit(f"Unexpected dimensions for {jpg_path}: {probe}")


if __name__ == "__main__":
    main()
