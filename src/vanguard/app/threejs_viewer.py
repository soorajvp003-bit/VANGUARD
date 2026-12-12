"""Interactive 3D Turbofan Visualization Component using Procedural Three.js WebGL.

Provides a self-contained, offline-ready 3D engineering visualization of a high-bypass
turbofan assembly with mouse orbit/zoom controls, cutaway casing modes, component
highlighting, animated fan rotation, airflow streamlines, and graceful WebGL fallback.

Epistemic Safeguard:
    This is an illustrative engineering visualization for demonstration and spatial orientation.
    It does not represent a validated physical digital twin or certified mechanical simulation.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from vanguard.config import PROJECT_ROOT

STATIC_JS_DIR = PROJECT_ROOT / "src" / "vanguard" / "app" / "static" / "js"
THREE_JS_PATH = STATIC_JS_DIR / "three.min.js"
ORBIT_CONTROLS_PATH = STATIC_JS_DIR / "OrbitControls.js"


def load_local_js_bundle() -> tuple[str, str]:
    """Load local Three.js and OrbitControls JavaScript bundles from disk."""
    three_code = ""
    orbit_code = ""

    if THREE_JS_PATH.exists():
        three_code = THREE_JS_PATH.read_text(encoding="utf-8")
    if ORBIT_CONTROLS_PATH.exists():
        orbit_code = ORBIT_CONTROLS_PATH.read_text(encoding="utf-8")

    return three_code, orbit_code


def generate_turbofan_html(
    height: int = 560,
    reduced_motion: bool = False,
    initial_cutaway: str = "cutaway_90",
    initial_highlight: str = "all",
) -> str:
    """Generate self-contained HTML/CSS/JS for the interactive 3D turbofan visualizer.

    Parameters:
        height: Height of the embedded canvas in pixels.
        reduced_motion: Accessibility flag to disable or drastically reduce animations.
        initial_cutaway: Initial cutaway mode ('full', 'cutaway_90', 'cutaway_180', 'wireframe').
        initial_highlight: Initial component highlight ('all', 'fan', 'lpc', 'hpc', 'combustor', 'hpt', 'lpt', 'exhaust').

    Returns:
        Complete HTML string with inline Three.js, OrbitControls, and procedural turbofan generator.
    """
    three_code, orbit_code = load_local_js_bundle()

    # Fallback CDN URLs if local files are unexpectedly missing
    three_fallback_cdn = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"
    orbit_fallback_cdn = "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"

    js_libraries = ""
    if three_code:
        js_libraries += f"<script>{three_code}</script>\n"
    else:
        js_libraries += f'<script src="{three_fallback_cdn}"></script>\n'

    if orbit_code:
        js_libraries += f"<script>{orbit_code}</script>\n"
    else:
        js_libraries += f'<script src="{orbit_fallback_cdn}"></script>\n'

    config_json = json.dumps({
        "reducedMotion": bool(reduced_motion),
        "initialCutaway": str(initial_cutaway),
        "initialHighlight": str(initial_highlight),
    })

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>VANGUARD Illustrative 3D Turbofan Visualization</title>
<style>
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    user-select: none;
    -webkit-user-select: none;
  }}
  body {{
    background-color: #0b1120;
    color: #f8fafc;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    overflow: hidden;
    height: {height}px;
    width: 100%;
    position: relative;
  }}
  #canvas-container {{
    width: 100%;
    height: 100%;
    position: absolute;
    top: 0;
    left: 0;
    cursor: grab;
  }}
  #canvas-container:active {{
    cursor: grabbing;
  }}
  /* Aerospace Command HUD Overlay */
  .hud-top {{
    position: absolute;
    top: 12px;
    left: 14px;
    right: 14px;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    pointer-events: none;
    z-index: 10;
  }}
  .hud-badge {{
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid #334155;
    border-radius: 6px;
    padding: 6px 12px;
    backdrop-filter: blur(8px);
    pointer-events: auto;
  }}
  .hud-title {{
    color: #38bdf8;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
  }}
  .hud-subtitle {{
    color: #94a3b8;
    font-size: 0.72rem;
    margin-top: 2px;
  }}
  /* Floating Interactive Toolbar */
  .hud-controls {{
    position: absolute;
    bottom: 12px;
    left: 14px;
    right: 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    pointer-events: none;
    z-index: 10;
  }}
  .control-group {{
    background: rgba(15, 23, 42, 0.88);
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 5px 8px;
    display: flex;
    align-items: center;
    gap: 6px;
    backdrop-filter: blur(8px);
    pointer-events: auto;
  }}
  .control-btn {{
    background: #1e293b;
    border: 1px solid #475569;
    color: #f1f5f9;
    border-radius: 5px;
    padding: 5px 10px;
    font-size: 0.74rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.15s ease-in-out;
    display: inline-flex;
    align-items: center;
    gap: 4px;
  }}
  .control-btn:hover {{
    background: #0284c7;
    border-color: #38bdf8;
    color: #ffffff;
  }}
  .control-btn.active {{
    background: #0369a1;
    border-color: #38bdf8;
    color: #ffffff;
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.35);
  }}
  .control-label {{
    color: #94a3b8;
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    margin-right: 4px;
    letter-spacing: 0.5px;
  }}
  .hud-disclaimer {{
    position: absolute;
    top: 54px;
    left: 14px;
    background: rgba(15, 23, 42, 0.88);
    border: 1px solid #334155;
    border-left: 3px solid #f59e0b;
    padding: 5px 12px;
    border-radius: 4px;
    color: #cbd5e1;
    font-size: 0.70rem;
    pointer-events: none;
    z-index: 10;
    max-width: 520px;
    backdrop-filter: blur(8px);
  }}
  /* WebGL Failure Fallback Screen */
  #webgl-fallback {{
    display: none;
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: #0b1120;
    padding: 30px;
    text-align: center;
    z-index: 100;
    flex-direction: column;
    justify-content: center;
    align-items: center;
  }}
  #webgl-fallback.active {{
    display: flex;
  }}
</style>
{js_libraries}
</head>
<body>

<div id="canvas-container"></div>

<!-- Top HUD Overlay -->
<div class="hud-top">
  <div class="hud-badge">
    <div class="hud-title">✈️ Turbofan Engineering Assembly (Illustrative)</div>
    <div class="hud-subtitle">Dual-Spool High-Bypass Configuration &bull; Interactive 3D Inspection</div>
  </div>
  <div class="hud-badge">
    <div id="fps-counter" style="color: #38bdf8; font-family: monospace; font-size: 0.75rem; font-weight: 700;">60 FPS</div>
  </div>
</div>

<!-- Mandatory Educational Disclaimer -->
<div class="hud-disclaimer">
  <strong>Illustrative Visualization:</strong> Educational procedural model for spatial orientation. 
  Not a validated physical digital twin or certified mechanical simulation.
</div>

<!-- Floating Interactive Controls Toolbar -->
<div class="hud-controls">
  <!-- Casing / Cutaway Controls -->
  <div class="control-group">
    <span class="control-label">Casing:</span>
    <button class="control-btn active" id="btn-cut-90" onclick="setCutawayMode('cutaway_90')">90° Cutaway</button>
    <button class="control-btn" id="btn-cut-180" onclick="setCutawayMode('cutaway_180')">180° Half</button>
    <button class="control-btn" id="btn-cut-full" onclick="setCutawayMode('full')">Full Casing</button>
    <button class="control-btn" id="btn-cut-none" onclick="setCutawayMode('wireframe')">Casing Off</button>
  </div>

  <!-- Highlight Section Selector -->
  <div class="control-group">
    <span class="control-label">Section:</span>
    <button class="control-btn active" id="hl-all" onclick="highlightSection('all')">All</button>
    <button class="control-btn" id="hl-fan" onclick="highlightSection('fan')">Fan</button>
    <button class="control-btn" id="hl-lpc" onclick="highlightSection('lpc')">LPC</button>
    <button class="control-btn" id="hl-hpc" onclick="highlightSection('hpc')">HPC</button>
    <button class="control-btn" id="hl-combustor" onclick="highlightSection('combustor')">Combustor</button>
    <button class="control-btn" id="hl-hpt" onclick="highlightSection('hpt')">HPT</button>
    <button class="control-btn" id="hl-lpt" onclick="highlightSection('lpt')">LPT</button>
    <button class="control-btn" id="hl-exhaust" onclick="highlightSection('exhaust')">Exhaust</button>
  </div>

  <!-- Animation & Camera Utility Controls -->
  <div class="control-group">
    <button class="control-btn" id="btn-pause" onclick="toggleAnimation()">⏸️ Pause</button>
    <button class="control-btn" id="btn-airflow" onclick="toggleAirflow()">💨 Airflow: ON</button>
    <button class="control-btn" id="btn-reset" onclick="resetCamera()">🎯 Reset View</button>
  </div>
</div>

<!-- WebGL Graceful Fallback Container -->
<div id="webgl-fallback">
  <div style="font-size: 3rem; margin-bottom: 12px;">✈️</div>
  <h2 style="color: #f59e0b; margin-bottom: 8px;">WebGL 3D Context Unavailable</h2>
  <p style="color: #94a3b8; max-width: 500px; font-size: 0.88rem; line-height: 1.5; margin-bottom: 20px;">
    Your browser or environment does not currently have WebGL hardware acceleration enabled.
    The 3D interactive turbofan requires WebGL to render.
    All RUL predictions, conformal intervals, and telemetry charts remain fully accessible in the diagnostic panels below.
  </p>
  <div style="background: #1e293b; border: 1px solid #334155; padding: 12px 20px; border-radius: 6px; color: #cbd5e1; font-family: monospace; font-size: 0.8rem;">
    [Engine Schematic] Intake (Fan) &rarr; Booster (LPC) &rarr; Core (HPC) &rarr; Combustor &rarr; HPT &rarr; LPT &rarr; Exhaust Nozzle
  </div>
</div>

<script>
(function() {{
  const CONFIG = {config_json};
  let scene, camera, renderer, controls;
  let rotorGroup, statorGroup, casingGroup, nacelleGroup, particleGroup;
  let isAnimating = !CONFIG.reducedMotion;
  let showAirflow = !CONFIG.reducedMotion;
  let currentCutaway = CONFIG.initialCutaway || 'cutaway_90';
  let activeHighlight = 'all';

  const container = document.getElementById('canvas-container');
  const fallback = document.getElementById('webgl-fallback');
  const fpsEl = document.getElementById('fps-counter');

  // Check WebGL Availability Defensively
  function hasWebGL() {{
    try {{
      const c = document.createElement('canvas');
      return !!(window.WebGLRenderingContext && (c.getContext('webgl') || c.getContext('experimental-webgl')));
    }} catch (e) {{
      return false;
    }}
  }}

  if (!hasWebGL() || typeof THREE === 'undefined') {{
    fallback.classList.add('active');
    return;
  }}

  // 1. Initialize Scene, Camera, Renderer
  scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0b1120);
  scene.fog = new THREE.FogExp2(0x0b1120, 0.015);

  const aspect = container.clientWidth / container.clientHeight;
  camera = new THREE.PerspectiveCamera(40, aspect, 0.5, 200);
  camera.position.set(22, 11, 24);

  try {{
    renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: false }});
    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    container.appendChild(renderer.domElement);
  }} catch (e) {{
    fallback.classList.add('active');
    return;
  }}

  if (typeof THREE.OrbitControls !== 'undefined') {{
    controls = new THREE.OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.06;
    controls.minDistance = 8;
    controls.maxDistance = 55;
    controls.target.set(0, 0, 0);
  }}

  // 2. Lighting Setup (Aerospace Studio Lighting)
  const ambientLight = new THREE.AmbientLight(0xffffff, 0.85);
  scene.add(ambientLight);

  const mainLight = new THREE.DirectionalLight(0xf0f9ff, 1.8);
  mainLight.position.set(25, 30, 20);
  mainLight.castShadow = true;
  scene.add(mainLight);

  const fillLight = new THREE.DirectionalLight(0x38bdf8, 0.9);
  fillLight.position.set(-25, -15, -20);
  scene.add(fillLight);

  const rimLight = new THREE.DirectionalLight(0x0284c7, 1.2);
  rimLight.position.set(-20, 25, 25);
  scene.add(rimLight);

  // 3. Materials Library (PBR Aerospace Finishes)
  const materials = {{
    titanium: new THREE.MeshStandardMaterial({{ color: 0xc8d1dc, metalness: 0.88, roughness: 0.22, name: 'titanium' }}),
    darkSteel: new THREE.MeshStandardMaterial({{ color: 0x475569, metalness: 0.82, roughness: 0.35, name: 'darkSteel' }}),
    shaftSteel: new THREE.MeshStandardMaterial({{ color: 0x334155, metalness: 0.92, roughness: 0.20, name: 'shaftSteel' }}),
    combustorLiner: new THREE.MeshStandardMaterial({{ color: 0x64748b, metalness: 0.70, roughness: 0.55, emissive: 0xd97706, emissiveIntensity: 0.25, name: 'combustor' }}),
    turbineNickel: new THREE.MeshStandardMaterial({{ color: 0xd97706, metalness: 0.85, roughness: 0.28, name: 'turbine' }}),
    casingOuter: new THREE.MeshStandardMaterial({{ color: 0x1e293b, metalness: 0.50, roughness: 0.40, side: THREE.DoubleSide, name: 'casing' }}),
    casingInner: new THREE.MeshStandardMaterial({{ color: 0x334155, metalness: 0.65, roughness: 0.35, side: THREE.DoubleSide, name: 'casingInner' }}),
    accentCyan: new THREE.MeshStandardMaterial({{ color: 0x0284c7, metalness: 0.60, roughness: 0.30, name: 'accent' }}),
    glowOrange: new THREE.MeshBasicMaterial({{ color: 0xf59e0b, wireframe: false }}),
  }};

  // 4. Construct Procedural Turbofan Assembly
  // Engine axis lies along the X-axis: Intake at X = -12.5, Exhaust at X = +12.0
  rotorGroup = new THREE.Group();  // Spinning components
  statorGroup = new THREE.Group(); // Stationary inner core components
  casingGroup = new THREE.Group(); // Outer bypass and core casings
  scene.add(rotorGroup);
  scene.add(statorGroup);
  scene.add(casingGroup);

  // High-level Section Groups for Component Highlighting
  const sectionMap = {{
    fan: new THREE.Group(),
    lpc: new THREE.Group(),
    hpc: new THREE.Group(),
    combustor: new THREE.Group(),
    hpt: new THREE.Group(),
    lpt: new THREE.Group(),
    exhaust: new THREE.Group(),
  }};

  Object.values(sectionMap).forEach(grp => scene.add(grp));

  // --- A. SPINNER & INTAKE FAN (X = -12.5 to -9.0) ---
  // Spinner Cone
  const spinnerGeom = new THREE.ConeGeometry(1.6, 3.2, 32);
  spinnerGeom.rotateZ(Math.PI / 2);
  const spinnerMesh = new THREE.Mesh(spinnerGeom, materials.titanium);
  spinnerMesh.position.set(-11.4, 0, 0);
  rotorGroup.add(spinnerMesh);
  sectionMap.fan.add(spinnerMesh);

  // Fan Disk Hub
  const fanHubGeom = new THREE.CylinderGeometry(1.65, 1.8, 1.0, 32);
  fanHubGeom.rotateZ(Math.PI / 2);
  const fanHub = new THREE.Mesh(fanHubGeom, materials.darkSteel);
  fanHub.position.set(-9.4, 0, 0);
  rotorGroup.add(fanHub);
  sectionMap.fan.add(fanHub);

  // 24 Titanium Wide-Chord Fan Blades
  const fanBladeCount = 24;
  for (let i = 0; i < fanBladeCount; i++) {{
    const angle = (i / fanBladeCount) * Math.PI * 2;
    // Aerodynamic tapered blade geometry
    const bladeGeom = new THREE.BoxGeometry(0.55, 3.2, 0.08);
    bladeGeom.translate(0, 1.7, 0); // Origin at root
    const blade = new THREE.Mesh(bladeGeom, materials.titanium);
    blade.position.set(-9.4, 0, 0);
    blade.rotation.x = angle;
    blade.rotation.y = -0.32; // Blade pitch twist
    blade.rotation.z = -0.15; // Sweep angle
    rotorGroup.add(blade);
    sectionMap.fan.add(blade);
  }}

  // --- B. CENTRAL DRIVE SHAFTS ---
  // Low-Pressure Inner Shaft (Coaxial)
  const lpShaftGeom = new THREE.CylinderGeometry(0.35, 0.35, 20.0, 24);
  lpShaftGeom.rotateZ(Math.PI / 2);
  const lpShaft = new THREE.Mesh(lpShaftGeom, materials.shaftSteel);
  lpShaft.position.set(0.5, 0, 0);
  rotorGroup.add(lpShaft);

  // High-Pressure Outer Shaft Drum (Coaxial)
  const hpShaftGeom = new THREE.CylinderGeometry(0.65, 0.65, 9.5, 24);
  hpShaftGeom.rotateZ(Math.PI / 2);
  const hpShaft = new THREE.Mesh(hpShaftGeom, materials.darkSteel);
  hpShaft.position.set(-0.5, 0, 0);
  rotorGroup.add(hpShaft);

  // --- C. LOW-PRESSURE COMPRESSOR (LPC / BOOSTER) (X = -8.5 to -5.5) ---
  const lpcStages = 3;
  for (let s = 0; s < lpcStages; s++) {{
    const xPos = -8.0 + s * 1.1;
    const radius = 2.4 - s * 0.15;
    // Rotor Disk
    const diskGeom = new THREE.CylinderGeometry(radius, radius, 0.35, 24);
    diskGeom.rotateZ(Math.PI / 2);
    const disk = new THREE.Mesh(diskGeom, materials.darkSteel);
    disk.position.set(xPos, 0, 0);
    rotorGroup.add(disk);
    sectionMap.lpc.add(disk);

    // LPC Rotor Blades (18 per stage)
    for (let b = 0; b < 18; b++) {{
      const bAngle = (b / 18) * Math.PI * 2;
      const bGeom = new THREE.BoxGeometry(0.32, 0.9, 0.06);
      bGeom.translate(0, radius + 0.45, 0);
      const bMesh = new THREE.Mesh(bGeom, materials.titanium);
      bMesh.position.set(xPos, 0, 0);
      bMesh.rotation.x = bAngle;
      bMesh.rotation.y = -0.22;
      rotorGroup.add(bMesh);
      sectionMap.lpc.add(bMesh);
    }}
  }}

  // --- D. HIGH-PRESSURE COMPRESSOR (HPC) (X = -5.0 to 0.0) ---
  const hpcStages = 6;
  for (let s = 0; s < hpcStages; s++) {{
    const xPos = -4.5 + s * 0.85;
    const radius = 2.0 - s * 0.14;
    // HPC Rotor Disk
    const hpcDiskGeom = new THREE.CylinderGeometry(radius, radius, 0.28, 24);
    hpcDiskGeom.rotateZ(Math.PI / 2);
    const hpcDisk = new THREE.Mesh(hpcDiskGeom, materials.darkSteel);
    hpcDisk.position.set(xPos, 0, 0);
    rotorGroup.add(hpcDisk);
    sectionMap.hpc.add(hpcDisk);

    // HPC Blades (20 per stage, smaller height)
    for (let b = 0; b < 20; b++) {{
      const bAngle = (b / 20) * Math.PI * 2;
      const bGeom = new THREE.BoxGeometry(0.24, 0.65, 0.05);
      bGeom.translate(0, radius + 0.32, 0);
      const bMesh = new THREE.Mesh(bGeom, materials.titanium);
      bMesh.position.set(xPos, 0, 0);
      bMesh.rotation.x = bAngle;
      bMesh.rotation.y = -0.28;
      rotorGroup.add(bMesh);
      sectionMap.hpc.add(bMesh);
    }}
  }}

  // --- E. COMBUSTION CHAMBER (X = 0.5 to 3.0) ---
  // Outer Annular Combustor Liner
  const combOuterGeom = new THREE.CylinderGeometry(1.65, 1.55, 2.4, 28, 1, true);
  combOuterGeom.rotateZ(Math.PI / 2);
  const combOuter = new THREE.Mesh(combOuterGeom, materials.combustorLiner);
  combOuter.position.set(1.7, 0, 0);
  statorGroup.add(combOuter);
  sectionMap.combustor.add(combOuter);

  // Inner Combustor Liner
  const combInnerGeom = new THREE.CylinderGeometry(0.85, 0.82, 2.4, 28, 1, true);
  combInnerGeom.rotateZ(Math.PI / 2);
  const combInner = new THREE.Mesh(combInnerGeom, materials.combustorLiner);
  combInner.position.set(1.7, 0, 0);
  statorGroup.add(combInner);
  sectionMap.combustor.add(combInner);

  // 16 Fuel Nozzle Injectors
  for (let n = 0; n < 16; n++) {{
    const nAngle = (n / 16) * Math.PI * 2;
    const nozzleGeom = new THREE.CylinderGeometry(0.12, 0.12, 0.45, 12);
    const nozzle = new THREE.Mesh(nozzleGeom, materials.turbineNickel);
    nozzle.position.set(0.65, Math.cos(nAngle) * 1.25, Math.sin(nAngle) * 1.25);
    nozzle.rotation.z = Math.PI / 2;
    statorGroup.add(nozzle);
    sectionMap.combustor.add(nozzle);
  }}

  // --- F. HIGH-PRESSURE TURBINE (HPT) (X = 3.3 to 4.5) ---
  const hptGeom = new THREE.CylinderGeometry(1.62, 1.62, 0.4, 24);
  hptGeom.rotateZ(Math.PI / 2);
  const hptDisk = new THREE.Mesh(hptGeom, materials.turbineNickel);
  hptDisk.position.set(3.6, 0, 0);
  rotorGroup.add(hptDisk);
  sectionMap.hpt.add(hptDisk);

  for (let b = 0; b < 24; b++) {{
    const bAngle = (b / 24) * Math.PI * 2;
    const bGeom = new THREE.BoxGeometry(0.35, 0.65, 0.06);
    bGeom.translate(0, 1.62 + 0.32, 0);
    const bMesh = new THREE.Mesh(bGeom, materials.turbineNickel);
    bMesh.position.set(3.6, 0, 0);
    bMesh.rotation.x = bAngle;
    bMesh.rotation.y = 0.32;
    rotorGroup.add(bMesh);
    sectionMap.hpt.add(bMesh);
  }}

  // --- G. LOW-PRESSURE TURBINE (LPT) (X = 4.8 to 8.0) ---
  const lptStages = 3;
  for (let s = 0; s < lptStages; s++) {{
    const xPos = 4.9 + s * 1.0;
    const radius = 1.8 + s * 0.18;
    const lptDiskGeom = new THREE.CylinderGeometry(radius, radius, 0.35, 24);
    lptDiskGeom.rotateZ(Math.PI / 2);
    const lptDisk = new THREE.Mesh(lptDiskGeom, materials.turbineNickel);
    lptDisk.position.set(xPos, 0, 0);
    rotorGroup.add(lptDisk);
    sectionMap.lpt.add(lptDisk);

    for (let b = 0; b < 22; b++) {{
      const bAngle = (b / 22) * Math.PI * 2;
      const bGeom = new THREE.BoxGeometry(0.32, 0.85, 0.06);
      bGeom.translate(0, radius + 0.42, 0);
      const bMesh = new THREE.Mesh(bGeom, materials.titanium);
      bMesh.position.set(xPos, 0, 0);
      bMesh.rotation.x = bAngle;
      bMesh.rotation.y = 0.28;
      rotorGroup.add(bMesh);
      sectionMap.lpt.add(bMesh);
    }}
  }}

  // --- H. EXHAUST MIXER CONE & NOZZLE (X = 8.2 to 12.0) ---
  const exhaustConeGeom = new THREE.ConeGeometry(1.4, 3.8, 28);
  exhaustConeGeom.rotateZ(-Math.PI / 2);
  const exhaustCone = new THREE.Mesh(exhaustConeGeom, materials.darkSteel);
  exhaustCone.position.set(9.8, 0, 0);
  statorGroup.add(exhaustCone);
  sectionMap.exhaust.add(exhaustCone);

  const nozzleGeom = new THREE.CylinderGeometry(2.3, 1.9, 2.5, 32, 1, true);
  nozzleGeom.rotateZ(Math.PI / 2);
  const nozzleMesh = new THREE.Mesh(nozzleGeom, materials.casingOuter);
  nozzleMesh.position.set(9.0, 0, 0);
  statorGroup.add(nozzleMesh);
  sectionMap.exhaust.add(nozzleMesh);

  // --- I. OUTER NACELLE & BYPASS CUTAWAY CASING ---
  function buildCasingMeshes(cutawayAngle) {{
    // Remove existing casing meshes
    while (casingGroup.children.length > 0) {{
      casingGroup.remove(casingGroup.children[0]);
    }}

    if (cutawayAngle === 'wireframe') {{
      return; // Casing turned off
    }}

    const thetaLength = (cutawayAngle === 'cutaway_90') ? Math.PI * 1.5 :
                        (cutawayAngle === 'cutaway_180') ? Math.PI : Math.PI * 2;
    const thetaStart = (cutawayAngle === 'cutaway_90') ? Math.PI * 0.25 :
                       (cutawayAngle === 'cutaway_180') ? 0 : 0;

    // 1. Fan Cowl / Outer Nacelle Casing
    const fanCowlGeom = new THREE.CylinderGeometry(4.8, 4.6, 6.5, 48, 1, true, thetaStart, thetaLength);
    fanCowlGeom.rotateZ(Math.PI / 2);
    const fanCowl = new THREE.Mesh(fanCowlGeom, materials.casingOuter);
    fanCowl.position.set(-8.8, 0, 0);
    casingGroup.add(fanCowl);

    // Nacelle Lip Ring
    const lipGeom = new THREE.TorusGeometry(4.8, 0.25, 16, 48, thetaLength);
    lipGeom.rotateY(Math.PI / 2);
    const lipMesh = new THREE.Mesh(lipGeom, materials.accentCyan);
    lipMesh.position.set(-12.0, 0, 0);
    casingGroup.add(lipMesh);

    // 2. Core Engine Cowling
    const coreCowlGeom = new THREE.CylinderGeometry(2.8, 2.3, 11.5, 36, 1, true, thetaStart, thetaLength);
    coreCowlGeom.rotateZ(Math.PI / 2);
    const coreCowl = new THREE.Mesh(coreCowlGeom, materials.casingInner);
    coreCowl.position.set(1.5, 0, 0);
    casingGroup.add(coreCowl);

    // Core Interconnecting Struts (6 radial aerodynamic struts)
    for (let s = 0; s < 6; s++) {{
      const sAngle = (s / 6) * Math.PI * 2;
      if (cutawayAngle === 'cutaway_90' && sAngle > Math.PI * 1.5) continue;
      if (cutawayAngle === 'cutaway_180' && sAngle > Math.PI) continue;

      const strutGeom = new THREE.BoxGeometry(0.3, 1.8, 0.08);
      strutGeom.translate(0, 3.6, 0);
      const strut = new THREE.Mesh(strutGeom, materials.darkSteel);
      strut.position.set(-5.6, 0, 0);
      strut.rotation.x = sAngle;
      casingGroup.add(strut);
    }}
  }}

  buildCasingMeshes(currentCutaway);

  // --- J. AIRFLOW STREAMLINE PARTICLES ---
  const particleCount = 180;
  const particlePositions = new Float32Array(particleCount * 3);
  const particleVelocities = new Float32Array(particleCount);
  const particleRadii = new Float32Array(particleCount);
  const particleAngles = new Float32Array(particleCount);

  for (let i = 0; i < particleCount; i++) {{
    particlePositions[i * 3] = -14.0 + Math.random() * 26.0; // X position
    const isBypass = Math.random() > 0.45;
    const r = isBypass ? (3.2 + Math.random() * 1.3) : (0.9 + Math.random() * 1.2);
    const a = Math.random() * Math.PI * 2;
    particleRadii[i] = r;
    particleAngles[i] = a;
    particlePositions[i * 3 + 1] = Math.cos(a) * r;
    particlePositions[i * 3 + 2] = Math.sin(a) * r;
    particleVelocities[i] = 0.12 + Math.random() * 0.18;
  }}

  const particleGeom = new THREE.BufferGeometry();
  particleGeom.setAttribute('position', new THREE.BufferAttribute(particlePositions, 3));

  const particleMat = new THREE.PointsMaterial({{
    color: 0x38bdf8,
    size: 0.22,
    transparent: true,
    opacity: 0.75,
    blending: THREE.AdditiveBlending,
  }});

  particleGroup = new THREE.Points(particleGeom, particleMat);
  scene.add(particleGroup);

  // 5. Global Interactive Handler Functions
  window.setCutawayMode = function(mode) {{
    currentCutaway = mode;
    buildCasingMeshes(mode);
    document.querySelectorAll('.control-btn[id^="btn-cut-"]').forEach(btn => btn.classList.remove('active'));
    const activeBtn = document.getElementById(
      mode === 'cutaway_90' ? 'btn-cut-90' :
      mode === 'cutaway_180' ? 'btn-cut-180' :
      mode === 'full' ? 'btn-cut-full' : 'btn-cut-none'
    );
    if (activeBtn) activeBtn.classList.add('active');
  }};

  window.highlightSection = function(section) {{
    activeHighlight = section;
    document.querySelectorAll('.control-btn[id^="hl-"]').forEach(btn => btn.classList.remove('active'));
    const btn = document.getElementById('hl-' + section);
    if (btn) btn.classList.add('active');

    // Emphasize selected section and dim others
    Object.keys(sectionMap).forEach(key => {{
      const grp = sectionMap[key];
      const isTarget = (section === 'all' || section === key);
      grp.traverse(child => {{
        if (child.isMesh) {{
          if (isTarget) {{
            child.material.opacity = 1.0;
            child.material.transparent = false;
          }} else {{
            child.material.opacity = 0.20;
            child.material.transparent = true;
          }}
        }}
      }});
    }});
  }};

  window.toggleAnimation = function() {{
    isAnimating = !isAnimating;
    const btn = document.getElementById('btn-pause');
    if (btn) {{
      btn.innerHTML = isAnimating ? '⏸️ Pause' : '▶️ Resume';
      btn.classList.toggle('active', !isAnimating);
    }}
  }};

  window.toggleAirflow = function() {{
    showAirflow = !showAirflow;
    particleGroup.visible = showAirflow;
    const btn = document.getElementById('btn-airflow');
    if (btn) {{
      btn.innerHTML = showAirflow ? '💨 Airflow: ON' : '💨 Airflow: OFF';
      btn.classList.toggle('active', showAirflow);
    }}
  }};

  window.resetCamera = function() {{
    camera.position.set(22, 11, 24);
    if (controls) {{
      controls.target.set(0, 0, 0);
      controls.update();
    }}
  }};

  // 6. Responsive Resize Listener
  window.addEventListener('resize', () => {{
    if (!renderer || !camera) return;
    camera.aspect = container.clientWidth / container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(container.clientWidth, container.clientHeight);
  }});

  // 7. Render Loop with FPS Tracking
  let frameCount = 0;
  let lastFpsTime = performance.now();

  function animate(now) {{
    requestAnimationFrame(animate);

    // FPS Meter Update
    frameCount++;
    if (now - lastFpsTime >= 1000) {{
      if (fpsEl) fpsEl.textContent = frameCount + ' FPS';
      frameCount = 0;
      lastFpsTime = now;
    }}

    // Fan and Rotor Group Rotation
    if (isAnimating && rotorGroup) {{
      rotorGroup.rotation.x += 0.045; // Smooth rotation
    }}

    // Airflow Particle Streamline Update
    if (showAirflow && particleGroup) {{
      const positions = particleGroup.geometry.attributes.position.array;
      for (let i = 0; i < particleCount; i++) {{
        positions[i * 3] += particleVelocities[i]; // Move along +X
        // Reset particle when exiting exhaust
        if (positions[i * 3] > 13.0) {{
          positions[i * 3] = -13.0;
        }}
      }}
      particleGroup.geometry.attributes.position.needsUpdate = true;
    }}

    if (controls) {{
      controls.update();
    }}

    renderer.render(scene, camera);
  }}

  requestAnimationFrame(animate);

  // Apply Initial Highlight if specified
  if (CONFIG.initialHighlight && CONFIG.initialHighlight !== 'all') {{
    highlightSection(CONFIG.initialHighlight);
  }}
}})();
</script>

</body>
</html>
"""
    return html_content


def render_turbofan_3d_viewer(
    height: int = 560,
    reduced_motion: bool = False,
    initial_cutaway: str = "cutaway_90",
) -> None:
    """Render the illustrative 3D turbofan visualizer into the active Streamlit app.

    Uses streamlit.components.v1.html to embed the WebGL canvas in a sandboxed,
    leakage-free iframe without causing Streamlit server reruns during user interaction.
    """
    import streamlit.components.v1 as components

    html_code = generate_turbofan_html(
        height=height,
        reduced_motion=reduced_motion,
        initial_cutaway=initial_cutaway,
    )
    components.html(html_code, height=height, scrolling=False)
