"""10강 학습용 도식: NIC·네트워크 인터페이스, LAN과 규모, Frame과 전송 속도,
L2 Access 스위치, 링크 업·다운과 업링크, L2 Distribution 스위치, 트래픽 경로와 장비 가격."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from excalidraw_scene import Scene, save, frame_origin, W, B, R

G = "#9ca3af"     # 보조 설명
Y_ = "#facc15"    # 경로 강조(노랑)
GR = "#22c55e"    # 녹색 LED
OR = "#f97316"    # 주황 LED
ROUND = {"type": 3}


def hline(s, x, y, w, color=W, **kw):
    s.line(x, y, [[0, 0], [w, 0]], color, **kw)


def vline(s, x, y, h, color=W, **kw):
    s.line(x, y, [[0, 0], [0, h]], color, **kw)


def dot(s, cx, cy, color=W, r=6):
    s.ellipse(cx - r, cy - r, 2 * r, 2 * r, color).update(backgroundColor=color)


def pc(s, x, y, label="PC", w=64, h=48, color=W):
    s.rect(x, y, w, h, color)
    s.ctext(x + w / 2, y + h / 2, label, 17, color)


def waves(s, x, y, color=B):
    for i, r in enumerate((16, 28, 40)):
        s.arrow(x - r * 0.2, y + r * 0.6, [[0, 0], [r * 0.5, -r * 0.6], [r, -r * 0.2]], color,
                head=None, strokeWidth=1)


# ================= 장면 1: NIC + LAN =================
def nic_slide(s):
    s.text(40, 24, "NIC + (L2) Frame + LAN card + MAC", 28, W)
    rows = [("NIC(Network Interface Card)는 흔히", W), ("LAN(Local Area Network) 카드이다.", W),
            ("유/무선 NIC이 있지만 굳이 구별하지 않고", W), ("NIC이라고 할 때가 많다.", W),
            ("NIC은 H/W이며 MAC주소를 갖는다.", W)]
    ys = [92, 122, 166, 196, 240]
    for (t, c), y in zip(rows, ys):
        s.text(60 if y not in (122, 196) else 78, y, ("• " if y in (92, 166, 240) else "") + t, 19, c)
    s.text(78, 274, "→ MAC 주소 = NIC(인터페이스)의 식별자", 16, R)
    # Host 정의 + PC 그림
    X = 640
    s.text(X, 24, "Host ≒ Computer + Network", 24, W)
    pc(s, X + 40, 100, "PC", 90, 70)
    # 유선 인터페이스(오른쪽 점) → 스위치
    dot(s, X + 130, 135, B)
    hline(s, X + 136, 135, 90, W)
    vline(s, X + 226, 100, 70, W)
    s.text(X + 240, 120, "유선 NIC", 16, G)
    # 무선 인터페이스(아래 점)
    dot(s, X + 85, 170, B)
    vline(s, X + 85, 176, 40, W)
    waves(s, X + 95, 216)
    s.text(X + 130, 206, "무선 NIC", 16, G)
    s.text(X + 350, 90, "NI × 2개", 22, B)
    s.text(X + 350, 124, "진한 점 = 인터페이스", 15, W)
    s.text(X + 350, 148, "점 2개 = 인터페이스 2개", 15, W)
    s.text(X + 350, 172, "(예: 노트북 무선+USB 유선)", 14, G)


def lan(s):
    nic_slide(s)
    hline(s, 40, 320, 1100, G, strokeWidth=1)
    s.text(40, 336, "네트워크 규모", 22, B)
    s.ellipse(60, 380, 420, 250, W)
    s.ellipse(120, 430, 290, 180, W)
    s.ellipse(180, 490, 160, 100, R)
    s.text(380, 392, "WAN", 22, W)
    s.text(300, 444, "MAN", 22, W)
    s.ctext(260, 540, "LAN", 24, R)
    s.text(500, 392, "WAN: Wide Area Network (가장 큼)", 16, W)
    s.text(500, 420, "MAN: Metropolitan Area Network (도시망)", 16, W)
    s.text(500, 448, "LAN: Local Area Network (가장 작음)", 16, R)
    # 홈 네트워크
    cx, cy = 845, 590
    s.ellipse(cx - 50, cy - 26, 100, 52, B)
    s.ctext(cx, cy, "공유기", 18, B)
    for label, dx, dy in (("태블릿", -230, -60), ("스마트폰", -230, 30),
                          ("PC", 170, -60), ("IPTV 수신기", 170, 30)):
        bx, by = cx + dx, cy + dy
        s.rect(bx - 10, by - 6, 130 if dx > 0 else 120, 40, W, roundness=ROUND, strokeWidth=1)
        s.ctext(bx + (55 if dx > 0 else 50), by + 14, label, 16, W)
        s.line(cx + (50 if dx > 0 else -50), cy, [[0, 0], [(bx - 10 if dx > 0 else bx + 110) - (cx + (50 if dx > 0 else -50)), by + 14 - cy]], G, strokeWidth=1)
    s.rect(560, 490, 580, 170, R, strokeStyle="dashed", strokeWidth=1)
    s.ctext(845, 512, "우리집 홈 네트워크 = 하나의 LAN", 16, R)


# ================= 장면 2: Frame과 속도 =================
def frame_speed(s):
    s.text(40, 24, "NIC + (L2) Frame + LAN card + MAC", 28, W)
    s.text(40, 90, "데이터 단위", 22, B)
    s.text(60, 130, "Packet", 22, W)
    s.text(200, 134, "인터넷에서 쓰는 단위 (앞에서 다룸)", 17, G)
    s.text(60, 172, "Frame", 22, R)
    s.text(200, 176, "L2 수준의 단위", 17, W)
    s.text(200, 204, "= 네트워크(인프라)에서 유통되는 데이터 단위", 17, W)
    s.rect(40, 250, 520, 120, W, roundness=ROUND, strokeWidth=1)
    s.text(60, 264, "Ethernet L2 Frame 크기", 18, B)
    s.text(60, 300, "보통 1514 Byte", 22, R)
    s.text(260, 304, "→  Jumbo Frame: 10KB 조금 안 됨", 17, W)
    s.text(60, 336, "IEEE 802.3(유선), 802.11(무선) 등 규격 번호", 15, G)
    # 속도
    X = 620
    s.text(X, 90, "전송 속도 표기", 22, B)
    s.text(X + 20, 136, "1 Gbps", 26, B)
    s.text(X + 150, 142, "b(소문자) = bit  ✓", 18, W)
    s.text(X + 20, 186, "1 GBps", 26, R)
    s.text(X + 150, 192, "B(대문자) = Byte  ✗", 18, R)
    s.text(X + 20, 230, "8 bit = 1 Byte → 1GBps라고 쓰면 8배 빠르다는 뜻", 15, G)
    hline(s, X, 268, 520, G, strokeWidth=1)
    s.text(X + 20, 286, "1 Gbps", 22, W)
    s.text(X + 140, 290, "요즘 유선 NIC (기가비트 랜카드, 구리선 단자)", 16, W)
    s.text(X + 20, 326, "10 Gbps", 22, W)
    s.text(X + 140, 330, "1Gbps의 10배, 주로 광 케이블(Optical Fiber)", 16, W)


# ================= 장면 3: L2 Access =================
DX, DY, DW, DH = 600, 80, 180, 40   # DoD 4계층


def access_base(s):
    s.text(40, 24, "L2 Access switch", 28, W)
    s.text(60, 80, "• End-point와 직접 연결되는 스위치", 19, W)
    s.text(60, 112, "• MAC주소를 근거로 스위칭", 19, B)
    # DoD
    s.text(DX + DW + 16, DY + 4, "DoD 4계층", 16, G)
    for i, name in enumerate(("Application", "Host-to-Host", "Internet", "Network Access")):
        y = DY + i * DH
        s.rect(DX, y, DW, DH, R if i == 3 else W, strokeWidth=2 if i == 3 else 1,
               **({"backgroundColor": "#3f1d1d", "fillStyle": "hachure"} if i == 3 else {}))
        s.ctext(DX + DW / 2, y + DH / 2, name, 15, R if i == 3 else W)
    s.text(DX + DW + 16, DY + 3 * DH + 10, "← L2 Access", 17, R)
    # 용어
    s.text(60, 170, "단자 하나 = Interface = Port", 20, B)
    s.text(60, 204, "24개 단자 → 24 Port Hub (스위치 허브)", 18, W)
    s.text(60, 234, "가격이 저렴한 스위치", 16, G)
    # 그림 표기
    Y0 = 300
    hline(s, 40, Y0 - 20, 1100, G, strokeWidth=1)
    s.text(40, Y0, "그림 표기", 20, B)
    pc(s, 80, Y0 + 50, "PC 1")
    pc(s, 80, Y0 + 150, "PC 2")
    for y in (Y0 + 74, Y0 + 174):
        dot(s, 144, y, B)
        hline(s, 150, y, 110, W)
    vline(s, 260, Y0 + 40, 190, W, strokeWidth=3)
    s.text(280, Y0 + 40, "직선 하나 = L2 Access 스위치", 17, W)
    s.text(280, Y0 + 66, "(이름을 적지 않아도 통함)", 15, G)
    s.text(40, Y0 + 246, "인터페이스(NIC) 하나당 케이블 한 가닥", 16, G)


def link(s):
    access_base(s)
    X = 600
    Y0 = 300
    s.text(X, Y0, "LED", 20, B)
    s.ellipse(X + 70, Y0 + 2, 20, 20, OR).update(backgroundColor=OR)
    s.text(X + 98, Y0, "주황: 충돌(Collision), 비정상", 17, W)
    s.ellipse(X + 70, Y0 + 36, 20, 20, GR).update(backgroundColor=GR)
    s.text(X + 98, Y0 + 34, "녹색 깜빡임: 정상 동작", 17, W)
    # 링크 상태
    s.text(300, Y0 + 104, "Link-up", 20, GR)
    s.text(300, Y0 + 128, "케이블 연결 · 녹색 불", 14, G)
    s.text(196, Y0 + 160, "✕", 22, R)
    s.text(300, Y0 + 178, "Link-down", 20, R)
    s.text(300, Y0 + 202, "케이블 분리·단선 등", 14, G)
    # 업링크
    s.line(260, Y0 + 40, [[0, 0], [0, -10], [250, -10]], Y_, strokeWidth=3)
    s.ellipse(510, Y0 + 8, 44, 44, B)
    s.ctext(532, Y0 + 30, "R", 20, B)
    s.text(380, Y0 + 2, "Uplink", 18, Y_)
    s.rect(X, Y0 + 90, 540, 130, W, roundness=ROUND, strokeWidth=1)
    s.text(X + 16, Y0 + 102, "Link-up / Link-down", 18, B)
    s.text(X + 16, Y0 + 128, "케이블이 물리적으로 연결됐는지 여부", 16, W)
    s.text(X + 16, Y0 + 164, "Uplink", 18, Y_)
    s.text(X + 16, Y0 + 190, "상위(더 큰 L3 쪽)로 나아가는 연결선", 16, W)


# ================= 장면 4: L2 Distribution =================
def distribution(s):
    s.text(40, 24, "L2 Distribution switch", 28, W)
    s.text(60, 80, "• 쉽게 생각하면 L2 Access 스위치를 위한 스위치", 19, W)
    s.text(60, 112, "• VLAN(Virtual LAN) 기능을 제공하는 것이 일반적", 19, W)
    Y = 260
    pc(s, 60, Y - 24, "PC")
    s.text(48, Y + 32, "End-point", 16, G)
    dot(s, 124, Y, B)
    hline(s, 130, Y, 120, W)
    vline(s, 250, Y - 50, 100, W, strokeWidth=3)
    s.text(232, Y - 84, "L2 Access", 16, B)
    hline(s, 250, Y, 180, W)
    s.rect(430, Y - 34, 90, 68, B, roundness=ROUND)
    s.ctext(475, Y, "Dist.", 18, B)
    hline(s, 520, Y, 140, W)
    s.ellipse(660, Y - 24, 48, 48, B)
    s.ctext(684, Y, "R", 20, B)
    # 아래쪽 다른 Access
    vline(s, 475, Y + 34, 60, W)
    hline(s, 420, Y + 94, 110, W, strokeWidth=3)
    s.text(540, Y + 82, "L2 Access", 16, B)
    vline(s, 450, Y + 94, 40, W)
    pc(s, 418, Y + 134, "PC")
    # 공간 비유
    s.text(250, Y + 200, "사무실(방)", 18, W)
    s.text(430, Y + 200, "층", 18, W)
    s.text(640, Y + 200, "건물", 18, W)
    for x in (250, 430, 640):
        s.arrow(x + 20, Y + 196, [[0, 0], [0, -24]], G, strokeWidth=1)
    X = 780
    s.text(X, 200, "방 하나 ↔ L2 Access 하나", 17, W)
    s.text(X, 230, "한 층의 Access를 모음 ↔ Distribution", 17, W)
    s.text(X, 260, "(10층 건물이면 Distribution 약 10개)", 15, G)
    s.text(X, 290, "건물 하나 ↔ Router 하나 (대략)", 17, W)
    s.text(X, 334, "같은 L2라도 한 급 위 고성능 스위치", 17, R)


# ================= 장면 5: 트래픽 경로와 가격 =================
def topology(s):
    s.text(40, 24, "L2 Distribution switch: 트래픽 경로와 장비 가격", 28, W)
    pcs_top = [(60, 110 + i * 60) for i in range(3)]
    for i, (x, y) in enumerate(pcs_top):
        pc(s, x, y, str(i + 1), 50, 40)
        hline(s, x + 50, y + 20, 50, W)
    vline(s, 160, 130, 120, W)
    A1 = (200, 160)
    s.rect(A1[0], A1[1], 90, 34, B, roundness=ROUND)
    s.ctext(A1[0] + 45, A1[1] + 17, "Access", 15, B)
    hline(s, 160, 177, 40, W)
    D = (420, 200)
    hline(s, 290, 177, 130, W)
    s.rect(D[0], D[1] - 40, 110, 50, B, roundness=ROUND, strokeWidth=3)
    s.ctext(D[0] + 55, D[1] - 15, "Distribution", 15, B)
    A2 = (430, 300)
    vline(s, 475, 210, 90, W)
    s.rect(A2[0], A2[1], 90, 34, B, roundness=ROUND)
    s.ctext(A2[0] + 45, A2[1] + 17, "Access", 15, B)
    hline(s, 380, 380, 190, W)
    vline(s, 475, 334, 46, W)
    for i in range(3):
        x = 360 + i * 80
        vline(s, x + 25, 380, 20, W)
        pc(s, x, 400, str(i + 4), 50, 40)
    hline(s, 530, 185, 150, W)
    s.ellipse(680, 160, 70, 50, B)
    s.ctext(715, 185, "Router", 15, B)
    hline(s, 750, 185, 120, W)
    s.ellipse(870, 145, 170, 80, B)
    s.ctext(955, 185, "Internet", 20, B)
    # 경로
    e = s.arrow(112, 136, [[0, 0], [30, 0], [30, 60], [0, 60]], R, strokeWidth=2)
    e["roundness"] = None
    s.text(10, 160, "1→2", 15, R)
    e = s.arrow(112, 252, [[0, 0], [38, 0], [38, -48], [398, -48], [398, 136],
                           [353, 136], [353, 146]], Y_, strokeWidth=3)
    e["roundness"] = None
    s.text(10, 270, "3→5", 15, Y_)
    # 설명
    Y = 480
    hline(s, 40, Y, 1100, G, strokeWidth=1)
    s.text(40, Y + 14, "1 → 2: Access 스위치 안에서 끝남 (위로 올라가지 않음)", 18, R)
    s.text(40, Y + 46, "3 → 5: Access → Distribution → Access를 거쳐 전달 (5 → 3도 같은 경로)", 18, Y_)
    s.text(40, Y + 96, "장비 가격", 20, B)
    names = ["L2 Access", "L2 Distribution", "L3 (Router)", "L4 스위치", "L7 스위치"]
    bw, gap = 180, 40
    for i, n in enumerate(names):
        x = 40 + i * (bw + gap)
        s.rect(x, Y + 140, bw, 50, B if i < 2 else W, roundness=ROUND)
        s.ctext(x + bw / 2, Y + 165, n, 17, B if i < 2 else W)
        if i:
            s.arrow(x - gap + 4, Y + 165, [[0, 0], [gap - 8, 0]], G, strokeWidth=1)
    s.text(40, Y + 204, "저렴", 17, W)
    s.text(1040, Y + 204, "매우 비쌈", 17, R)
    s.arrow(100, Y + 216, [[0, 0], [920, 0]], R, strokeWidth=2)
    s.ctext(570, Y + 244, "계층이 올라갈수록 장비가 무겁고(고성능) 비싸짐", 18, R)


specs = [
    ("01_NIC와_네트워크_인터페이스", 300, [nic_slide]),
    ("02_LAN과_네트워크_규모", 680, [lan]),
    ("03_Frame과_전송_속도", 390, [frame_speed]),
    ("04_L2_Access_스위치", 580, [access_base]),
    ("05_링크_업_다운과_업링크", 580, [link]),
    ("06_L2_Distribution_스위치", 500, [distribution]),
    ("07_트래픽_경로와_장비_가격", 760, [topology]),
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
