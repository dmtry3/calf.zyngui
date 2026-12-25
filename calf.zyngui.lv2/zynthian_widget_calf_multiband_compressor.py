#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Multiband Compressor Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_multiband_compressor(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Multiband Compressor'
    VIZ_KIND = 'dynamics'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'freq0', 'freq1']), ('Main 2', ['freq2', 'mode', 'threshold0', 'ratio0']), ('Main 3', ['attack0', 'release0', 'makeup0', 'knee0'])]), ('Tone', [('Tone 1', ['detection0', 'bypass0', 'solo0', 'threshold1']), ('Tone 2', ['ratio1', 'attack1', 'release1', 'makeup1']), ('Tone 3', ['knee1', 'detection1', 'bypass1', 'solo1'])]), ('Mod', [('Mod 1', ['threshold2', 'ratio2', 'attack2', 'release2']), ('Mod 2', ['makeup2', 'knee2', 'detection2', 'bypass2']), ('Mod 3', ['solo2', 'threshold3', 'ratio3', 'attack3'])]), ('Shape', [('Shape 1', ['release3', 'makeup3', 'knee3', 'detection3']), ('Shape 2', ['bypass3', 'solo3', 'notebook'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
