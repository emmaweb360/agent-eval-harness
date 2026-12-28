import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import EvalCase, evaluate


def test_evaluate_counts_passes():
    report = evaluate([EvalCase("a", "yes", "Yes"), EvalCase("b", "no", "yes")])
    assert report["passed"] == 1
    assert report["pass_rate"] == 0.5
