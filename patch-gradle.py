import os, re, sys
p = 'android/app/build.gradle'
s = open(p, encoding='utf-8').read()
s, n1 = re.subn(r'(buildTypes\s*\{\s*release\s*\{)', r'\1\n            signingConfig signingConfigs.release', s, count=1)
sc = """    signingConfigs {
        release {
            storeFile file(System.getenv('KS_PATH'))
            storePassword System.getenv('KS_PASS')
            keyAlias 'darb-upload'
            keyPassword System.getenv('KS_PASS')
            storeType 'pkcs12'
        }
    }
    buildTypes {"""
s, n2 = re.subn(r'buildTypes\s*\{', lambda m: sc, s, count=1)
s, n3 = re.subn(r'versionCode\s*=?\s*\d+', 'versionCode ' + os.environ['RUN_NUMBER'], s, count=1)
if not (n1 == 1 and n2 == 1 and n3 == 1):
    print('PATCH FAILED', n1, n2, n3)
    print(s)
    sys.exit(1)
open(p, 'w', encoding='utf-8').write(s)
print('gradle patched: signing config added, versionCode =', os.environ['RUN_NUMBER'])
