"""Lightweight evaluation harness for agent outputs."""
from dataclasses import dataclass


@dataclass
class EvalCase:
    name: str
    expected: str
    actual: str

    @property
    def passed(self):
        return self.expected.strip().lower() == self.actual.strip().lower()


def evaluate(cases):
    results = [{"name": c.name, "passed": c.passed} for c in cases]
    passed = sum(r["passed"] for r in results)
    return {"total": len(cases), "passed": passed, "pass_rate": passed / len(cases) if cases else 0.0, "results": results}


def main():
    print(evaluate([EvalCase("greeting", "hello", "Hello"), EvalCase("sum", "4", "5")]))


if __name__ == "__main__":
    main()
