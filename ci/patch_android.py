"""Ajustes no projeto Android gerado pelo Capacitor (roda no GitHub Actions)."""
import pathlib, re

res = pathlib.Path('android/app/src/main/res')
manifest = pathlib.Path('android/app/src/main/AndroidManifest.xml')

# 1. Notificações (Android 13+), microfone e acesso aos motores de voz (Android 11+)
m = manifest.read_text(encoding='utf-8')
if 'POST_NOTIFICATIONS' not in m:
    m = m.replace('</manifest>', '''    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <queries>
        <intent>
            <action android:name="android.intent.action.TTS_SERVICE" />
        </intent>
        <intent>
            <action android:name="android.speech.RecognitionService" />
        </intent>
    </queries>
</manifest>''')
manifest.write_text(m, encoding='utf-8')

# 2. Cores das barras do sistema iguais ao fundo do app, no tema claro e no escuro
for folder, bg, light in [('values', '#F3ECE0', 'true'), ('values-night', '#15120E', 'false')]:
    d = res / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / 'app_bars.xml').write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="app_bars_bg">{bg}</color>
    <bool name="app_light_bars">{light}</bool>
</resources>
''', encoding='utf-8')

styles = res / 'values' / 'styles.xml'
s = styles.read_text(encoding='utf-8')
items = '''        <item name="android:windowBackground">@color/app_bars_bg</item>
        <item name="android:statusBarColor">@color/app_bars_bg</item>
        <item name="android:navigationBarColor">@color/app_bars_bg</item>
        <item name="android:windowLightStatusBar">@bool/app_light_bars</item>
        <item name="android:windowLightNavigationBar">@bool/app_light_bars</item>
'''
pat = re.compile(r'(<style name="AppTheme\.NoActionBar"[^>]*>)(.*?)(</style>)', re.S)
if not pat.search(s):
    raise SystemExit('Tema AppTheme.NoActionBar não encontrado em styles.xml')
s = pat.sub(lambda mt: mt.group(1) + mt.group(2).rstrip() + '\n' + items + '    ' + mt.group(3), s, count=1)
styles.write_text(s, encoding='utf-8')

print(manifest.read_text(encoding='utf-8'))
print(s)
