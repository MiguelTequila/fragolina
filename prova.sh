export ANDROID_AVD_HOME=$HOME/avd; mkdir -p $ANDROID_AVD_HOME; df -h / | tail -1; S=$ANDROID_HOME; I="system-images;android-36;google_apis;x86_64"; export PATH=$S/emulator:$S/platform-tools:$S/cmdline-tools/latest/bin:$PATH
sdkmanager "$I" emulator platform-tools >/dev/null; echo no | avdmanager create avd -n p -k "$I" -d pixel_6; ls $ANDROID_AVD_HOME; printf "disk.dataPartition.size=4G\n" >> $ANDROID_AVD_HOME/p.avd/config.ini; emulator -list-avds
emulator -avd p -no-window -no-audio -no-boot-anim -gpu swiftshader_indirect -no-snapshot -memory 4096 >/tmp/emu.txt 2>&1 </dev/null &
sleep 25; tail -15 /tmp/emu.txt; pgrep -f qemu >/dev/null || { echo NON PARTITO; exit 1; }
adb start-server >/dev/null 2>&1; timeout 300 adb wait-for-device; for i in $(seq 100); do [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = 1 ] && break; sleep 3; done; echo "avviato: $(adb shell getprop sys.boot_completed)"
adb shell settings put global auto_time 0; adb root >/dev/null; sleep 4; adb wait-for-device; adb shell date 060110302027.00; sleep 20
adb install o/prova.apk; adb logcat -c; adb shell am start -W -n it.saralafragolina.gioco/.Gioco; sleep 60; adb exec-out screencap -p > esito/s1.png
P=it.saralafragolina.gioco; f(){ adb exec-out screencap -p > esito/$1.png; }
adb shell input tap 926 627; sleep 6; f s2      # chiude l'avviso di Android sullo schermo intero
adb shell input tap 540 620; sleep 10; f s3     # Gioca
adb shell input keyevent 4; sleep 5; f s4; echo "indietro 1: $(adb shell dumpsys activity activities | grep -m1 topResumed)"
adb shell input keyevent 4; sleep 5; echo "indietro 2: $(adb shell dumpsys activity activities | grep -m1 topResumed)"
adb shell am start -W -n $P/.Gioco | grep Status; sleep 30; f s5
adb logcat -d | grep -E "AndroidRuntime|FATAL|gioco.fragolina|CONSOLE" | head -20; echo "vivo: $(adb shell pidof $P)"; echo fine
