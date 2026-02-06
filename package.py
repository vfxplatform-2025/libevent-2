# package.py
# -*- coding: utf-8 -*-
name        = "libevent"
version     = "2.1.12"
authors     = ["M83"]
description = "libevent 2.1.12 built from source"

requires = [
    # libevent 자체에는 런타임 의존이 없으므로 비워둡니다
]

build_requires = [
    "gcc-11.5.0",       # C 컴파일러
    "cmake-3.26.5",     # 빌드 시스템 생성
    "ninja-1.11.1",     # cmake -G Ninja
    "openssl-3.0.16",   # optional TLS support
]

build_command = "python {root}/rezbuild.py install"

def commands():
    # 런타임에 bin/lib 경로가 올라가도록
    env.LIBEVENT_ROOT = "{root}"
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib")
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")

