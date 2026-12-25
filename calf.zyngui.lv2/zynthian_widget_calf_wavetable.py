#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Wavetable Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_wavetable(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Wavetable'
    VIZ_KIND = 'instrument'
    SECTION_SPECS = [('Main', [('Main 1', ['o1wave', 'o1offset', 'o1trans', 'o1detune']), ('Main 2', ['o1level', 'o2wave', 'o2offset', 'o2trans'])]), ('Tone', [('Tone 1', ['o2detune', 'o2level', 'adsr_a', 'adsr_d']), ('Tone 2', ['adsr_s', 'adsr_f', 'adsr_r', 'adsr_v'])]), ('Mod', [('Mod 1', ['adsr2_a', 'adsr2_d', 'adsr2_s', 'adsr2_f']), ('Mod 2', ['adsr2_r', 'adsr2_v', 'adsr3_a', 'adsr3_d'])]), ('Shape', [('Shape 1', ['adsr3_s', 'adsr3_f', 'adsr3_r', 'adsr3_v']), ('Shape 2', ['pbend_range', 'eg1amp', 'lfo1_rate', 'lfo2_rate'])]), ('Out', [('Out 1', ['midi'])])]
    MONITOR_SYMS = ()
