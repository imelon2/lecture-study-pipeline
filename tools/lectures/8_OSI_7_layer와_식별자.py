"""8강 학습용 도식: OSI 7 layer와 식별자 (학습 범위 → 식별자 → Port 번호 → ipconfig → DoD)."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from excalidraw_scene import Scene, save, frame_origin, W, B, R

G = "#9ca3af"  # 보조 설명(회색)
ROUND = {"type": 3}

# ---------- 공통 격자 ----------
TOP, U_K, S_H, BOT = 110, 260, 420, 560      # User | Kernel, S/W | H/W 경계
X_L, X_LINE_END = 40, 720
DOD_X, DOD_W = 165, 165                      # DoD 열
OSI_X, OSI_W = 345, 180                      # OSI 7 Layer 열
IMP_X, IMP_W = 580, 125                      # 구현 요소 열
ID_X = 760                                   # 식별자 열
ROWS = [  # (계층, 프로토콜, 계층 이름, 위, 아래)
    ("L7", "HTTP", "Application", TOP, 170),
    ("L6", "–", "Presentation", 170, 210),
    ("L5", "SSL (TLS)", "Session", 210, U_K),
    ("L4", "TCP, UDP", "Transport", U_K, 330),
    ("L3", "Internet (IP)", "Network", 330, S_H),
    ("L2", "Ethernet", "Data Link", S_H, 490),
    ("L1", "다루지 않음", "Physical", 490, BOT),
]
MID = {lv: (a + b) / 2 for lv, _, _, a, b in ROWS}


def box(s, x, y, w, h, label=None, size=20, color=W, stroke=W, **kw):
    s.rect(x, y, w, h, stroke, **kw)
    if label:
        s.ctext(x + w / 2, y + h / 2, label, size, color)


def stage_base(s):
    s.text(40, 24, "OSI 7 layer와 식별자", 28, W)
    for y in (U_K, S_H):
        s.line(X_L, y, [[0, 0], [X_LINE_END - X_L, 0]])
    s.text(X_L, U_K - 30, "User mode", 18)
    s.text(X_L, U_K + 8, "Kernel mode", 18)
    s.text(X_L, S_H - 30, "S/W", 18)
    s.text(X_L, S_H + 8, "H/W", 18)
    # DoD 열(비어 있음)
    s.rect(DOD_X, TOP, DOD_W, BOT - TOP, W)
    # OSI 7 Layer 열
    s.ctext(OSI_X + OSI_W / 2, 84, "OSI 7 Layer", 22, B)
    s.rect(OSI_X, TOP, OSI_W, BOT - TOP, W)
    for lv, proto, name, a, b in ROWS:
        s.rect(OSI_X, a, OSI_W, b - a, W, strokeWidth=1)
        s.text(OSI_X + 6, a + 4, lv, 13, G)
        if b - a >= 50:
            s.ctext(OSI_X + OSI_W / 2 + 8, (a + b) / 2 - 8, proto, 19,
                    G if lv == "L1" else B)
            s.ctext(OSI_X + OSI_W / 2 + 8, (a + b) / 2 + 14, name, 13, G)
        else:
            s.ctext(OSI_X + OSI_W / 2 + 8, (a + b) / 2, f"{name} (–)", 13, G)


def stage_impl(s):
    # Chrome 창 + Socket
    s.rect(IMP_X, 118, IMP_W, 62, W, roundness=ROUND)
    s.line(IMP_X, 136, [[0, 0], [IMP_W, 0]], strokeWidth=1)
    s.text(IMP_X + IMP_W - 18, 117, "x", 14)
    s.ctext(IMP_X + IMP_W / 2, 158, "Chrome", 20, W)
    s.ellipse(IMP_X + 37, 198, 50, 44, B)
    s.text(IMP_X + IMP_W - 25, 206, "Socket", 15, G)
    # Kernel: TCP / IP, Driver
    s.rect(IMP_X, 268, IMP_W, 110, W)
    s.line(IMP_X, 323, [[0, 0], [IMP_W, 0]], strokeStyle="dashed", strokeWidth=1)
    s.ctext(IMP_X + IMP_W / 2, 296, "TCP", 19, W)
    s.ctext(IMP_X + IMP_W / 2, 351, "IP", 19, W)
    box(s, IMP_X, 384, IMP_W, 30, "Driver", 16)
    # H/W: NIC
    box(s, IMP_X, 440, IMP_W, 100, "NIC", 20)
    # OSI 계층 ↔ 구현 요소 대응(점선)
    bx = OSI_X + OSI_W + 14
    for a, b, y_imp in ((TOP, U_K, 149), (U_K, 330, 296), (330, S_H, 351)):
        s.line(bx, a + 6, [[0, 0], [0, b - a - 12]], B, strokeWidth=1)
        s.line(bx, (a + b) / 2, [[0, 0], [IMP_X - bx - 4, y_imp - (a + b) / 2]], B,
               strokeStyle="dashed", strokeWidth=1)
    # L2 ↔ Driver + NIC
    s.line(bx, S_H + 6, [[0, 0], [0, 490 - S_H - 12]], B, strokeWidth=1)
    s.line(IMP_X - 12, 384, [[0, 0], [0, 156]], B, strokeWidth=1)
    s.line(bx, MID["L2"], [[0, 0], [IMP_X - 12 - bx, 0]], B, strokeStyle="dashed",
           strokeWidth=1)


def stage_scope(s):
    s.text(ID_X, 118, "Chrome: HTTP + SSL = HTTPS", 18, W)
    s.text(ID_X, 146, "L5~L7을 User mode Process가 구현", 15, G)
    s.text(ID_X, 285, "TCP: L4 전송 계층", 18, W)
    s.text(ID_X, 312, "TCP 위주, UDP 함께", 15, G)
    s.text(ID_X, 345, "IP: L3 인터넷 계층", 18, W)
    s.text(ID_X, 372, "IPv4만 다룸", 15, G)
    s.text(ID_X, 440, "Driver + NIC: L2", 18, W)
    s.text(ID_X, 467, "유선 네트워크 = Ethernet", 15, G)
    s.text(ID_X, 512, "L1 물리 계층(전선 규격·신호)", 15, G)
    s.text(ID_X, 534, "은 다루지 않음", 15, G)


ID_ROWS = [("L4", "Port 번호", None), ("L3", "IP 주소 (IPv4·IPv6)", "Host"),
           ("L2", "MAC 주소", "NIC (LAN 카드)")]


def stage_ids(s, port_target=False):
    s.ctext(ID_X + 190, 84, "식별자", 22, B)
    for lv, ident, target in ID_ROWS:
        y = MID[lv]
        s.arrow(IMP_X + IMP_W + 6, y, [[0, 0], [ID_X - IMP_X - IMP_W - 14, 0]], W,
                strokeWidth=1)
        s.text(ID_X, y - 14, ident, 21, R)
        if target:
            s.text(ID_X + 10, y + 16, f"→ {target} 식별", 16, W)
    s.text(ID_X + 10, MID["L2"] + 42, "48비트 · 하드웨어(물리적) 주소", 14, G)
    s.text(ID_X + 10, MID["L3"] + 42, "인터넷에 연결된 컴퓨터", 14, G)
    if not port_target:
        s.text(ID_X + 10, MID["L4"] + 16, "→ 관점에 따라 다름", 16, W)


def stage_port(s):
    stage_ids(s, port_target=True)
    rows = [("Process", "PC·서버 등 엔드포인트 관리 관점"),
            ("Service", "L3·L4 네트워크 관리 관점"),
            ("Interface", "L2 스위치·공유기 단자 관점")]
    s.rect(ID_X - 10, 112, 400, 150, B, strokeStyle="dashed", strokeWidth=1)
    for i, (name, sub) in enumerate(rows):
        y = 124 + i * 46
        s.text(ID_X + 4, y, name, 20, B)
        s.text(ID_X + 118, y + 4, sub, 15, W)
    s.arrow(ID_X + 50, MID["L4"] - 18, [[0, 0], [0, 262 - MID["L4"] + 22]], B,
            strokeWidth=1)


def stage_dod(s):
    s.ctext(DOD_X + DOD_W / 2, 84, "DoD 모델", 22, B)
    for a, b, name, sub in ((TOP, U_K, "Application", "L5~L7"),
                            (U_K, 330, "Host-to-Host", "L4 (호스트 = 컴퓨터)"),
                            (330, S_H, "Internet", "L3"),
                            (S_H, BOT, "Network Access", "L1 + L2 (하드웨어)")):
        s.rect(DOD_X, a, DOD_W, b - a, W, strokeWidth=1)
        s.ctext(DOD_X + DOD_W / 2, (a + b) / 2 - 10, name, 18, B)
        s.ctext(DOD_X + DOD_W / 2, (a + b) / 2 + 14, sub, 13, G)
    s.rect(DOD_X - 4, S_H + 3, DOD_W + OSI_W + 20, BOT - S_H - 6, R,
           strokeStyle="dashed", strokeWidth=1)


def stage_ipconfig(s):
    s.text(40, 24, "ipconfig /all 로 확인하는 식별자", 28, W)
    s.rect(40, 80, 1100, 380, W, roundness=ROUND)
    s.line(40, 110, [[0, 0], [1100, 0]], strokeWidth=1)
    s.text(56, 84, "명령 프롬프트 (Windows)", 15, G)
    rows = [
        (125, "C:\\> ipconfig /all", W, 18),
        (165, "무선 LAN 어댑터 Wi-Fi 2:", W, 18),
        (205, "   설명 . . . . . . : Realtek 8812BU Wireless LAN 802.11ac USB NIC #2", G, 17),
        (245, "   물리적 주소 . . : 88-36-6C-F5-E8-3E", R, 19),
        (285, "   IPv4 주소 . . . : 192.168.50.14", B, 19),
        (325, "   서브넷 마스크 . : 255.255.255.0", G, 17),
        (360, "   기본 게이트웨이 : 192.168.50.1", G, 17),
        (395, "   DNS 서버 . . . : 8.8.8.8", G, 17),
    ]
    for y, t, c, size in rows:
        s.text(60, y, t, size, c)
    s.arrow(560, 257, [[0, 0], [90, 0]], R, strokeWidth=1)
    s.text(660, 230, "MAC 주소", 20, R)
    s.text(660, 266, "48비트 = 16진수 2자리 × 6", 15, W)
    s.arrow(560, 297, [[0, 0], [90, 0]], B, strokeWidth=1)
    s.text(660, 286, "IP 주소 (IPv4)", 20, B)
    s.rect(40, 480, 1100, 56, B, roundness=ROUND, strokeWidth=1)
    s.ctext(590, 508, "Linux에서는 ifconfig (p가 아니라 f)", 18, B)


specs = [
    ("01_OSI_7_Layer와_학습_범위", 590, [stage_base, stage_impl, stage_scope]),
    ("02_MAC_주소와_IP_주소", 590, [stage_base, stage_impl, stage_ids]),
    ("03_Port_번호", 590, [stage_base, stage_impl, stage_port]),
    ("04_ipconfig", 560, [stage_ipconfig]),
    ("05_DoD_모델", 590, [stage_base, stage_impl, stage_port, stage_dod]),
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
