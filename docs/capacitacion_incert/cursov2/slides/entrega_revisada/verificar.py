#!/usr/bin/env python3
"""Verifica los Markdown y PPTX con Pandoc y la biblioteca estándar de Python."""

import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PANDOC_FROM = "markdown+tex_math_dollars+tex_math_single_backslash+fenced_divs"
NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
}


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def plain(value):
    if isinstance(value, list):
        return "".join(plain(v) for v in value)
    if not isinstance(value, dict):
        return ""
    kind, content = value.get("t"), value.get("c")
    if kind == "Str":
        return content
    if kind in ("Space", "SoftBreak", "LineBreak"):
        return " "
    if kind in ("Math", "Code"):
        return content[1]
    if kind in ("Link", "Image", "Span"):
        return plain(content[1])
    return plain(content)


def without_math(value):
    if isinstance(value, dict):
        if value.get("t") == "Math":
            return {"t": "Str", "c": ""}
        return {key: without_math(child) for key, child in value.items()}
    if isinstance(value, list):
        return [without_math(child) for child in value]
    return value


def normalized(text):
    return " ".join(text.split())


def module_objective_count(module):
    """Count numbered objectives in section 2 of the authoritative module."""
    source = HERE.parent.parent / "modulos" / {
        "M1": "M1_trazabilidad", "M2": "M2_modelo_medicion",
        "M3": "M3_conceptos_gum", "M4": "M4_presupuesto_analizador",
        "M5": "M5_patrones_transferencia", "M6": "M6_no_nox_quimioluminiscencia",
        "M7": "M7_taller",
    }[module]
    source = source.with_suffix(".md")
    assert source.is_file(), f"Falta módulo fuente para {module}: {source}"
    text = source.read_text(encoding="utf-8")
    match = re.search(r"(?ms)^##\s+2\b.*?\n(.*?)(?=^##\s|\Z)", text)
    assert match, f"Falta sección 2 de objetivos en {source.name}"
    return len(re.findall(r"(?m)^\s*\d+[.)]\s+", match.group(1)))


def verify_docx(md, slides, math_count, note_math_count):
    """Check the DOCX package, headings, notes, visible text and OMML."""
    docx = md.with_suffix(".docx")
    assert docx.is_file(), f"Falta DOCX para {md.name}"
    with ZipFile(docx) as z:
        assert z.testzip() is None, "DOCX corrupto"
        names = z.namelist()
        assert "word/document.xml" in names, "DOCX sin word/document.xml"
        assert "[Content_Types].xml" in names, "DOCX sin [Content_Types].xml"
        for name in names:
            if name.endswith((".xml", ".rels")):
                ET.fromstring(z.read(name))
        root = ET.fromstring(z.read("word/document.xml"))
        heading_titles = []
        paragraphs = []
        for paragraph in root.findall(".//w:p", NS):
            style = paragraph.find("./w:pPr/w:pStyle", NS)
            text = "".join(node.text or "" for node in paragraph.findall(".//w:t", NS))
            paragraphs.append(normalized(text))
            if style is not None and style.get("{%(w)s}val" % NS) in ("Heading2", "heading 2"):
                heading_titles.append(normalized(text))
        assert heading_titles == [normalized(slide["title"]) for slide in slides], (
            f"Encabezados distintos en {docx.name}"
        )
        document_text = " ".join(paragraphs)
        for number, slide in enumerate(slides, 1):
            expected = normalized(plain(without_math(slide["body"])))
            assert any(expected == paragraph or expected in paragraph for paragraph in paragraphs), (
                f"Texto perdido en DOCX, slide {number}"
            )
            note_text = normalized(plain(slide["notes"]))
            assert note_text and note_text in document_text, (
                f"Notas perdidas en DOCX, slide {number}"
            )
        formulas = len(root.findall(".//m:oMath", NS))
        expected_formulas = math_count + note_math_count
        assert formulas == expected_formulas, (
            f"Ecuaciones DOCX: MD={expected_formulas}, DOCX={formulas}"
        )
    return {"docx": docx.name, "ecuaciones_editables": formulas}


def verify(md):
    doc = json.loads(subprocess.check_output([
        "pandoc", str(md), f"--from={PANDOC_FROM}", "--to=json",
        "--fail-if-warnings",
    ]))
    assert not doc["meta"].get("title"), "No usar portada automática"
    slides = []
    for block in doc["blocks"]:
        if block["t"] == "Header":
            assert block["c"][0] == 2, "Cada diapositiva debe comenzar con ##"
            slides.append({"title": plain(block["c"][2]), "body": [], "notes": []})
        elif block["t"] == "Div" and "notes" in block["c"][0][1]:
            assert slides, "Notas sin diapositiva"
            slides[-1]["notes"].append(block)
        else:
            assert slides, "Contenido anterior a la primera diapositiva"
            slides[-1]["body"].append(block)
    assert slides, "Documento sin diapositivas"
    word_counts, math_count = [], 0
    for number, slide in enumerate(slides, 1):
        label = f"{md.name}, diapositiva {number}"
        assert len(slide["title"]) <= 65, f"{label}: título mayor de 65 caracteres"
        assert len(slide["body"]) == 1 and slide["body"][0]["t"] == "Para", (
            f"{label}: se requiere exactamente un párrafo visible"
        )
        words = len(plain(slide["body"]).split())
        assert 0 < words <= 75, f"{label}: {words} palabras"
        word_counts.append(words)
        visible_text = plain(without_math(slide["body"]))
        assert not re.search(r"\\(?:[A-Za-z]+|[,;!])", visible_text), (
            f"{label}: comando LaTeX fuera de una ecuación"
        )
        assert slide["notes"], f"{label}: falta nota con fuente"
        links = [n for n in walk(slide["notes"]) if n.get("t") == "Link"]
        assert links, f"{label}: falta enlace a fuente"
        for link in links:
            target = link["c"][2][0].split("#")[0]
            if target and "://" not in target:
                assert (md.parent / target).is_file(), f"{label}: enlace roto {target}"
        math_count += sum(n.get("t") == "Math" for n in walk(slide["body"]))
    exercise = [i for i, s in enumerate(slides, 1) if s["title"].startswith("Ejercicio")]
    answers = [i for i, s in enumerate(slides, 1) if s["title"].startswith("Solucionario")]
    assert exercise and answers and max(exercise) < min(answers), "Orden ejercicio/solucionario"
    objectives = [i for i, s in enumerate(slides, 1) if s["title"].startswith("Objetivo ")]
    assert objectives == list(range(2, len(objectives) + 2)), (
        f"{md.name}: objetivos deben abrir el módulo en orden"
    )

    pptx = md.with_suffix(".pptx")
    with ZipFile(pptx) as z:
        assert z.testzip() is None, "PPTX corrupto"
        for name in z.namelist():
            if name.endswith((".xml", ".rels")):
                ET.fromstring(z.read(name))
        slide_names = sorted(
            (n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
            key=lambda n: int(re.search(r"slide(\d+)\.xml", n)[1]),
        )
        assert len(slide_names) == len(slides), "Diferencia de cantidad MD/PPTX"
        formulas = 0
        for i, name in enumerate(slide_names):
            root = ET.fromstring(z.read(name))
            # Evaluar el contenido nativo de PowerPoint; el fallback es una
            # representación alternativa del mismo párrafo, no otro slide.
            for parent in root.iter():
                for child in list(parent):
                    if child.tag == "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback":
                        assert child.findall(".//a:t", NS), "Fallback vacío"
                        parent.remove(child)
            title_nodes = []
            body_text = []
            for shape in root.findall(".//p:sp", NS):
                ph = shape.find(".//p:ph", NS)
                if ph is not None and ph.get("type") in ("title", "ctrTitle"):
                    title_nodes = shape.findall(".//a:t", NS)
                elif ph is not None and ph.get("type") not in ("dt", "ftr", "sldNum"):
                    body_text.extend(n.text or "" for n in shape.findall(".//a:t", NS))
            title = "".join(n.text or "" for n in title_nodes)
            assert title == slides[i]["title"], f"Título distinto en PPTX {i+1}: {title}"
            expected = normalized(plain(without_math(slides[i]["body"])))
            assert normalized("".join(body_text)) == expected, f"Texto distinto en PPTX {i+1}"
            slide_formulas = len(root.findall(".//m:oMath", NS))
            expected_formulas = sum(n.get("t") == "Math" for n in walk(slides[i]["body"]))
            assert slide_formulas == expected_formulas, f"Ecuaciones distintas en slide {i+1}"
            formulas += slide_formulas
        note_names = [n for n in z.namelist() if re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", n)]
        assert len(note_names) == len(slides), "Notas faltantes en PPTX"
        assert formulas == math_count, f"Ecuaciones: MD={math_count}, PPTX={formulas}"
        size = ET.fromstring(z.read("ppt/presentation.xml")).find("p:sldSz", NS)
        assert abs(int(size.get("cx"))/int(size.get("cy")) - 16/9) < 0.001
    docx_report = None
    if md.name.startswith(("M3_", "M4_", "M5_", "M6_", "M7_")):
        note_math_count = sum(n.get("t") == "Math" for s in slides for n in walk(s["notes"]))
        docx_report = verify_docx(md, slides, math_count, note_math_count)
    report = {
        "documento": md.name,
        "diapositivas": len(slides),
        "ejercicio": [min(exercise), max(exercise)],
        "solucionario": [min(answers), max(answers)],
        "objetivos": len(objectives),
        "max_palabras_parrafo": max(word_counts),
        "notas": len(note_names),
        "ecuaciones_editables": formulas,
        "ecuaciones_notas": note_math_count if docx_report else 0,
        "resultado": "OK",
    }
    if docx_report:
        report["docx"] = docx_report
    return report


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--modules", nargs="+", choices=("M1", "M2", "M3", "M4", "M5", "M6", "M7"),
        metavar="M1", help="módulos a validar (por defecto M3–M7)",
    )
    args = parser.parse_args()
    stems = {
        "M1": "M1_trazabilidad_slides", "M2": "M2_modelo_medicion_slides",
        "M3": "M3_conceptos_gum_slides", "M4": "M4_presupuesto_analizador_slides",
        "M5": "M5_patrones_transferencia_slides", "M6": "M6_no_nox_quimioluminiscencia_slides",
        "M7": "M7_taller_slides",
    }
    selected = tuple(args.modules or ("M3", "M4", "M5", "M6", "M7"))
    results = []
    for module in selected:
        md = HERE / f"{stems[module]}.md"
        if not md.exists():
            if args.modules is not None:
                raise SystemExit(f"Módulo seleccionado sin Markdown: {md}")
            print(f"Omitido {module}: aún no existe {md.name}")
            continue
        results.append(verify(md))
    # La selección puede anticipar documentos que todavía están en redacción;
    # se informa el conjunto disponible sin bloquear la validación parcial.
    available = (m for m in selected if (HERE / f"{stems[m]}.md").exists())
    for module, result in zip(available, results):
        expected = module_objective_count(module)
        assert result["objetivos"] == expected, (
            f"Objetivos de {module}: slides={result['objetivos']}, módulo={expected}"
        )
    # Recalcular con los datos originales, sin depender del redondeo del texto.
    c_t, c_p = 100 / 298.15, -100 / 101.325
    u_t, u_p = abs(c_t) * 0.15, abs(c_p) * 0.05
    assert round(c_t, 3) == 0.335 and round(c_p, 3) == -0.987
    assert round(u_t, 4) == 0.0503 and round(u_p, 5) == 0.04935
    sabio = [0.6, 1 / (3 ** 0.5), 2 / (3 ** 0.5), 1.2 / (3 ** 0.5)]
    sabio_total = sum(value * value for value in sabio) ** 0.5
    assert abs(sabio_total - 1.5832456) < 1e-7
    report = {"documentos": results, "recalculo_M2": {
        "c_T": c_t, "c_P": c_p, "u_T": u_t, "u_P": u_p,
        "diferencia": u_t-u_p, "razon": u_t/u_p,
    }, "recalculo_M3_Sabio": {
        "componentes_ppb": sabio, "total_ppb": sabio_total,
    }}
    report["documentos"] = results
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
