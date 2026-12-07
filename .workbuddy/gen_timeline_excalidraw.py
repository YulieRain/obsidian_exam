import json
import random
import time

SRC = r"C:\Users\yangl\Desktop\Materials资料\obsidian_exam\20-Areas\A-程序设计基础\查找\基数排序.excalidraw"
OUT = r"C:\Users\yangl\Desktop\Materials资料\obsidian_exam\20-Areas\A-政治\毛概\重点会议时间线.excalidraw"

with open(SRC, encoding="utf-8") as f:
    base = json.load(f)

TS = int(time.time() * 1000)


def nonce():
    return random.randint(1, 2 ** 31 - 1)


def el(eid, etype, x, y, w, h):
    return {
        "id": eid, "type": etype, "x": x, "y": y, "width": w, "height": h,
        "angle": 0, "strokeColor": "#1971c2", "backgroundColor": "transparent",
        "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid",
        "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": None, "seed": nonce(), "version": 2, "versionNonce": nonce(),
        "isDeleted": False, "boundElements": [], "updated": TS, "link": None,
        "locked": False,
    }


def text_el(eid, x, y, text, size=16, color="#343a40"):
    lines = text.count("\n") + 1
    e = el(eid, "text", x, y, 820, size * 1.25 * lines)
    e["strokeColor"] = color
    e.update({
        "fontSize": size, "fontFamily": 2, "textAlign": "left",
        "verticalAlign": "top", "containerId": None, "text": text,
        "originalText": text, "lineHeight": 1.25, "baseline": size,
        "autoResize": True,
    })
    return e


def circle_el(eid, x, y, key):
    e = el(eid, "ellipse", x, y, 16, 16)
    e["strokeWidth"] = 2
    e["backgroundColor"] = "#1971c2" if key else "#ffffff"
    return e


def line_el(eid, x, y1, y2):
    e = el(eid, "line", x, y1, 0, y2 - y1)
    e["strokeWidth"] = 2
    e["strokeColor"] = "#adb5bd"
    e.update({
        "points": [[0, 0], [0, y2 - y1]], "lastCommittedPoint": None,
        "startBinding": None, "endBinding": None,
        "startArrowhead": None, "endArrowhead": None,
    })
    return e


events = [
    ("1978", "十一届三中全会", "实事求是 · 工作重心转移\n改革开放 · 伟大历史转折", True),
    ("1982", "十二大", "提出建设有中国特色的社会主义", False),
    ("1984", "十二届三中全会", "公有制基础上有计划的商品经济", False),
    ("1987", "十三大", "社会主义初级阶段理论\n一个中心、两个基本点基本路线", False),
    ("1992", "十四大", "系统概括中国特色社会主义理论\n确立社会主义市场经济体制目标", False),
    ("1997", "十五大", "邓小平理论写入党章\n社会主义初级阶段基本纲领", True),
    ("2002", "十六大", "三个代表重要思想写入党章\n全面建设小康社会奋斗目标", True),
    ("2003", "十六届三中全会", "首次提出科学发展观", False),
    ("2007", "十七大", "科学发展观写入党章\n概括中国特色社会主义理论体系", True),
    ("2012", "十八大", "确立科学发展观为指导思想\n全面建成小康社会", True),
    ("2013", "十八届三中全会", "全面深化改革：完善发展中国特色社会主义制度\n推进国家治理体系和治理能力现代化", False),
    ("2014", "十八届四中全会", "全面依法治国", False),
    ("2015", "十八届五中全会", "新发展理念：创新、协调、绿色、开放、共享", False),
    ("2016", "十八届六中全会", "全面从严治党", False),
    ("2017", "十九大", "习近平新时代中国特色社会主义思想写入党章、确立指导思想\n八个明确、十四个坚持；社会主要矛盾转变", True),
    ("2018", "十九届二中、三中全会 · 十三届人大一次会议", "二中全会：修宪建议；三中全会：深化党和国家机构改革\n人大一次会议：习新思正式载入宪法", True),
    ("2019", "十九届四中全会", "坚持和完善中国特色社会主义制度\n推进国家治理体系和治理能力现代化", False),
    ("2020", "十九届五中全会", "十四五规划 · 2035 远景目标", False),
    ("2021", "十九届六中全会", "第三个历史决议 · 十个明确\n总结百年奋斗重大成就与历史经验", True),
]

elements = []
elements.append(text_el("title", 80, 40, "党的重点会议时间线（1978—2021）", 28, "#1971c2"))
elements.append(text_el("subtitle", 80, 84, "蓝色节点为转折性会议", 16, "#868e96"))

Y0 = 140
STEP = 96
AXIS_X = 290
y_end = Y0 + (len(events) - 1) * STEP
elements.append(line_el("axis", AXIS_X, Y0 - 10, y_end + 20))

for i, (year, name, desc, key) in enumerate(events):
    cy = Y0 + i * STEP
    num = str(i + 1)
    elements.append(text_el("year" + num, 110, cy - 12, year, 20,
                            "#1971c2" if key else "#495057"))
    elements.append(circle_el("dot" + num, AXIS_X - 8, cy - 8, key))
    elements.append(text_el("name" + num, 340, cy - 20, name, 20,
                            "#1971c2" if key else "#343a40"))
    elements.append(text_el("desc" + num, 340, cy + 8, desc, 16, "#495057"))

out = {
    "type": "excalidraw",
    "version": 2,
    "source": base.get("source", "https://github.com/zsviczian/obsidian-excalidraw-plugin"),
    "elements": elements,
    "appState": base["appState"],
    "files": {},
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("wrote", OUT, "elements:", len(elements))
