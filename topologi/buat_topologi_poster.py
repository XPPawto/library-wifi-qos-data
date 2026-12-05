"""Diagram topologi untuk poster (gaya sama dengan poster WiFi QoS).
Data diambil dari topologi Packet Tracer: Topologi_Perpus_Unsri_InterVLAN.pkt (folder yang sama)
Jalankan: python buat_topologi_poster.py   ->  topologi_perpus_unsri_poster.png
"""
import os
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Arc, Polygon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "topologi_perpus_unsri_poster.png")

# ---- palet (sama dengan poster) ----
GREEN_D = "#0E3B2E"   # hijau tua poster
GREEN = "#2E9E6B"     # VLAN 10
ORANGE = "#F5A524"    # VLAN 20
BLUE = "#5B8DEF"      # VLAN 30
RED = "#E5484D"
INK = "#101828"
MUTED = "#667085"
LINE = "#D0D5DD"
WAN = "#98A2B3"
mpl.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]

XMAX, YMAX = 36.5, 18.2
fig, ax = plt.subplots(figsize=(18, 9), dpi=200)
ax.set_xlim(0, XMAX); ax.set_ylim(0, YMAX); ax.set_aspect("equal"); ax.axis("off")
fig.patch.set_facecolor("white")


def card(x, y, w, h, fc, ec, lw=1.8, r=0.5, z=0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, zorder=z))


# ---- zona ----
card(0.3, 6.6, 9.3, 7.0, "#F4F5F7", "#E4E7EC", r=0.6)
ax.text(0.8, 13.05, "INTERNET / ISP", fontsize=11.5, fontweight="bold", color=MUTED, va="center")
card(10.0, 0.8, 26.2, 16.6, "#F1F8F4", "#CFE8DB", r=0.6)
ax.text(10.5, 16.85, "UNIVERSITAS SRIWIJAYA LIBRARY  -  CAMPUS NETWORK", fontsize=11.5, fontweight="bold", color=MUTED, va="center")

# ---- posisi node (titik tengah ikon) ----
POS = {
    "Server-Internet": (2.6, 10.0), "R-ISP": (7.6, 10.0),
    "R-UNSRI-GW": (13.2, 10.0), "SW-CORE": (19.0, 10.0),
    "Server-Perpus": (19.0, 15.0),
    "SW-LT1": (24.0, 13.0), "SW-LT2": (24.0, 5.0),
    "AP-LT1": (29.5, 14.6), "PC-Staff": (29.5, 10.4), "AP-LT2": (29.5, 5.0),
    "Laptop-Mhs1": (34.0, 14.6), "Laptop-Mhs2": (34.0, 5.0),
}
TW, TH = 2.0, 1.6   # ukuran ubin ikon


# ---- glyph ikon ----
def g_router(cx, cy):
    ax.add_patch(Circle((cx, cy), 0.5, fc="none", ec="white", lw=2.0, zorder=6))
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        ax.annotate("", xy=(cx + dx * 0.34, cy + dy * 0.34), xytext=(cx, cy),
                    arrowprops=dict(arrowstyle="-|>", color="white", lw=1.6, mutation_scale=7), zorder=7)


def g_switch(cx, cy):
    ax.annotate("", xy=(cx + 0.55, cy + 0.2), xytext=(cx - 0.55, cy + 0.2),
                arrowprops=dict(arrowstyle="-|>", color="white", lw=2.0, mutation_scale=9), zorder=7)
    ax.annotate("", xy=(cx - 0.55, cy - 0.2), xytext=(cx + 0.55, cy - 0.2),
                arrowprops=dict(arrowstyle="-|>", color="white", lw=2.0, mutation_scale=9), zorder=7)


def g_ap(cx, cy):
    ax.add_patch(Circle((cx, cy - 0.28), 0.08, fc="white", ec="white", zorder=7))
    for r in (0.3, 0.55, 0.8):
        ax.add_patch(Arc((cx, cy - 0.28), 2 * r, 2 * r, theta1=40, theta2=140, ec="white", lw=2.0, zorder=6))


def g_laptop(cx, cy):
    ax.add_patch(FancyBboxPatch((cx - 0.5, cy - 0.12), 1.0, 0.68, boxstyle="round,pad=0,rounding_size=0.06", fc="none", ec=INK, lw=2.0, zorder=6))
    ax.add_patch(Polygon([(cx - 0.7, cy - 0.12), (cx + 0.7, cy - 0.12), (cx + 0.55, cy - 0.34), (cx - 0.55, cy - 0.34)], fc=INK, ec=INK, zorder=6))


def g_pc(cx, cy):
    ax.add_patch(FancyBboxPatch((cx - 0.52, cy - 0.12), 1.04, 0.72, boxstyle="round,pad=0,rounding_size=0.06", fc="none", ec=INK, lw=2.0, zorder=6))
    ax.plot([cx, cx], [cy - 0.12, cy - 0.34], color=INK, lw=2.0, zorder=6)
    ax.plot([cx - 0.3, cx + 0.3], [cy - 0.36, cy - 0.36], color=INK, lw=2.4, solid_capstyle="round", zorder=6)


def g_server(cx, cy):
    for yy in (0.34, 0.0, -0.34):
        ax.add_patch(FancyBboxPatch((cx - 0.5, cy + yy - 0.13), 1.0, 0.26, boxstyle="round,pad=0,rounding_size=0.05", fc="none", ec="white", lw=1.9, zorder=6))
        ax.add_patch(Circle((cx + 0.33, cy + yy), 0.05, fc="white", ec="white", zorder=7))


KIND = {"router": (GREEN_D, g_router), "switch": ("#2F6F58", g_switch), "ap": (GREEN, g_ap),
        "server": ("#475467", g_server), "laptop": ("white", g_laptop), "pc": ("white", g_pc)}


def node(name, kind, lines, accent=None, side="below"):
    cx, cy = POS[name]
    fc, glyph = KIND[kind]
    ec = fc if fc != "white" else INK
    card(cx - TW / 2 + 0.07, cy - TH / 2 - 0.07, TW, TH, "#00000014", "none", lw=0, r=0.28, z=2)  # bayangan
    card(cx - TW / 2, cy - TH / 2, TW, TH, fc, ec, lw=2.2, r=0.28, z=5)
    glyph(cx, cy + 0.02)
    if side == "below":
        ax.text(cx, cy - TH / 2 - 0.42, name, fontsize=12, fontweight="bold", color=INK, ha="center", va="center", zorder=8)
        for i, t in enumerate(lines):
            ax.text(cx, cy - TH / 2 - 0.9 - i * 0.4, t, fontsize=9.6, color=MUTED, ha="center", va="center", zorder=8)
    else:  # teks di sisi kanan ikon
        x0 = cx + TW / 2 + 0.35
        ax.text(x0, cy + 0.35, name, fontsize=12, fontweight="bold", color=INK, ha="left", va="center", zorder=8)
        for i, t in enumerate(lines):
            ax.text(x0, cy - 0.15 - i * 0.4, t, fontsize=9.6, color=MUTED, ha="left", va="center", zorder=8)
    if accent:
        ax.add_patch(Circle((cx + TW / 2 - 0.02, cy + TH / 2 - 0.02), 0.2, fc=accent, ec="white", lw=1.8, zorder=9))


def pill(x, y, text, color, fs=9.0, tc="white"):
    ax.text(x, y, text, fontsize=fs, fontweight="bold", color=tc, ha="center", va="center", zorder=9,
            bbox=dict(boxstyle="round,pad=0.28,rounding_size=0.8", fc=color, ec="none"))


# ---- kabel ----
def edge_pt(a, b):
    (x1, y1), (x2, y2) = POS[a], POS[b]
    v = np.array([x2 - x1, y2 - y1], float); u = v / np.hypot(*v)
    tx = (TW / 2) / abs(u[0]) if abs(u[0]) > 1e-9 else 1e9
    ty = (TH / 2) / abs(u[1]) if abs(u[1]) > 1e-9 else 1e9
    return np.array([x1, y1]) + u * min(tx, ty), u


def link(a, b, pa, pb, color, lw=3.4, ls="-", mid=None, mid_color=None, port_side=1.0, mid_off=0.95):
    p1, u = edge_pt(a, b); p2, _ = edge_pt(b, a)
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw, ls=ls, solid_capstyle="round", zorder=3)
    n = np.array([-u[1], u[0]]) * port_side
    for p, txt, sgn in ((p1, pa, 1), (p2, pb, -1)):
        if txt:
            q = p + u * sgn * 0.95 + n * 0.42
            ax.text(q[0], q[1], txt, fontsize=8.6, color=INK, ha="center", va="center", zorder=8,
                    bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=LINE, lw=0.8))
    if mid:
        m = (p1 + p2) / 2 - n * mid_off
        pill(m[0], m[1], mid, mid_color or color, 8.8)


link("Server-Internet", "R-ISP", "Fa0", "Gi0/1", WAN, mid="8.8.8.0/24", mid_off=-1.0)
link("R-ISP", "R-UNSRI-GW", "Gi0/0", "Gi0/1", WAN, mid="WAN 203.0.113.0/30", mid_off=-1.0)
link("R-UNSRI-GW", "SW-CORE", "Gi0/0", "Gi0/1", GREEN_D, lw=5.0, mid="TRUNK 10/20/30", mid_off=-1.0)
link("SW-CORE", "Server-Perpus", "Fa0/3", "Fa0", BLUE, port_side=-1.0)
link("SW-CORE", "SW-LT1", "Fa0/1", "Fa0/1", GREEN_D, lw=5.0, mid="TRUNK")
link("SW-CORE", "SW-LT2", "Fa0/2", "Fa0/1", GREEN_D, lw=5.0, mid="TRUNK", mid_off=-0.95)
link("SW-LT1", "AP-LT1", "Fa0/2", None, GREEN)
link("SW-LT1", "PC-Staff", "Fa0/3", "Fa0", ORANGE, port_side=-1.0)
link("SW-LT2", "AP-LT2", "Fa0/2", None, GREEN)
link("AP-LT1", "Laptop-Mhs1", None, None, GREEN, lw=2.6, ls=(0, (2.2, 2.2)), mid="Wi-Fi 5 GHz", mid_off=0.6)
link("AP-LT2", "Laptop-Mhs2", None, None, GREEN, lw=2.6, ls=(0, (2.2, 2.2)), mid="Wi-Fi 5 GHz", mid_off=0.6)

# ---- node ----
node("Server-Internet", "server", ["8.8.8.8", "(public DNS)"])
node("R-ISP", "router", ["Gi0/0  203.0.113.1/30", "Gi0/1  8.8.8.1/24"])
node("R-UNSRI-GW", "router", ["Gateway + DHCP + PAT", "ACL on Gi0/0.10 (in)"])
node("SW-CORE", "switch", ["Catalyst 2960", "VLAN 10 / 20 / 30"])
node("Server-Perpus", "server", ["10.8.139.10 (static)", "VLAN 30"], accent=BLUE, side="right")
node("SW-LT1", "switch", ["Floor 1 switch"])
node("SW-LT2", "switch", ["Floor 2 switch"])
node("AP-LT1", "ap", ["Access point, VLAN 10"], accent=GREEN)
node("AP-LT2", "ap", ["Access point, VLAN 10"], accent=GREEN)
node("PC-Staff", "pc", ["10.8.138.11 (DHCP)", "VLAN 20"], accent=ORANGE)
node("Laptop-Mhs1", "laptop", ["10.8.136.13 (DHCP)", "VLAN 10"], accent=GREEN)
node("Laptop-Mhs2", "laptop", ["10.8.136.14 (DHCP)", "VLAN 10"], accent=GREEN)

# ---- kotak subinterface (router-on-a-stick) ----
bx, by, bw, bh = 10.3, 1.4, 6.3, 3.9
card(bx, by, bw, bh, "white", GREEN_D, lw=2.0, r=0.35, z=4)
ax.text(bx + 0.35, by + bh - 0.5, "Router-on-a-stick", fontsize=11, fontweight="bold", color=GREEN_D, va="center", zorder=8)
ax.text(bx + 0.35, by + bh - 1.1, "R-UNSRI-GW Gi0/0 subinterfaces", fontsize=9.2, color=MUTED, va="center", zorder=8)
for i, (c, sub, txt) in enumerate([(GREEN, "Gi0/0.10", "VLAN 10   10.8.136.1/23"),
                                   (ORANGE, "Gi0/0.20", "VLAN 20   10.8.138.1/24"),
                                   (BLUE, "Gi0/0.30", "VLAN 30   10.8.139.1/24")]):
    yy = by + bh - 1.9 - i * 0.62
    ax.add_patch(Circle((bx + 0.5, yy), 0.16, fc=c, ec="none", zorder=8))
    ax.text(bx + 0.85, yy, sub, fontsize=9.8, fontweight="bold", color=INK, va="center", zorder=8)
    ax.text(bx + 2.3, yy, txt, fontsize=9.6, color=INK, va="center", zorder=8)

# ---- kotak ACL ----
cx0, cy0, cw, ch = 17.0, 1.4, 5.6, 3.9
card(cx0, cy0, cw, ch, "#FEF3F2", RED, lw=2.0, r=0.35, z=4)
ax.text(cx0 + 0.35, cy0 + ch - 0.5, "ACL BLOCK-MHS-TO-STAFF", fontsize=10.2, fontweight="bold", color="#B42318", va="center", zorder=8)
ax.text(cx0 + 0.35, cy0 + ch - 1.1, "Gi0/0.10, direction in", fontsize=9.2, color=MUTED, va="center", zorder=8)
for i, (t, lab, col) in enumerate([("VLAN 10  to  VLAN 20", "DENY", RED),
                                   ("VLAN 10  to  VLAN 30", "PERMIT", GREEN),
                                   ("VLAN 10  to  Internet", "PERMIT", GREEN)]):
    yy = cy0 + ch - 1.9 - i * 0.62
    ax.text(cx0 + 0.35, yy, t, fontsize=9.8, color=INK, va="center", zorder=8)
    pill(cx0 + cw - 0.9, yy, lab, col, 8.4)

# ---- legenda ----
card(0.3, 0.8, 9.3, 5.2, "white", LINE, lw=1.4, r=0.4, z=1)
lx, ytop, step = 0.8, 5.3, 0.7
ax.text(lx, ytop, "LEGEND", fontsize=10.2, fontweight="bold", color=MUTED, va="center", zorder=8)
for i, (c, t) in enumerate([(GREEN, "VLAN 10  Student Wi-Fi  10.8.136.0/23"), (ORANGE, "VLAN 20  Library staff  10.8.138.0/24"),
                            (BLUE, "VLAN 30  Library servers  10.8.139.0/24")]):
    yy = ytop - (i + 1) * step
    ax.add_patch(Circle((lx + 0.2, yy), 0.16, fc=c, ec="none", zorder=8))
    ax.text(lx + 0.65, yy, t, fontsize=9.6, color=INK, va="center", zorder=8)
yy = ytop - 4 * step
ax.plot([lx, lx + 0.42], [yy, yy], color=GREEN_D, lw=5, solid_capstyle="round", zorder=8)
ax.text(lx + 0.65, yy, "Trunk 802.1Q (VLAN 10, 20, 30)", fontsize=9.6, color=INK, va="center", zorder=8)
yy = ytop - 5 * step
ax.plot([lx, lx + 0.42], [yy, yy], color=WAN, lw=3.4, solid_capstyle="round", zorder=8)
ax.text(lx + 0.65, yy, "Routed WAN / Internet link", fontsize=9.6, color=INK, va="center", zorder=8)

fig.savefig(OUT, dpi=200, bbox_inches="tight", pad_inches=0.15, facecolor="white")
print("OK ->", OUT)
