"""按例题名定位章节、列出运行条件，并用当前 Python 启动教材代码。"""
import argparse
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
GROUPS = {"base": {"base"}, "no-tex": {"base", "solver"}, "full": {"base", "solver", "tex"}}

# 这些程序实际启用了外部 LaTeX，或显式调用了优化求解器。
TEX = {
    "Pex2_38", "Pex2_39", "Pex2_44", "Pex2_46", "Pex2_47",
    "Pex3_4", "Pex3_5_1", "Pex3_9", "Pex8_6", "Pex8_12", "Pex12_5", "Pz13_1",
}
SOLVERS = {
    **dict.fromkeys(("Pan5_1_2", "Pan5_1_3", "Pex5_6", "Pex6_1", "Pex6_2",
                     "Pex6_3_1", "Pex6_3_2"), "CVXPY、GLPK_MI"),
    **dict.fromkeys(("Pex5_4", "Pex5_5", "Pex6_6"), "CVXOPT"),
    "Pex6_7": "CVXPY、SCIP（PySCIPOpt）",
}
NOTES = {
    "Pex2_22": "二进制文件按小端 32 位整数读写，三系统使用相同的 24 字节格式。",
    "Pex2_28": "Windows 列出当前盘符或网络共享的根目录，Linux 和 macOS 列出 /。",
    "Pex3_21": "3.15 使用 math.signbit，3.12–3.14 使用 math.copysign 判断符号。",
    "Pex4_24": "3.12–3.15 均使用 NumPy 按行展平观测。",
    "Pex8_10_1": "3.13–3.15 使用 batched(strict=True)，3.12 通过二元解包检出缺行。",
    "Pex17_2": "请先运行 Pex17_1，在同一章节目录生成距离表。",
    "Pex20_1": "使用 OpenCV 显示图像，--headless 可跳过窗口并写出 JPEG。",
    "Pex20_2": "使用 OpenCV 播放视频，--headless 可无窗口提取视频帧。",
    "example_font": "第 20 章共用的 Pillow 字体模块。",
}


def chapter_files():
    return sorted(ROOT.glob("[0-9][0-9]*/*.py"))


def profile(name):
    if name in TEX:
        return "tex"
    if name in SOLVERS:
        return "solver"
    return "base"


def ci_profile():
    """返回本机对应的 CI 依赖组合。CI 使用各 Python 系列的补丁版本。"""
    if sys.implementation.name != "cpython" or not (3, 12) <= sys.version_info[:2] <= (3, 15):
        return None
    if sys.version_info[:3] == (3, 14, 1):  # NetworkX 3.7 excludes this patch release.
        return None
    system, arch = platform.system(), platform.machine().lower()
    if system == "Linux" and arch in {"x86_64", "amd64"}:
        return "full"
    if ((system == "Windows" and arch in {"x86_64", "amd64"})
            or (system == "Darwin" and arch == "arm64" and int(platform.mac_ver()[0].split(".")[0] or 0) >= 15)):
        return "base" if sys.version_info[:2] == (3, 15) else "no-tex"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", nargs="?", help="例题名，例如 Pex3_21 或 Pex3_21.py")
    commands = parser.add_mutually_exclusive_group()
    commands.add_argument("--list", action="store_true", help="列出各章脚本及依赖分组")
    commands.add_argument("--info", action="store_true", help="只查看指定例题的运行条件")
    parser.add_argument("--group", choices=("base", "solver", "tex"), help="筛选 --list 的结果")
    parser.add_argument("--tested", action="store_true", help="只列出本机对应 CI 组合覆盖的脚本")
    parser.add_argument("--headless", action="store_true", help="无图形窗口运行，适合服务器")
    args = parser.parse_args()
    files = chapter_files()
    tested = ci_profile()
    if args.list:
        if args.example or args.headless:
            parser.error("--list 可配合 --group 和 --tested 使用")
        if args.tested and tested is None:
            parser.error("CI 没有对应的系统、架构和 Python 系列。请用 --list 查看全目录。")
        for path in files:
            group = profile(path.stem)
            if (args.group is None or args.group == group) and (not args.tested or group in GROUPS[tested]):
                print(f"{group:6} {path.parent.name}/{path.name}")
        return 0
    if args.group or args.tested or not args.example:
        parser.error("请指定例题名，或用 --list [--group base|solver|tex] 列出脚本")
    name = args.example.removesuffix(".py")
    script = next((path for path in files if path.stem == name), None)
    if script is None:
        parser.error(f"未找到例题 {name}，可用 --list 查看名称")
    if args.info:
        group = profile(name)
        print(f"{script.relative_to(ROOT)}\n当前环境：{platform.python_implementation()} "
              f"{platform.python_version()} / {platform.system()} {platform.machine()}")
        print("依赖组：", group)
        covered = tested and group in GROUPS[tested]
        print("对应系统、架构和 Python 系列的 CI 覆盖：", "有" if covered else "未覆盖")
        if name in TEX:
            print("绘图需要可执行的 latex、dvipng 和相应字体。")
        elif name in SOLVERS:
            print("求解依赖：", SOLVERS[name])
        if name in NOTES:
            print(NOTES[name])
        return 0
    env = os.environ.copy()
    env.setdefault("MATPLOTLIBRC", str(ROOT / "matplotlibrc"))
    if args.headless:
        env.update(MPLBACKEND="Agg", PYTHON_MEM_PD_HEADLESS="1")
    return subprocess.run([sys.executable, script.name], cwd=script.parent, env=env).returncode


if __name__ == "__main__":
    raise SystemExit(main())
