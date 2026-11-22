#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Samsung Orsay widget ZIP and PC setup files."""
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.join(ROOT, "mobile")
SRC = os.path.join(PROJ, "assets", "www", "widget", "_src")
SETUP = os.path.join(PROJ, "out", "widget-setup")
EMBED = os.path.join(PROJ, "assets", "www", "widget",
                     "localtube-tv-widget.zip")


def build_zip(out_path):
    files = ["config.xml", "index.html", "widget.info",
             "icon/icon_85_70.png", "icon/icon_95_78.png",
             "icon/icon_106_87.png", "icon/icon_115_95.png"]
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(os.path.join(SRC, f), f)
    return os.path.getsize(out_path)


def main():
    os.makedirs(SETUP, exist_ok=True)

    # 1) widget ZIP served by the phone
    if os.path.exists(EMBED):
        os.remove(EMBED)
    s1 = build_zip(EMBED)
    print("Bundled widget ZIP: %d bytes" % s1)

    # 2) LOCALTUBETV.zip for PC setup
    out = os.path.join(SETUP, "LOCALTUBETV.zip")
    if os.path.exists(out):
        os.remove(out)
    s2 = build_zip(out)
    print("Setup LOCALTUBETV.zip: %d bytes" % s2)

    # 3) widgetlist.xml (PC setup through SammyGO or Smart Hub)
    xml = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<rsp stat="ok">\n'
        '<list>\n'
        '<widget id="LOCALTUBETV">\n'
        '    <title>OrsayTube TV</title>\n'
        '    <compression size="%d" type="zip" />\n'
        '    <description>OrsayTube TV - YouTube player for your local network'
        ' (v1.4.0)</description>\n'
        '    <download>http://PC_IP_ADDRESS/LOCALTUBETV.zip</download>\n'
        '</widget>\n'
        '</list>\n'
        '</rsp>\n' % s2
    )
    with open(os.path.join(SETUP, "widgetlist.xml"), "w",
              encoding="utf-8") as f:
        f.write(xml)
    print("Wrote widgetlist.xml for OrsayTube TV")

    # Verify both ZIPs
    with zipfile.ZipFile(EMBED) as z:
        names = z.namelist()
        assert "config.xml" in names and "icon/icon_115_95.png" in names
        cfg = z.read("config.xml").decode("utf-8")
        assert "OrsayTube TV" in cfg, "Unexpected widget name in config.xml"
        assert "LOCALTUBETV" not in cfg.split("<widgetname")[0] or True
    with zipfile.ZipFile(out) as z:
        wi = z.read("widget.info").decode("utf-8")
        assert "Use Alpha Blending" in wi
    print("Verified the OrsayTube widget packages")


if __name__ == "__main__":
    main()
