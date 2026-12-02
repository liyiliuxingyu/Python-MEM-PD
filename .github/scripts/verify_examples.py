"""Exercise each chapter entry point in a disposable copy of its data directory."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import random
import runpy
import shutil
import subprocess
import sys
import tempfile
import warnings

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from run_example import GROUPS, SOLVERS, TEX, chapter_files, profile
INPUTS = {
    "Pex1_1": "2.5", "Pex1_2": "3,4", "Pex1_3": "5", "Pex1_4": "30",
    "Pex1_8": "6", "Pex1_9": "2,4", "Pz1_8": "1\n2\n0",
    "Pex11_9": "2", "Pex13_4": "10",
}


BOXPLOT_CASES = {
    # Each group gives its whiskers, quartiles, median and sorted outliers.
    "Pex4_9.py": ("figure4_9.png", ["女子", "男子"], [
        (2.7, 3.2, 3.5, 3.7, 4.2, []),
        (4.1, 4.7, 5.3, 5.8, 6.7, []),
    ]),
    "Pex4_10.py": ("figure4_10.png", ["身高", "体重"], [
        (158, 167, 170, 173, 182, [155, 184, 186]),
        (47, 57, 62, 65.25, 77, []),
    ]),
}


def check_boxplot(name):
    from unittest.mock import patch
    from matplotlib.axes import Axes
    from PIL import Image
    import numpy as np

    filename, labels, groups = BOXPLOT_CASES[name]
    output = Path(filename)
    assert not output.exists(), f"Expected a clean output location for {filename}"
    drawn = []
    original_bxp = Axes.bxp

    def capture_boxes(ax, *args, **kwargs):
        artists = original_bxp(ax, *args, **kwargs)
        drawn.append((ax, artists))
        return artists

    with warnings.catch_warnings(), patch.object(Axes, "bxp", capture_boxes):
        warnings.filterwarnings("error", message=r".*glyph.*missing.*")
        runpy.run_path(name, run_name="__main__")
        (ax, artists), = drawn
        ax.figure.canvas.draw()

    ticks = ax.get_xticklabels()
    assert [tick.get_text() for tick in ticks if tick.get_visible()] == labels
    assert len(artists["boxes"]) == len(groups)
    for i, (low, q1, median, q3, high, outliers) in enumerate(groups):
        box = artists["boxes"][i].get_ydata()
        np.testing.assert_allclose([min(box), max(box)], [q1, q3])
        lower, upper = artists["whiskers"][2 * i:2 * i + 2]
        np.testing.assert_allclose(lower.get_ydata(), [q1, low])
        np.testing.assert_allclose(upper.get_ydata(), [q3, high])
        middle = artists["medians"][i]
        np.testing.assert_allclose(middle.get_ydata(), [median, median])
        np.testing.assert_allclose(np.mean(middle.get_xdata()), ax.get_xticks()[i])
        np.testing.assert_allclose(np.sort(artists["fliers"][i].get_ydata()), outliers)

    with Image.open(output) as png:
        assert png.format == "PNG"
        png.load()
        np.testing.assert_allclose(png.info["dpi"], [500, 500], atol=0.02, rtol=0)
        np.testing.assert_allclose(png.size, ax.figure.get_size_inches() * 500, atol=1, rtol=0)
        darkest, lightest = png.convert("L").getextrema()
        assert darkest < lightest, f"{filename} contains a single brightness level"


def check_bisection(solve):
    from math import inf, nextafter
    assert solve(lambda x: 1e-200 * (x - 0.25), 1e-214, 0, 1) == 0.25
    assert solve(lambda x: x, 0, -0.0, 2) == 0
    assert solve(lambda x: x - 1, 0, 0, 1) == 1
    for fun, eps, lo, hi, error in (
        (lambda x: x*x + 1, 0, -1, 1, ValueError),
        (lambda x: (x - 1) - 2**-53, 2**-54, 1, nextafter(1, inf), ArithmeticError),
    ):
        try:
            solve(fun, eps, lo, hi)
        except error:
            continue
        raise AssertionError(f"Expected {error.__name__} for {lo}, {hi}")


def run_child(name):
    sys.path.insert(0, str(Path.cwd()))
    sys.argv = [name]
    source = Path(name).read_text(encoding="utf-8-sig")
    random.seed(42)
    if "numpy" in source:
        import numpy as np
        np.random.seed(42)
    if name in BOXPLOT_CASES:
        check_boxplot(name)
        return
    result = runpy.run_path(name, run_name="__main__")
    if name == "Pex2_22.py":
        from struct import pack
        assert Path("Pdata2_22.bin").read_bytes() == pack("<6i", *range(6))
    elif name == "Pex2_28.py":
        assert result["current"] == Path.cwd()
        assert result["root"] == Path(Path.cwd().anchor)
    elif name == "Pex3_21.py":
        check_bisection(result["binary_search"])
    elif name == "Pex4_24.py":
        import numpy as np
        table = result["anovat"]
        np.testing.assert_array_equal(table["df"], [3, 2, 6, 12])
        np.testing.assert_allclose(table["sum_sq"], [19.125, 40.083333333333336, 18.25, 57.5])
    elif name == "Pex4_21.py":
        import numpy as np
        from scipy.special import ndtr
        weights = np.loadtxt("Pdata4_6_2.txt").reshape(-1, 2)[:, 1]
        np.testing.assert_array_equal(result["w"], weights)
        mu, sigma = weights.mean(), weights.std(ddof=1)
        np.testing.assert_allclose([result["mu"], result["s"]], [mu, sigma])
        w = np.sort(weights)
        cdf = ndtr((w - mu) / sigma)
        n = len(w)
        expected = max(np.max(np.arange(1, n + 1) / n - cdf),
                       np.max(cdf - np.arange(n) / n))
        np.testing.assert_allclose(result["statVal"], expected)
        # Two-sided finite-sample probability for the 100 weights in the textbook.
        np.testing.assert_allclose(result["pVal"], 0.8561177331775733, rtol=1e-10)
    elif name == "Pex6_7.py":
        import cvxpy as cp
        import numpy as np
        assert result["prob"].status == cp.OPTIMAL
        x = np.rint(result["x"].value)
        np.testing.assert_allclose(result["x"].value, x, atol=1e-5, rtol=0)
        assert np.all((x >= 0) & (x <= 99)) and np.all(result["a"] @ x <= result["b"])
        np.testing.assert_array_equal(result["solution"], x)
        assert result["value"] == result["c1"] @ (x**2) + result["c2"] @ x == -17
        assert abs(result["prob"].value + 17) < 1e-5
    elif name in {"Pex11_11.py", "Pex11_12.py"}:
        import matplotlib.pyplot as plt
        import numpy as np
        from scipy.cluster.hierarchy import leaves_list
        objects = np.loadtxt("Pdata11_11.txt").T
        scaled = (objects - objects.min(axis=0)) / np.ptp(objects, axis=0)
        distances = np.linalg.norm(scaled[:, None] - scaled[None, :], axis=2)
        np.testing.assert_allclose(result["b"], scaled, atol=1e-14)
        np.testing.assert_allclose(result["d"], distances[np.triu_indices(len(objects), 1)])
        if name == "Pex11_11.py":
            np.testing.assert_allclose(result["dd"], distances)
            # Single linkage on the seven textbook observations.
            expected = [
                (3, 4, 0.162581321060, 2), (0, 2, 0.278535637149, 2),
                (1, 8, 0.356182480171, 3), (5, 6, 0.376265389465, 2),
                (7, 9, 0.477814584809, 5), (10, 11, 1.016029143183, 7),
            ]
        else:
            # Complete linkage on the same observations.
            expected = [
                (3, 4, 0.162581321060, 2), (0, 2, 0.278535637149, 2),
                (5, 6, 0.376265389465, 2), (1, 8, 0.542907356747, 3),
                (7, 10, 1.013970331916, 5), (9, 11, 1.572033476597, 7),
            ]
        # Swapping the two children of a merge mirrors the drawing of the same tree.
        z = result["z"]
        expected = np.asarray(expected)
        np.testing.assert_array_equal(np.sort(z[:, :2], axis=1), expected[:, :2])
        np.testing.assert_allclose(z[:, 2:], expected[:, 2:], rtol=1e-10, atol=1e-12)
        labels = [tick.get_text() for tick in plt.gca().get_xticklabels()]
        assert labels == [str(i + 1) for i in leaves_list(z)]
    elif name == "Pan11_1.py":
        import numpy as np
        assert np.isrealobj(result["df"]) and np.isrealobj(result["pdf"]["xh"].to_numpy())
        np.testing.assert_allclose(result["val"], np.sort(np.linalg.eigvals(result["r"]).real)[::-1])
    elif name == "Pex8_10_1.py":
        parse = result["read_observations"]
        assert list(parse(["1990 2000", "1.5 2.5"])) == [(1990, 1.5), (2000, 2.5)]
        for bad in (["1990"], ["1990 2000", "1.5"]):
            try:
                list(parse(bad))
            except ValueError:
                continue
            raise AssertionError("Expected ValueError on incomplete population record")
    elif name == "Pex20_1.py":
        from display_support import read_image, write_image
        import numpy as np
        assert not result["gui"]
        decoded = read_image("Lena.jpg")
        assert decoded.shape == result["img"].shape
        path = Path("含空格的 图像.png")
        write_image(path, decoded)
        np.testing.assert_array_equal(read_image(path), decoded)
    elif name == "Pex20_2.py":
        import cv2
        assert not result["gui"]
        frames = list(Path("source").glob("*.jpg"))
        assert {p.name for p in frames} == {f"{i}.jpg" for i in range(174)}
        assert all(cv2.imread(str(p)) is not None for p in frames)
    elif name == "example_font.py":
        font = result["example_font"](24)
        missing = bytes(font.getmask("\u0378"))
        assert all(bytes(font.getmask(char)) != missing for char in "春天美丽的花")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=("base", "no-tex", "full"), default="full",
                        help="base omits solvers and TeX; no-tex includes solvers; full runs everything")
    args = parser.parse_args()
    chapters = chapter_files()
    names = {p.stem for p in chapters}
    assert len(names) == len(chapters), "The launcher requires unique example names"
    assert (TEX | SOLVERS.keys()) <= names and TEX.isdisjoint(SOLVERS)
    with warnings.catch_warnings():
        warnings.simplefilter("error", SyntaxWarning)
        # Helpers and the launcher must also parse on the oldest supported interpreter.
        for script in [*chapters, ROOT / "run_example.py", *ROOT.glob("[0-9][0-9]*/*/*.py")]:
            compile(script.read_bytes(), str(script), "exec")
    print(f"Compiled {len(chapters)} chapter files plus helpers with {sys.version}", flush=True)
    chapters = [p for p in chapters if profile(p.stem) in GROUPS[args.profile]]
    print(f"Running {len(chapters)} chapter files ({args.profile}) on {sys.platform}", flush=True)

    with tempfile.TemporaryDirectory() as directory:
        scratch = Path(directory)
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
        shutil.copy2(ROOT / "matplotlibrc", scratch)
        env.update(PYTHONUTF8="1", PYTHONIOENCODING="utf-8", PYTHON_MEM_PD_HEADLESS="1",
                   MPLBACKEND="Agg", MPLCONFIGDIR=str(scratch / "matplotlib"),
                   MATPLOTLIBRC=str(ROOT / "matplotlibrc"),
                   PYTHONHASHSEED="0", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
                   OMP_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
        # Exercise the documented launcher from outside the repository with a chapter-local input file.
        subprocess.run([sys.executable, str(ROOT / "run_example.py"), "--headless", "Pex4_21"],
                       cwd=scratch, env=env, check=True)
        def run(script):
            with tempfile.TemporaryDirectory(dir=scratch) as tmp:
                work = Path(tmp)
                shutil.copytree(script.parent, work, dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns("__pycache__"))
                if script.name in BOXPLOT_CASES:
                    (work / BOXPLOT_CASES[script.name][0]).unlink(missing_ok=True)
                if script.stem == "Pex17_2":
                    shutil.copy2(scratch / "Pdata17_2.txt", work)
                try:
                    proc = subprocess.run(
                        [sys.executable, "-P", "-s", "-B", str(Path(__file__).resolve()), "--child", script.name],
                        cwd=work, env=env, input=INPUTS.get(script.stem, "") + "\n",
                        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
                    )
                except subprocess.TimeoutExpired:
                    print(f"FAIL {script.name}: timed out", flush=True)
                    return False
                if proc.returncode:
                    print(f"FAIL {script.name}\n{proc.stderr[-6000:]}", flush=True)
                    return False
                if script.stem == "Pex17_1":
                    shutil.copy2(work / "Pdata17_2.txt", scratch)
                print(f"PASS {script.name}", flush=True)
                return True

        producer = next(p for p in chapters if p.stem == "Pex17_1")
        if not run(producer):
            raise SystemExit("Distance-table generation failed")
        with ThreadPoolExecutor(max_workers=2) as pool:
            passed = 1 + sum(pool.map(run, (p for p in chapters if p != producer)))
    print(f"{passed}/{len(chapters)} chapter files passed")
    return passed != len(chapters)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--child"]:
        run_child(sys.argv[2])
    else:
        raise SystemExit(main())
