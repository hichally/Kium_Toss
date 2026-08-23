from __future__ import annotations

import os
import zipfile
from xml.sax.saxutils import escape

ROOT = r"D:\AI-Project\Projects\KiumToss"
DATE = "2026.08.22"
VERSION = "2026.08.22_5"


def _paragraph(text: str, *, bold: bool = False, size: int = 24) -> str:
    if bold:
        run = f'<w:r><w:rPr><w:b/><w:sz w:val="{size}"/></w:rPr><w:t>{escape(text)}</w:t></w:r>'
    else:
        run = f'<w:r><w:rPr><w:sz w:val="{size}"/></w:rPr><w:t>{escape(text)}</w:t></w:r>'
    return f"<w:p>{run}</w:p>"


def write_docx(path: str, title: str, sections: list[tuple[str, list[str]]]) -> None:
    paras = [
        _paragraph(title, bold=True, size=36),
        _paragraph(f"생성일자: {DATE}", size=22),
        _paragraph(f"문서버전: {VERSION}", size=22),
    ]
    for heading, lines in sections:
        paras.append(_paragraph(heading, bold=True, size=28))
        for line in lines:
            paras.append(_paragraph(line, size=22))

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {''.join(paras)}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/>
    </w:sectPr>
  </w:body>
</w:document>"""

    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

    doc_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

    styles = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
  </w:style>
</w:styles>"""

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document_xml)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("word/styles.xml", styles)


def _ppt_body(lines: list[str]) -> str:
    chunks = []
    for line in lines:
        chunks.append(
            "<a:p><a:r><a:rPr lang=\"ko-KR\" sz=\"1800\"/><a:t>"
            + escape(line)
            + "</a:t></a:r><a:endParaRPr lang=\"ko-KR\"/></a:p>"
        )
    return "".join(chunks)


def write_pptx(path: str, slides: list[tuple[str, list[str]]]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    slide_xmls = []
    for title, body_lines in slides:
        slide_xmls.append(
            f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
 xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr/>
      <p:sp>
        <p:nvSpPr><p:cNvPr id="2" name="Title"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
        <p:spPr/>
        <p:txBody><a:bodyPr/><a:lstStyle/>{_ppt_body([title])}</p:txBody>
      </p:sp>
      <p:sp>
        <p:nvSpPr><p:cNvPr id="3" name="Body"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
        <p:spPr/>
        <p:txBody><a:bodyPr/><a:lstStyle/>{_ppt_body(body_lines)}</p:txBody>
      </p:sp>
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""
        )

    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
    ]
    for i in range(1, len(slides) + 1):
        content_types.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
    content_types.append("</Types>")

    pres_rels = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
    ]
    for i in range(1, len(slides) + 1):
        pres_rels.append(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
    pres_rels.append("</Relationships>")

    presentation = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<p:presentation xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"',
        ' xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">',
        "<p:sldIdLst>",
    ]
    for i in range(1, len(slides) + 1):
        presentation.append(f'<p:sldId id="{256 + i}" r:id="rId{i}"/>')
    presentation += [
        "</p:sldIdLst>",
        '<p:sldSz cx="12192000" cy="6858000"/>',
        '<p:notesSz cx="6858000" cy="9144000"/>',
        "</p:presentation>",
    ]

    root_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
</Relationships>"""

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", "\n".join(content_types))
        z.writestr("_rels/.rels", root_rels)
        z.writestr("ppt/presentation.xml", "\n".join(presentation))
        z.writestr("ppt/_rels/presentation.xml.rels", "\n".join(pres_rels))
        for i, xml in enumerate(slide_xmls, start=1):
            z.writestr(f"ppt/slides/slide{i}.xml", xml)


if __name__ == "__main__":
    docx_path = os.path.join(ROOT, "KiumToss_Integrated_Design_2026.08.23.docx")
    pptx_path = os.path.join(ROOT, "KiumToss_Integrated_Design_2026.08.23.pptx")

    doc_sections = [
        ("1. 설계 핵심", [
            "Main / Base Chart / Techniques / Analysis / Storage / Realtime / Settings의 7개 브랜치를 기준으로 구성한다.",
            "timeframe, symbol, provider는 모든 모듈 공통 표준이다.",
            "기법과 지표는 섞지 않고 분리해서 관리한다.",
        ]),
        ("2. 화면 관계", [
            "메인 화면은 전체 상태 요약과 다음 브랜치 제안을 담당한다.",
            "기본차트는 멀티 timeframe 오버레이와 상위 구조 전파를 보여준다.",
            "기법, 분석, 저장, 실시간 판단은 각자 독립 창으로 상세 분기된다.",
        ]),
        ("3. 차트 원칙", [
            "한 창에 여러 timeframe을 겹쳐 그린다.",
            "상위 기준봉, 피봇, 추세선은 하위 차트로 전파한다.",
            "지표 상태는 완성 / 미완성 / 자료없음으로 색상을 구분한다.",
        ]),
        ("4. 실시간 판단", [
            "지연이 커질 경우 저장을 생략하고 실시간 판단만 수행할 수 있어야 한다.",
            "캐시 사용 여부, skip-store 여부, alert 여부는 모두 체크형 옵션으로 분리한다.",
            "판단 근거는 매수 이유 / 매도 이유 / 사후 분석으로 이어져야 한다.",
        ]),
        ("5. 버전 규칙", [
            f"생성일자: {DATE}",
            f"문서버전: {VERSION}",
            "같은 날 수정되면 _1, _2, _3, _4, _5 순으로 증가시킨다.",
        ]),
    ]
    write_docx(docx_path, "KiumToss Integrated Design", doc_sections)

    slides = [
        ("KiumToss Integrated Design", [
            f"생성일자: {DATE}",
            f"문서버전: {VERSION}",
            "한 화면, 하나의 역할, 하나의 의사결정 흐름.",
        ]),
        ("Main Tree", [
            "Main / Base Chart / Techniques / Analysis / Storage / Realtime / Settings.",
            "각 브랜치는 같은 성격의 정보만 담는다.",
        ]),
        ("Window Rule", [
            "메인 화면은 요약과 이동, 기본차트는 해석, 기법은 검증, 분석은 기록을 맡는다.",
            "같은 목적은 같은 창 안에 묶고, 다른 목적은 분리한다.",
        ]),
        ("Chart Rule", [
            "멀티 timeframe overlay.",
            "상위 기준봉, 피봇, 추세선 전파.",
            "지표 색상은 완성 / 미완성 / 자료없음으로 구분.",
        ]),
        ("Realtime Rule", [
            "지연 발생 시 skip-store 가능.",
            "캐시 / 알림 / 저장을 독립 옵션으로 둔다.",
        ]),
        ("UI Rule", [
            "버튼은 브랜치 이동, 탭은 동급 분기, 체크박스는 되돌릴 수 있는 옵션.",
            "화면과 문서가 같은 구조를 보도록 유지한다.",
        ]),
    ]
    write_pptx(pptx_path, slides)
