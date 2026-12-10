p = "android/app/src/main/AndroidManifest.xml"
s = open(p).read()
perms = ["POST_NOTIFICATIONS", "SCHEDULE_EXACT_ALARM", "USE_FULL_SCREEN_INTENT",
         "VIBRATE", "WAKE_LOCK", "RECEIVE_BOOT_COMPLETED"]
add = "".join('    <uses-permission android:name="android.permission.%s" />\n' % x
              for x in perms if ("permission." + x) not in s)
s = s.replace("</manifest>", add + "</manifest>")
open(p, "w").write(s)
print("Manifest patched")
