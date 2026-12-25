#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Shared ZynthianTouchWidget base for the full Calf Studio Gear LV2 bundle (51 plugins)."""

import math
import re

from zyngui.zynthian_widget_touch import (
    TouchSection,
    TouchSubpage,
    ZynthianTouchWidget,
    format_zctrl_value,
    mix_hex,
    zctrl_norm,
    zctrl_toggle,
)

MULTI_INSTANCE = True

VIZ_ACCENTS = {
    "dynamics": "#4ea1f3",
    "eq": "#ff922b",
    "drive": "#f76707",
    "space": "#51cf66",
    "organ": "#e5993e",
    "instrument": "#a78bfa",
    "utility": "#38c99a",
}


def _norm_key(name):
    return re.sub(r"[^a-z0-9]+", "_", str(name or "").strip().lower()).strip("_")


class CalfTouchWidget(ZynthianTouchWidget):
    """Category-aware ZynthianTouchWidget base for all 51 Calf Studio Gear LV2 plugins."""

    MULTI_INSTANCE = True
    SHOW_ENCODER_BADGES = False
    short_bold_cuias = ("arrow_up", "arrow_down")

    PLUGIN_TITLE = "Calf"
    VIZ_KIND = "space"
    SECTION_SPECS = []
    MONITOR_SYMS = ()

    def __init__(self, parent):
        super().__init__(parent)
        self._ctrl_by_norm = {}
        self._apply_calf_palette()

    def font(self, size, bold=False):
        return self.fit_font("", 0, size, bold=bold)

    def _apply_calf_palette(self):
        accent = VIZ_ACCENTS.get(self.VIZ_KIND, "#4ea1f3")
        self.pal["bg"] = "#13171d"
        self.pal["panel"] = "#1c222b"
        self.pal["panel_alt"] = "#252d3a"
        self.pal["accent"] = accent
        self.pal["border"] = "#303a49"
        self.pal["grid"] = "#232c39"
        self.pal["text"] = "#eef3fa"
        self.pal["dim"] = "#8f9eb3"
        try:
            self.widget_canvas.configure(bg=self.pal["bg"])
        except Exception:
            pass

    def _index_controls(self, processor):
        self._ctrl_by_norm = {}
        cdict = getattr(processor, "controllers_dict", None) or {}
        for k, z in cdict.items():
            if z is None:
                continue
            sym = getattr(z, "symbol", None) or k
            for cand in (_norm_key(sym), _norm_key(k)):
                if cand:
                    self._ctrl_by_norm.setdefault(cand, z)

    def _ctrl(self, key):
        return self._ctrl_by_norm.get(_norm_key(key))

    def _norm(self, key, default=0.5):
        z = self._ctrl(key)
        return zctrl_norm(z) if z is not None else default

    def _mon(self, *keys, default=0.0):
        mons = getattr(self, "monitors", None) or {}
        for k in keys:
            if k in mons:
                try:
                    return float(mons[k])
                except Exception:
                    pass
        return default

    def build_sections(self):
        self._index_controls(self.processor)
        accent = VIZ_ACCENTS.get(self.VIZ_KIND, self.pal["accent"])
        sections = []
        for sec_title, sub_specs in self.SECTION_SPECS:
            subpages = []
            for sub_title, keys in sub_specs:
                ctrls = []
                for k in keys:
                    z = self._ctrl(k)
                    if z is not None:
                        ctrls.append(z)
                if ctrls:
                    subpages.append(TouchSubpage(sub_title, ctrls[:4]))
            if subpages:
                sections.append(TouchSection(sec_title, accent, subpages))
        return sections

    def state_snapshot(self):
        vals = tuple(
            (k, round(zctrl_norm(z), 4))
            for k, z in sorted(self._ctrl_by_norm.items())
        )
        mons = tuple(
            (k, round(self._mon(k, default=0.0), 3))
            for k in self.MONITOR_SYMS
        )
        return (
            self.active_section_idx,
            self.active_subpage_idx,
            self.width,
            self.height,
            vals,
            mons,
        )

    def draw_custom_body(self, rx0, ry0, rx1, ry1):
        c = self.widget_canvas
        if not self._sections or self.active_section_idx >= len(self._sections):
            return
        section = self._sections[self.active_section_idx]
        if not section.subpages or self.active_subpage_idx >= len(section.subpages):
            return
        subpage = section.subpages[self.active_subpage_idx]
        w = rx1 - rx0
        h = ry1 - ry0
        if w < 80 or h < 60:
            return

        accent = section.accent or self.pal["accent"]
        pad = max(4, int(min(w, h) * 0.025))
        viz_h = max(46, int(h * 0.40))
        vx0, vy0, vx1, vy1 = rx0 + pad, ry0 + pad, rx1 - pad, ry0 + pad + viz_h

        self.draw_rounded_rect(vx0, vy0, vx1, vy1, radius=8, fill="#0e131a", outline=self.pal["border"])

        # Optional Bypass LED pill in top-right of viz card
        byp = self._ctrl("bypass")
        if byp is not None and (vx1 - vx0) > 140:
            pw = 66
            px0, py0, px1, py1 = vx1 - pw - 6, vy0 + 5, vx1 - 6, vy0 + 25
            active_byp = zctrl_norm(byp) >= 0.5
            self.draw_led_pill(px0, py0, px1, py1, "BYP", active_byp, "#ff6b6b", "toggle", byp)

        kind = self.VIZ_KIND
        if kind == "dynamics":
            self._draw_dynamics_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)
        elif kind == "eq":
            self._draw_eq_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)
        elif kind == "drive":
            self._draw_drive_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)
        elif kind == "organ":
            self._draw_organ_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)
        elif kind == "instrument":
            self._draw_instrument_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)
        elif kind == "utility":
            self._draw_utility_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)
        else:
            self._draw_space_viz(c, vx0 + 8, vy0 + 8, vx1 - 8, vy1 - 8, accent)

        cy0 = vy1 + pad
        cy1 = ry1 - pad
        if cy1 - cy0 >= 32 and subpage.controls:
            self.draw_control_grid(rx0 + pad, cy0, rx1 - pad, cy1, zctrls=subpage.controls, accent=accent)

    def _draw_dynamics_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        # Left: transfer curve; Right: GR meter
        gw = max(32, int(w * 0.68))
        gx1 = x0 + gw
        c.create_line(x0, y1 - 2, gx1, y0 + 2, fill=self.pal["grid"], dash=(3, 3))
        thr = self._norm("threshold", self._norm("limit", 0.55))
        rat = 1.0 + self._norm("ratio", 0.35) * 9.0
        pts = []
        for i in range(25):
            t = i / 24.0
            y = t if t <= thr else thr + (t - thr) / rat
            pts.extend([x0 + t * gw, y1 - 2 - max(0.0, min(1.0, y)) * (h - 6)])
        c.create_line(*pts, fill=accent, width=2, smooth=True)
        # GR bar on right
        gr = self._mon("compression", "gating", "att", default=1.0)
        gr_n = max(0.0, min(1.0, 1.0 - gr if gr <= 1.0 else 0.0))
        bx0, bx1 = gx1 + 14, x1 - 6
        if bx1 - bx0 >= 16:
            c.create_rectangle(bx0, y0 + 24, bx1, y1 - 12, fill="#1a2230", outline=self.pal["border"])
            bh = int((y1 - y0 - 36) * gr_n)
            if bh > 1:
                c.create_rectangle(bx0 + 2, y0 + 24, bx1 - 2, y0 + 24 + bh, fill="#ff6b6b", outline="")
            c.create_text((bx0 + bx1) * 0.5, y1 - 5, text="GR", fill=self.pal["dim"], font=self.font(9, bold=True))
        c.create_text(x0 + 2, y0 + 2, text=self.PLUGIN_TITLE, anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))

    def _draw_eq_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        mid_y = y0 + h * 0.5
        c.create_line(x0, mid_y, x1, mid_y, fill=self.pal["grid"], width=1)
        # Collect up to 8 gain/freq controls for curve shaping
        gains = [zctrl_norm(z) - 0.5 for k, z in sorted(self._ctrl_by_norm.items()) if "level" in k or "gain" in k or "ls_level" in k or "hs_level" in k][:8]
        if not gains:
            gains = [self._norm("freq", 0.5) - 0.5, self._norm("res", 0.25) - 0.25]
        pts = []
        n = max(1, len(gains))
        for i in range(41):
            t = i / 40.0
            val = 0.0
            for idx, g in enumerate(gains):
                center = (idx + 0.5) / n
                val += g * math.exp(-((t - center) / max(0.08, 0.45 / n)) ** 2)
            yy = max(y0 + 4, min(y1 - 4, mid_y - val * (h * 0.72)))
            pts.extend([x0 + t * w, yy])
        c.create_line(*pts, fill=accent, width=2, smooth=True)
        c.create_text(x0 + 2, y0 + 2, text=self.PLUGIN_TITLE, anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))

    def _draw_drive_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        mid_y = y0 + h * 0.5
        c.create_line(x0, mid_y, x1, mid_y, fill=self.pal["grid"], width=1)
        drv = 1.0 + self._norm("drive", self._norm("amount", self._norm("bits", 0.4))) * 6.0
        pts = []
        for i in range(41):
            t = (i / 20.0) - 1.0
            y = math.tanh(t * drv) / max(0.01, math.tanh(drv))
            pts.extend([x0 + (i / 40.0) * w, mid_y - y * (h * 0.42)])
        c.create_line(*pts, fill=accent, width=2, smooth=True)
        c.create_text(x0 + 2, y0 + 2, text=self.PLUGIN_TITLE, anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))

    def _draw_organ_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        bars = [self._norm(f"l{i}", 0.5) for i in range(1, 10)]
        gap = 4
        bw = max(6, (w - gap * 10) / 9.0)
        labels = ("16", "5⅓", "8", "4", "2⅔", "2", "1⅗", "1⅓", "1")
        for i, val in enumerate(bars):
            bx0 = x0 + gap + i * (bw + gap)
            bx1 = bx0 + bw
            c.create_rectangle(bx0, y0 + 18, bx1, y1 - 12, fill="#1a2230", outline=self.pal["border"])
            bh = max(2, int((y1 - y0 - 30) * val))
            c.create_rectangle(bx0 + 1, y0 + 18, bx1 - 1, y0 + 18 + bh, fill=accent, outline="")
            c.create_text((bx0 + bx1) * 0.5, y1 - 5, text=labels[i], fill=self.pal["dim"], font=self.font(8, bold=True))
        c.create_text(x0 + 2, y0 + 2, text="Calf Organ Drawbars", anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))

    def _draw_instrument_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        a = self._norm("adsr_a", self._norm("eg1_attack", 0.1))
        d = self._norm("adsr_d", self._norm("eg1_decay", 0.3))
        s = self._norm("adsr_s", self._norm("eg1_sustain", 0.6))
        r = self._norm("adsr_r", self._norm("eg1_release", 0.25))
        x_a = x0 + w * (0.05 + a * 0.22)
        x_d = x_a + w * (0.08 + d * 0.25)
        x_s = x_d + w * 0.22
        x_r = min(x1 - 4, x_s + w * (0.08 + r * 0.22))
        y_top = y0 + 16
        y_bot = y1 - 4
        y_sus = y_bot - s * (y_bot - y_top)
        pts = [x0 + 4, y_bot, x_a, y_top, x_d, y_sus, x_s, y_sus, x_r, y_bot]
        c.create_polygon(*pts, fill=mix_hex("#0e131a", accent, 0.28), outline="")
        c.create_line(*pts, fill=accent, width=2)
        c.create_text(x0 + 2, y0 + 2, text=self.PLUGIN_TITLE, anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))

    def _draw_space_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        mid_y = y0 + h * 0.52
        c.create_line(x0, mid_y, x1, mid_y, fill=self.pal["grid"], width=1)
        rate = self._norm("mod_rate", self._norm("decay_time", self._norm("time_l", 0.35)))
        depth = self._norm("mod_depth", self._norm("amount", self._norm("feedback", 0.5)))
        pts = []
        for i in range(41):
            t = i / 40.0
            xx = x0 + t * w
            env = math.exp(-t * 1.4) if "reverb" in self.PLUGIN_TITLE.lower() or "delay" in self.PLUGIN_TITLE.lower() else 1.0
            yy = mid_y - math.sin(t * (2.0 + rate * 6.0) * math.pi) * (h * 0.34) * (0.2 + depth * 0.8) * env
            pts.extend([xx, yy])
        c.create_line(*pts, fill=accent, width=2, smooth=True)
        c.create_text(x0 + 2, y0 + 2, text=self.PLUGIN_TITLE, anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))

    def _draw_utility_viz(self, c, x0, y0, x1, y1, accent):
        w, h = x1 - x0, y1 - y0
        if w < 40 or h < 24:
            return
        ml = max(0.0, min(1.0, self._mon("meter_inL", "meter_L", default=0.25)))
        mr = max(0.0, min(1.0, self._mon("meter_inR", "meter_R", default=0.25)))
        for idx, (lbl, val) in enumerate((("L", ml), ("R", mr))):
            by0 = y0 + 20 + idx * 18
            by1 = min(y1 - 4, by0 + 12)
            c.create_rectangle(x0 + 18, by0, x1 - 8, by1, fill="#1a2230", outline=self.pal["border"])
            bw = int((x1 - x0 - 26) * val)
            if bw > 1:
                c.create_rectangle(x0 + 19, by0 + 1, x0 + 19 + bw, by1 - 1, fill=accent, outline="")
            c.create_text(x0 + 8, (by0 + by1) * 0.5, text=lbl, fill=self.pal["dim"], font=self.font(9, bold=True))
        c.create_text(x0 + 2, y0 + 2, text=self.PLUGIN_TITLE, anchor="nw", fill=self.pal["dim"], font=self.font(10, bold=True))
