"""11강 학습용 도식: Broadcast와 Unicast, Broadcast 주소, Frame 헤더와 Broadcast 전파,
Broadcast 범위 제한, Physical·Logical(Virtual), 가상화, LAN과 WAN의 경계."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from excalidraw_scene import Scene, save, frame_origin, W, B, R

G = "#9ca3af"     # 보조 설명
Y_ = "#facc15"    # 강사 노랑 강조
ROUND = {"type": 3}


def hline(s, x, y, w, color=W, **kw):
    s.line(x, y, [[0, 0], [w, 0]], color, **kw)


def vline(s, x, y, h, color=W, **kw):
    s.line(x, y, [[0, 0], [0, h]], color, **kw)


def person(s, cx, y, color=B):
    s.ellipse(cx - 9, y, 18, 18, color)
    vline(s, cx, y + 18, 26, color)
    hline(s, cx - 12, y + 26, 24, color)
    s.line(cx, y + 44, [[0, 0], [-10, 16]], color)
    s.line(cx, y + 44, [[0, 0], [10, 16]], color)


# ================= 장면 1: Broadcast와 Unicast =================
def bullets(s):
    s.text(40, 24, "LAN과 WAN의 경계 그리고 Broadcast", 28, W)
    rows = ["• Broadcast 범위를 생각해보자.",
            "• Broadcast 주소라는 매우 특별한 주소가",
            "   존재한다. (MAC, IP 모두 존재)",
            "• 논리적인 것인지 아니면 물리적인 것인지",
            "   로 구분하는 것도 방법이다.",
            "• 일단 MAN(Metropolitan Area Network)은",
            "   제외하자."]
    for i, t in enumerate(rows):
        s.text(50, 86 + i * 30, t, 19, W)


def cast(s):
    bullets(s)
    X = 640
    s.text(X, 86, "Broadcast (방송)", 22, B)
    s.text(X + 230, 86, "≠", 24, W)
    s.text(X + 270, 86, "Unicast", 22, B)
    s.text(X, 120, "효율 ↓ · 꼭 필요할 때만", 16, R)
    s.text(X + 270, 120, "콕 집어 한 곳에만", 16, W)
    # Unicast: 두 사람
    person(s, X + 300, 170)
    person(s, X + 380, 170)
    s.arrow(X + 318, 190, [[0, 0], [44, 0]], W, startArrowhead="arrow", strokeWidth=1)
    s.text(X + 270, 244, "둘만 소곤소곤 대화", 15, G)
    # Broadcast: 한 사람 → 모두
    person(s, X + 90, 160, R)
    for dx in (-60, 0, 60):
        s.arrow(X + 90, 222, [[0, 0], [dx * 0.8, 36]], R, strokeWidth=1)
    s.rect(X + 10, 262, 160, 72, R, strokeStyle="dashed", strokeWidth=1)
    for dx in (-60, 0, 60):
        s.ellipse(X + 90 + dx - 8, 272, 16, 16, B)
        vline(s, X + 90 + dx, 288, 30, B)
    s.text(X + 190, 290, "주변 모두에게 들림", 15, G)
    s.text(X + 190, 312, "→ 시끄럽고 방해가 됨", 15, R)


# ================= 장면 2: Broadcast 주소 =================
def address(s):
    s.text(40, 24, "Broadcast 주소", 28, W)
    s.text(60, 86, "MAC 주소 = 48 bit", 22, B)
    s.text(60, 136, "FF", 24, B)
    s.text(110, 140, "(16진수)  →", 18, W)
    s.text(240, 136, "1111 1111", 24, W)
    s.text(380, 140, "(2진수, 8 bit)", 18, W)
    s.rect(50, 186, 520, 56, R, roundness=ROUND, strokeWidth=2)
    s.ctext(310, 214, "FF-FF-FF-FF-FF-FF", 26, R)
    s.text(60, 254, "8 bit × 6 = 48 bit 전부 1 → Broadcast 주소", 17, W)
    s.text(60, 284, "(IP 주소에도 Broadcast 주소가 있음)", 15, G)
    X = 640
    s.text(X, 86, "주소는 두 개", 22, B)
    s.rect(X, 130, 180, 56, W, roundness=ROUND)
    s.ctext(X + 90, 158, "출발지", 20, W)
    s.arrow(X + 186, 158, [[0, 0], [70, 0]], W)
    s.rect(X + 262, 130, 180, 56, R, roundness=ROUND, strokeWidth=2)
    s.ctext(X + 352, 158, "목적지", 20, R)
    s.text(X, 210, "목적지 = FF-FF-FF-FF-FF-FF", 18, R)
    s.text(X, 240, "→ 전부 다 받으라는 뜻", 18, R)
    s.text(X, 284, "모든 비트가 1 = 모든 대상에 해당 (AND 마스크)", 15, G)


# ================= 장면 3·4: Frame 헤더와 Broadcast 전파 =================
TX, TY = 60, 190   # 토폴로지 기준점


def frame_box(s):
    s.text(40, 24, "LAN → Frame", 28, W)
    s.text(300, 40, "송장", 18, R)
    s.rect(370, 24, 520, 70, B)
    s.rect(370, 24, 150, 70, Y_, strokeWidth=2)
    s.ctext(445, 46, "Header", 18, Y_)
    s.ctext(445, 72, "Src → Dst", 16, W)
    s.rect(520, 24, 370, 70, B, fillStyle="hachure", backgroundColor="#1e3a5f")
    s.ctext(705, 59, "Data", 20, B)
    s.text(370, 104, "주소 × 2 (출발지·목적지 MAC, 각 48 bit) + 타입값", 16, W)


def pcbox(s, x, y, label, color=W):
    s.rect(x, y, 44, 34, color)
    s.ctext(x + 22, y + 17, label, 16, color)


def topology(s, mode):
    frame_box(s)
    x0, y0 = TX, TY
    # PC 1~3
    for i in range(3):
        pcbox(s, x0, y0 + i * 56, str(i + 1), R if (i == 0) else W)
        hline(s, x0 + 44, y0 + 17 + i * 56, 40, W)
    vline(s, x0 + 84, y0 + 17, 112, W)
    hline(s, x0 + 84, y0 + 73, 50, W)
    A1 = (x0 + 134, y0 + 56)
    s.rect(A1[0], A1[1], 100, 34, B, roundness=ROUND)
    s.ctext(A1[0] + 50, A1[1] + 17, "L2 Access", 15, B)
    hline(s, A1[0] + 100, y0 + 73, 120, W)
    D = (A1[0] + 220, y0 + 50)
    s.rect(D[0], D[1], 130, 46, B, roundness=ROUND, strokeWidth=3)
    s.ctext(D[0] + 65, D[1] + 14, "Distribution", 15, B)
    s.ctext(D[0] + 65, D[1] + 34, "(VLAN 지원)", 12, G)
    hline(s, D[0] + 130, y0 + 73, 120, W)
    Rt = (D[0] + 250, y0 + 50)
    s.ellipse(Rt[0], Rt[1], 90, 46, B)
    s.ctext(Rt[0] + 45, Rt[1] + 23, "Router", 15, B)
    hline(s, Rt[0] + 90, y0 + 73, 90, W)
    s.ellipse(Rt[0] + 180, y0 + 33, 150, 80, B)
    s.ctext(Rt[0] + 255, y0 + 73, "Internet", 18, B)
    # 아래 Access와 PC 4~6
    vline(s, D[0] + 65, D[1] + 46, 70, W)
    A2 = (D[0] + 15, D[1] + 116)
    s.rect(A2[0], A2[1], 100, 34, B, roundness=ROUND)
    s.ctext(A2[0] + 50, A2[1] + 17, "L2 Access", 15, B)
    vline(s, D[0] + 65, A2[1] + 34, 30, W)
    hline(s, D[0] - 5, A2[1] + 64, 140, W)
    for i in range(3):
        px = D[0] - 27 + i * 70
        vline(s, px + 22, A2[1] + 64, 20, W)
        pcbox(s, px, A2[1] + 84, str(i + 4))
    pcs_y = A2[1] + 84
    # Broadcast 전파(빨강)
    s.ellipse(x0 - 12, y0 - 12, 68, 58, R).update(strokeWidth=2)
    for i in (1, 2):
        s.arrow(x0 + 84, y0 + 17, [[0, 0], [-20, i * 56]], R, strokeWidth=1)
    s.arrow(A1[0] + 100, y0 + 66, [[0, 0], [118, 0]], R, strokeWidth=2)
    if mode == "spread":
        s.arrow(D[0] + 130, y0 + 66, [[0, 0], [118, 0]], R, strokeWidth=2)
        s.arrow(D[0] + 75, D[1] + 46, [[0, 0], [0, 68]], R, strokeWidth=2)
        for i in range(3):
            px = D[0] - 5 + i * 70
            s.arrow(D[0] + 75, A2[1] + 34, [[0, 0], [px - (D[0] + 75), 48]], R, strokeWidth=1)
        s.text(D[0] + 220, pcs_y, "✕", 30, R)
        s.text(D[0] + 260, pcs_y + 4, "4 ↔ 5 통신도 방해받음", 16, R)
    else:
        # Distribution에서 차단
        s.text(D[0] + 150, y0 + 52, "✕", 30, Y_)
        s.text(D[0] + 50, D[1] + 66, "✕", 30, Y_)
        s.rect(x0 - 20, y0 - 20, 270, 190, Y_, strokeStyle="dashed", strokeWidth=2)
        s.text(x0 - 10, y0 + 176, "Broadcast 범위", 16, Y_)
        s.rect(D[0] - 40, pcs_y - 10, 230, 56, G, strokeStyle="dashed", strokeWidth=1)
        s.text(D[0] + 200, pcs_y + 10, "영향 없음", 16, G)
        s.ellipse(Rt[0] + 10, Rt[1] + 70, 70, 44, B)
        s.ctext(Rt[0] + 45, Rt[1] + 92, "IP", 18, B)
        s.text(Rt[0] + 90, Rt[1] + 82, "IP 네트워크: IP 주소 범위로 제한", 15, B)
    return pcs_y


def spread(s):
    pcs_y = topology(s, "spread")
    Y = pcs_y + 70
    hline(s, 40, Y, 1100, G, strokeWidth=1)
    s.text(40, Y + 14, "1번이 Broadcast → Access → Distribution → Router, 다른 Access까지 모두 퍼짐", 17, R)
    s.text(40, Y + 44, "Broadcast가 끝날 때까지 나머지 호스트는 통신하지 못함 → 최소화해야 함", 17, W)


def limit(s):
    pcs_y = topology(s, "limit")
    Y = pcs_y + 70
    hline(s, 40, Y, 1100, G, strokeWidth=1)
    s.text(40, Y + 14, "Distribution 스위치 정책으로 다른 쪽에 전달하지 않음 → Broadcast가 1·2·3 안에서 끝남", 17, Y_)
    s.text(40, Y + 44, "장점: 4·5·6은 영향 없음 → 운영 효율 ↑", 17, W)
    s.text(40, Y + 72, "단점: 꼭 필요한 Broadcast에 반응하지 못할 수 있음", 17, R)


# ================= 장면 5~7: Physical·Logical, 가상화, LAN과 WAN =================
SX, SY, SW, SH = 230, 90, 170, 40
LAYERS = ["HTTP", "(Presentation)", "SSL", "TCP, UDP", "Internet (IP)", "Ethernet", "(Physical)"]


def stack(s):
    s.text(SX + 20, 40, "OSI 7 Layer", 24, W)
    for i, name in enumerate(LAYERS):
        y = SY + i * SH
        dim = name.startswith("(")
        s.rect(SX, y, SW, SH, W)
        s.ctext(SX + SW / 2, y + SH / 2, name, 13 if dim else 16, G if dim else B)
    hline(s, 40, SY + 3 * SH, SX + SW + 20 - 40, W, strokeWidth=1)
    s.text(110, SY + 3 * SH - 24, "User mode", 14, W)
    s.text(110, SY + 3 * SH + 3, "Kernel mode", 14, W)
    hline(s, 40, SY + 5 * SH, SX + SW + 20 - 40, W, strokeWidth=1)
    s.text(44, SY + 5 * SH - 20, "S/W", 14, B)
    s.text(44, SY + 5 * SH + 6, "H/W", 15, B)
    s.text(70, SY + 4 * SH + 3, "Logical", 17, B)
    s.text(146, SY + 4 * SH + 6, "(Virtual)", 13, R)
    s.text(96, SY + 6 * SH + 4, "Physical", 18, B)
    s.arrow(SX - 14, SY + 7 * SH, [[0, 0], [0, -2 * SH]], R, startArrowhead="arrow", strokeWidth=1)
    X = SX + SW + 16
    s.text(X, SY + 4 * SH + 9, "→ IPv4 주소 · 논리적", 16, B)
    s.text(X, SY + 5 * SH + 9, "→ MAC 주소 · 물리적", 16, B)
    s.arrow(X + 180, SY + 4 * SH + 20, [[0, 0], [30, 0]], R)
    s.text(X + 216, SY + 4 * SH + 9, "가상", 16, R)


def logical(s):
    stack(s)
    Y = SY + 7 * SH + 30
    s.text(40, Y, "Physical(물리적): 전기 신호·랜 케이블처럼 눈에 보이고 손에 잡히는 것으로 설명", 16, W)
    s.text(40, Y + 28, "Logical(논리적) = Virtual(가상): 실체 없이 논리적으로만 존재 (예: 화면 속 마우스 포인터)", 16, W)


def virt(s):
    logical(s)
    X = 860
    s.text(X, 40, "CPU → Machine", 22, B)
    s.text(X, 76, "S/W로 구현하면", 16, W)
    s.text(X, 100, "→ Virtual Machine", 22, R)
    s.text(X, 136, "H/W를 S/W로 구현", 16, W)
    s.text(X, 160, "= 가상화 기술", 18, R)


def lanwan(s):
    virt(s)
    s.rect(SX, SY + 5 * SH, 14, 2 * SH, Y_, fillStyle="hachure", backgroundColor=Y_)
    s.rect(SX - 4, SY + 4 * SH - 2, SW + 8, SH + 4, Y_, strokeWidth=2)
    s.text(740, SY + 4 * SH - 2, "WAN", 28, Y_)
    s.text(740, SY + 5 * SH + 20, "LAN", 28, Y_)
    s.text(860, 230, "LAN ≒ 물리 네트워크 (L1~L2)", 16, Y_)
    s.text(860, 258, "WAN(인터넷) ≒ 논리 네트워크 (L3~)", 16, Y_)
    s.text(860, 292, "논리 네트워크는 물리 네트워크", 16, W)
    s.text(860, 316, "위에 존재 (몸 위의 정신처럼)", 16, W)
    s.text(860, 352, "※ 정답이 아닌 이해를 돕는 요령", 14, G)
    s.text(860, 376, "※ MAN은 제외", 14, G)


specs = [
    ("01_Broadcast와_Unicast", 360, [cast]),
    ("02_Broadcast_주소", 330, [address]),
    ("03_Frame_헤더와_Broadcast_전파", 590, [spread]),
    ("04_Broadcast_범위_제한", 620, [limit]),
    ("05_Physical과_Logical", 470, [logical]),
    ("06_가상화_기술", 470, [virt]),
    ("07_LAN과_WAN의_경계", 470, [lanwan]),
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
