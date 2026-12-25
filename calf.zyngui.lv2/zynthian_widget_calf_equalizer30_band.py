#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""Calf Equalizer 30 Band Touch Widget for Zynthian (ZynthianTouchWidget)."""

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


class zynthian_widget_calf_equalizer30_band(_base_mod.CalfTouchWidget):
    MULTI_INSTANCE = True
    PLUGIN_TITLE = 'Calf Equalizer 30 Band'
    VIZ_KIND = 'eq'
    SECTION_SPECS = [('Main', [('Main 1', ['level_in', 'filters', 'gainscale1', 'gainscale2']), ('Main 2', ['level_out', 'gain11', 'gain12', 'gain13']), ('Main 3', ['gain14', 'gain15', 'gain16', 'gain17'])]), ('Tone', [('Tone 1', ['gain18', 'gain19', 'gain110', 'gain111']), ('Tone 2', ['gain112', 'gain113', 'gain114', 'gain115']), ('Tone 3', ['gain116', 'gain117', 'gain118', 'gain119'])]), ('Mod', [('Mod 1', ['gain120', 'gain121', 'gain122', 'gain123']), ('Mod 2', ['gain124', 'gain125', 'gain126', 'gain127']), ('Mod 3', ['gain128', 'gain129', 'gain130', 'gain21'])]), ('Shape', [('Shape 1', ['gain22', 'gain23', 'gain24', 'gain25']), ('Shape 2', ['gain26', 'gain27', 'gain28', 'gain29']), ('Shape 3', ['gain210', 'gain211', 'gain212', 'gain213'])]), ('Out', [('Out 1', ['gain214', 'gain215', 'gain216', 'gain217']), ('Out 2', ['gain218', 'gain219', 'gain220', 'gain221']), ('Out 3', ['gain222', 'gain223', 'gain224', 'gain225'])])]
    MONITOR_SYMS = ('level_in_vuL', 'level_in_vuR', 'level_in_clipL', 'level_in_clipR', 'level_out_vuL', 'level_out_vuR')
