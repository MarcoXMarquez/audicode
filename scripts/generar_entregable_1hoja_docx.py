#!/usr/bin/env python3
"""Script para la generación del Entregable Oficial de 1 Hoja en formato DOCX y PDF.
Cumple estrictamente con las directrices de la EC2 (Auditoría de Sistemas - Grupo B7).
- Tipografía: Strictly 'Times New Roman'
- Color de texto: Strictly Negro (#000000)
- Tamaño base: 11 pt para párrafos/títulos, celdas optimizadas (9.5-10 pt) para ajuste milimétrico.
- Extensión física: EXACTAMENTE 1 PÁGINA FÍSICA A4 (verificado con fitz/PyMuPDF).
"""

import os
import sys
import subprocess
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DELIVERABLES_DIR = os.path.join(BASE_DIR, "docs", "deliverables")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo_unsa.png")
DIAGRAM_PATH = os.path.join(ASSETS_DIR, "arquitectura_agente_pims.png")
OUTPUT_DOCX = os.path.join(DELIVERABLES_DIR, "entregable_tif_ec2_agente_consentimiento.docx")
OUTPUT_PDF = os.path.join(DELIVERABLES_DIR, "entregable_tif_ec2_agente_consentimiento.pdf")

def set_cell_margins(cell, top=25, bottom=25, left=50, right=50):
    """Establece márgenes internos de una celda en DXA (1 pt = 20 dxa)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'  <w:top w:w="{top}" w:type="dxa"/>'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'  <w:left w:w="{left}" w:type="dxa"/>'
        f'  <w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex="F0F0F0"):
    """Establece fondo neutro/claro a una celda."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_table_borders(table, color="000000", sz="4", val="single"):
    """Configura bordes nítidos para una tabla."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def set_run_font(run, font_name="Times New Roman", size_pt=11.0, bold=False, italic=False, color_rgb=(0,0,0)):
    """Aplica formato estricto a un run de texto."""
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)
    rPr = run._r.get_or_add_rPr()
    rFonts = parse_xml(
        f'<w:rFonts {nsdecls("w")} w:ascii="{font_name}" w:hAnsi="{font_name}" w:cs="{font_name}" w:eastAsia="{font_name}"/>'
    )
    rPr.append(rFonts)

def build_docx(tuning_params):
    doc = Document()
    
    # Configuración de página A4
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(tuning_params.get("top_margin", 0.8))
    section.bottom_margin = Cm(tuning_params.get("bottom_margin", 0.8))
    section.left_margin = Cm(tuning_params.get("side_margin", 1.2))
    section.right_margin = Cm(tuning_params.get("side_margin", 1.2))
    section.header_distance = Cm(0.3)
    section.footer_distance = Cm(0.3)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    
    # ==================== ENCABEZADO INSTITUCIONAL ====================
    header_table = doc.add_table(rows=1, cols=2)
    header_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_table.autofit = False
    
    header_table.columns[0].width = Cm(3.4)
    header_table.columns[1].width = Cm(15.2)
    row = header_table.rows[0]
    cell_logo = row.cells[0]
    cell_data = row.cells[1]
    cell_logo.width = Cm(3.4)
    cell_data.width = Cm(15.2)
    cell_logo.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    cell_data.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    
    set_cell_margins(cell_logo, top=0, bottom=0, left=0, right=15)
    set_cell_margins(cell_data, top=0, bottom=0, left=25, right=0)
    
    tblPr = header_table._tbl.tblPr
    tblBorders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="none"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:bottom w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'  <w:insideH w:val="none"/>'
        f'  <w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(tblBorders)
    
    # Inserción de Logo UNSA
    p_logo = cell_logo.paragraphs[0]
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(0)
    p_logo.paragraph_format.line_spacing = 1.0
    run_logo = p_logo.add_run()
    run_logo.add_picture(LOGO_PATH, width=Cm(tuning_params.get("logo_width", 3.2)))
    
    # Datos Institucionales e Integrantes EXACTOS
    p_data = cell_data.paragraphs[0]
    p_data.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_data.paragraph_format.space_before = Pt(0)
    p_data.paragraph_format.space_after = Pt(0)
    p_data.paragraph_format.line_spacing = 1.02
    
    r1 = p_data.add_run("UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA\n")
    set_run_font(r1, size_pt=11.0, bold=True)
    
    r2 = p_data.add_run("Facultad de Ingeniería de Producción y Servicios · Escuela Profesional de Ingeniería de Sistemas\n")
    set_run_font(r2, size_pt=9.5, bold=False)
    
    r3 = p_data.add_run("Auditoría de Sistemas · Grupo B (Grupo B7) · TIF - Evaluación Continua 2 (EC2 - 90%)\n")
    set_run_font(r3, size_pt=9.5, bold=True)
    
    r4 = p_data.add_run("Integrantes: ")
    set_run_font(r4, size_pt=9.0, bold=True)
    r5 = p_data.add_run("1. Alfonso Huacasi Sebastian Alejandro   ·   2. Marquez Herrera Marco Antonio\n")
    set_run_font(r5, size_pt=9.0, bold=False)
    r6 = p_data.add_run("                      3. Huisa Perez Willy Alexander   ·   4. Ayamamani Añasco Francis Willian")
    set_run_font(r6, size_pt=9.0, bold=False)

    # Línea divisoria formal
    p_div = doc.add_paragraph()
    p_div.paragraph_format.space_before = Pt(tuning_params.get("div_before", 2))
    p_div.paragraph_format.space_after = Pt(tuning_params.get("div_after", 3))
    p_div.paragraph_format.line_spacing = 1.0
    p_div_border = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="1" w:color="000000"/></w:pBdr>')
    p_div._p.get_or_add_pPr().append(p_div_border)

    # ==================== IDENTIFICACIÓN DEL AGENTE Y ALCANCE ====================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    p_title.paragraph_format.line_spacing = 1.0
    r_tit = p_title.add_run("AGENTE DE CONSENTIMIENTO PIMS (ISO/IEC 27701:2025 & LEY N.° 29733)")
    set_run_font(r_tit, size_pt=12.0, bold=True)

    p_scope = doc.add_paragraph()
    p_scope.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_scope.paragraph_format.space_before = Pt(0)
    p_scope.paragraph_format.space_after = Pt(tuning_params.get("scope_after", 3))
    p_scope.paragraph_format.line_spacing = 1.05
    
    r_sc1 = p_scope.add_run("Rol y Alcance Exclusivo: ")
    set_run_font(r_sc1, size_pt=10.0, bold=True)
    r_sc2 = p_scope.add_run(
        "Asegurar la licitud en la recopilación de datos personales, obtención de consentimiento informado y expreso, "
        "determinación determinística de exigencia por proceso universitario (SÍ/NO para prevenir sobre-consentimiento) "
        "y auditoría de cláusulas de privacidad en acuerdos DPA con terceros encargados.\n"
    )
    set_run_font(r_sc2, size_pt=10.0, bold=False)
    r_sc3 = p_scope.add_run("Fronteras y Delimitación Estricta: ")
    set_run_font(r_sc3, size_pt=10.0, bold=True)
    r_sc4 = p_scope.add_run(
        "No modela flujos BPMN (Proc.), no audita contratos laborales ni RRHH (Doc.), no evalúa riesgos de red o TI (Riesgos), "
        "ni administra cronogramas anuales de SGSI (Auditoría)."
    )
    set_run_font(r_sc4, size_pt=10.0, bold=False)

    # ==================== DIAGRAMA DE ARQUITECTURA ====================
    p_diag_tit = doc.add_paragraph()
    p_diag_tit.paragraph_format.space_before = Pt(tuning_params.get("diag_tit_before", 2))
    p_diag_tit.paragraph_format.space_after = Pt(1)
    p_diag_tit.paragraph_format.line_spacing = 1.0
    r_dt = p_diag_tit.add_run("1. Arquitectura del Agente: Pipeline Tripartito de Auditoría Preventiva")
    set_run_font(r_dt, size_pt=11.0, bold=True)

    p_diag = doc.add_paragraph()
    p_diag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_diag.paragraph_format.space_before = Pt(0)
    p_diag.paragraph_format.space_after = Pt(tuning_params.get("diag_after", 3))
    p_diag.paragraph_format.line_spacing = 1.0
    r_diag = p_diag.add_run()
    r_diag.add_picture(DIAGRAM_PATH, width=Cm(tuning_params.get("diag_width", 18.5)))

    # ==================== MATRIZ DE TRAZABILIDAD Y REGLAS ====================
    p_tab_tit = doc.add_paragraph()
    p_tab_tit.paragraph_format.space_before = Pt(tuning_params.get("tab_tit_before", 2))
    p_tab_tit.paragraph_format.space_after = Pt(1)
    p_tab_tit.paragraph_format.line_spacing = 1.0
    r_tt = p_tab_tit.add_run("2. Matriz de Trazabilidad Normativa y Compuerta de Auditoría (18 Reglas)")
    set_run_font(r_tt, size_pt=11.0, bold=True)

    matrix_data = [
        # Encabezado
        ("Control ISO/IEC 27701:2025", "Ley N.° 29733 (LPDP)", "Reglas AudiCode", "Criterio Técnico y Veredicto de Auditoría"),
        # Fila 1
        ("7.2.1 / A.1.2.2 - A.1.2.3\n(Finalidad y Licitud)", "Arts. 12, 13.1, 14\n(Finalidad y Excepciones)", "R-001, R-002,\nR-016", "Determina base legal; rechaza finalidades ambiguas. Previene sobre-consentimiento en matrícula regular (Art. 14). [BLOQUEADO / ADVERTENCIA]"),
        # Fila 2
        ("7.2.2, 7.2.3 / A.1.2.4, A.1.2.5\n(Obtención y Registro)", "Arts. 13.2 - 13.5\n(Libre, Expreso, Escrito)", "R-003, R-008,\nR-010, R-011", "Prohíbe casillas premarcadas (opt-out). Exige consentimiento expreso por escrito para biometría en comedor/asistencia. [BLOQUEADO]"),
        # Fila 3
        ("7.2.4 / A.1.3.3 - A.1.3.4\n(Deber de Información)", "Art. 18\n(Información Previa)", "R-006, R-014,\nR-018", "Audita 6 elementos mínimos en Avisos de Privacidad (identidad, finalidad, destinatarios, banco, consecuencias, ARCO). [OBSERVADO]"),
        # Fila 4
        ("7.2.2 / A.1.2.4\n(Menores de Edad)", "D.S. 003-2013 Art. 27\n(Patria Potestad/Tutela)", "R-007", "Bloquea de forma automática registros de postulantes <14 años sin DNI ni acreditación expresa del padre o tutor. [BLOQUEADO]"),
        # Fila 5
        ("7.2.7, 8.2.1 / Tabla A.2\n(Terceros y Encargados)", "Art. 21\n(Seguridad y Confidencialidad)", "R-015", "Audita contratos DPA de servicios externos/cloud: valida 8 cláusulas (subencargo, notificación de brechas, auditoría). [BLOQUEADO]"),
        # Fila 6
        ("7.2.8 / A.1.3.5, A.1.4.8\n(Revocación e Integridad)", "Art. 13.6, Art. 18\n(Revocación Libre/Gratuita)", "R-004, R-005,\nR-009, R-013, R-017", "Garantiza revocación simétrica y no gravosa. Verificación de hash SHA-256 e inmutabilidad en libro ce_consent_ledger. [CONFORME]"),
    ]

    col_widths = [Cm(3.6), Cm(3.3), Cm(2.4), Cm(9.3)]  # Total = 18.6 cm
    table = doc.add_table(rows=len(matrix_data), cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table, color="000000", sz="4", val="single")

    cell_pad_top = tuning_params.get("cell_pad_top", 10)
    cell_pad_bot = tuning_params.get("cell_pad_bot", 10)
    cell_font_size = tuning_params.get("cell_font_size", 9.4)

    for i, row_data in enumerate(matrix_data):
        row = table.rows[i]
        is_header = (i == 0)
        for j, text in enumerate(row_data):
            cell = row.cells[j]
            cell.width = col_widths[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=cell_pad_top, bottom=cell_pad_bot, left=40, right=40)
            
            if is_header:
                set_cell_shading(cell, "EAEAEA")
            
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (j < 3 and not is_header) else (WD_ALIGN_PARAGRAPH.CENTER if is_header else WD_ALIGN_PARAGRAPH.LEFT)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.02
            
            run = p.add_run(text)
            set_run_font(run, size_pt=(cell_font_size + 0.3 if is_header else cell_font_size), bold=is_header)

    # ==================== PARÁMETROS DE DESPLIEGUE Y ACCESO ====================
    p_dep_tit = doc.add_paragraph()
    p_dep_tit.paragraph_format.space_before = Pt(tuning_params.get("dep_tit_before", 2))
    p_dep_tit.paragraph_format.space_after = Pt(1)
    p_dep_tit.paragraph_format.line_spacing = 1.0
    r_dpt = p_dep_tit.add_run("3. Parámetros de Despliegue, Endpoints y Acceso Local")
    set_run_font(r_dpt, size_pt=11.0, bold=True)

    p_dep = doc.add_paragraph()
    p_dep.paragraph_format.space_before = Pt(0)
    p_dep.paragraph_format.space_after = Pt(0)
    p_dep.paragraph_format.line_spacing = 1.03
    
    r_dp1 = p_dep.add_run("• Despliegue Dual Sincronizado: ")
    set_run_font(r_dp1, size_pt=9.5, bold=True)
    r_dp2 = p_dep.add_run("GESTITEL (http://localhost:8000 · Copiloto de consentimiento embebido) | AudiCode PIMS (http://localhost:7000 · Workspace forense standalone).\n")
    set_run_font(r_dp2, size_pt=9.5, bold=False)
    
    r_dp3 = p_dep.add_run("• Endpoints de Auditoría Preventiva: ")
    set_run_font(r_dp3, size_pt=9.5, bold=True)
    r_dp4 = p_dep.add_run("/api/ce/audit/document (inspección PDF/DOCX de avisos y DPAs) | /api/ce/import/{kind} (ingestión masiva Excel) | /api/v1/gestitel/chat (asistente).\n")
    set_run_font(r_dp4, size_pt=9.5, bold=False)

    r_dp5 = p_dep.add_run("• Evidencia e Inmutabilidad: ")
    set_run_font(r_dp5, size_pt=9.5, bold=True)
    r_dp6 = p_dep.add_run("Base SQLite en audicode/data/db/consent.db con libro mayor criptográfico SHA-256 (ce_consent_ledger) y trazabilidad completa de revocación.")
    set_run_font(r_dp6, size_pt=9.5, bold=False)

    doc.save(OUTPUT_DOCX)
    print(f"DOCX guardado en {OUTPUT_DOCX}")

def convert_to_pdf(docx_path, out_dir):
    cmd = [
        "libreoffice",
        "--headless",
        "--convert-to", "pdf",
        "--outdir", out_dir,
        docx_path
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Error en LibreOffice: {res.stderr}")
    pdf_name = os.path.splitext(os.path.basename(docx_path))[0] + ".pdf"
    return os.path.join(out_dir, pdf_name)

def audit_page_count(pdf_path):
    import fitz  # PyMuPDF
    doc = fitz.open(pdf_path)
    count = doc.page_count
    doc.close()
    return count

def main():
    print("Iniciando generación y calibración de entregable de 1 hoja...")
    
    tuning = {
        "top_margin": 0.8,
        "bottom_margin": 0.8,
        "side_margin": 1.2,
        "logo_width": 3.2,
        "div_before": 2,
        "div_after": 2,
        "scope_after": 2,
        "diag_tit_before": 2,
        "diag_after": 2,
        "diag_width": 18.5,
        "tab_tit_before": 2,
        "cell_pad_top": 10,
        "cell_pad_bot": 10,
        "cell_font_size": 9.4,
        "dep_tit_before": 2
    }
    
    max_attempts = 5
    for attempt in range(1, max_attempts + 1):
        print(f"\n--- Intento {attempt} ---")
        build_docx(tuning)
        pdf_path = convert_to_pdf(OUTPUT_DOCX, BASE_DIR)
        pages = audit_page_count(pdf_path)
        print(f"Páginas generadas en el PDF: {pages}")
        
        if pages == 1:
            print("¡ÉXITO TOTAL! El documento tiene EXACTAMENTE 1 PÁGINA FÍSICA A4.")
            break
        elif pages > 1:
            print("El documento excedió 1 página. Ajustando parámetros de espaciado y márgenes...")
            tuning["top_margin"] = max(0.6, tuning["top_margin"] - 0.1)
            tuning["bottom_margin"] = max(0.6, tuning["bottom_margin"] - 0.1)
            tuning["diag_width"] = max(16.0, tuning["diag_width"] - 0.6)
            tuning["cell_pad_top"] = max(6, tuning["cell_pad_top"] - 2)
            tuning["cell_pad_bot"] = max(6, tuning["cell_pad_bot"] - 2)
            tuning["cell_font_size"] = max(8.0, tuning["cell_font_size"] - 0.3)
            tuning["div_after"] = 1
            tuning["scope_after"] = 1
            tuning["diag_after"] = 1
    else:
        print("ADVERTENCIA: No se logró 1 página exacta en los intentos predeterminados.")
        sys.exit(1)

if __name__ == "__main__":
    main()
