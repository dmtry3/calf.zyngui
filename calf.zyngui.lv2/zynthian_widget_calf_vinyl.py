#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Vinyl Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_vinyl(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Vinyl'
    VIZ_KIND = 'drive'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'drone', 'speed']), ('Main 2', ['aging', 'freq', 'gain0', 'pitch0'])]), ('Tone', [('Tone 1', ['active0', 'gain1', 'pitch1', 'active1']), ('Tone 2', ['gain2', 'pitch2', 'active2', 'gain3'])]), ('Mod', [('Mod 1', ['pitch3', 'active3', 'gain4', 'pitch4']), ('Mod 2', ['active4', 'gain5', 'pitch5', 'active5'])]), ('Shape', [('Shape 1', ['gain6', 'pitch6', 'active6'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
