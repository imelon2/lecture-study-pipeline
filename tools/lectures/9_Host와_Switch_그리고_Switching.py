"""9강 학습용 도식: Host 분류(End-point·Switch), 고속도로 비유와 Switching, Router·Routing Table,
계층별 스위치, 비용(Metric)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from excalidraw_scene import Scene, save, frame_origin, W, B, R

G = "#9ca3af"     # 보조 설명
Y_ = "#c9a227"    # 판서의 노란 원(호스트 종류)
ROUND = {"type": 3}


def hline(s, x, y, w, color=W, **kw):
    s.line(x, y, [[0, 0], [w, 0]], color, **kw)


# ================= Host 장면 =================
def host_def(s):
    s.text(40, 24, "Host는 이렇게 외우자", 30, W)
    s.text(640, 30, "Host", 30, R)
    s.text(730, 34, "←  Computer + Network", 26, W)
    s.text(792, 4, "(기계)", 16, G)
    s.text(800, 76, "· PC", 20, W)
    s.text(800, 104, "· Smart Phone", 20, W)
    s.text(640, 140, "네트워크(인터넷)에 연결된 컴퓨터 = Host", 18, B)
    # Host 전체 영역
    s.ellipse(40, 180, 700, 420, W)
    s.text(110, 200, "Host", 24, W)
    # End-point 영역
    s.ellipse(80, 250, 340, 320, W)
    s.ctext(250, 280, "End-point", 24, B)
    # Switch 영역(경계 없이 원으로 표현)
    s.ctext(570, 262, "Switch", 24, B)


EP = [("Client", 165, 380), ("Server", 290, 380), ("Peer", 228, 480)]
SW = [("Router", 520, 340), ("IPS", 650, 400), ("Tap ·\nAggregation", 545, 490)]


def host_circles(s, labeled):
    for name, cx, cy in EP:
        s.ellipse(cx - 62, cy - 58, 124, 116, Y_)
        if labeled:
            s.ctext(cx, cy, name, 20, R)
    for name, cx, cy in SW:
        r = 52
        s.ellipse(cx - r, cy - r, 2 * r, 2 * r, Y_)
        if labeled:
            parts = name.split("\n")
            for j, part in enumerate(parts):
                s.ctext(cx, cy + (j - (len(parts) - 1) / 2) * 20, part, 15 if len(parts) > 1 else 19, R)


def host_base(s):
    host_def(s)
    host_circles(s, False)


def host_kind(s):
    host_def(s)
    host_circles(s, True)
    s.ctext(250, 306, "이용 주체 · 단말기", 15, G)
    s.text(470, 290, "네트워크 그 자체를 이루는 Host", 15, G)
    # 오른쪽 설명
    X = 780
    s.text(X, 200, "End-point (단말기)", 22, B)
    s.text(X, 232, "네트워크(인프라)를 이용하는 주체", 17, W)
    s.text(X, 260, "· Client / Server: 역할에 따른 분류", 16, G)
    s.text(X, 286, "· Peer: 제공자이자 소비자 (P2P)", 16, G)
    hline(s, X, 330, 360, G, strokeWidth=1)
    s.text(X, 350, "Switch", 22, B)
    s.text(X, 382, "네트워크 그 자체를 이루는 Host (Infra)", 17, W)
    s.text(X, 410, "· Router: L3 스위치의 일종", 16, G)
    s.text(X, 436, "· IPS 등: 보안(Security) 스위치", 16, G)
    s.text(X, 462, "· Tap · Aggregation: 관리용 특수 스위치", 16, G)
    hline(s, X, 506, 360, G, strokeWidth=1)
    s.text(X, 524, "IP 주소가 붙는 것은 일단 Host", 17, R)
    s.text(X, 552, "(L2 스위치는 Host라 하지 않음)", 15, G)


# ================= 도로 장면 =================
XS = (200, 330, 460)
YS = (180, 280, 380)
NODES = {"A": (XS[0], YS[0]), "B": (XS[1], YS[1]), "C": (XS[2], YS[0])}
PX = 690


def road(s, title="Switch가 하는 일", circled=True):
    s.text(40, 24, title, 30, W)
    for y in YS:
        s.rect(130, y - 10, 420, 20, W, backgroundColor="#3b4252", strokeWidth=1)
    for x in XS:
        s.rect(x - 10, 120, 20, 320, W, backgroundColor="#3b4252", strokeWidth=1)
    s.ellipse(40, YS[0] - 34, 68, 68, Y_)
    s.ctext(74, YS[0], "출발지", 15, W)
    s.ellipse(560, YS[2] - 34, 68, 68, Y_)
    s.ctext(594, YS[2], "목적지", 15, W)
    if circled:
        for n, (x, y) in NODES.items():
            s.ellipse(x - 26, y - 26, 52, 52, R).update(strokeStyle="dashed", strokeWidth=1)
            s.text(x + 22, y - 48, n, 20, B)


def switching(s):
    road(s)
    s.rect(112, YS[0] - 44, 40, 20, B, roundness=ROUND)
    s.arrow(158, YS[0] - 34, [[0, 0], [30, 0]], B, strokeWidth=1)
    s.ctext(132, YS[0] - 60, "자동차", 14, B)
    s.text(PX, 110, "Network  →  고속도로망", 24, B)
    s.text(PX, 160, "교차로  →  경로 선택", 22, W)
    s.text(PX, 196, "선택의 근거: 이정표", 22, W)
    hline(s, PX, 236, 440, G, strokeWidth=1)
    s.text(PX, 254, "Switch = 교차로", 22, R)
    s.text(PX, 290, "Switching = 경로(Interface) 선택", 22, R)


def routing(s):
    switching(s)
    s.text(PX, 344, "도로 비유", 16, G)
    s.text(PX + 220, 344, "인터넷", 16, G)
    rows = [("자동차 (단위)", "Packet"), ("교차로", "Router (L3 Switch)"),
            ("이정표", "Routing Table"), ("도로망", "Internet")]
    for i, (a, b) in enumerate(rows):
        y = 374 + i * 34
        s.text(PX, y, a, 19, W)
        s.text(PX + 170, y, "→", 19, G)
        s.text(PX + 220, y, b, 19, B)
    s.rect(40, 470, 600, 92, B, roundness=ROUND, strokeWidth=1)
    s.text(60, 482, "IP 주소(L3 Network 계층)를 근거로 Switching", 18, W)
    s.text(60, 514, "= L3 Switching  →  하는 장비: Router", 20, R)


def layers(s):
    routing(s)
    Y = 600
    hline(s, 40, Y, 1100, G, strokeWidth=1)
    s.text(40, Y + 16, "Switching의 근거가 되는 정보의 계층 = 스위치 이름", 22, B)
    cols = [(40, "근거 정보"), (300, "OSI 계층"), (560, "스위치")]
    for x, t in cols:
        s.text(x, Y + 60, t, 17, G)
    rows = [("MAC 주소", "L2 Data Link", "L2 스위치"),
            ("IP 주소", "L3 Network", "L3 스위치 (Router)"),
            ("Port 번호", "L4 Transport", "L4 스위치"),
            ("HTTP 정보", "L7 Application", "L7 스위치")]
    for i, (a, b, c) in enumerate(rows):
        y = Y + 92 + i * 38
        hline(s, 40, y - 6, 760, G, strokeWidth=1)
        s.text(40, y, a, 20, W)
        s.text(300, y, b, 20, B)
        s.text(560, y, c, 20, R)


# ================= 비용 장면 =================
def cost(s):
    road(s, "항상 고민해야 할 주제는 '비용'", circled=False)
    ax, ay = NODES["A"]
    s.ellipse(ax - 22, ay - 22, 44, 44, R).update(strokeWidth=1)
    s.text(ax - 6, ay - 54, "A", 20, B)
    s.arrow(ax + 24, ay - 30, [[0, 0], [100, 0]], R)
    s.text(ax + 52, ay - 62, "100", 20, R)
    s.arrow(ax - 30, ay + 24, [[0, 0], [0, 80]], "#facc15", strokeWidth=3)
    s.text(ax - 76, ay + 46, "50", 20, "#facc15")
    s.text(PX, 110, "비용 = Metric 값", 26, R)
    s.text(PX, 156, "A에서 오른쪽: 100 / 아래: 50", 20, W)
    s.text(PX, 188, "→ 비용이 낮은 50 쪽으로 이동", 20, B)
    s.text(PX, 236, "비용은 쌀수록 좋다", 20, W)
    # route print
    Y = 470
    s.rect(40, Y, 1100, 330, W, roundness=ROUND)
    hline(s, 40, Y + 30, 1100, W, strokeWidth=1)
    s.text(56, Y + 4, "명령 프롬프트 (Windows)", 15, G)
    s.text(60, Y + 44, "C:\\> route print", 18, W)
    s.text(60, Y + 76, "IPv4 경로 테이블 — 활성 경로", 16, G)
    cols = [(60, "네트워크 대상"), (250, "네트워크 마스크"), (450, "게이트웨이"),
            (620, "인터페이스"), (800, "메트릭")]
    for x, t in cols:
        s.text(x, Y + 106, t, 16, B)
    rows = [("0.0.0.0", "0.0.0.0", "192.168.50.1", "192.168.50.14", "35"),
            ("127.0.0.0", "255.0.0.0", "연결됨", "127.0.0.1", "331"),
            ("192.168.50.0", "255.255.255.0", "연결됨", "192.168.50.14", "291"),
            ("192.168.50.14", "255.255.255.255", "연결됨", "192.168.50.14", "291"),
            ("224.0.0.0", "240.0.0.0", "연결됨", "127.0.0.1", "331")]
    for i, row in enumerate(rows):
        y = Y + 140 + i * 32
        for (x, _), v in zip(cols, row):
            s.text(x, y, v, 16, R if x == 800 else W)
    s.rect(790, Y + 100, 90, 202, R, strokeStyle="dashed", strokeWidth=1)
    s.text(900, Y + 150, "경로마다", 17, W)
    s.text(900, Y + 178, "비용(Metric)이", 17, W)
    s.text(900, Y + 206, "매겨져 있음", 17, W)


specs = [
    ("01_호스트", 620, [host_base]),
    ("02_엔드포인트와_스위치", 620, [host_kind]),
    ("03_고속도로_비유와_스위칭", 470, [switching]),
    ("04_라우터와_라우팅_테이블", 590, [routing]),
    ("05_계층별_스위치", 880, [layers]),
    ("06_비용과_Metric", 830, [cost]),
]
frames = []
for i, (name, h, stages) in enumerate(specs):
    s = Scene(*frame_origin(i))
    for st in stages:
        st(s)
    for e in s.items:
        e["roughness"] = 0
    frames.append((name, h, s))
save(frames, sys.argv[1])
print("saved")
