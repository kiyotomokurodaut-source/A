#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第84弾: /juku/ 柱のデータ束ね（学年別13・時期別10・偏差値6・悩み24＝53ページ）。"""
from __future__ import annotations

from s84_data_juku_a import GRADE, SEASON
from s84_data_juku_b import HENSACHI, WORRY

RECORDS = GRADE + SEASON + HENSACHI + WORRY
