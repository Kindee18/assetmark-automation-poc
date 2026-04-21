import unittest
from src.main import AssetMarkInfraAuditor

class TestAssetMarkAuditor(unittest.TestCase):
    def test_audit_fail(self):
        auditor = AssetMarkInfraAuditor()
        res = auditor.audit_resources({"encryption_enabled": False, "stack_status": "ROLLBACK_COMPLETE"})
        self.assertEqual(res["status"], "NON-COMPLIANT")
        self.assertEqual(len(res["findings"]), 2)

    def test_audit_pass(self):
        auditor = AssetMarkInfraAuditor()
        res = auditor.audit_resources({"encryption_enabled": True, "stack_status": "CREATE_COMPLETE"})
        self.assertEqual(res["status"], "COMPLIANT")
