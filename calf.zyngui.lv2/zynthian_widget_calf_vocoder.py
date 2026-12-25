#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Vocoder Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_vocoder(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Vocoder'
    VIZ_KIND = 'eq'
    SECTION_SPECS = [('Main', [('Main 1', ['link', 'detectors', 'carrier_in', 'mod_in']), ('Main 2', ['out', 'carrier', 'modulator', 'processed']), ('Main 3', ['order', 'bands', 'hiq', 'attack'])]), ('Tone', [('Tone 1', ['release', 'analyzer', 'volume1', 'pan1']), ('Tone 2', ['noise1', 'mod1', 'solo1', 'q1']), ('Tone 3', ['volume2', 'pan2', 'noise2', 'mod2'])]), ('Mod', [('Mod 1', ['solo2', 'q2', 'volume3', 'pan3']), ('Mod 2', ['noise3', 'mod3', 'solo3', 'q3']), ('Mod 3', ['volume4', 'pan4', 'noise4', 'mod4'])]), ('Shape', [('Shape 1', ['solo4', 'q4', 'volume5', 'pan5']), ('Shape 2', ['noise5', 'mod5', 'solo5', 'q5']), ('Shape 3', ['volume6', 'pan6', 'noise6', 'mod6'])]), ('Out', [('Out 1', ['solo6', 'q6', 'volume7', 'pan7']), ('Out 2', ['noise7', 'mod7', 'solo7', 'q7']), ('Out 3', ['volume8', 'pan8', 'noise8', 'mod8'])])]
    MONITOR_SYMS = ('carrier_inL', 'carrier_inR', 'carrier_clip_inL', 'carrier_clip_inR', 'mod_inL', 'mod_inR')
