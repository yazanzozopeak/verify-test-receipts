import hashlib, subprocess, sys, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
    p=Path(d)
    def git(*args):
        return subprocess.check_output(["git","-C",d,*args],text=True).strip()
    git("init","-q")
    git("config","user.name","Fixture")
    git("config","user.email","fixture@example.invalid")
    (p/"test_run.py").write_text("import unittest\nfrom config import value\nclass T(unittest.TestCase):\n def test_config(self):\n  self.assertEqual(value, 1)\n")
    git("add","test_run.py")
    git("commit","-qm","fixture")
    (p/"config.py").write_text("value=1\n")
    def fp():
        return git("rev-parse","HEAD"), tuple(hashlib.sha256((p/n).read_bytes()).hexdigest() for n in ("test_run.py","config.py"))
    def accepted(result, before, after):
        return result.returncode == 0 and "Ran 1 test" in result.stderr and "(skipped=" not in result.stderr and before == after

    before=fp()
    r=subprocess.run([sys.executable,"-B","-m","unittest","test_run.T.test_config"],cwd=d,text=True,capture_output=True)
    assert accepted(r, before, fp())
    assert not git("diff","--name-only")
    (p/"config.py").write_text("value=2\n")
    assert not git("diff","--name-only") and before!=fp()
    print("PASS: 1 test executed at the recorded state; untracked input changed, so old receipt is stale.")

    assert not accepted(r, before, fp())
    (p/"skip_run.py").write_text(
        "import unittest\nclass T(unittest.TestCase):\n"
        " @unittest.skip('fixture')\n def test_skip(self): pass\n"
    )
    stable=fp()
    skipped=subprocess.run([sys.executable,"-B","-m","unittest","skip_run.T.test_skip"],cwd=d,text=True,capture_output=True)
    assert skipped.returncode == 0 and not accepted(skipped, stable, fp())
    print("PASS: an all-skipped run is rejected despite exit 0; a mismatched before/after fingerprint is rejected.")