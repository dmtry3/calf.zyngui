#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Monosynth Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_monosynth(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Monosynth'
    VIZ_KIND = 'instrument'
    SECTION_SPECS = [
        ('Osc', [
            ('Osc 1', ['o1_wave', 'o1_pw', 'o1_stretch', 'o1_window']),
            ('Osc 2', ['o2_wave', 'o2_pw', 'o2_xpose', 'o2_unison']),
            ('Mix',   ['o12_mix', 'o12_detune', 'o1_xpose', 'o2_unisonfrq']),
            ('Phase', ['phase_mode', 'scale_detune', 'o1_pw', 'o2_pw']),
        ]),
        ('Filter', [
            ('Core',  ['filter', 'cutoff', 'res', 'filter_sep']),
            ('Mod',   ['env2cutoff', 'env2res', 'key_follow', 'vel2filter']),
        ]),
        ('Env', [
            ('ADSR1', ['adsr_a', 'adsr_d', 'adsr_s', 'adsr_r']),
            ('Env1+', ['adsr_f', 'env2amp', 'env2cutoff', 'env2res']),
            ('ADSR2', ['adsr2_a', 'adsr2_d', 'adsr2_s', 'adsr2_r']),
            ('Env2+', ['adsr2_f', 'adsr2_cutoff', 'adsr2_res', 'adsr2_amp']),
        ]),
        ('LFO', [
            ('LFO 1', ['lfo_rate', 'lfo_delay', 'lfo2cutoff', 'lfo2pitch']),
            ('LFO 2', ['lfo2_rate', 'lfo2_delay', 'lfo2res', 'lfo2pw']),
        ]),
        ('Perf', [
            ('Master', ['master', 'legato', 'portamento', 'pbend_range']),
            ('Vel',    ['vel2amp', 'vel2filter', 'master', 'portamento']),
        ]),
    ]
    MONITOR_SYMS = ()
