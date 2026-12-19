[app]

title = Игра в 21 очко
package.name = blackjack21
package.domain = org.example
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1

[android]

android.api =  35
android.minapi = 21
android.archs = arm64-v8a