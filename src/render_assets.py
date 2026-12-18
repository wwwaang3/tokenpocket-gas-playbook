#!/usr/bin/env python3
"""Render crisp 1280x720 intro/outro cards for the TokenPocket explainer video
and synthesize a warm stereo fintech ambient audio bed."""

from pathlib import Path
import math
import struct
import subprocess
import wave

ROOT = Path("/Users/wang/antigravity/考证/bounty-hunter/superteam-tokenpocket-creator")
HTML_DIR = ROOT / "src" / "html"
FONTS_DIR = Path("/Users/wang/antigravity/考证/bounty-hunter/fonts")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FFMPEG = "/opt/homebrew/bin/ffmpeg"

BASE_HEAD = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><style>
@font-face {{
  font-family: 'SpaceGrotesk';
  src: url('file://{FONTS_DIR}/SpaceGrotesk-Medium.ttf') format('truetype');
  font-weight: 500;
}}
@font-face {{
  font-family: 'SpaceGrotesk';
  src: url('file://{FONTS_DIR}/SpaceGrotesk-Bold.ttf') format('truetype');
  font-weight: 700;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1280px; height: 720px; overflow: hidden;
  background: #070B14; color: #F8FAFC;
  font-family: 'SpaceGrotesk', -apple-system, BlinkMacSystemFont, sans-serif;
}}
.stage {{
  position: relative; width: 1280px; height: 720px;
  padding: 48px 64px 84px 64px;
  display: flex; flex-direction: column; justify-content: space-between;
  background:
    radial-gradient(circle at 20% 25%, rgba(41, 128, 255, 0.25), transparent 46%),
    radial-gradient(circle at 80% 75%, rgba(245, 158, 11, 0.16), transparent 45%),
    linear-gradient(180deg, #080D1A 0%, #050810 100%);
}}
.grid {{
  position: absolute; inset: 0;
  background-image:
    linear-gradient(rgba(148, 163, 184, 0.05) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148, 163, 184, 0.05) 1px, transparent 1px);
  background-size: 40px 40px;
}}
.inner {{ position: relative; z-index: 2; height: 100%; display: flex; flex-direction: column; justify-content: space-between; }}
.pill {{
  display: inline-flex; align-items: center; gap: 10px;
  padding: 8px 16px; border-radius: 999px;
  background: rgba(41, 128, 255, 0.16);
  border: 1px solid rgba(56, 189, 248, 0.42);
  color: #7DD3FC; font-size: 14px; font-weight: 700; letter-spacing: 0.08em;
  width: fit-content;
}}
.hero-title {{
  font-size: 56px; line-height: 1.08; font-weight: 700; letter-spacing: -0.025em;
  margin-top: 24px;
}}
.blue {{ color: #38BDF8; }}
.gold {{ color: #FBBF24; }}
.green {{ color: #34D399; }}
.sub {{
  margin-top: 18px; font-size: 22px; line-height: 1.4; color: #CBD5E1; max-width: 940px;
}}
.cards-3 {{
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px;
}}
.cbox {{
  background: rgba(14, 21, 37, 0.92);
  border: 1px solid rgba(56, 189, 248, 0.3);
  border-radius: 16px; padding: 20px 22px;
}}
.ck {{ font-size: 12px; color: #7DD3FC; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; }}
.cv {{ font-size: 21px; font-weight: 700; color: #FFFFFF; margin-top: 6px; }}
.cd {{ font-size: 14px; color: #94A3B8; margin-top: 6px; line-height: 1.35; }}
.bot {{
  display: flex; justify-content: space-between; align-items: center;
  border-top: 1px solid rgba(148, 163, 184, 0.18); padding-top: 14px;
  font-size: 15px; color: #94A3B8;
}}
</style></head>"""

TP_SVG = """<svg width="22" height="22" viewBox="0 0 24 24" fill="none"><rect x="2" y="2" width="20" height="20" rx="6" fill="#2980FF"/><path d="M7 8.5H17V10.8H13.2V17H10.8V10.8H7V8.5Z" fill="white"/><circle cx="16.8" cy="15.4" r="1.7" fill="#FBBF24"/></svg>"""

INTRO_HTML = BASE_HEAD + f"""<body><div class="stage"><div class="grid"></div><div class="inner">
  <div>
    <div class="pill">{TP_SVG} TOKENPOCKET HOLIDAY PLAYBOOK</div>
    <div class="hero-title">Holding <span class="green">USDT / USDC</span> With<br><span class="gold">$0 Native Gas?</span> Do This Instead.</div>
    <div class="sub">Pay fees directly in stablecoins—or send completely Gas-Free—across Solana, 5 EVM chains, and TRON inside @TokenPocket_TP.</div>
  </div>
  <div class="cards-3">
    <div class="cbox">
      <div class="ck">01 · Solana</div>
      <div class="cv">USDC / USDT for Gas</div>
      <div class="cd">Switch Network Fee away from SOL and verify live fee due before Confirm.</div>
    </div>
    <div class="cbox" style="border-color:rgba(251,191,36,0.38);">
      <div class="ck" style="color:#FCD34D;">02 · EVM &amp; TRON</div>
      <div class="cv">EIP-7702 + USDT/USDD</div>
      <div class="cd">Covers ETH, BNB Chain, Base, Polygon, Arbitrum &amp; TRON Energy Rental.</div>
    </div>
    <div class="cbox" style="border-color:rgba(52,211,153,0.4);">
      <div class="ck" style="color:#6EE7B7;">03 · Free &amp; Subsidies</div>
      <div class="cv">Zero-Gas + TRON Claim</div>
      <div class="cd">Daily eligible free transfers + TRON Transfer Subsidy up to 100% off.</div>
    </div>
  </div>
</div></div></body></html>"""

OUTRO_HTML = BASE_HEAD + f"""<body><div class="stage"><div class="grid"></div><div class="inner">
  <div>
    <div class="pill">{TP_SVG} CHECK LIVE RULES &amp; STAY SAFE</div>
    <div class="hero-title">Move Stablecoins.<br><span class="blue">Skip the Gas Dust Tax.</span></div>
    <div class="sub">Verify live supported tokens, daily free quotas, and estimated fee deductions inside TokenPocket before every transfer.</div>
  </div>
  <div class="cards-3">
    <div class="cbox">
      <div class="ck">Official Website</div>
      <div class="cv" style="color:#38BDF8;">tokenpocket.pro</div>
      <div class="cd">Download or update only from official TokenPocket channels.</div>
    </div>
    <div class="cbox" style="border-color:rgba(52,211,153,0.4);">
      <div class="ck" style="color:#6EE7B7;">EIP-7702 Safety</div>
      <div class="cv">Upgrade In-App Only</div>
      <div class="cd">Never sign delegation links from DMs or external sites. Keep keys private.</div>
    </div>
    <div class="cbox" style="border-color:rgba(251,191,36,0.4);">
      <div class="ck" style="color:#FCD34D;">Follow &amp; Tag</div>
      <div class="cv">@TokenPocket_TP</div>
      <div class="cd">YT: @TokenPocketTP · TikTok: @tokenpocket_en · #TokenPocket #StablecoinWallet</div>
    </div>
  </div>
</div></div></body></html>"""


def render_card(name: str, html: str) -> Path:
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    html_path = HTML_DIR / f"{name}.html"
    png_raw = HTML_DIR / f"{name}_2x.png"
    png_out = HTML_DIR / f"{name}.png"
    html_path.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1280,720",
            "--virtual-time-budget=1200",
            f"--screenshot={png_raw}",
            f"file://{html_path}",
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    subprocess.run(
        [
            FFMPEG,
            "-y",
            "-i",
            str(png_raw),
            "-vf",
            "scale=1280:720:flags=lanczos",
            str(png_out),
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return png_out


def synthesize_audio(wav_path: Path, duration: float = 55.0, sr: int = 44100) -> None:
    """Synthesize a clean, warm ambient fintech synth chord bed + transition chimes."""
    # Chord progression in Hz (Cmaj9 -> Am9 -> Fmaj9 -> G6), 4 seconds per chord
    chords = [
        [261.63, 329.63, 392.00, 493.88, 587.33],  # Cmaj9
        [220.00, 261.63, 329.63, 392.00, 493.88],  # Am9
        [174.61, 220.00, 261.63, 329.63, 392.00],  # Fmaj9
        [196.00, 246.94, 293.66, 329.63, 392.00],  # G6
    ]
    # Scene transition bell times matching the video edits
    chime_times = [0.2, 5.2, 16.8, 28.8, 40.8, 50.5]
    n_samples = int(duration * sr)

    frames = bytearray()
    for i in range(n_samples):
        t = i / sr
        chord_idx = int(t // 4.0) % len(chords)
        chord_pos = (t % 4.0) / 4.0
        notes = chords[chord_idx]

        # Smooth cross-envelope inside each 4-second chord bar
        bar_env = math.sin(math.pi * min(1.0, chord_pos / 0.12) * 0.5) if chord_pos < 0.12 else 1.0
        if chord_pos > 0.88:
            bar_env *= max(0.25, 1.0 - (chord_pos - 0.88) / 0.12 * 0.75)

        # Warm stereo pad (detuned sine + gentle 2nd harmonic)
        pad_l = 0.0
        pad_r = 0.0
        for idx, freq in enumerate(notes):
            # Sub-octave warmth on root
            if idx == 0:
                pad_l += 0.22 * math.sin(2.0 * math.pi * (freq * 0.5) * t)
                pad_r += 0.22 * math.sin(2.0 * math.pi * (freq * 0.5) * t + 0.08)
            detune = 1.0 + (0.0018 if idx % 2 == 0 else -0.0018)
            s_l = math.sin(2.0 * math.pi * freq * t) + 0.14 * math.sin(2.0 * math.pi * freq * 2.0 * t)
            s_r = math.sin(2.0 * math.pi * freq * detune * t + 0.3) + 0.14 * math.sin(2.0 * math.pi * freq * detune * 2.0 * t)
            pad_l += 0.13 * s_l
            pad_r += 0.13 * s_r

        # Gentle rhythmic pulse every 0.5s (120 BPM subtle bass/kick thump)
        beat_pos = t % 0.5
        pulse_env = math.exp(-beat_pos * 14.0)
        root_hz = notes[0] * 0.5
        pulse = 0.14 * pulse_env * math.sin(2.0 * math.pi * root_hz * t)

        # Soft glassy chime on chapter transitions
        chime_l = 0.0
        chime_r = 0.0
        for ct in chime_times:
            dt = t - ct
            if 0.0 <= dt < 1.8:
                c_env = math.exp(-dt * 3.8) * min(1.0, dt / 0.015)
                chime_l += 0.16 * c_env * math.sin(2.0 * math.pi * 783.99 * dt)
                chime_r += 0.16 * c_env * math.sin(2.0 * math.pi * 1046.50 * dt)

        # Master fade in/out
        master = 1.0
        if t < 1.2:
            master = t / 1.2
        elif t > duration - 2.0:
            master = max(0.0, (duration - t) / 2.0)

        l = max(-0.92, min(0.92, master * (bar_env * pad_l + pulse + chime_l)))
        r = max(-0.92, min(0.92, master * (bar_env * pad_r + pulse + chime_r)))
        frames.extend(struct.pack("<hh", int(l * 24000), int(r * 24000)))

    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(bytes(frames))


if __name__ == "__main__":
    p_in = render_card("00-intro-hook", INTRO_HTML)
    p_out = render_card("05-outro-cta", OUTRO_HTML)
    wav = ROOT / "src" / "audio_bed.wav"
    synthesize_audio(wav, duration=55.0)
    print("Generated:", p_in, p_out, wav, f"({wav.stat().st_size/1024:.1f} KB)")
