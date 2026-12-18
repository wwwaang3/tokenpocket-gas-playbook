#!/usr/bin/env python3
"""Build 55s 1280x720 H.264 explainer MP4 with kinetic captions, progress bar,
xfade transitions, subtle zoompan, and stereo AAC audio."""

from pathlib import Path
import subprocess
import sys

ROOT = Path("/Users/wang/antigravity/考证/bounty-hunter/superteam-tokenpocket-creator")
HTML_DIR = ROOT / "src" / "html"
CAPTIONS_DIR = ROOT / "src" / "captions"
MEDIA_DIR = ROOT / "media"
FRAMES_DIR = ROOT / "src" / "verify_frames"
FONTS_DIR = Path("/Users/wang/antigravity/考证/bounty-hunter/fonts")

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

FPS = 30

# Timeline segments (sum = 58.0s; 5 xfade * 0.6s = 3.0s => exact 55.0s total)
SCENES = [
    (HTML_DIR / "00-intro-hook_2x.png", 5.8, True),
    (HTML_DIR / "01-hero-no-native-gas.png", 12.2, False),
    (HTML_DIR / "02-evm-tron-alt-gas.png", 12.6, True),
    (HTML_DIR / "03-tron-daily-subsidy.png", 12.0, False),
    (HTML_DIR / "04-cheat-sheet-all-chains.png", 10.6, True),
    (HTML_DIR / "05-outro-cta_2x.png", 4.8, False),
]

# Kinetic callout cues (start, end, badge, accent_hex, text)
CUES = [
    (0.3, 5.2, "INTRO", "#38BDF8", "Stranded with USDT/USDC and $0 in native gas? Watch this 55s TokenPocket playbook."),
    (5.5, 11.2, "1/3 · SOLANA", "#38BDF8", "Open Solana Wallet -> pick USDC or USDT -> tap Send -> Network Fee -> Pay With."),
    (11.2, 16.8, "1/3 · VERIFY", "#34D399", "Switch SOL to USDT or USDC -> verify live fee quote (or Gas-Free) before Confirm."),
    (17.1, 23.0, "2/3 · EVM CHAINS", "#38BDF8", "ETH, BNB Chain, Base, Polygon & Arbitrum: 1-click EIP-7702 keeps your same address."),
    (23.0, 28.8, "2/3 · TRON DEMO", "#FBBF24", "On TRON, tap Pay With -> USDT or USDD (Energy Rental saves up to 75% vs TRX burn)."),
    (29.1, 34.8, "3/3 · SUBSIDY", "#FBBF24", "TRON Daily Subsidy: TRON Wallet -> Transfer -> tap Subsidy -> Claim (daily FCFS pool)."),
    (34.8, 40.2, "3/3 · CHECK FEE", "#34D399", "Check Estimated Network Fee & Subsidy Deduction (up to 100% off) before signing."),
    (40.5, 50.2, "ALL CHAINS", "#34D399", "Free transfers: ETH (EURC) · Base (EURC/USDC) · BNB · Polygon · Solana. Verify in-app!"),
    (50.5, 54.8, "PLAYBOOK CTA", "#FBBF24", "Update at tokenpocket.pro · Follow @TokenPocket_TP · #TokenPocket #StablecoinWallet"),
]


def render_caption_bars() -> list[Path]:
    CAPTIONS_DIR.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for idx, (_s, _e, badge, color, text) in enumerate(CUES):
        html_p = CAPTIONS_DIR / f"cap_{idx:02d}.html"
        png_p = CAPTIONS_DIR / f"cap_{idx:02d}.png"
        html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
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
  width: 1280px; height: 56px; overflow: hidden;
  background: #060A14;
  font-family: 'SpaceGrotesk', -apple-system, BlinkMacSystemFont, sans-serif;
}}
.bar {{
  width: 1280px; height: 56px;
  padding: 0 36px 4px 36px;
  display: flex; align-items: center; gap: 16px;
  background: linear-gradient(90deg, #091224 0%, #070C18 100%);
  border-top: 2px solid {color};
}}
.badge {{
  padding: 5px 12px;
  border-radius: 7px;
  background: rgba(56, 189, 248, 0.14);
  border: 1px solid {color};
  color: {color};
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.06em;
  white-space: nowrap;
  flex-shrink: 0;
}}
.txt {{
  color: #F8FAFC;
  font-size: 17px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}
</style></head>
<body><div class="bar"><div class="badge">{badge}</div><div class="txt">{text}</div></div></body></html>"""
        html_p.write_text(html, encoding="utf-8")
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                "--window-size=1280,56",
                "--virtual-time-budget=800",
                f"--screenshot={png_p}",
                f"file://{html_p}",
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        paths.append(png_p)
    return paths


def main() -> None:
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)

    # Verify 2x source PNGs exist for slides 01..04 (rendered during build_slides.py)
    for idx, (img, _dur, _zin) in enumerate(SCENES):
        if not img.exists():
            sys.exit(f"Missing scene asset: {img}")

    cap_paths = render_caption_bars()
    audio_wav = ROOT / "src" / "audio_bed.wav"
    out_mp4 = MEDIA_DIR / "tokenpocket_explainer.mp4"

    cmd = [FFMPEG, "-y"]
    # Inputs 0..5: 6 visual scenes
    for img, dur, _zin in SCENES:
        cmd.extend(["-loop", "1", "-t", f"{dur:.2f}", "-i", str(img)])
    # Inputs 6..14: 9 kinetic caption bars
    for cp in cap_paths:
        cmd.extend(["-loop", "1", "-t", "55.0", "-i", str(cp)])
    # Input 15: audio bed
    cmd.extend(["-i", str(audio_wav)])

    filters: list[str] = []

    # Step 1: Subtle smooth zoompan on 2560x1440 sources -> 1280x720@30fps
    for i, (_img, dur, zoom_in) in enumerate(SCENES):
        frames = int(round(dur * FPS))
        if zoom_in:
            z_expr = f"1.0+0.018*(on/{frames})"
        else:
            z_expr = f"1.018-0.018*(on/{frames})"
        filters.append(
            f"[{i}:v]scale=2560:1440:flags=lanczos,"
            f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1280x720:fps={FPS},"
            f"format=yuv420p,setsar=1[v{i}]"
        )

    # Step 2: Chain xfade transitions
    xfades = [
        ("slideleft", 5.2),
        ("wipeleft", 16.8),
        ("wipeleft", 28.8),
        ("wipeleft", 40.2),
        ("dissolve", 50.2),
    ]
    prev = "v0"
    for idx, (transition, offset) in enumerate(xfades, start=1):
        out_label = f"xf{idx}" if idx < len(xfades) else "base"
        filters.append(
            f"[{prev}][v{idx}]xfade=transition={transition}:duration=0.6:offset={offset:.2f}[{out_label}]"
        )
        prev = out_label

    # Step 3: Overlay kinetic caption bars with smooth 0.25s slide-up entry
    cur = "base"
    for idx, (start, end, _b, _c, _t) in enumerate(CUES):
        in_cap = 6 + idx
        nxt = f"cap_{idx}"
        y_expr = f"if(lt(t-{start:.2f},0.25),720-56*((t-{start:.2f})/0.25),664)"
        filters.append(
            f"[{cur}][{in_cap}:v]overlay=x=0:y='{y_expr}':enable='between(t,{start:.2f},{end:.2f})'[{nxt}]"
        )
        cur = nxt

    # Step 4: Animated bottom progress track + fill bar (y=716..720)
    filters.append(f"[{cur}]drawbox=x=0:y=716:w=1280:h=4:color=0x1E293B@0.9:t=fill[pb0]")
    # Draw dynamic progress fill via crop/color? No, drawbox w doesn't evaluate t in all ffmpeg builds;
    # instead animate an overlay color strip sliding from x=-1280 to x=0 over 55.0s!
    filters.append("color=c=0x38BDF8:s=1280x4:d=55.0[pfill]")
    filters.append("[pb0][pfill]overlay=x='-1280+1280*(t/55.0)':y=716:shortest=1[vfinal]")

    # Step 5: Audio mastering (gentle EQ + loudness normalization + fades)
    filters.append(
        "[15:a]highpass=f=60,lowpass=f=12000,volume=-4dB,"
        "afade=t=in:st=0:d=1.0,afade=t=out:st=53.0:d=2.0[afinal]"
    )

    filter_complex = ";\n".join(filters)
    cmd.extend(
        [
            "-filter_complex",
            filter_complex,
            "-map",
            "[vfinal]",
            "-map",
            "[afinal]",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-r",
            str(FPS),
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "44100",
            "-movflags",
            "+faststart",
            "-t",
            "55.0",
            str(out_mp4),
        ]
    )

    print("Running ffmpeg build for tokenpocket_explainer.mp4...")
    subprocess.run(cmd, check=True)

    # Probe output
    probe_json = subprocess.check_output(
        [
            FFPROBE,
            "-v",
            "error",
            "-show_format",
            "-show_streams",
            "-of",
            "json",
            str(out_mp4),
        ],
        text=True,
    )
    print("=== FFPROBE ===")
    print(probe_json)

    # Extract 6 representative verification frames
    for t_sec in [2, 8, 20, 32, 45, 52]:
        frame_p = FRAMES_DIR / f"frame_{t_sec:02d}s.jpg"
        subprocess.run(
            [
                FFMPEG,
                "-y",
                "-ss",
                str(t_sec),
                "-i",
                str(out_mp4),
                "-frames:v",
                "1",
                "-q:v",
                "2",
                str(frame_p),
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        print("Extracted frame:", frame_p)


if __name__ == "__main__":
    main()
