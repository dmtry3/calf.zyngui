#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Sidechain Gate Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_sidechain_gate(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Sidechain Gate'
    VIZ_KIND = 'dynamics'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'range', 'threshold', 'ratio']), ('Main 2', ['attack', 'release', 'makeup', 'knee'])]), ('Tone', [('Tone 1', ['detection', 'stereo_link', 'sc_mode', 'f1_freq']), ('Tone 2', ['f2_freq', 'f1_level', 'f2_level', 'sc_listen'])]), ('Mod', [('Mod 1', ['sc_route', 'sc_level'])])]
    MONITOR_SYMS = ('meter_in', 'meter_out', 'clip_in', 'clip_out', 'gating', 'f1_active')
