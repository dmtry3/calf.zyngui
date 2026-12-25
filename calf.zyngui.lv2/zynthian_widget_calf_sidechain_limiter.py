#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Sidechain Limiter Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_sidechain_limiter(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Sidechain Limiter'
    VIZ_KIND = 'dynamics'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'level_out', 'freq0', 'freq1']), ('Main 2', ['freq2', 'mode', 'limit', 'attack'])]), ('Tone', [('Tone 1', ['release', 'minrel', 'weight0', 'weight1']), ('Tone 2', ['weight2', 'weight3', 'weight_sc', 'release0'])]), ('Mod', [('Mod 1', ['release1', 'release2', 'release3', 'release_sc']), ('Mod 2', ['solo0', 'solo1', 'solo2', 'solo3'])]), ('Shape', [('Shape 1', ['solo_sc', 'asc', 'asc_coeff', 'oversampling']), ('Shape 2', ['level_sc', 'auto_level'])])]
    MONITOR_SYMS = ('meter_inL', 'meter_inR', 'meter_outL', 'meter_outR', 'clip_inL', 'clip_inR')
