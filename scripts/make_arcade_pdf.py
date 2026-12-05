import os
import pypdfium2 as pdfium
from weasyprint import HTML

out_dir = "/root/Nimbo-Numba-Whon/assets/arcade"
os.makedirs(out_dir, exist_ok=True)
pdf_path = os.path.join(out_dir, "nimbo_numba_whon_arcade.pdf")
png_path = os.path.join(out_dir, "nimbo_numba_whon_arcade.png")

# Use absolute paths for fonts and images
font_dir = "/root/Nimbo-Numba-Whon/assets/fonts"
img_powerstance = "/root/.hermes/profiles/nimbo/cache/scratch/nimbo_smelter_power_stance.png"
img_face = "/root/.hermes/profiles/nimbo/cache/scratch/nimbo_throat_sealed_test2.png"

html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
@font-face {{
  font-family: 'PressStart';
  src: url('file://{font_dir}/PressStart2P.ttf');
}}
@font-face {{
  font-family: 'VT323';
  src: url('file://{font_dir}/VT323.ttf');
}}
@font-face {{
  font-family: 'Orbitron';
  src: url('file://{font_dir}/Orbitron.ttf');
}}

@page {{
  size: 8.5in 11in;
  margin: 0;
  background-color: #080312;
}}

* {{
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}}

body {{
  width: 8.5in;
  height: 11in;
  background-color: #080312;
  color: #fff;
  font-family: 'VT323', monospace;
  position: relative;
  overflow: hidden;
  padding: 0.35in 0.4in;
  background-image: 
    radial-gradient(circle at 50% 30%, rgba(180, 20, 140, 0.25) 0%, transparent 65%),
    linear-gradient(rgba(0, 240, 255, 0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(0, 240, 255, 0.04) 1px, transparent 1px);
  background-size: 100% 100%, 20px 20px, 20px 20px;
}}

/* CRT scanline overlay */
.scanlines {{
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: repeating-linear-gradient(
    0deg,
    rgba(0, 0, 0, 0.25) 0px,
    rgba(0, 0, 0, 0.25) 1px,
    transparent 1px,
    transparent 3px
  );
  pointer-events: none;
  z-index: 100;
}}

/* Header Marquee */
.marquee-header {{
  border: 4px solid #ff0077;
  box-shadow: 0 0 15px #ff0077, inset 0 0 15px #ff0077;
  background: rgba(10, 2, 25, 0.9);
  padding: 12px;
  text-align: center;
  border-radius: 8px;
  margin-bottom: 15px;
  position: relative;
}}

.system-tag {{
  font-family: 'PressStart', monospace;
  font-size: 8pt;
  color: #00ffff;
  letter-spacing: 2px;
  margin-bottom: 5px;
  text-shadow: 0 0 8px #00ffff;
}}

.arcade-title {{
  font-family: 'PressStart', monospace;
  font-size: 22pt;
  color: #ffe600;
  text-shadow: 3px 3px 0px #ff0055, 6px 6px 0px #7700ff, 0 0 18px #ffdd00;
  letter-spacing: 2px;
  line-height: 1.2;
  margin: 4px 0;
}}

.sub-marquee {{
  display: flex;
  justify-content: space-between;
  font-family: 'PressStart', monospace;
  font-size: 7.5pt;
  color: #39ff14;
  margin-top: 6px;
  padding: 0 10px;
  text-shadow: 0 0 6px #39ff14;
}}

/* Main Grid Layout */
.main-grid {{
  display: flex;
  gap: 15px;
  height: 8.8in;
}}

.left-column {{
  flex: 1.1;
  display: flex;
  flex-direction: column;
  gap: 12px;
}}

.right-column {{
  flex: 1.2;
  display: flex;
  flex-direction: column;
  gap: 12px;
}}

/* Panel styling */
.panel {{
  background: rgba(12, 5, 30, 0.85);
  border: 2px solid #00f0ff;
  box-shadow: 0 0 10px rgba(0, 240, 255, 0.4);
  border-radius: 6px;
  padding: 10px;
  position: relative;
}}

.panel-header {{
  font-family: 'PressStart', monospace;
  font-size: 8pt;
  color: #00f0ff;
  text-transform: uppercase;
  margin-bottom: 8px;
  padding-bottom: 4px;
  border-bottom: 1px dashed #00f0ff;
  display: flex;
  justify-content: space-between;
}}

/* Fighter Photo Card */
.fighter-frame {{
  border: 3px solid #ff00aa;
  box-shadow: 0 0 12px #ff00aa;
  border-radius: 4px;
  overflow: hidden;
  height: 275px;
  position: relative;
  background: #000;
  text-align: center;
}}

.fighter-frame img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 25%;
}}

.fighter-badge {{
  position: absolute;
  bottom: 8px;
  left: 8px;
  right: 8px;
  background: rgba(0, 0, 0, 0.85);
  border: 1px solid #ffe600;
  padding: 4px 6px;
  font-family: 'PressStart', monospace;
  font-size: 6.5pt;
  color: #ffe600;
  text-shadow: 0 0 5px #ffe600;
}}

/* Stat Bars */
.stat-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
  font-size: 13pt;
}}

.stat-label {{
  width: 120px;
  color: #ff99cc;
}}

.stat-bar-container {{
  flex: 1;
  height: 12px;
  background: #1a0836;
  border: 1px solid #ff00aa;
  border-radius: 2px;
  overflow: hidden;
  margin: 0 8px;
}}

.stat-fill {{
  height: 100%;
  background: linear-gradient(90deg, #ff0077, #ffe600);
}}

.stat-val {{
  font-family: 'PressStart', monospace;
  font-size: 7pt;
  color: #39ff14;
  width: 38px;
  text-align: right;
}}

/* Move List */
.move-entry {{
  display: flex;
  justify-content: space-between;
  margin-bottom: 6px;
  font-size: 13pt;
  border-bottom: 1px dotted rgba(255, 255, 255, 0.15);
  padding-bottom: 2px;
}}

.move-command {{
  color: #ffe600;
  font-family: 'VT323', monospace;
  font-size: 14pt;
}}

.move-desc {{
  color: #00ffff;
  text-align: right;
}}

/* Council Diagnostic Terminal */
.diagnostic-box {{
  font-size: 12pt;
  line-height: 1.25;
  color: #c4d7e0;
}}

.diag-title {{
  font-family: 'PressStart', monospace;
  font-size: 7.5pt;
  color: #39ff14;
  margin: 6px 0 3px 0;
  text-shadow: 0 0 4px #39ff14;
}}

.diag-highlight {{
  color: #ff00bb;
  font-weight: bold;
}}

.verdict-banner {{
  background: #ffe600;
  color: #000;
  font-family: 'PressStart', monospace;
  font-size: 9pt;
  padding: 6px;
  text-align: center;
  font-weight: bold;
  margin: 8px 0;
  letter-spacing: 1px;
  box-shadow: 0 0 10px #ffe600;
}}

/* Arcade Footer */
.arcade-footer {{
  position: absolute;
  bottom: 0.35in;
  left: 0.4in;
  right: 0.4in;
  border-top: 2px solid #ff0077;
  padding-top: 6px;
  display: flex;
  justify-content: space-between;
  font-family: 'PressStart', monospace;
  font-size: 6.5pt;
  color: #ff99dd;
}}
</style>
</head>
<body>
<div class="scanlines"></div>

<!-- Top Marquee -->
<div class="marquee-header">
  <div class="system-tag">★ PEETBOG COIN-OP SYSTEMS 1996 ★ HARDWARE SPEC V2.4 ★</div>
  <div class="arcade-title">NIMBO-NUMBA-WHON</div>
  <div class="sub-marquee">
    <span>CREDITS: 02</span>
    <span>HI-SCORE: 9,999,990</span>
    <span>INSERT COIN TO POWER STANCE</span>
  </div>
</div>

<div class="main-grid">
  <!-- Left Column: Character Card & Move List -->
  <div class="left-column">
    <div class="panel">
      <div class="panel-header">
        <span>FIGHTER PROFILE</span>
        <span>P1 READY</span>
      </div>
      <div class="fighter-frame">
        <img src="file://{img_powerstance}" />
        <div class="fighter-badge">CLASS: DESERT SORCERESS HEXER</div>
      </div>
    </div>

    <div class="panel">
      <div class="panel-header">
        <span>HARDWARE BATTLE STATS</span>
      </div>
      <div class="stat-row">
        <span class="stat-label">DUAL SMELTER STR</span>
        <div class="stat-bar-container"><div class="stat-fill" style="width: 100%;"></div></div>
        <span class="stat-val">60</span>
      </div>
      <div class="stat-row">
        <span class="stat-label">DEX SCALING</span>
        <div class="stat-bar-container"><div class="stat-fill" style="width: 45%;"></div></div>
        <span class="stat-val">15</span>
      </div>
      <div class="stat-row">
        <span class="stat-label">JIGGLE PHYSICS</span>
        <div class="stat-bar-container"><div class="stat-fill" style="width: 98%;"></div></div>
        <span class="stat-val">MAX</span>
      </div>
      <div class="stat-row">
        <span class="stat-label">CHEEKINESS</span>
        <div class="stat-bar-container"><div class="stat-fill" style="width: 100%;"></div></div>
        <span class="stat-val">999</span>
      </div>
      <div class="stat-row">
        <span class="stat-label">CLOTH DEFENSE</span>
        <div class="stat-bar-container"><div class="stat-fill" style="width: 15%;"></div></div>
        <span class="stat-val">04</span>
      </div>
    </div>

    <div class="panel">
      <div class="panel-header">
        <span>SPECIAL COMMAND MOVES</span>
      </div>
      <div class="move-entry">
        <span class="move-command">↓ ↘ → + HP</span>
        <span class="move-desc">MOLTEN VOLCANO SMASH</span>
      </div>
      <div class="move-entry">
        <span class="move-command">← ↙ ↓ ↘ → + HK</span>
        <span class="move-desc">AGED BLUE MAGIC WAVE</span>
      </div>
      <div class="move-entry">
        <span class="move-command">↓ ↓ + START</span>
        <span class="move-desc">DESERT GIGGLE & KISS (TAUNT)</span>
      </div>
      <div class="move-entry">
        <span class="move-command">LP + LK + HP + HK</span>
        <span class="move-desc">POWER STANCE CRITICAL</span>
      </div>
    </div>
  </div>

  <!-- Right Column: Council Verdict & Engineering Pipeline -->
  <div class="right-column">
    <div class="panel" style="flex: 1;">
      <div class="panel-header">
        <span>6-SEAT MOA COUNCIL DIAGNOSTIC</span>
        <span>STATUS: PASS</span>
      </div>

      <div class="verdict-banner">
        ★ ARCHITECTURE VERDICT: SPLIT RIG ★
      </div>

      <div class="diagnostic-box">
        <div class="diag-title">[ROOM 1: DESKTOP GIGGLE MASCOT]</div>
        <p>• <span class="diag-highlight">PHYSICS ENGINE:</span> Blender Wiggle 2 + Spring Bones.</p>
        <p>• <span class="diag-highlight">BUDGET:</span> 8–12 hair chains (2–3 bones each). Max 25 total.</p>
        <p>• <span class="diag-highlight">DAMPING FORMULA:</span> Stiffness 0.3–0.7, Damping 0.5–0.8. Overdamped to kill rubber jelly artifacting.</p>
        <p>• <span class="diag-highlight">FRAMERATE:</span> 30 FPS authoring. Pose bake with Context Override.</p>
        <p>• <span class="diag-highlight">RENDER ENGINE:</span> Cycles + Metal on 5K iMac (zero EEVEE blackouts).</p>

        <div class="diag-title" style="margin-top: 10px;">[ROOM 2: DARK SOULS 2 GAME ENGINE]</div>
        <p>• <span class="diag-highlight">THE HARD TRUTH:</span> DS2 player armor has NO runtime spring bones. Extra hair bones will lock in bind pose.</p>
        <p>• <span class="diag-highlight">RULE 1:</span> Hair must be 100% weighted to HEAD bone node.</p>
        <p>• <span class="diag-highlight">RULE 2:</span> Armor uses open boundary loops matching vanilla neck/wrist/ankle seams (NEVER a single watertight mesh!).</p>
        <p>• <span class="diag-highlight">POWER STANCE MATH:</span> Base Smelter STR is 40. 1.5x power stance req = <span style="color:#ffe600; font-weight:bold;">60 STR / 15 DEX!</span></p>

        <div class="diag-title" style="margin-top: 10px;">[ROOM 3: FAST WORKER AUTOMATION]</div>
        <p>• <span class="diag-highlight">THE ARCHITECT RULE:</span> Strong model authors & freezes Python CLI entrypoints.</p>
        <p>• <span class="diag-highlight">CHEAP MODEL ROLE:</span> Executes fixed <span style="color:#00ffff;">scripts/NN_step.py</span> at $0.50/M tokens. Zero invented bpy hallucinations.</p>
      </div>
    </div>

    <div class="panel">
      <div class="panel-header">
        <span>PORCELAIN SEAM HEALING VERIFIED</span>
      </div>
      <div style="display: flex; gap: 10px; align-items: center;">
        <img src="file://{img_face}" style="width: 85px; height: 85px; object-fit: cover; border: 2px solid #ffe600; border-radius: 4px;" />
        <div style="font-size: 11pt; line-height: 1.25; color: #a0d8ef;">
          <p>• Boundary vertices welded at dist=0.012.</p>
          <p>• Neck crack completely sealed.</p>
          <p>• V-line chin + button nose primed for lip pout morph target.</p>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="arcade-footer">
  <span>© 1996 PEETBOG GAMES CORP.</span>
  <span>POWERED BY HERMES 2026 & MOA LEAN SWARM</span>
  <span>STAGE 1 COMPLETE</span>
</div>

</body>
</html>
"""

html_path = os.path.join(out_dir, "arcade.html")
with open(html_path, "w") as f:
    f.write(html_content)

print("Compiling PDF with WeasyPrint...")
HTML(html_path).write_pdf(pdf_path)
print(f"Saved PDF to {pdf_path} ({os.path.getsize(pdf_path)} bytes)")

print("Rendering PNG preview with pypdfium2...")
pdf = pdfium.PdfDocument(pdf_path)
page = pdf[0]
image = page.render(scale=2.0).to_pil()
image.save(png_path)
print(f"Saved PNG preview to {png_path} ({os.path.getsize(png_path)} bytes)")
