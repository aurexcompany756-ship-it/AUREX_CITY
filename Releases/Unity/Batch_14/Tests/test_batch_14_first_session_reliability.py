from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

class Batch14FirstSessionReliabilityTests(unittest.TestCase):
    def test_save_service_reports_primary_and_backup_presence(self):
        source = read("Assets/AUREX/Save/AurexSaveService.cs")
        self.assertIn("public bool HasAnyProfileFile", source)
        self.assertIn('System.IO.File.Exists(path + ".bak")', source)
        self.assertIn("public string ProfileStatusLabel", source)
        self.assertIn("BACKUP FOUND  /  WILL RESTORE ON LOAD", source)

    def test_storage_probe_performs_write_read_and_cleanup(self):
        source = read("Assets/AUREX/Save/AurexSaveService.cs")
        for token in (
            "CheckPersistentStorageAccess(out string detail)",
            'Directory.CreateDirectory(Application.persistentDataPath)',
            'File.WriteAllText(probePath, probeValue)',
            'File.ReadAllText(probePath)',
            'File.Delete(probePath)',
        ):
            self.assertIn(token, source)

    def test_storage_probe_never_touches_the_actual_profile_file(self):
        source = read("Assets/AUREX/Save/AurexSaveService.cs")
        method = source.split("public bool CheckPersistentStorageAccess", 1)[1].split("public void Initialize", 1)[0]
        self.assertIn(".lta_storage_probe_", method)
        self.assertNotIn("SaveFile", method)
        self.assertIn("finally", method)

    def test_runtime_readiness_requires_persistent_storage(self):
        source = read("Assets/AUREX/Core/Runtime/AurexRuntimeReadinessProbe.cs")
        self.assertIn('Add("Persistent save storage", storageReady', source)
        self.assertIn('Add("Profile slot awareness", save != null', source)
        self.assertIn("CheckPersistentStorageAccess(out storageDetail)", source)

    def test_title_menu_does_not_label_an_empty_profile_as_continue(self):
        source = read("Assets/AUREX/Core/Runtime/AurexGameFlowUI.cs")
        self.assertIn('string continueLabel = hasSavedJourney ? "CONTINUE JOURNEY" : "START NEW JOURNEY";', source)
        self.assertIn('if (hasSavedJourney) save.Load();', source)
        self.assertIn("save.ProfileStatusLabel", source)

    def test_touch_pause_menu_exposes_load_last_save(self):
        source = read("Assets/AUREX/Core/Runtime/AurexGameFlowUI.cs")
        self.assertIn('"LOAD LAST SAVED JOURNEY"', source)
        self.assertIn("if (save != null) save.Load();", source)
        self.assertIn("buttonGap * 4f", source)

    def test_controls_explain_touch_accessible_load(self):
        source = read("Assets/AUREX/Core/Runtime/AurexGameFlowUI.cs")
        self.assertIn("PAUSE > LOAD LAST SAVED JOURNEY", source)

    def test_player_profile_schema_remains_compatible(self):
        source = read("Assets/AUREX/Save/AurexSaveService.cs")
        self.assertIn("public int schemaVersion = 5;", source)
        self.assertIn("data.schemaVersion > 5", source)
        self.assertNotIn("schemaVersion = 6", source)

if __name__ == "__main__":
    unittest.main()
