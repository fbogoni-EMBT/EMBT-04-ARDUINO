# Project  : Corso Programmazione Arduino - slide delle lezioni
# File     : lib.py
# Title    : Libreria comune del generatore di slide (stile EMBT04)
# Author   : Fabrizio Bogoni (Bosmart)
# Date     : 2026-12-14
# Revision : 00
# Hardware : nessuno (script Python 3 + python-pptx)
# Notes    : importata da l1.py e l2.py

import copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

BLUE = "007DC3"; LBLUE = "E6F2FA"
GREEN = "2E7D32"; LGREEN = "E8F5E9"
ORANGE = "E46C0A"; LORANGE = "FDEFE3"
PURPLE = "6A3D9A"; LPURPLE = "F0EAF7"
NAVY = "0B3C5D"; LNAVY = "F4F8FB"
TXT = "262626"; GREY = "6B6B6B"; WHITE = "FFFFFF"
FONT = "Arial"

PAL = {"blue": (BLUE, LBLUE), "green": (GREEN, LGREEN), "orange": (ORANGE, LORANGE),
       "purple": (PURPLE, LPURPLE), "navy": (NAVY, LNAVY)}


def rgb(h):
    return RGBColor.from_string(h)


class Deck:
    def __init__(self, template, cover_lines, docenti):
        self.p = Presentation(template)
        p = self.p
        # delete all slides except the cover
        sldIdLst = p.slides._sldIdLst
        for sldId in list(sldIdLst)[1:]:
            p.part.drop_rel(sldId.rId)
            sldIdLst.remove(sldId)
        self.layout = [l for l in p.slide_layouts if l.name == "Solo titolo"][0]
        cover = p.slides[0]
        for sh in cover.shapes:
            if sh.name == "Rectangle 2":
                paras = sh.text_frame.paragraphs
                runs = paras[7].runs
                runs[0].text = cover_lines
                for r in runs[1:]:
                    r.text = ""
            if sh.name == "Rectangle 4":
                r = sh.text_frame.paragraphs[0].runs
                r[1].text = ": " + docenti
                r[0].text = "Docenti"
        self.n = 1

    def notes(self, slide, text):
        slide.notes_slide.notes_text_frame.text = text

    def cover_notes(self, text):
        self.notes(self.p.slides[0], text)

    def new(self, title, title_w=11.54, notes=None):
        s = self.p.slides.add_slide(self.layout)
        self.n += 1
        t = s.shapes.title
        t.left, t.top, t.width, t.height = Inches(1.31), Inches(1.0), Inches(title_w), Inches(0.8)
        t.text_frame.text = title
        for r in t.text_frame.paragraphs[0].runs:
            r.font.size = Pt(28)
        tb = s.shapes.add_textbox(Inches(12.15), Inches(7.08), Inches(0.9), Inches(0.3))
        para = tb.text_frame.paragraphs[0]
        para.alignment = PP_ALIGN.RIGHT
        r = para.add_run(); r.text = str(self.n)
        r.font.size = Pt(11); r.font.color.rgb = rgb(GREY); r.font.name = FONT
        if notes:
            self.notes(s, notes)
        return s

    # ---------- primitives ----------
    def box(self, s, x, y, w, h, fill, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.06):
        sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
            sh.adjustments[0] = adj
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = rgb(line); sh.line.width = Pt(1.25)
        else:
            sh.line.fill.background()
        sh.shadow.inherit = False
        return sh

    def text(self, s, x, y, w, h, paras, anchor="t", autofit=False):
        """paras: list of dicts or tuples. dict keys: t (str or list of (text,bold)), size, bold, color,
        bullet ('dot'|'num'|None), align, after, num_start"""
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Emu(45720)
        tf.margin_top = tf.margin_bottom = Emu(27432)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        first = True
        num = 0
        for pd in paras:
            if isinstance(pd, str):
                pd = {"t": pd}
            para = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            para.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[pd.get("align", "l")]
            para.space_after = Pt(pd.get("after", 5))
            bullet = pd.get("bullet")
            color = pd.get("color", TXT)
            if bullet:
                pPr = para._p.get_or_add_pPr()
                pPr.set("marL", str(pd.get("marL", 300000))); pPr.set("indent", "-260000")
                buClr = etree.SubElement(pPr, qn("a:buClr"))
                c = etree.SubElement(buClr, qn("a:srgbClr")); c.set("val", pd.get("bucolor", BLUE))
                if bullet == "num":
                    num = pd.get("num_start", num + 1)
                    b = etree.SubElement(pPr, qn("a:buAutoNum")); b.set("type", "arabicPeriod")
                    if num > 1:
                        b.set("startAt", str(num))
                else:
                    b = etree.SubElement(pPr, qn("a:buChar")); b.set("char", "•")
            runs = pd["t"] if isinstance(pd["t"], list) else [(pd["t"], pd.get("bold", False))]
            for rt in runs:
                if isinstance(rt, str):
                    rt = (rt, pd.get("bold", False))
                r = para.add_run(); r.text = rt[0]
                f = r.font; f.size = Pt(pd.get("size", 15)); f.bold = rt[1]
                f.name = pd.get("font", FONT)
                f.color.rgb = rgb(rt[2] if len(rt) > 2 else color)
                if pd.get("italic"):
                    f.italic = True
        return tb

    def card(self, s, x, y, w, h, kind, head, items=(), size=15, head_size=18, bullet="dot", extra=None, line=False):
        dark, light = PAL[kind]
        self.box(s, x, y, w, h, light, line=dark if line else None)
        paras = []
        if head:
            paras.append({"t": head, "size": head_size, "bold": True, "color": dark, "after": 6})
        for it in items:
            if isinstance(it, dict):
                d = dict(it); d.setdefault("size", size); d.setdefault("bucolor", dark)
                if "bullet" not in d:
                    d["bullet"] = bullet
                paras.append(d)
            else:
                paras.append({"t": it, "size": size, "bullet": bullet, "bucolor": dark, "after": 5})
        if extra:
            paras += extra
        return self.text(s, x + 0.15, y + 0.1, w - 0.3, h - 0.2, paras)

    def tag(self, s, label, kind="green", w=1.89):
        dark, _ = PAL[kind]
        sh = self.box(s, 12.85 - w, 1.18, w, 0.42, dark, adj=0.5)
        tf = sh.text_frame
        tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = label
        r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = rgb(WHITE); r.font.name = FONT
        return sh

    def circle(self, s, x, y, d, label, fill=BLUE, size=18):
        sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill); sh.line.fill.background(); sh.shadow.inherit = False
        tf = sh.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = label; r.font.size = Pt(size); r.font.bold = True
        r.font.color.rgb = rgb(WHITE); r.font.name = FONT
        return sh

    def block(self, s, x, y, w, h, kind, lines, size=15, line=False):
        """block of a diagram: first line bold colored, others regular"""
        dark, light = PAL[kind]
        self.box(s, x, y, w, h, light, line=dark if line else None)
        paras = []
        for i, l in enumerate(lines):
            paras.append({"t": l, "size": size if i == 0 else size - 2, "bold": i == 0,
                          "color": dark if i == 0 else TXT, "align": "c", "after": 2})
        return self.text(s, x + 0.06, y + 0.04, w - 0.12, h - 0.08, paras, anchor="m")

    def arrow(self, s, x1, y1, x2, y2, color=GREY, width=1.75, head=True):
        c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        c.line.color.rgb = rgb(color); c.line.width = Pt(width)
        if head:
            ln = c.line._get_or_add_ln()
            te = etree.SubElement(ln, qn("a:tailEnd")); te.set("type", "triangle"); te.set("w", "med"); te.set("len", "med")
        return c

    def table(self, s, x, y, w, rows, colw=None, size=14, head_fill=BLUE, row_h=0.38, align=None, bold_first_col=False):
        nr, nc = len(rows), len(rows[0])
        gs = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
        tbl = gs.table
        if colw:
            tot = sum(colw)
            for i, cw in enumerate(colw):
                tbl.columns[i].width = Inches(w * cw / tot)
        for ri, row in enumerate(rows):
            tbl.rows[ri].height = Inches(row_h)
            for ci, val in enumerate(row):
                cell = tbl.cell(ri, ci)
                cell.margin_left = cell.margin_right = Emu(54864)
                cell.margin_top = cell.margin_bottom = Emu(27432)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.fill.solid()
                if ri == 0:
                    cell.fill.fore_color.rgb = rgb(head_fill)
                else:
                    cell.fill.fore_color.rgb = rgb(WHITE if ri % 2 else LNAVY)
                tf = cell.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                a = "c"
                if align and ri > 0:
                    a = align[ci]
                p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER}[a]
                r = p.add_run(); r.text = str(val)
                r.font.size = Pt(size); r.font.name = FONT
                r.font.bold = (ri == 0) or (bold_first_col and ci == 0)
                r.font.color.rgb = rgb(WHITE if ri == 0 else TXT)
        return gs

    def image(self, s, path, x, y, w=None, h=None):
        kw = {}
        if w: kw["width"] = Inches(w)
        if h: kw["height"] = Inches(h)
        return s.shapes.add_picture(path, Inches(x), Inches(y), **kw)

    def fit_image(self, s, path, x, y, w, h):
        from PIL import Image
        iw, ih = Image.open(path).size
        r = min(w / iw, h / ih)
        pw, ph = iw * r, ih * r
        return s.shapes.add_picture(path, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))

    def code(self, s, x, y, w, h, lines, size=14):
        self.box(s, x, y, w, h, LNAVY, line="C9D6E2", adj=0.03)
        paras = [{"t": l if l else " ", "size": size, "font": "Courier New", "color": NAVY, "after": 0} for l in lines]
        return self.text(s, x + 0.15, y + 0.1, w - 0.3, h - 0.2, paras)

    def section(self, title, heading, items, notes=None):
        s = self.new(title, notes=notes)
        self.box(s, 1.31, 2.0, 11.54, 3.4, LBLUE)
        paras = [{"t": heading, "size": 32, "bold": True, "color": BLUE, "after": 18}]
        paras += [{"t": i, "size": 21, "bullet": "dot", "after": 10} for i in items]
        self.text(s, 1.81, 2.35, 10.54, 3.0, paras)
        return s

    def objectives(self, items, notes=None):
        s = self.new("Obiettivi: al termine della lezione lo studente è in grado di…", notes=notes)
        for i, (h, b) in enumerate(items):
            col, row = i % 3, i // 3
            x = 1.31 + col * 3.945; y = 2.0 + row * 2.4
            self.box(s, x, y, 3.65, 2.1, LBLUE)
            self.circle(s, x + 0.2, y + 0.2, 0.6, str(i + 1))
            self.text(s, x + 0.9, y + 0.18, 2.65, 0.7, [{"t": h, "size": 17, "bold": True, "color": BLUE}], anchor="m")
            self.text(s, x + 0.2, y + 0.95, 3.25, 1.05, [{"t": b, "size": 15}])
        return s

    def autoverifica(self, qs, notes=None):
        s = self.new("Autoverifica di fine lezione", title_w=9.0, notes=notes)
        self.tag(s, "AUTOVERIFICA", "purple", w=2.37)
        for i, (q, sub) in enumerate(qs):
            col, row = i % 2, i // 2
            x = 1.31 + col * 5.92; y = 2.0 + row * 1.67
            self.box(s, x, y, 5.62, 1.45, LPURPLE)
            self.text(s, x + 0.15, y + 0.1, 5.32, 1.25, [
                {"t": f"{i+1}. {q}", "size": 15, "bold": True, "color": NAVY, "after": 4},
                {"t": sub, "size": 15}])
        return s

    def save(self, path):
        self.p.save(path)
