export ANDROID_AVD_HOME=$HOME/avd; mkdir -p $ANDROID_AVD_HOME; df -h / | tail -1; S=$ANDROID_HOME; I="system-images;android-36;google_apis;x86_64"; export PATH=$S/emulator:$S/platform-tools:$S/cmdline-tools/latest/bin:$PATH
sdkmanager "$I" emulator platform-tools >/dev/null; echo no | avdmanager create avd -n p -k "$I" -d pixel_6; ls $ANDROID_AVD_HOME; printf "disk.dataPartition.size=4G\n" >> $ANDROID_AVD_HOME/p.avd/config.ini; emulator -list-avds
emulator -avd p -no-window -no-audio -no-boot-anim -gpu swiftshader_indirect -no-snapshot -memory 4096 >/tmp/emu.txt 2>&1 </dev/null &
sleep 25; tail -15 /tmp/emu.txt; pgrep -f qemu >/dev/null || { echo NON PARTITO; exit 1; }
adb start-server >/dev/null 2>&1; timeout 300 adb wait-for-device; for i in $(seq 100); do [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = 1 ] && break; sleep 3; done; echo "avviato: $(adb shell getprop sys.boot_completed)"
adb shell settings put global auto_time 0; adb root >/dev/null; sleep 4; adb wait-for-device; adb shell date 060110302027.00; sleep 20
adb install o/prova.apk; adb logcat -c; adb shell am start -W -n it.saralafragolina.gioco/.Gioco; sleep 60; adb exec-out screencap -p > esito/s1.png
adb shell wm size; P=it.saralafragolina.gioco
adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml esito/u.xml >/dev/null
adb shell input keyevent 4; sleep 5; echo "dopo indietro: $(adb shell pidof $P) $(adb shell dumpsys activity activities | grep -m1 topResumed)"; 
adb shell am start -W -n $P/.Gioco; sleep 25; python3 - <<'X'
import re,subprocess,time
t=open('esito/u.xml').read()
for i,(x) in enumerate(re.findall(r'text="([^"]*)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',t)):
    if x[0]:print(x)
def tocca(n):
    t=open('esito/u.xml').read()
    m=[x for x in re.findall(r'(?:text|content-desc)="([^"]*)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',t) if n.lower() in x[0].lower()]
    if not m:print('non trovato',n);return
    a=list(map(int,m[0][1:]));subprocess.run(['adb','shell','input','tap',str((a[0]+a[2])//2),str((a[1]+a[3])//2)])
tocca('Gioca');time.sleep(8);subprocess.run('adb exec-out screencap -p > esito/s2.png',shell=True)
X
adb logcat -d | grep -E "AndroidRuntime|FATAL|chromium.*(ERR|rror)" | head -20; echo fine
