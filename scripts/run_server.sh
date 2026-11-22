#!/bin/bash
# Run the OrsayTube server on a desktop for testing.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
JDK=${JDK:-/usr/bin}
JAVAC="$JDK/javac"
JAVA="$JDK/java"
SRC="$ROOT/mobile/src"
LIBS="$ROOT/mobile/libs"
OUT="$ROOT/mobile/out/desktop"
rm -rf "$OUT"
mkdir -p "$OUT"
"$JAVAC" -encoding UTF-8 --release 11 -nowarn -g:none \
  -classpath "$LIBS/newpipe-extractor.jar:$LIBS/jsoup-1.22.2.jar:$LIBS/rhino-1.8.1.jar:$LIBS/rhino-engine-1.8.1.jar:$LIBS/nanojson.jar" \
  -d "$OUT" \
  "$SRC/com/localtube/mobil/Json.java" \
  "$SRC/com/localtube/mobil/Net.java" \
  "$SRC/com/localtube/mobil/Npe.java" \
  "$SRC/com/localtube/mobil/Resolver.java" \
  "$SRC/com/localtube/mobil/LocalServer.java" \
  "$SRC/com/localtube/mobil/Diag.java" \
  "$SRC/com/localtube/mobil/TestServer.java"
"$JAVA" -cp "$OUT:$LIBS/newpipe-extractor.jar:$LIBS/jsoup-1.22.2.jar:$LIBS/rhino-1.8.1.jar:$LIBS/rhino-engine-1.8.1.jar:$LIBS/protobuf-javalite-4.35.1.jar:$LIBS/nanojson.jar" \
  com.localtube.mobil.TestServer
