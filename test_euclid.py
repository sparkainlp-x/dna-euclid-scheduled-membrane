# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from euclid import run, kernel, WEAK
def test_kernel_sizes():
    assert len(kernel('cross'))==4
    assert len(kernel('euclid'))>len(kernel('euclid_r1'))
def test_weak_fraction():
    assert 0.3<WEAK.mean()<0.6
def test_deterministic():
    assert run(7)==run(7)
def test_range():
    r=run(8); assert 0<=r['cryst']<=1
def test_carriers_help():
    assert run(9,f=0.22)['cryst']>=run(9,f=0)['cryst']-0.05
