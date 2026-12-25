#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Rotary Speaker Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_rotary_speaker(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Rotary Speaker'
    VIZ_KIND = 'drive'
    SECTION_SPECS = [('Main', [('Main 1', ['vib_speed', 'spacing', 'shift', 'mod_depth']), ('Main 2', ['treble_speed', 'bass_speed', 'mic_distance', 'reflection'])]), ('Tone', [('Tone 1', ['am_depth', 'test', 'level_in', 'level_out'])])]
    MONITOR_SYMS = ('meter_l', 'meter_h', 'meter_inL', 'meter_inR', 'meter_outL', 'meter_outR')
