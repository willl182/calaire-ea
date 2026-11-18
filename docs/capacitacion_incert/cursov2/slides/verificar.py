#!/usr/bin/env python3
"""Verifica la estructura Markdown y los PPTX generados para M1 y M2."""

from __future__ import annotations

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
        return "".join(plain(item) for item in value)
    if not isinstance(value, dict):
        return ""
    kind, content = value.get("t"), value.get("c")
    if kind == "Str":
        return content
    if kind in ("Space", "SoftBreak", "LineBreak"):
        return " "
    if kind in ("Math", "Code"):
        return content[1]
    if kind == "CodeBlock":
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


def parse_slides(md):
    doc = json.loads(
        subprocess.check_output(
            ["pandoc", str(md), f"--from={PANDOC_FROM}", "--to=json"]
        )
    )
    slides = []
    title = normalized(plain(doc["meta"].get("title", {})))
    if title:
        slides.append({"level": 0, "title": title, "body": [], "notes": []})

    current = None
    for block in doc["blocks"]:
        if block["t"] == "Header" and block["c"][0] in (1, 2):
            current = {
                "level": block["c"][0],
                "title": normalized(plain(block["c"][2])),
                "body": [],
                "notes": [],
            }
            slides.append(current)
        elif block["t"] == "Div" and "notes" in block["c"][0][1]:
            assert current is not None, "Notas sin diapositiva"
            current["notes"].append(block)
        else:
            assert current is not None, "Contenido anterior a la primera diapositiva"
            current["body"].append(block)
    return slides


def verify_markdown(md):
    slides = parse_slides(md)
    assert slides and slides[0]["level"] == 0, f"{md.name}: falta portada YAML"

    word_counts = []
    math_count = 0
    content_count = 0
    section_count = 0
    notes_count = 0

    for number, slide in enumerate(slides, 1):
        label = f"{md.name}, diapositiva {number}"
        assert len(slide["title"]) <= 65, f"{label}: título mayor de 65 caracteres"

        if slide["level"] == 0:
            assert not slide["body"], f"{label}: contenido inesperado en portada"
            continue
        if slide["level"] == 1:
            section_count += 1
            assert not slide["body"], f"{label}: separador de sección con contenido"
            continue

        content_count += 1
        assert len(slide["body"]) == 1, (
            f"{label}: se requiere exactamente una unidad visible"
        )
        block = slide["body"][0]
        assert block["t"] in ("Para", "CodeBlock"), (
            f"{label}: usar un párrafo, ecuación o esquema único; se obtuvo {block['t']}"
        )
        words = len(plain(slide["body"]).split())
        assert 0 < words <= 75, f"{label}: {words} palabras"
        word_counts.append(words)
        if block["t"] == "Para":
            visible_text = plain(without_math(slide["body"]))
            assert not re.search(r"\\(?:[A-Za-z]+|[,;!])", visible_text), (
                f"{label}: comando LaTeX fuera de una ecuación"
            )
        if slide["notes"]:
            notes_count += 1
        math_count += sum(
            node.get("t") == "Math" and node["c"][0].get("t") == "DisplayMath"
            for node in walk(slide["body"])
        )

    exercise = [
        i for i, slide in enumerate(slides, 1)
        if slide["level"] == 1 and slide["title"] == "Ejercicio"
    ]
    solutions = [
        i for i, slide in enumerate(slides, 1)
        if slide["level"] == 1 and slide["title"] == "Solucionario"
    ]
    assert len(exercise) == 1 and len(solutions) == 1, (
        f"{md.name}: debe existir una sección Ejercicio y una Solucionario"
    )
    assert exercise[0] < solutions[0], f"{md.name}: orden ejercicio/solucionario"

    return {
        "slides": slides,
        "content_count": content_count,
        "section_count": section_count,
        "notes_count": notes_count,
        "max_words": max(word_counts),
        "math_count": math_count,
        "exercise": exercise[0],
        "solution": solutions[0],
    }


def slide_xml_names(zipped):
    return sorted(
        (
            name
            for name in zipped.namelist()
            if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)
        ),
        key=lambda name: int(re.search(r"slide(\d+)\.xml", name)[1]),
    )


def shape_text(root):
    title_nodes = []
    body_text = []
    for shape in root.findall(".//p:sp", NS):
        placeholder = shape.find(".//p:ph", NS)
        if placeholder is None:
            continue
        placeholder_type = placeholder.get("type")
        texts = [node.text or "" for node in shape.findall(".//a:t", NS)]
        if placeholder_type in ("title", "ctrTitle"):
            title_nodes.extend(texts)
        elif placeholder_type not in ("dt", "ftr", "sldNum"):
            body_text.extend(texts)
    return normalized("".join(title_nodes)), normalized("".join(body_text))


def verify_pptx(md, summary):
    pptx = md.with_suffix(".pptx")
    slides = summary["slides"]
    with ZipFile(pptx) as zipped:
        assert zipped.testzip() is None, f"{pptx.name}: PPTX corrupto"
        for name in zipped.namelist():
            if name.endswith((".xml", ".rels")):
                ET.fromstring(zipped.read(name))

        names = slide_xml_names(zipped)
        assert len(names) == len(slides), (
            f"{pptx.name}: MD={len(slides)}, PPTX={len(names)}"
        )

        formulas = 0
        for index, name in enumerate(names):
            root = ET.fromstring(zipped.read(name))
            title, body = shape_text(root)
            expected = slides[index]
            assert title == expected["title"], (
                f"{pptx.name}, diapositiva {index + 1}: título distinto: {title!r}"
            )
            math_nodes = [
                node for node in walk(expected["body"]) if node.get("t") == "Math"
            ]
            expected_formulas = sum(
                node["c"][0].get("t") == "DisplayMath" for node in math_nodes
            )
            if expected["level"] == 2 and not math_nodes:
                expected_body = normalized(plain(expected["body"]))
                assert body == expected_body, (
                    f"{pptx.name}, diapositiva {index + 1}: texto visible distinto"
                )
            slide_formulas = len(root.findall(".//m:oMath", NS))
            if expected_formulas:
                assert body, (
                    f"{pptx.name}, diapositiva {index + 1}: ecuación sin contenido visible"
                )
            formulas += slide_formulas

        size = ET.fromstring(zipped.read("ppt/presentation.xml")).find("p:sldSz", NS)
        assert abs(int(size.get("cx")) / int(size.get("cy")) - 16 / 9) < 0.001, (
            f"{pptx.name}: formato distinto de 16:9"
        )

    return formulas


def verify(md):
    summary = verify_markdown(md)
    formulas = verify_pptx(md, summary)
    return {
        "documento": md.name,
        "diapositivas": len(summary["slides"]),
        "portadas": 1,
        "separadores": summary["section_count"],
        "diapositivas_de_contenido": summary["content_count"],
        "ejercicio_desde": summary["exercise"],
        "solucionario_desde": summary["solution"],
        "max_palabras_unidad_visible": summary["max_words"],
        "diapositivas_con_notas": summary["notes_count"],
        "expresiones_matematicas": summary["math_count"],
        "expresiones_office_math": formulas,
        "resultado": "OK",
    }


def main():
    results = [
        verify(HERE / name)
        for name in ("M1_trazabilidad_slides.md", "M2_modelo_medicion_slides.md")
    ]

    c_t, c_p = 100 / 298.15, -100 / 101.325
    u_t, u_p = abs(c_t) * 0.15, abs(c_p) * 0.05
    assert round(c_t, 3) == 0.335 and round(c_p, 3) == -0.987
    assert round(u_t, 4) == 0.0503 and round(u_p, 5) == 0.04935

    report = {
        "documentos": results,
        "recalculo_M2": {
            "c_T": c_t,
            "c_P": c_p,
            "u_T": u_t,
            "u_P": u_p,
            "diferencia": u_t - u_p,
            "razon": u_t / u_p,
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
