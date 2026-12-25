#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Saturator Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_saturator(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Saturator'
    VIZ_KIND = 'drive'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'mix', 'drive']), ('Main 2', ['blend', 'lp_pre_freq', 'hp_pre_freq', 'lp_post_freq'])]), ('Tone', [('Tone 1', ['hp_post_freq', 'p_freq', 'p_level', 'p_q']), ('Tone 2', ['pre', 'post'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
