# -*- coding: utf-8 -*-
"""P8 (E202) : document de référence pandoc en Georgia 11 pt, palette navy #1F2A44 / gold #B8912F (H-10).
Part de tools/reference_t7_p7.docx (référence P7) et écrit tools/reference_t7.docx. Usage : python3 tools/make_reference_p8.py <racine>"""
import sys, os, re, zipfile
ROOT = sys.argv[1]
SRC, DST = os.path.join(ROOT, "tools/reference_t7_p7.docx"), os.path.join(ROOT, "tools/reference_t7.docx")
NAVY, GOLD = "1F2A44", "B8912F"
GEO = '<w:rFonts w:ascii="Georgia" w:hAnsi="Georgia" w:eastAsia="Georgia" w:cs="Georgia" />'


def styles(s):
    s = re.sub(r'<w:rFonts w:asciiTheme="(minor|major)HAnsi"[^>]*/>', GEO, s)
    s = re.sub(r'<w:color w:val="[0-9A-F]{6}" w:themeColor="[^"]+"( w:themeShade="[^"]+")? */>', "", s)
    def patch(sid, f):
        nonlocal s
        m = re.search(r'(<w:style [^>]*w:styleId="%s".*?</w:style>)' % sid, s, re.S)
        s = s.replace(m.group(1), f(m.group(1)))
    patch("Heading1", lambda x: x.replace("<w:outlineLvl w:val=\"0\" />",
          '<w:outlineLvl w:val="0" /><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="2" w:color="%s"/></w:pBdr>' % GOLD))
    patch("Heading3", lambda x: x.replace('<w:color w:val="%s" />' % NAVY, '<w:color w:val="%s" />' % GOLD))
    patch("Title", lambda x: x.replace("<w:jc w:val=\"center\" />",
          '<w:jc w:val="center" /><w:pBdr><w:bottom w:val="single" w:sz="12" w:space="4" w:color="%s"/></w:pBdr>' % GOLD))
    # espacements (mise en page continue P8) : corps 3 pt avant/après, titres resserrés
    patch("BodyText", lambda x: x.replace('<w:spacing w:before="80" w:after="80" />', '<w:spacing w:before="40" w:after="40" />'))
    patch("Heading1", lambda x: x.replace('<w:spacing w:before="480" w:after="0" />', '<w:spacing w:before="300" w:after="60" />'))
    for h in ("Heading2", "Heading3"):
        patch(h, lambda x: x.replace('<w:spacing w:before="200" w:after="0" />', '<w:spacing w:before="140" w:after="20" />'))
    return s


with zipfile.ZipFile(SRC) as zin, zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED) as zout:
    for it in zin.infolist():
        d = zin.read(it.filename)
        if it.filename == "word/styles.xml":
            d = styles(d.decode("utf-8")).encode("utf-8")
        elif it.filename == "word/document.xml":
            d = d.replace(b'w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"', b'w:top="1021" w:right="1021" w:bottom="1021" w:left="1021"')
        elif it.filename == "word/theme/theme1.xml":
            d = re.sub(rb'(<a:(?:minor|major)Font><a:latin typeface=")[^"]+', rb"\1Georgia", d)
        zout.writestr(it, d)
print("->", DST)
