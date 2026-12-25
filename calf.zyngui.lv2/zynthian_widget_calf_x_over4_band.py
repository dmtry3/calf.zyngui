#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf X-Over 4 Band Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_x_over4_band(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf X-Over 4 Band'
    VIZ_KIND = 'eq'
    SECTION_SPECS = [('Main', [('Main 1', ['level', 'mode', 'freq0', 'freq1']), ('Main 2', ['freq2', 'level1', 'active1', 'phase1'])]), ('Tone', [('Tone 1', ['delay1', 'level2', 'active2', 'phase2']), ('Tone 2', ['delay2', 'level3', 'active3', 'phase3'])]), ('Mod', [('Mod 1', ['delay3', 'level4', 'active4', 'phase4']), ('Mod 2', ['delay4'])])]
    MONITOR_SYMS = ('meter_L', 'meter_R', 'meter_L1', 'meter_R1', 'meter_L2', 'meter_R2')
