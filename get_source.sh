#!/bin/bash
set -e

# 현재 디렉토리에서 버전 추출 (예: 2.1.12 → libevent-2.1.12-stable)
VER=$(basename "$(pwd)")
ARCHIVE="libevent-${VER}-stable.tar.gz"
DIR="libevent-${VER}-stable"

mkdir -p source
cd source

if [ ! -f "$ARCHIVE" ]; then
    echo "📦 Downloading $ARCHIVE"
    wget "https://github.com/libevent/libevent/releases/download/release-${VER}-stable/${ARCHIVE}"
else
    echo "✅ Archive already exists: $ARCHIVE"
fi

if [ ! -d "$DIR" ]; then
    echo "📂 Extracting $ARCHIVE"
    tar -xf "$ARCHIVE"
    mv "$DIR" "libevent-${VER}"  # rezbuild.py에서 기대하는 이름으로 리네임
else
    echo "✅ Source directory already exists: $DIR"
fi
