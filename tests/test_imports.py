import subprocess
import sys

import pytest


@pytest.mark.parametrize("module", ["legal_verify.verify", "legal_verify.refine", "legal_verify.debate",
                                    "legal_verify.hierarchy", "legal_verify.scoring.judge", "legal_verify.agreement"])
def test_module_imports_first_in_fresh_interpreter(module):
    # import vòng chỉ lộ khi module này được nạp đầu tiên, nên phải chạy ở tiến trình mới
    done = subprocess.run([sys.executable, "-c", f"import {module}"], capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
