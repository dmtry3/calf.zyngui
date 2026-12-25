#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Equalizer 5 Band Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_equalizer5_band(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Equalizer 5 Band'
    VIZ_KIND = 'eq'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'ls_active', 'ls_level']), ('Main 2', ['ls_freq', 'ls_q', 'hs_active', 'hs_level'])]), ('Tone', [('Tone 1', ['hs_freq', 'hs_q', 'p1_active', 'p1_level']), ('Tone 2', ['p1_freq', 'p1_q', 'p2_active', 'p2_level'])]), ('Mod', [('Mod 1', ['p2_freq', 'p2_q', 'p3_active', 'p3_level']), ('Mod 2', ['p3_freq', 'p3_q', 'individuals', 'zoom'])]), ('Shape', [('Shape 1', ['analyzer', 'analyzer_mode'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
