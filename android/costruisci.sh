#!/bin/bash
# costruisci.sh: compila, impacchetta e firma l'app
set -eo pipefail
cd /home/claude/app; P=/usr/lib/android-sdk/platforms/android-23/android.jar; K=/home/claude/chiave
export JAVA_TOOL_OPTIONS=
rm -rf out/*; mkdir -p out/c gen
aapt package -f -m -J gen -M AndroidManifest.xml -S res -I $P
javac -nowarn -Xlint:-options --release 8 -encoding UTF-8 -cp $P -d out/c $(find src gen -name '*.java')
for c in Gioco Aggiorna Gara 'Gioco$Ponte' 'Gioco$PonteGara'; do [ -f "out/c/it/fragolina/gioco/$c.class" ] || { echo "MANCA $c"; exit 1; }; done
dalvik-exchange --dex --min-sdk-version=24 --output=out/classes.dex out/c
aapt package -f -M AndroidManifest.xml -S res -A assets -I $P -F out/base.apk
(cd out && aapt add base.apk classes.dex >/dev/null)
zipalign -f -p 4 out/base.apk out/allineata.apk
apksigner sign --ks $K/fragolina.jks --ks-key-alias fragolina --ks-pass file:$K/password.txt --min-sdk-version 24 --out out/fragolina.apk out/allineata.apk
apksigner verify --min-sdk-version 24 --print-certs out/fragolina.apk | head -2
aapt dump badging out/fragolina.apk | grep -E "^package|sdkVersion|targetSdk|launchable|uses-permission"
ls -la out/fragolina.apk
