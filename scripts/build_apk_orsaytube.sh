#!/bin/bash
# Build the OrsayTube v4.7 Android phone APK.
set -e

SDK=${SDK:-/home/z/android-sdk}
BT="$SDK/android-14"
PLAT="$SDK/android-13/android.jar"
JDK=${JDK:-/home/z/jdk/bin}
R8=${R8:-/home/z/my-project/r8.jar}
# Resolve source paths from the repository root.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PROJ="$ROOT/mobile"
LIBS="$PROJ/libs"
OUT="$PROJ/out/apk47"
SRC="$PROJ/src/com/localtube/mobil"

# Keep the bundled filename so the phone server can serve it to TVs.
# To bundle a different TV APK: TVAPK=/yol/OrsayTube-Android-TV-v1.3.apk ./build_apk_orsaytube.sh
if [ -n "$TVAPK" ] && [ -f "$TVAPK" ]; then
  cp "$TVAPK" "$PROJ/assets/www/localtube-tv.apk"
  echo "[0/8] Bundled TV APK: $(stat -c%s "$TVAPK") bytes"
else
  echo "[0/8] Using the bundled TV APK: $(stat -c%s "$PROJ/assets/www/localtube-tv.apk") bytes"
fi

rm -rf "$OUT"
mkdir -p "$OUT/obj" "$OUT/dex"

echo "[1/8] aapt2 compile (resources)"
"$BT/aapt2" compile --dir "$PROJ/res" -o "$OUT/res.zip"

echo "[2/8] aapt2 link (base APK and assets)"
"$BT/aapt2" link -o "$OUT/base.apk" \
  -I "$PLAT" \
  --manifest "$PROJ/AndroidManifest.xml" \
  --min-sdk-version 26 --target-sdk-version 33 \
  --version-code 49 --version-name 4.7 \
  -A "$PROJ/assets" \
  "$OUT/res.zip"

echo "[3/8] javac (Java 11 with patched extractor)"
"$JDK/javac" -encoding UTF-8 --release 11 -nowarn -g:none \
  -classpath "$PLAT:$LIBS/newpipe-extractor.jar:$LIBS/jsoup-1.22.2.jar:$LIBS/jsr305-3.0.2.jar:$LIBS/protobuf-javalite-4.35.1.jar:$LIBS/rhino-1.8.1.jar:$LIBS/rhino-engine-1.8.1.jar:$LIBS/nanojson.jar" \
  -d "$OUT/obj" \
  "$SRC/Json.java" \
  "$SRC/Net.java" \
  "$SRC/Npe.java" \
  "$SRC/Resolver.java" \
  "$SRC/LocalServer.java" \
  "$SRC/Diag.java" \
  "$SRC/ServerService.java" \
  "$SRC/Bridge.java" \
  "$SRC/MainActivity.java"

echo "[4/8] d8 (app, patched extractor and dependencies to DEX, min-api 26)"
"$JDK/jar" cf "$OUT/app-classes.jar" -C "$OUT/obj" .
"$JDK/java" -cp "$R8" com.android.tools.r8.D8 --release \
  --lib "$PLAT" --min-api 26 \
  --output "$OUT/dex" \
  "$OUT/app-classes.jar" \
  "$LIBS/newpipe-extractor.jar" \
  "$LIBS/jsoup-1.22.2.jar" \
  "$LIBS/rhino-1.8.1.jar" \
  "$LIBS/rhino-engine-1.8.1.jar" \
  "$LIBS/protobuf-javalite-4.35.1.jar" \
  "$LIBS/nanojson.jar" \
  "$LIBS/jsr305-3.0.2.jar"

echo "[5/8] add DEX files and align the APK"
ls "$OUT/dex/"
cd "$OUT/dex"
zip -q -j "$OUT/base.apk" classes*.dex
cd "$PROJ"
"$BT/zipalign" -f -p 4 "$OUT/base.apk" "$OUT/aligned.apk"

echo "[6/8] sign and verify"
"$BT/apksigner" sign \
  --ks "$PROJ/keystore/localtube.keystore" \
  --ks-key-alias localtube \
  --ks-pass pass:localtubemobil2024 \
  --key-pass pass:localtubemobil2024 \
  --out "$OUT/OrsayTube-Mobile-v4.7.apk" \
  "$OUT/aligned.apk"

"$BT/apksigner" verify --print-certs "$OUT/OrsayTube-Mobile-v4.7.apk" | head -4

echo "[7/8] verify the APK"
"$BT/aapt2" dump badging "$OUT/OrsayTube-Mobile-v4.7.apk" | head -3
echo "--- bundled assets (TV APK + widget + TV interface) ---"
unzip -l "$OUT/OrsayTube-Mobile-v4.7.apk" | grep -E "localtube-tv.apk|localtube-tv-widget.zip|tv.html|tv.css|tv.js" | head -6
echo "--- check webEnrich in DEX ---"
"$BT/dexdump" "$OUT"/dex/classes*.dex 2>/dev/null | grep -c "webEnrich" || echo "ERROR: webEnrich is missing from DEX"

echo "--- check the app name in DEX and assets ---"
"$BT/dexdump" "$OUT"/dex/classes*.dex 2>/dev/null | grep -o "OrsayTube Mobil" | head -2
unzip -p "$OUT/OrsayTube-Mobile-v4.7.apk" assets/www/index.html | grep -o "OrsayTube" | head -2
unzip -p "$OUT/OrsayTube-Mobile-v4.7.apk" assets/www/widget/localtube-tv-widget.zip > /tmp/w.zip && unzip -p /tmp/w.zip config.xml | grep -o "OrsayTube TV" | head -1

ls -la "$OUT/OrsayTube-Mobile-v4.7.apk"
echo "Mobile APK: $OUT/OrsayTube-Mobile-v4.7.apk"
