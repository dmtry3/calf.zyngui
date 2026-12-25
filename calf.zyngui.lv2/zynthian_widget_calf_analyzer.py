#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Analyzer Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_analyzer(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Analyzer'
    VIZ_KIND = 'utility'
    SECTION_SPECS = [('Main', [('Main 1', ['analyzer_level', 'analyzer_mode', 'analyzer_scale', 'analyzer_post']), ('Main 2', ['analyzer_view', 'analyzer_smoothing', 'analyzer_windowing', 'analyzer_accuracy'])]), ('Tone', [('Tone 1', ['analyzer_speed', 'analyzer_display', 'analyzer_hold', 'analyzer_freeze']), ('Tone 2', ['gonio_mode', 'gonio_use_fade', 'gonio_fade', 'gonio_accuracy'])]), ('Mod', [('Mod 1', ['gonio_display'])])]
    MONITOR_SYMS = ('meter_L', 'meter_R', 'clip_L', 'clip_R')
