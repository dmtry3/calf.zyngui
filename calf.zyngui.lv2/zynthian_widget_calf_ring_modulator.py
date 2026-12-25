#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Ring Modulator Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_ring_modulator(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Ring Modulator'
    VIZ_KIND = 'space'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'mod_mode', 'mod_freq']), ('Main 2', ['mod_amount', 'mod_phase', 'mod_detune', 'mod_listen'])]), ('Tone', [('Tone 1', ['lfo1_mode', 'lfo1_freq', 'lfo1_reset', 'lfo1_mod_freq_lo']), ('Tone 2', ['lfo1_mod_freq_hi', 'lfo1_mod_freq_active', 'lfo1_mod_detune_lo', 'lfo1_mod_detune_hi'])]), ('Mod', [('Mod 1', ['lfo1_mod_detune_active', 'lfo2_mode', 'lfo2_freq', 'lfo2_reset']), ('Mod 2', ['lfo2_lfo1_freq_lo', 'lfo2_lfo1_freq_hi', 'lfo2_lfo1_freq_active', 'lfo2_mod_amount_lo'])]), ('Shape', [('Shape 1', ['lfo2_mod_amount_hi', 'lfo2_mod_amount_active'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
