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
android.minapi = 24
android.ndk = 28c
android.build_tools_version = 34.0.0
[buildozer]
log_level = 2
warn_on_root = 1
