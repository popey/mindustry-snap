#!/usr/bin/env python3
"""Reject missing, undersized or blank application captures."""
import sys
from PIL import Image, ImageStat
with Image.open(sys.argv[1]) as image:
    w, h = image.size
    assert w >= 600 and h >= 400, (w, h)
    content = image.crop((30, 60, w-30, h-30)).convert('RGB')
    assert max(ImageStat.Stat(content).stddev) > 8, 'Application content is blank'
print('Rendered application capture passed')
