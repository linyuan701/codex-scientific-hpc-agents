from __future__ import annotations

import runpy
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
VALIDATOR = ROOT / "full" / "harness" / "validate_configuration.py"


class ConfigurationAuditTests(unittest.TestCase):
    def test_static_configuration_audit_passes(self) -> None:
        namespace = runpy.run_path(str(VALIDATOR), run_name="configuration_audit")
        self.assertEqual(namespace["main"](), 0)

    def test_runtime_scenarios_cover_single_owner_and_main_direct(self) -> None:
        scenarios = (ROOT / "full" / "harness" / "DELEGATION_RUNTIME_REGRESSION.md").read_text(encoding="utf-8")
        for marker in ("| A |", "| B |", "| C |", "| D |", "| E |"):
            self.assertIn(marker, scenarios)
        self.assertIn("Delegate exactly `project-historian`", scenarios)
        self.assertIn("Delegate exactly `network-worker`", scenarios)
        self.assertIn("Delegate exactly `network-methodologist`", scenarios)
        self.assertIn("Main may handle directly", scenarios)


if __name__ == "__main__":
    unittest.main()
