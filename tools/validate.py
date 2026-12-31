#!/usr/bin/env python3
"""Cek: setiap drawable di appfilter.xml ada di kedua varian."""
import os, sys, xml.etree.ElementTree as ET
root = ET.parse("app/src/main/res/xml/appfilter.xml").getroot()
names = {e.get("drawable") for e in root.iter("item")}
bad = [f"{v}:{n}" for n in names for v, p in (("bitmap", f"app/src/bitmap/res/drawable-nodpi/{n}.png"),
       ("adaptive", f"app/src/adaptive/res/drawable-anydpi-v26/{n}.xml")) if not os.path.exists(p)]
print(f"{len(root.findall('item'))} komponen, {len(names)} ikon, hilang: {bad}")
sys.exit(1 if bad else 0)
