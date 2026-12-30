#!/usr/bin/env python3
"""Generate pure minimalist warm-charcoal & cream SVG: Kali ASCII <-> HAQY ASCII with roaming him."""

from __future__ import annotations

import base64
import html
import pathlib

KALI_ASCII = [' .--===++++****#####**+=:.                            ', '             ..::--=+*#%@@%%*                         ', '--==+++****++++==+++*#%@@@@@@.     ..                 ', ':::...      .:-=++****++===-*#=::.:====-:.            ', '       :=+***+=-:.         .+@@@@%%%###***+=.         ', '   :=+*+=:.              .*@@=:.   ..:=+*#%@%+        ', '   :.                    #@%              .#@@@-      ', '                         %@#                 .=#=     ', '                         .%@#-                        ', '                           -#@@%%#####**+=-:.         ', '                              .:---===+*#%@@@%*+=.    ', '                                          .-*%%++##=  ', '                                              =%+ :##.', '                                                #@. +*', '                                                 *@   ', '                                                  @=  ']
HAQY_ASCII = ['██╗  ██╗ █████╗  ██████╗ ██╗   ██╗', '██║  ██║██╔══██╗██╔═══██╗╚██╗ ██╔╝', '███████║███████║██║   ██║ ╚████╔╝ ', '██╔══██║██╔══██║██║▄▄ ██║  ╚██╔╝  ', '██║  ██║██║  ██║╚██████╔╝   ██║   ', '╚═╝  ╚═╝╚═╝  ╚═╝ ╚══▀▀═╝    ╚═╝   ']


def encode_sprite(path: pathlib.Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("ascii")


def build_svg(sprites_dir: pathlib.Path) -> str:
    w1 = encode_sprite(sprites_dir / "walk-1.png")
    w2 = encode_sprite(sprites_dir / "walk-2.png")
    w3 = encode_sprite(sprites_dir / "walk-3.png")
    c1 = encode_sprite(sprites_dir / "climb-1.png")
    c2 = encode_sprite(sprites_dir / "climb-2.png")

    # Center Kali ASCII (54 cols x 16 rows, font-size=11.5, line-height=12.5 -> height ~198px, centered in y=58..302 -> start y=87)
    kali_texts = "\n".join(
        f'        <text x="440" y="{87 + i * 12.5:.1f}" text-anchor="middle" style="white-space:pre">{html.escape(line)}</text>'
        for i, line in enumerate(KALI_ASCII)
    )

    # Center HAQY ASCII (34 cols x 6 rows, font-size=21, line-height=25 -> height ~146px, centered in y=58..302 -> start y=126)
    haqy_texts = "\n".join(
        f'        <text x="440" y="{126 + i * 25}" text-anchor="middle" style="white-space:pre">{html.escape(line)}</text>'
        for i, line in enumerate(HAQY_ASCII)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="360" viewBox="0 0 880 360" role="img" aria-label="HAQY — Kali Linux ASCII">
  <defs>
    <radialGradient id="warmGlow" cx="50%" cy="50%" r="48%">
      <stop offset="0%" stop-color="#EDE3CE" stop-opacity="0.10"/>
      <stop offset="60%" stop-color="#B89C7A" stop-opacity="0.03"/>
      <stop offset="100%" stop-color="#B89C7A" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="asciiGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F5EFE4"/>
      <stop offset="55%" stop-color="#DECBB0"/>
      <stop offset="100%" stop-color="#B89C7A"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#EDE3CE" stop-opacity="0"/>
      <stop offset="50%" stop-color="#EDE3CE" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#EDE3CE" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="innerClip">
      <rect x="58" y="58" width="764" height="244" rx="14"/>
    </clipPath>
    <style>
      .mono {{ font-family: 'JetBrains Mono', 'SF Mono', ui-monospace, 'Cascadia Code', Menlo, Monaco, Consolas, monospace; }}
      .px {{ image-rendering: pixelated; image-rendering: crisp-edges; }}

      .scan {{ animation: scanMove 6.5s linear infinite; }}
      @keyframes scanMove {{
        0% {{ transform: translateY(-45px); }}
        100% {{ transform: translateY(270px); }}
      }}

      /* 8s smooth glitch-dissolve transition: Kali ASCII to HAQY ASCII */
      .phase-kali {{
        animation: showKali 8s ease-in-out infinite;
      }}
      @keyframes showKali {{
        0%, 40%   {{ opacity: 1; transform: translateX(0px); }}
        43%       {{ opacity: 0.85; transform: translateX(3px); }}
        45%       {{ opacity: 0.45; transform: translateX(-3px); }}
        49%, 92%  {{ opacity: 0; transform: translateX(0px); }}
        95%       {{ opacity: 0.45; transform: translateX(2px); }}
        97%       {{ opacity: 0.85; transform: translateX(-2px); }}
        100%      {{ opacity: 1; transform: translateX(0px); }}
      }}

      .phase-haqy {{
        animation: showHaqy 8s ease-in-out infinite;
      }}
      @keyframes showHaqy {{
        0%, 45%   {{ opacity: 0; transform: translateX(0px); }}
        48%       {{ opacity: 0.55; transform: translateX(-3px); }}
        51%       {{ opacity: 0.90; transform: translateX(2px); }}
        53%, 90%  {{ opacity: 1; transform: translateX(0px); }}
        93%       {{ opacity: 0.65; transform: translateX(3px); }}
        96%, 100% {{ opacity: 0; transform: translateX(0px); }}
      }}

      /* Perimeter roam around the entire README screen (24s loop) */
      .him-patrol {{
        animation: roamPerimeter 24s linear infinite;
      }}
      @keyframes roamPerimeter {{
        0%     {{ transform: translate(10px, 300px); }}
        35%    {{ transform: translate(822px, 300px); }}
        50%    {{ transform: translate(822px, 2px); }}
        85%    {{ transform: translate(10px, 2px); }}
        100%   {{ transform: translate(10px, 300px); }}
      }}

      .state-walk-r {{ animation: showWalkR 24s steps(1, end) infinite; }}
      .state-climb  {{ animation: showClimb 24s steps(1, end) infinite; }}
      .state-walk-l {{ animation: showWalkL 24s steps(1, end) infinite; }}

      @keyframes showWalkR {{
        0%, 34.9% {{ opacity: 1; }}
        35%, 100% {{ opacity: 0; }}
      }}
      @keyframes showClimb {{
        0%, 34.9%  {{ opacity: 0; }}
        35%, 49.9% {{ opacity: 1; }}
        50%, 84.9% {{ opacity: 0; }}
        85%, 100%  {{ opacity: 1; }}
      }}
      @keyframes showWalkL {{
        0%, 49.9%  {{ opacity: 0; }}
        50%, 84.9% {{ opacity: 1; }}
        85%, 100%  {{ opacity: 0; }}
      }}

      .wf-1 {{ animation: wf1 0.54s steps(1, end) infinite; }}
      .wf-2 {{ animation: wf2 0.54s steps(1, end) infinite; }}
      .wf-3 {{ animation: wf3 0.54s steps(1, end) infinite; }}
      @keyframes wf1 {{ 0%, 33.3% {{ opacity: 1; }} 33.4%, 100% {{ opacity: 0; }} }}
      @keyframes wf2 {{ 0%, 33.3% {{ opacity: 0; }} 33.4%, 66.6% {{ opacity: 1; }} 66.7%, 100% {{ opacity: 0; }} }}
      @keyframes wf3 {{ 0%, 66.6% {{ opacity: 0; }} 66.7%, 100% {{ opacity: 1; }} }}

      .cf-1 {{ animation: cf1 0.44s steps(1, end) infinite; }}
      .cf-2 {{ animation: cf2 0.44s steps(1, end) infinite; }}
      @keyframes cf1 {{ 0%, 49.9% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes cf2 {{ 0%, 49.9% {{ opacity: 0; }} 50%, 100% {{ opacity: 1; }} }}
    </style>
  </defs>

  <!-- Outer Screen Frame -->
  <rect x="2" y="2" width="876" height="356" rx="16" fill="#0F0E0E" stroke="#252220" stroke-width="1"/>

  <!-- Inner Minimalist Card -->
  <g clip-path="url(#innerClip)">
    <rect x="58" y="58" width="764" height="244" rx="14" fill="#161514"/>
    <rect x="58" y="58" width="764" height="244" rx="14" fill="url(#warmGlow)"/>
    <line x1="72" y1="59" x2="808" y2="59" stroke="#EDE3CE" stroke-opacity="0.10" stroke-width="1"/>
    <rect class="scan" x="58" y="58" width="764" height="44" fill="url(#scanGrad)"/>

    <!-- Phase 1: Official Kali Linux Dragon ASCII -->
    <g class="phase-kali mono" font-size="11.5" fill="url(#asciiGrad)">
{kali_texts}
    </g>

    <!-- Phase 2: HAQY ASCII -->
    <g class="phase-haqy mono" font-size="21" fill="url(#asciiGrad)">
{haqy_texts}
    </g>
  </g>
  <rect x="58" y="58" width="764" height="244" rx="14" fill="none" stroke="#2D2926" stroke-width="1"/>

  <!-- HIM Roaming Around the Entire Screen Perimeter -->
  <g class="him-patrol">
    <ellipse cx="24" cy="55" rx="15" ry="3" fill="#000000" fill-opacity="0.45"/>

    <g class="state-walk-r">
      <image class="px wf-1" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{w1}"/>
      <image class="px wf-2" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{w2}"/>
      <image class="px wf-3" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{w3}"/>
    </g>

    <g class="state-climb">
      <image class="px cf-1" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{c1}"/>
      <image class="px cf-2" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{c2}"/>
    </g>

    <g class="state-walk-l">
      <g transform="translate(48, 0) scale(-1, 1)">
        <image class="px wf-1" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{w1}"/>
        <image class="px wf-2" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{w2}"/>
        <image class="px wf-3" x="0" y="0" width="48" height="58" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{w3}"/>
      </g>
    </g>
  </g>
</svg>
'''


def main() -> None:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    sprites_dir = repo_root / "assets" / "sprites"
    out_path = repo_root / "assets" / "profile.svg"
    svg = build_svg(sprites_dir)
    out_path.write_text(svg, encoding="utf-8")
    print(f"Generated {out_path} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
