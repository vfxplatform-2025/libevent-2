# rezbuild.py
# -*- coding: utf-8 -*-
import os, sys, shutil, subprocess, importlib.util

def run_cmd(cmd, cwd=None, env=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True, env=env)

def clean_build_dir(path):
    if os.path.isdir(path):
        print(f"🧹 Cleaning build dir (preserve *.rxt): {path}")
        for f in os.listdir(path):
            if f.endswith(".rxt"):
                continue
            p = os.path.join(path, f)
            if os.path.isdir(p): shutil.rmtree(p)
            else:                os.remove(p)
    else:
        os.makedirs(path, exist_ok=True)

def clean_install_dir(path):
    if os.path.isdir(path):
        print(f"🧹 Removing install dir: {path}")
        shutil.rmtree(path, ignore_errors=True)

def get_version():
    spec = importlib.util.spec_from_file_location("pkg", os.path.join(os.getcwd(), "package.py"))
    pkg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pkg)
    return pkg.version

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", f"libevent-{version}")
    if not os.path.isdir(src):
        print(f"🔁 Source missing: {src}, running get_source.sh")
        run_cmd(f"bash {os.path.join(source_path,'get_source.sh')}", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")
    return src

def copy_package_py(source_path, install_root):
    src = os.path.join(source_path, "package.py")
    dst = os.path.join(install_root, "package.py")
    print(f"📄 Copying package.py → {dst}")
    shutil.copy(src, dst)

def write_marker(build_path):
    m = os.path.join(build_path, "build.rxt")
    print(f"📝 Touching build marker: {m}")
    open(m, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION") or get_version()
    src_dir = ensure_source(version, source_path)

    # install 모드일 때 스토어 위치 override
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/libevent/{version}"
        clean_install_dir(install_root)
    else:
        install_root = install_path

    # build dir 초기화
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    # env 설정: OpenSSL, pkg-config
    env = os.environ.copy()
    env["OPENSSL_ROOT_DIR"]      = f"/core/Linux/APPZ/packages/openssl/3.0.16"
    env["CMAKE_PREFIX_PATH"]     = f"{env.get('CMAKE_PREFIX_PATH','')}:/core/Linux/APPZ/packages/openssl/3.0.16"
    env["PKG_CONFIG_PATH"]       = f"{install_root}/lib/pkgconfig:" + env.get("PKG_CONFIG_PATH","")

    # 1) cmake configure
    cm = (
        f"cmake -G Ninja {src_dir} "
        f"-DCMAKE_INSTALL_PREFIX={install_root} "
        "-DBUILD_SHARED_LIBS=OFF "
        "-DENABLE_TESTS=OFF "
        "-DCMAKE_POSITION_INDEPENDENT_CODE=ON "
    )
    run_cmd(cm, cwd=build_path, env=env)

    # 2) 빌드
    run_cmd("ninja -v", cwd=build_path, env=env)

    # 3) install & 후처리
    if "install" in targets:
        run_cmd("ninja install", cwd=build_path, env=env)
        copy_package_py(source_path, install_root)

    # 4) 마커
    write_marker(build_path)
    print(f"✅ libevent {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

