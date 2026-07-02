[app]
title = رمز ساز
package.name = ramzsaz
package.domain = org.myapp

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
version = 0.1
requirements = python3,kivy,arabic-reshaper,python-bidi
android.extra_srcs = B Mitra.ttf
android.permissions = INTERNET
android.api = 34
android.ndk = 23b
android.sdk = 33

[buildozer]
log_level = 2
warn_on_root = 1
