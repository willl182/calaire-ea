"""Conserva OMML editable y añade texto matemático para lectores sin a14:m.

PowerPoint utiliza mc:Choice; LibreOffice puede utilizar mc:Fallback.
El fallback es texto Unicode con notación lineal, no una imagen ni un reemplazo
de la ecuación original. El conversor falla ante construcciones no soportadas.
"""

from copy import deepcopy
import io
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
A14 = "http://schemas.microsoft.com/office/drawing/2010/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
for prefix, uri in (("p", P), ("a", A), ("m", M), ("a14", A14), ("r", R)):
    ET.register_namespace(prefix, uri)

SUPER = dict(zip("0123456789+-−=()in", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁱⁿ"))
SUB = dict(zip("0123456789+-−=()aehijklmnoprstuvx", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ"))


def script(text, mapping, marker):
    if text and all(char in mapping for char in text):
        return "".join(mapping[c] for c in text)
    return marker + (text if len(text) == 1 else "(" + text + ")")


def math_text(node):
    if node is None:
        return ""
    tag = node.tag.rsplit("}", 1)[-1]
    if tag.endswith("Pr") or tag in ("sty", "degHide"):
        return ""
    if tag in ("chr", "begChr", "endChr", "sepChr"):
        return node.get(f"{{{M}}}val", node.get("val", ""))
    if tag == "t":
        return node.text or ""
    if tag in ("oMath", "r", "e", "sub", "sup", "deg", "num", "den", "lim", "fName", "borderBox", "box"):
        return "".join(math_text(child) for child in node)
    if tag in ("sSub", "sSup", "sSubSup"):
        base = math_text(node.find(f"{{{M}}}e"))
        if tag in ("sSub", "sSubSup"):
            base += script(math_text(node.find(f"{{{M}}}sub")), SUB, "_")
        if tag in ("sSup", "sSubSup"):
            base += script(math_text(node.find(f"{{{M}}}sup")), SUPER, "^")
        return base
    if tag == "rad":
        degree = node.find(f"{{{M}}}deg")
        degree_text = math_text(degree) if degree is not None else ""
        prefix = script(degree_text, SUPER, "^") if degree_text else ""
        return prefix + "√(" + math_text(node.find(f"{{{M}}}e")) + ")"
    if tag == "f":
        return "(" + math_text(node.find(f"{{{M}}}num")) + ")/(" + math_text(node.find(f"{{{M}}}den")) + ")"
    if tag == "nary":
        operator = "∑"
        props = node.find(f"{{{M}}}naryPr")
        if props is not None:
            char = props.find(f"{{{M}}}chr")
            if char is not None:
                operator = math_text(char) or operator
        return operator + math_text(node.find(f"{{{M}}}sub")) + math_text(node.find(f"{{{M}}}sup")) + math_text(node.find(f"{{{M}}}e"))
    if tag == "bar":
        content = math_text(node.find(f"{{{M}}}e"))
        return content + "̄" if len(content) == 1 else "¯(" + content + ")"
    if tag == "acc":
        props = node.find(f"{{{M}}}accPr")
        char = props.find(f"{{{M}}}chr") if props is not None else None
        accent = math_text(char) if char is not None else ""
        if accent not in ("̄", "¯", "‾", "̂"):
            raise ValueError(f"Acento OMML no soportado en fallback: {accent or '<ausente>'}")
        content = math_text(node.find(f"{{{M}}}e"))
        mark = "̂" if accent == "̂" else "̄"
        return content + mark if len(content) == 1 else ("hat" if accent == "̂" else "bar") + "(" + content + ")"
    if tag == "d":
        props = node.find(f"{{{M}}}dPr")
        begin, end = "(", ")"
        if props is not None:
            b, e = props.find(f"{{{M}}}begChr"), props.find(f"{{{M}}}endChr")
            if b is not None:
                begin = math_text(b)
            if e is not None:
                end = math_text(e)
        return begin + math_text(node.find(f"{{{M}}}e")) + end
    if tag == "groupChr":
        props = node.find(f"{{{M}}}groupChrPr")
        char = props.find(f"{{{M}}}chr") if props is not None else None
        symbol = math_text(char) if char is not None else ""
        if symbol not in ("⏞", "⏟", "⌢", "⌣"):
            raise ValueError(f"Símbolo groupChr OMML no soportado en fallback: {symbol or '<ausente>'}")
        return symbol + math_text(node.find(f"{{{M}}}e"))
    if tag in ("limLow", "limUpp"):
        base = math_text(node.find(f"{{{M}}}e"))
        limit = math_text(node.find(f"{{{M}}}lim"))
        return base + ("_" if tag == "limLow" else "^") + limit
    if tag == "func":
        return "".join(math_text(child) for child in node if child.tag.rsplit("}", 1)[-1] != "funcPr")
    if tag == "eqArr":
        return "; ".join(math_text(child) for child in node if child.tag.rsplit("}", 1)[-1] != "eqArrPr")
    raise ValueError(f"Construcción OMML no soportada en fallback: {tag}")


def math_runs(node, baseline=0, scale=1.0):
    """Genera texto con subíndices/superíndices DrawingML para el fallback."""
    if node is None:
        return []
    tag = node.tag.rsplit("}", 1)[-1]
    if tag.endswith("Pr") or tag in ("sty", "degHide"):
        return []
    if tag in ("chr", "begChr", "endChr", "sepChr"):
        return [(node.get(f"{{{M}}}val", node.get("val", "")), baseline, scale)]
    if tag == "t":
        return [(node.text or "", baseline, scale)]
    if tag in ("oMath", "r", "e", "sub", "sup", "deg", "num", "den", "lim", "fName", "borderBox", "box"):
        return [run for child in node for run in math_runs(child, baseline, scale)]
    if tag in ("sSub", "sSup", "sSubSup"):
        runs = math_runs(node.find(f"{{{M}}}e"), baseline, scale)
        if tag in ("sSub", "sSubSup"):
            runs += math_runs(node.find(f"{{{M}}}sub"), baseline - 25000, scale * 0.7)
        if tag in ("sSup", "sSubSup"):
            runs += math_runs(node.find(f"{{{M}}}sup"), baseline + 35000, scale * 0.7)
        return runs
    if tag == "rad":
        degree = node.find(f"{{{M}}}deg")
        runs = math_runs(degree, baseline + 35000, scale * 0.7) if degree is not None else []
        return runs + [("√(", baseline, scale)] + math_runs(node.find(f"{{{M}}}e"), baseline, scale) + [(")", baseline, scale)]
    if tag == "f":
        return [("(", baseline, scale)] + math_runs(node.find(f"{{{M}}}num"), baseline, scale) + [(")/(", baseline, scale)] + math_runs(node.find(f"{{{M}}}den"), baseline, scale) + [(")", baseline, scale)]
    if tag == "nary":
        operator = "∑"
        props = node.find(f"{{{M}}}naryPr")
        if props is not None:
            char = props.find(f"{{{M}}}chr")
            if char is not None:
                operator = math_text(char) or operator
        runs = [(operator, baseline, scale)]
        runs += math_runs(node.find(f"{{{M}}}sub"), baseline - 25000, scale * 0.7)
        runs += math_runs(node.find(f"{{{M}}}sup"), baseline + 35000, scale * 0.7)
        return runs + math_runs(node.find(f"{{{M}}}e"), baseline, scale)
    if tag == "bar":
        content = math_text(node.find(f"{{{M}}}e"))
        return [(content + "̄", baseline, scale)]
    if tag == "acc":
        props = node.find(f"{{{M}}}accPr")
        char = props.find(f"{{{M}}}chr") if props is not None else None
        accent = math_text(char) if char is not None else ""
        if accent not in ("̄", "¯", "‾", "̂"):
            raise ValueError(f"Acento OMML no soportado en fallback: {accent or '<ausente>'}")
        content = math_text(node.find(f"{{{M}}}e"))
        mark = "̂" if accent == "̂" else "̄"
        return [(content + mark, baseline, scale)]
    if tag == "d":
        props = node.find(f"{{{M}}}dPr")
        begin, end = "(", ")"
        if props is not None:
            b, e = props.find(f"{{{M}}}begChr"), props.find(f"{{{M}}}endChr")
            if b is not None:
                begin = math_text(b)
            if e is not None:
                end = math_text(e)
        return [(begin, baseline, scale)] + math_runs(node.find(f"{{{M}}}e"), baseline, scale) + [(end, baseline, scale)]
    if tag == "groupChr":
        # Preserve the group symbol in the fallback instead of dropping it.
        props = node.find(f"{{{M}}}groupChrPr")
        char = props.find(f"{{{M}}}chr") if props is not None else None
        symbol = math_text(char) if char is not None else ""
        if symbol not in ("⏞", "⏟", "⌢", "⌣"):
            raise ValueError(f"Símbolo groupChr OMML no soportado en fallback: {symbol or '<ausente>'}")
        return [(symbol, baseline, scale)] + math_runs(node.find(f"{{{M}}}e"), baseline, scale)
    if tag in ("limLow", "limUpp"):
        runs = math_runs(node.find(f"{{{M}}}e"), baseline, scale)
        runs += math_runs(node.find(f"{{{M}}}lim"), baseline + (35000 if tag == "limUpp" else -25000), scale * 0.7)
        return runs
    if tag == "func":
        return [run for child in node if child.tag.rsplit("}", 1)[-1] != "funcPr" for run in math_runs(child, baseline, scale)]
    if tag == "eqArr":
        runs = []
        for child in node:
            if child.tag.rsplit("}", 1)[-1] == "eqArrPr":
                continue
            if runs:
                runs.append(("; ", baseline, scale))
            runs.extend(math_runs(child, baseline, scale))
        return runs
    raise ValueError(f"Construcción OMML no soportada en fallback: {tag}")


def fallback_shape(shape_xml):
    wrapper = ET.fromstring(
        f'<root xmlns:p="{P}" xmlns:a="{A}" xmlns:m="{M}" '
        f'xmlns:a14="{A14}" xmlns:r="{R}">{shape_xml}</root>'
    )
    shape = deepcopy(wrapper[0])
    count = 0
    for parent in shape.iter():
        # Reconstruir la lista evita desplazar índices al sustituir una
        # ecuación por varios runs consecutivos.
        children = []
        changed = False
        for child in list(parent):
            if child.tag != f"{{{A14}}}m":
                children.append(child)
                continue
            # Las ecuaciones en línea contienen ``oMath`` directamente;
            # las ecuaciones de bloque lo anidan dentro de ``oMathPara``.
            formula = child.find(f".//{{{M}}}oMath")
            if formula is None:
                raise ValueError("Ecuación sin nodo oMath")
            for text, baseline, scale in math_runs(formula):
                run = ET.Element(f"{{{A}}}r")
                ET.SubElement(run, f"{{{A}}}rPr", {"baseline": str(baseline), "sz": str(round(2400*scale))})
                ET.SubElement(run, f"{{{A}}}t").text = text
                children.append(run)
            changed = True
            count += 1
        if changed:
            parent[:] = children
    if not count:
        raise ValueError("Se esperaba al menos una ecuación en la forma")
    return ET.tostring(shape, encoding="unicode")


def add_fallbacks(pptx):
    original = pptx.read_bytes()
    output = io.BytesIO()
    count = 0
    with ZipFile(io.BytesIO(original)) as source, ZipFile(output, "w", ZIP_DEFLATED) as target:
        for item in source.infolist():
            data = source.read(item.filename)
            if re.fullmatch(r"ppt/slides/slide\d+\.xml", item.filename):
                text = data.decode("utf-8")

                def append_fallback(match):
                    nonlocal count
                    block = match.group(0)
                    if "<mc:Fallback" in block:
                        return block
                    shape = re.search(r"<p:sp>.*?</p:sp>", block, re.S)
                    if shape is None or "<a14:m>" not in shape.group(0):
                        return block
                    fallback = fallback_shape(shape.group(0))
                    count += 1
                    return block.replace("</mc:AlternateContent>", f"<mc:Fallback>{fallback}</mc:Fallback></mc:AlternateContent>")

                text = re.sub(r"<mc:AlternateContent\b.*?</mc:AlternateContent>", append_fallback, text, flags=re.S)
                ET.fromstring(text)
                data = text.encode("utf-8")
            target.writestr(item, data)
    pptx.write_bytes(output.getvalue())
    return count
