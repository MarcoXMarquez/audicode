"""Generador del Diagrama de Arquitectura del Agente de Consentimiento PIMS (3 Capas).
Produce un archivo SVG y lo exporta a PNG en alta resolución (300 DPI) mediante Inkscape.
"""
import os
import subprocess

SVG_CONTENT = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1350 420" width="1350" height="420">
  <defs>
    <style>
      .title { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 19px; font-weight: bold; fill: #000000; }
      .subtitle { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 14px; font-style: italic; fill: #222222; }
      .box-title { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 16px; font-weight: bold; fill: #000000; letter-spacing: 0.5px; }
      .box-badge { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 12px; font-weight: bold; fill: #000000; }
      .item-bold { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 13.5px; font-weight: bold; fill: #000000; }
      .item-desc { font-family: 'Times New Roman', 'Liberation Serif', serif; font-size: 12.5px; fill: #111111; }
      .code-text { font-family: monospace, 'Courier New'; font-size: 11.5px; fill: #000000; }
      .arrow { stroke: #000000; stroke-width: 2.5; fill: none; marker-end: url(#arrowhead); }
      .box { fill: #ffffff; stroke: #000000; stroke-width: 1.8; rx: 6; ry: 6; }
      .inner-box { fill: #fbfbfb; stroke: #666666; stroke-width: 1.2; stroke-dasharray: 4,3; rx: 4; ry: 4; }
      .gate-box { fill: #fafafa; stroke: #000000; stroke-width: 2.2; rx: 6; ry: 6; }
    </style>
    <marker id="arrowhead" markerWidth="8" markerHeight="7" refX="7" refY="3.5" orient="auto">
      <polygon points="0 0, 8 3.5, 0 7" fill="#000000" />
    </marker>
  </defs>

  <!-- Fondo blanco neutro -->
  <rect x="0" y="0" width="1350" height="420" fill="#ffffff" />
  <rect x="2" y="2" width="1346" height="416" fill="none" stroke="#000000" stroke-width="1.2" rx="4" ry="4"/>

  <!-- Título Superior del Diagrama -->
  <text x="675" y="28" text-anchor="middle" class="title">ARQUITECTURA DEL PIPELINE TRIPARTITO DE AUDITORÍA PREVENTIVA (PIMS)</text>
  <text x="675" y="47" text-anchor="middle" class="subtitle">Conformidad Estricta: ISO/IEC 27701:2025 (§7.2.1-§7.2.8, Anexo A) · Ley N.° 29733 (Arts. 12, 13, 14, 18, 21)</text>
  <line x1="40" y1="58" x2="1310" y2="58" stroke="#000000" stroke-width="1.2"/>

  <!-- ==================== CAPA 1 ==================== -->
  <g transform="translate(30, 72)">
    <rect class="box" x="0" y="0" width="370" height="325" />
    <rect x="0" y="0" width="370" height="36" fill="#f0f0f0" stroke="#000000" stroke-width="1.5" rx="6" ry="6"/>
    <text x="185" y="24" text-anchor="middle" class="box-title">CAPA 1: INGESTIÓN Y ENRUTAMIENTO</text>

    <!-- Sub-bloque A: Ingestión Multiformato -->
    <rect class="inner-box" x="15" y="48" width="340" height="90" />
    <text x="25" y="68" class="item-bold">1.1 Ingestión de Datos y Documentos</text>
    <text x="25" y="88" class="item-desc">• Padrones Excel (.xlsx): 71 titulares UNSA</text>
    <text x="25" y="106" class="item-desc">• Instrumentos (.pdf, .docx, .txt): Avisos y DPAs</text>
    <text x="25" y="124" class="code-text">   Extracción: openpyxl, PyMuPDF (fitz), python-docx</text>

    <!-- Sub-bloque B: Router Semántico -->
    <rect class="inner-box" x="15" y="150" width="340" height="95" />
    <text x="25" y="170" class="item-bold">1.2 Router Semántico &amp; Delimitación</text>
    <text x="25" y="190" class="item-desc">• Clasificador de Intención PIMS determinístico</text>
    <text x="25" y="208" class="item-desc">• Barrera de Alcance: Exclusivo consentimiento</text>
    <text x="25" y="226" class="item-desc">• Rechazo estricto: BPMN, Redes TI, Contratos lab.</text>

    <!-- Sub-bloque C: Calificación de Procesos -->
    <rect class="inner-box" x="15" y="255" width="340" height="58" />
    <text x="25" y="275" class="item-bold">1.3 Calificación de Base de Licitud</text>
    <text x="25" y="295" class="item-desc">• Dictamen SÍ/NO por proceso (Previene sobre-consent.)</text>
  </g>

  <!-- Flecha 1 -> 2 -->
  <path d="M 405 235 L 455 235" class="arrow" />
  <text x="430" y="225" text-anchor="middle" class="box-badge">Eventos</text>

  <!-- ==================== CAPA 2 ==================== -->
  <g transform="translate(465, 72)">
    <rect class="gate-box" x="0" y="0" width="420" height="325" />
    <rect x="0" y="0" width="420" height="36" fill="#e6e6e6" stroke="#000000" stroke-width="1.8" rx="6" ry="6"/>
    <text x="210" y="24" text-anchor="middle" class="box-title">CAPA 2: COMPUERTA DE AUDITORÍA (AUDIT GATE)</text>

    <!-- Motor de Reglas -->
    <rect class="inner-box" x="15" y="48" width="390" height="135" />
    <text x="25" y="68" class="item-bold">2.1 Motor de 18 Reglas Normativas Deterministas</text>
    <text x="25" y="88" class="item-desc">• R-001 a R-003: Finalidad, expiración y licitud legal</text>
    <text x="25" y="106" class="item-desc">• R-004 a R-005: Hash SHA-256 e integridad temporal</text>
    <text x="25" y="124" class="item-desc">• R-007: Bloqueo de menores sin tutor (D.S. 003-2013)</text>
    <text x="25" y="142" class="item-desc">• R-010: Exigencia escrita para biometría (Art. 13.5)</text>
    <text x="25" y="160" class="item-desc">• R-011 a R-013: Prohibición opt-out y revocación simétrica</text>
    <text x="25" y="176" class="item-desc">• R-014 (6 elem. Aviso Art. 18) y R-015 (8 cláusu. DPA ISO)</text>

    <!-- Veredictos -->
    <rect class="inner-box" x="15" y="193" width="390" height="120" />
    <text x="25" y="213" class="item-bold">2.2 Matriz de Veredictos y Puntuación (Score /100)</text>
    
    <rect x="25" y="224" width="110" height="26" fill="#ffffff" stroke="#000000" stroke-width="1.5" rx="3"/>
    <text x="80" y="242" text-anchor="middle" class="item-bold">[CONFORME]</text>
    <text x="145" y="242" class="item-desc">Cumple 100% requisitos legales.</text>

    <rect x="25" y="255" width="110" height="26" fill="#ffffff" stroke="#000000" stroke-width="1.5" rx="3"/>
    <text x="80" y="273" text-anchor="middle" class="item-bold">[OBSERVADO]</text>
    <text x="145" y="273" class="item-desc">Deficiencias formales remediables.</text>

    <rect x="25" y="286" width="110" height="26" fill="#000000" stroke="#000000" stroke-width="1.5" rx="3"/>
    <text x="80" y="304" text-anchor="middle" class="item-bold" fill="#ffffff">BLOQUEADO</text>
    <text x="145" y="304" class="item-desc">Infracción grave; bloqueo de BD.</text>
  </g>

  <!-- Flecha 2 -> 3 -->
  <path d="M 890 235 L 940 235" class="arrow" />
  <text x="915" y="225" text-anchor="middle" class="box-badge">Dictamen</text>

  <!-- ==================== CAPA 3 ==================== -->
  <g transform="translate(950, 72)">
    <rect class="box" x="0" y="0" width="370" height="325" />
    <rect x="0" y="0" width="370" height="36" fill="#f0f0f0" stroke="#000000" stroke-width="1.5" rx="6" ry="6"/>
    <text x="185" y="24" text-anchor="middle" class="box-title">CAPA 3: BITÁCORA Y DESPLIEGUE DUAL</text>

    <!-- Sub-bloque A: Ledger -->
    <rect class="inner-box" x="15" y="48" width="340" height="100" />
    <text x="25" y="68" class="item-bold">3.1 Ledger Criptográfico Inmutable</text>
    <text x="25" y="88" class="item-desc">• Tabla ce_consent_ledger (Hash encadenado)</text>
    <text x="25" y="106" class="item-desc">• Algoritmo SHA-256 de evidencia forense</text>
    <text x="25" y="124" class="item-desc">• Trazabilidad histórica de revocaciones</text>
    <text x="25" y="140" class="code-text">   Auditoría probatoria ISO 27701 §7.2.8</text>

    <!-- Sub-bloque B: Despliegue Dual -->
    <rect class="inner-box" x="15" y="158" width="340" height="155" />
    <text x="25" y="178" class="item-bold">3.2 Despliegue Dual Sincronizado</text>
    <text x="25" y="198" class="item-bold">• Interfaz 1: GESTITEL (Puerto 8000)</text>
    <text x="35" y="216" class="item-desc">Barra lateral IA embebida en ERP universitario</text>
    <text x="35" y="232" class="item-desc">Consultas SÍ/NO y revocación en tiempo real</text>
    <text x="25" y="254" class="item-bold">• Interfaz 2: AudiCode Standalone (Puerto 7000)</text>
    <text x="35" y="272" class="item-desc">Espacio forense, Dropzone y auditoría documental</text>
    <text x="25" y="296" class="item-bold">• API REST: /api/ce/* y /api/v1/gestitel/chat</text>
  </g>
</svg>
'''

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    assets_dir = os.path.join(base_dir, "assets")
    os.makedirs(assets_dir, exist_ok=True)
    
    svg_path = os.path.join(assets_dir, "arquitectura_agente_pims.svg")
    png_path = os.path.join(assets_dir, "arquitectura_agente_pims.png")
    
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(SVG_CONTENT)
    print(f"SVG written to {svg_path}")
    
    # Export to PNG at 300 DPI using Inkscape
    cmd = [
        "inkscape",
        svg_path,
        f"--export-filename={png_path}",
        "--export-dpi=300",
        "--export-background=white"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"PNG generated successfully at {png_path}")
    else:
        print(f"Inkscape error: {res.stderr}")

if __name__ == "__main__":
    main()
