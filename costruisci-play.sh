#!/bin/bash
# compila il pacchetto .aab per il Play Store (senza firma: la firma si mette altrove, la chiave non sta qui)
set -euo pipefail
S=$ANDROID_HOME; yes | $S/cmdline-tools/latest/bin/sdkmanager --licenses >/dev/null 2>&1 || true
$S/cmdline-tools/latest/bin/sdkmanager "platforms;android-36" "build-tools;36.0.0" >/dev/null
B=$S/build-tools/36.0.0; J=$S/platforms/android-36/android.jar
curl -fsSL -o bt.jar https://github.com/google/bundletool/releases/download/1.18.1/bundletool-all-1.18.1.jar
rm -rf o; mkdir -p o/c o/dex o/gen o/base/{manifest,dex}
$B/aapt2 compile --dir progetto/res -o o/res.zip
$B/aapt2 link --proto-format -o o/p.apk -I $J --manifest progetto/AndroidManifest.xml --java o/gen --auto-add-overlay -A progetto/assets o/res.zip
javac -nowarn -Xlint:-options --release 11 -encoding UTF-8 -cp $J -d o/c $(find progetto/src o/gen -name '*.java')
$B/d8 --release --min-api 24 --lib $J --output o/dex $(find o/c -name '*.class')
(cd o/base && unzip -q ../p.apk && mv AndroidManifest.xml manifest/ && cp ../dex/classes.dex dex/ && zip -qr ../base.zip .)
java -jar bt.jar build-bundle --modules=o/base.zip --output=o/fragolina-play.aab
java -jar bt.jar validate --bundle=o/fragolina-play.aab | head -20
# firma finta, solo per installare la prova sul telefono simulato
keytool -genkeypair -keystore o/prova.jks -storepass prova123 -keypass prova123 -alias p -keyalg RSA -validity 30 -dname CN=prova 2>/dev/null
java -jar bt.jar build-apks --ks=o/prova.jks --ks-pass=pass:prova123 --ks-key-alias=p --key-pass=pass:prova123 --mode=universal --bundle=o/fragolina-play.aab --output=o/u.apks
unzip -p o/u.apks universal.apk > o/prova.apk
$B/aapt2 dump badging o/prova.apk | grep -E "^package|sdkVersion|targetSdk|launchable|uses-permission|label" | head
ls -la o/*.aab o/*.apk
