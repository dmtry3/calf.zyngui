#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Equalizer 12 Band Touch Widget for Zynthian (ZynthianTouchWidget)."""

import importlib.util as _ilu
from pathlib import Path as _Path
import sys as _sys

_base_path = _Path(__file__).with_name("calf_touch_base.py")
_base_stamp = (_base_path.stat().st_mtime_ns, _base_path.stat().st_size)
_base_mod = _sys.modules.get("_calf_touch_base")
if getattr(_base_mod, "_source_stamp", None) != _base_stamp:
    _spec = _ilu.spec_from_file_location("_calf_touch_base", _base_path)
    _base_mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_base_mod)
    _base_mod._source_stamp = _base_stamp
    _sys.modules["_calf_touch_base"] = _base_mod

MULTI_INSTANCE = True


class zynthian_widget_calf_equalizer12_band(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Equalizer 12 Band'
    VIZ_KIND = 'eq'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'hp_active', 'hp_freq']), ('Main 2', ['hp_mode', 'hp_q', 'lp_active', 'lp_freq']), ('Main 3', ['lp_mode', 'lp_q', 'ls_active', 'ls_level'])]), ('Tone', [('Tone 1', ['ls_freq', 'ls_q', 'hs_active', 'hs_level']), ('Tone 2', ['hs_freq', 'hs_q', 'p1_active', 'p1_level']), ('Tone 3', ['p1_freq', 'p1_q', 'p2_active', 'p2_level'])]), ('Mod', [('Mod 1', ['p2_freq', 'p2_q', 'p3_active', 'p3_level']), ('Mod 2', ['p3_freq', 'p3_q', 'p4_active', 'p4_level']), ('Mod 3', ['p4_freq', 'p4_q', 'p5_active', 'p5_level'])]), ('Shape', [('Shape 1', ['p5_freq', 'p5_q', 'p6_active', 'p6_level']), ('Shape 2', ['p6_freq', 'p6_q', 'p7_active', 'p7_level']), ('Shape 3', ['p7_freq', 'p7_q', 'p8_active', 'p8_level'])]), ('Out', [('Out 1', ['p8_freq', 'p8_q', 'individuals', 'zoom']), ('Out 2', ['analyzer', 'analyzer_mode'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
