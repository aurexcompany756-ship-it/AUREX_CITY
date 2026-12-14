#!/usr/bin/env python3
"""Static contract tests for the 0.4.15 durable wallet patch."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "LTA_Unity_Project" / "Assets" / "AUREX"
SESSION = (ASSETS / "Core" / "Runtime" / "AurexSessionService.cs").read_text(encoding="utf-8")
ENTRY = (ASSETS / "Core" / "Runtime" / "AurexRuntimeEntry.cs").read_text(encoding="utf-8")
EDITOR = (ASSETS / "Editor" / "AurexCoreSystemsSelfTest.cs").read_text(encoding="utf-8")
SAVE_STORE = next(ASSETS.rglob("AurexSaveStore.cs")).read_text(encoding="utf-8")

class WalletPersistenceTests(unittest.TestCase):
    def test_wallet_file_has_stable_name(self):
        self.assertIn('"lta_wallet_v1.json"', SESSION)

    def test_wallet_save_has_schema_version(self):
        self.assertIn("public int schemaVersion = 1;", SESSION)

    def test_wallet_data_contains_credit_balance(self):
        self.assertIn("public int credits;", SESSION)

    def test_initialize_loads_wallet(self):
        self.assertIn("AurexSaveStore.TryLoad(WalletSaveFile", SESSION)
        self.assertIn("Credits = Mathf.Clamp(data.credits", SESSION)

    def test_runtime_initializes_wallet_before_world(self):
        self.assertIn("var session = gameObject.AddComponent<AurexSessionService>();", ENTRY)
        self.assertIn("session.Initialize();", ENTRY)
        self.assertLess(ENTRY.index("session.Initialize();"), ENTRY.index("var world = gameObject.AddComponent<AurexWorldBuilder>();"))

    def test_rewards_persist_immediately(self):
        block = SESSION.split("public void AddCredits", 1)[1].split("public bool TrySpendCredits", 1)[0]
        self.assertIn("PersistWallet();", block)

    def test_reward_addition_uses_wide_integer_to_prevent_overflow(self):
        self.assertIn("(long)Credits + amount", SESSION)
        self.assertIn("Math.Min(MaximumCredits", SESSION)

    def test_purchases_persist_immediately(self):
        block = SESSION.split("public bool TrySpendCredits", 1)[1].split("public void SetCredits", 1)[0]
        self.assertIn("Credits -= amount;", block)
        self.assertIn("PersistWallet();", block)

    def test_manual_profile_load_updates_wallet_checkpoint(self):
        block = SESSION.split("public void SetCredits", 1)[1].split("public static bool IsValidWalletBalance", 1)[0]
        self.assertIn("PersistWallet();", block)

    def test_wallet_validation_rejects_negative_values(self):
        self.assertIn("return value >= 0 && value <= MaximumCredits;", SESSION)

    def test_wallet_validation_has_upper_bound(self):
        self.assertIn("private const int MaximumCredits = 999999999;", SESSION)

    def test_wallet_save_validation_checks_schema(self):
        self.assertIn("data.schemaVersion == 1", SESSION)
        self.assertIn("IsValidWalletBalance(data.credits)", SESSION)

    def test_wallet_writes_use_backup_capable_save_store(self):
        self.assertIn("AurexSaveStore.TrySave(WalletSaveFile", SESSION)
        self.assertIn("File.Copy(path, backupPath, true);", SAVE_STORE)

    def test_wallet_write_failure_is_reported(self):
        self.assertIn("[AUREX Wallet] Wallet save failed:", SESSION)

    def test_editor_assertions_cover_wallet_bounds(self):
        self.assertIn("AurexSessionService.IsValidWalletBalance(0)", EDITOR)
        self.assertIn("AurexSessionService.IsValidWalletBalance(999999999)", EDITOR)
        self.assertIn("AurexSessionService.IsValidWalletBalance(-1)", EDITOR)
        self.assertIn("AurexSessionService.IsValidWalletBalance(1000000000)", EDITOR)

    def test_existing_save_schema_is_not_modified(self):
        save_service = next(ASSETS.rglob("AurexSaveService.cs")).read_text(encoding="utf-8")
        self.assertIn("schemaVersion = 8", save_service)

if __name__ == "__main__":
    unittest.main(verbosity=2)
