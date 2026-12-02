"""Exercise each chapter entry point in a disposable copy of its data directory."""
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
INPUTS = {
    "Pex1_1": "2.5", "Pex1_2": "3,4", "Pex1_3": "5", "Pex1_4": "30",
    "Pex1_8": "6", "Pex1_9": "2,4", "Pz1_8": "1\n2\n0",
    "Pex11_9": "2", "Pex13_4": "10",
}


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
    if "PIL" in source or "qrcode" in source:
        from PIL import Image
        def show_without_window(image, *args, **kwargs):
            image.load()
        Image.Image.show = show_without_window
    if "cv2" in source:
        import cv2
        cv2.imshow = lambda *args: None
        cv2.waitKey = lambda *args: -1
        cv2.destroyAllWindows = lambda: None

    result = runpy.run_path(name, run_name="__main__")
    if name == "Pex3_21.py":
        check_bisection(result["binary_search"])
    elif name == "Pex4_24.py":
        import numpy as np
        table = result["anovat"]
        np.testing.assert_array_equal(table["df"], [3, 2, 6, 12])
        np.testing.assert_allclose(table["sum_sq"], [19.125, 40.083333333333336, 18.25, 57.5])
    elif name == "Pex4_21.py":
        import numpy as np
        from scipy.special import ndtr
        w = np.sort(result["w"])
        cdf = ndtr((w - w.mean()) / w.std(ddof=1))
        n = len(w)
        expected = max(np.max(np.arange(1, n + 1) / n - cdf),
                       np.max(cdf - np.arange(n) / n))
        np.testing.assert_allclose(result["statVal"], expected)
    elif name == "Pex6_7.py":
        import numpy as np
        x = np.rint(result["x"].value)
        np.testing.assert_allclose(result["x"].value, x, atol=1e-5)
        assert np.all((x >= 0) & (x <= 99)) and np.all(result["a"] @ x <= result["b"])
        assert result["c1"] @ (x**2) + result["c2"] @ x == -17
        assert abs(result["prob"].value + 17) < 1e-5
    elif name in {"Pex11_11.py", "Pex11_12.py"}:
        import numpy as np
        b = result["b"]
        expected = [np.linalg.norm(first - second)
                    for i, first in enumerate(b) for second in b[i + 1:]]
        np.testing.assert_allclose(result["d"], expected)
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
    elif name == "Pex20_2.py":
        frames = list(Path("source").glob("*.jpg"))
        assert {p.name for p in frames} == {f"{i}.jpg" for i in range(174)}
        assert all(cv2.imread(str(p)) is not None for p in frames)
    elif name == "example_font.py":
        assert result["example_font"](16).getbbox("春天")[2] > 0


def main():
    if sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 15):
        raise SystemExit(f"CPython 3.15 required, got {sys.version}")
    chapters = sorted(ROOT.glob("[0-9][0-9]*/*.py"))
    with warnings.catch_warnings():
        warnings.simplefilter("error", SyntaxWarning)
        for script in chapters:
            compile(script.read_bytes(), str(script), "exec")
    print(f"Compiled {len(chapters)} files with {sys.version}", flush=True)

    with tempfile.TemporaryDirectory() as directory:
        scratch = Path(directory)
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
        env.update(MPLBACKEND="Agg", MPLCONFIGDIR=str(scratch / "matplotlib"),
                   PYTHONHASHSEED="0", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
                   OMP_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
        def run(script):
            with tempfile.TemporaryDirectory(dir=scratch) as tmp:
                work = Path(tmp)
                shutil.copytree(script.parent, work, dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns("__pycache__"))
                if script.stem == "Pex17_2":
                    shutil.copy2(scratch / "Pdata17_2.txt", work)
                try:
                    proc = subprocess.run(
                        [sys.executable, "-P", "-s", "-B", str(Path(__file__).resolve()), "--child", script.name],
                        cwd=work, env=env, input=INPUTS.get(script.stem, "") + "\n",
                        capture_output=True, text=True, errors="replace", timeout=300,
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
