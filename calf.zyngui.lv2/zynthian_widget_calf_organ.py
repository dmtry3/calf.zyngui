#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Organ Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_organ(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Organ'
    VIZ_KIND = 'organ'
    SECTION_SPECS = [('DRAWBAR', [('DRAWBAR 1', ['l1', 'l2', 'l3', 'l4']), ('DRAWBAR 2', ['l5', 'l6', 'l7', 'l8']), ('DRAWBAR 3', ['l9'])]), ('FREQ', [('FREQ 1', ['f1', 'f2', 'f3', 'f4']), ('FREQ 2', ['f5', 'f6', 'f7', 'f8']), ('FREQ 3', ['f9'])]), ('WAVE', [('WAVE 1', ['w1', 'w2', 'w3', 'w4']), ('WAVE 2', ['w5', 'w6', 'w7', 'w8']), ('WAVE 3', ['w9'])]), ('DETUNE', [('DETUNE 1', ['detune1', 'detune2', 'detune3', 'detune4']), ('DETUNE 2', ['detune5', 'detune6', 'detune7', 'detune8']), ('DETUNE 3', ['detune9'])]), ('PHASE', [('PHASE 1', ['phase1', 'phase2', 'phase3', 'phase4']), ('PHASE 2', ['phase5', 'phase6', 'phase7', 'phase8']), ('PHASE 3', ['phase9'])])]
    MONITOR_SYMS = ()
