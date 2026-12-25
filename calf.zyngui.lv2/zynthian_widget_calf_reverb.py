#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Reverb Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_reverb(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Reverb'
    VIZ_KIND = 'space'
    SECTION_SPECS = [('Main', [('Main 1', ['decay_time', 'hf_damp', 'room_size', 'diffusion']), ('Main 2', ['amount', 'dry', 'predelay', 'bass_cut'])]), ('Tone', [('Tone 1', ['treble_cut', 'on', 'level_in', 'level_out'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'clip_outL', 'meter_outL', 'meter_outR', 'clip_inL')
