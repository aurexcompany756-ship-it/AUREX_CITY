#!/usr/bin/env python3
"""Static contract tests for LTA 0.4.16 playable session and save integration."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "LTA_Unity_Project" / "Assets" / "AUREX"
SAVE = (ASSETS / "Save" / "AurexSaveService.cs").read_text(encoding="utf-8")
PLAYER = (ASSETS / "Characters" / "AurexPlayerMotor.cs").read_text(encoding="utf-8")
DISCOVERY = (ASSETS / "World" / "AurexWorldDiscoveryPoint.cs").read_text(encoding="utf-8")
WORLD = (ASSETS / "World" / "AurexWorldBuilder.cs").read_text(encoding="utf-8")
HUD = (ASSETS / "UI" / "AurexExplorationHud.cs").read_text(encoding="utf-8")
RUNTIME = (ASSETS / "Core" / "Runtime" / "AurexRuntimeEntry.cs").read_text(encoding="utf-8")
FLOW = (ASSETS / "Core" / "Runtime" / "AurexPlaySessionController.cs").read_text(encoding="utf-8")
TOWN = (ASSETS / "Activities" / "AurexTownServices.cs").read_text(encoding="utf-8")
EVENTS = (ASSETS / "Activities" / "AurexWorldEventDirector.cs").read_text(encoding="utf-8")
INTERIORS = (ASSETS / "Interaction" / "AurexInteriorService.cs").read_text(encoding="utf-8")
WORKSHOP = (ASSETS / "Activities" / "AurexVehicleWorkshopService.cs").read_text(encoding="utf-8")
PHONE = (ASSETS / "Core" / "Runtime" / "AurexPhoneService.cs").read_text(encoding="utf-8")
PUMP = (ASSETS / "Vehicles" / "AurexFuelPump.cs").read_text(encoding="utf-8")
TOUCH = (ASSETS / "Input" / "AurexTouchHud.cs").read_text(encoding="utf-8")
EDITOR = (ASSETS / "Editor" / "AurexCoreSystemsSelfTest.cs").read_text(encoding="utf-8")


class SaveSchemaV9Tests(unittest.TestCase):
    def test_new_save_schema_is_v9(self):
        self.assertIn("public int schemaVersion = 9;", SAVE)

    def test_player_rotation_is_persisted(self):
        self.assertIn("public Quaternion playerRotation = Quaternion.identity;", SAVE)
        self.assertIn("playerRotation = player.FacingRotation", SAVE)

    def test_discovery_ids_are_part_of_profile(self):
        self.assertIn("public string[] discoveredIds = new string[0];", SAVE)
        self.assertIn("discoveredIds = world != null ? world.CaptureDiscoveryIds()", SAVE)

    def test_timestamp_is_written(self):
        self.assertIn("public long saveUtcTicks;", SAVE)
        self.assertIn("saveUtcTicks = DateTime.UtcNow.Ticks", SAVE)

    def test_validator_accepts_v9(self):
        self.assertIn("data.schemaVersion > 9", SAVE)

    def test_validator_rejects_unknown_future_schema(self):
        self.assertIn("data.schemaVersion < 1 || data.schemaVersion > 9", SAVE)

    def test_v9_rotation_is_checked(self):
        self.assertIn("!ValidRotation(data.playerRotation)", SAVE)

    def test_v9_discovery_array_is_bounded(self):
        self.assertIn("data.discoveredIds.Length > 128", SAVE)

    def test_v9_timestamp_must_be_positive(self):
        self.assertIn("data.saveUtcTicks <= 0L", SAVE)

    def test_duplicate_discovery_ids_are_rejected(self):
        self.assertIn("!uniqueIds.Add(id)", SAVE)

    def test_legacy_schema_v8_is_still_supported(self):
        self.assertIn("data.schemaVersion >= 9", SAVE)
        self.assertIn("data.schemaVersion >= 7", SAVE)

    def test_profile_credit_limit_matches_wallet(self):
        self.assertIn("data.credits > 999999999", SAVE)
        self.assertIn("private const int MaximumCredits = 999999999;", (ASSETS / "Core" / "Runtime" / "AurexSessionService.cs").read_text(encoding="utf-8"))

    def test_load_restores_saved_player_facing(self):
        self.assertIn("data.schemaVersion >= 9 ? data.playerRotation : Quaternion.identity", SAVE)

    def test_load_restores_all_discovered_ids(self):
        self.assertIn("world.RestoreDiscoveryIds(data.discoveredIds)", SAVE)

    def test_legacy_discovery_flag_is_retained(self):
        self.assertIn("world.RestoreDiscovery(data.harbourLookoutCollected)", SAVE)


class DiscoveryPersistenceTests(unittest.TestCase):
    def test_discovery_ids_have_safe_validator(self):
        self.assertIn("public static bool IsValidDiscoveryId(string value)", DISCOVERY)

    def test_discovery_ids_reject_path_separators(self):
        block = DISCOVERY.split("public static bool IsValidDiscoveryId", 1)[1].split("public void RestoreDiscovered", 1)[0]
        self.assertNotIn("/", block)
        self.assertNotIn("\\\\", block)

    def test_discovery_restore_writes_playerprefs(self):
        block = DISCOVERY.split("public void RestoreDiscovered", 1)[1].split("public void Configure", 1)[0]
        self.assertIn("PlayerPrefs.SetInt(discoveryId", block)

    def test_discovery_restore_disables_collected_point(self):
        block = DISCOVERY.split("public void RestoreDiscovered", 1)[1].split("public void Configure", 1)[0]
        self.assertIn("if (value) enabled = false", block)

    def test_world_captures_all_children(self):
        self.assertIn("worldRoot.GetComponentsInChildren<AurexWorldDiscoveryPoint>(true)", WORLD)

    def test_world_capture_is_sorted_deterministically(self):
        self.assertIn("ids.Sort(StringComparer.Ordinal)", WORLD)

    def test_world_restore_is_additive_and_never_erases_prior_discovery(self):
        self.assertIn("point.IsDiscovered || discovered.Contains(point.DiscoveryId)", WORLD)
        self.assertIn("point.RestoreDiscovered(true)", WORLD)

    def test_world_restore_flushes_playerprefs(self):
        self.assertIn("PlayerPrefs.Save();", WORLD)


class SafeSaveAndLifecycleTests(unittest.TestCase):
    def test_manual_save_uses_shared_safe_save_path(self):
        self.assertIn("return SaveInternal(true, false);", SAVE)

    def test_autosave_has_non_manual_entrypoint(self):
        self.assertIn("public bool AutoSaveIfSafe()", SAVE)
        self.assertIn("return SaveInternal(true, true);", SAVE)

    def test_save_blocks_inside_interiors(self):
        self.assertIn("interiors.IsInsideBuilding", SAVE)

    def test_save_blocks_in_vehicle(self):
        self.assertIn("else if (player.InVehicle)", SAVE)

    def test_save_blocks_while_swimming(self):
        self.assertIn("else if (player.IsSwimming)", SAVE)

    def test_save_requires_stable_ground(self):
        self.assertIn("else if (!player.IsGrounded)", SAVE)
        self.assertIn("public bool IsGrounded =>", PLAYER)

    def test_runtime_controller_is_instantiated(self):
        self.assertIn("AddComponent<AurexPlaySessionController>()", RUNTIME)
        self.assertIn("playSession.Initialize(player, session, save, phone, townServices, worldEvents, world.WorkshopService)", RUNTIME)

    def test_autosave_interval_is_bounded(self):
        self.assertIn("Mathf.Clamp(seconds, 30f, 3600f)", FLOW)

    def test_blocked_autosave_retries_without_waiting_full_interval(self):
        self.assertIn("saved ? AutosaveIntervalSeconds : 15f", FLOW)
        self.assertIn("private bool TryLifecycleAutosave()", FLOW)

    def test_autosave_uses_unscaled_time(self):
        self.assertIn("Time.unscaledTime < nextAutosaveAt", FLOW)

    def test_app_pause_saves_safely(self):
        self.assertIn("private void OnApplicationPause(bool isPaused)", FLOW)
        self.assertIn("if (isPaused) TryLifecycleAutosave();", FLOW)

    def test_android_focus_loss_saves_safely(self):
        self.assertIn("!hasFocus && Application.isMobilePlatform", FLOW)

    def test_quit_saves_safely(self):
        self.assertIn("private void OnApplicationQuit()", FLOW)
        self.assertIn("TryLifecycleAutosave();", FLOW)

    def test_pause_stops_simulation_time_and_audio(self):
        self.assertIn("Time.timeScale = 0f;", FLOW)
        self.assertIn("AudioListener.pause = true;", FLOW)

    def test_pause_button_is_below_exploration_header(self):
        self.assertIn("112f * scale", FLOW)

    def test_touch_hud_reserves_pause_tap_zone(self):
        self.assertIn("IsPauseButtonZone(nx, ny)", TOUCH)
        self.assertIn("if (IsPauseButtonZone(x, y)) return;", TOUCH)

    def test_resume_restores_prior_time_scale_and_audio(self):
        self.assertIn("Time.timeScale = Mathf.Max(0f, priorTimeScale);", FLOW)
        self.assertIn("AudioListener.pause = priorAudioPause;", FLOW)

    def test_pause_shortcut_does_not_conflict_with_phone_p_key(self):
        update_block = FLOW.split("private void Update()", 1)[1].split("private bool HasModalOverlayOpen", 1)[0]
        self.assertIn("Input.GetKeyDown(KeyCode.Escape)", update_block)
        self.assertNotIn("KeyCode.P", update_block)
        self.assertIn("Input.GetKeyDown(KeyCode.P)", PHONE)

    def test_escape_closes_modal_before_pausing(self):
        self.assertIn("else if (!HasModalOverlayOpen()) SetPaused(true);", FLOW)
        self.assertIn("phone.IsOpen", FLOW)
        self.assertIn("townServices.IsModalOpen", FLOW)
        self.assertIn("worldEvents.IsDialogueOpen", FLOW)
        self.assertIn("workshop.IsPanelOpen", FLOW)
        self.assertIn("playSession.Initialize(player, session, save, phone, townServices, worldEvents, world.WorkshopService)", RUNTIME)

    def test_world_exposes_workshop_service_for_pause_modal_guard(self):
        self.assertIn("public AurexVehicleWorkshopService WorkshopService => workshopService;", WORLD)

    def test_workshop_prompt_reflects_driver_state(self):
        self.assertIn('if (vehicle.HasDriver) return "EXIT VEHICLE BEFORE USING WORKSHOP";', WORKSHOP)
        self.assertIn("public bool IsPanelOpen => panelOpen;", WORKSHOP)

    def test_pause_menu_offers_resume_save_and_load(self):
        self.assertIn("RESUME GAME", FLOW)
        self.assertIn("QUICK SAVE", FLOW)
        self.assertIn("LOAD PROFILE", FLOW)

    def test_destroy_restores_pause_state(self):
        self.assertIn("private void OnDestroy()", FLOW)
        self.assertIn("if (paused)", FLOW)


class InteractionAndHudTests(unittest.TestCase):
    def test_world_exposes_contextual_prompt(self):
        self.assertIn("public string GetInteractionPrompt(AurexPlayerMotor player)", WORLD)

    def test_town_services_prompt_matches_existing_interactions(self):
        self.assertIn("public string GetInteractionPrompt(AurexPlayerMotor actor)", TOWN)
        self.assertIn("OPEN MARKET", TOWN)
        self.assertIn("TALK TO HARBOUR FOREMAN", TOWN)

    def test_world_prompt_includes_interior_portals(self):
        self.assertIn("interiors.GetInteractionPrompt(player.transform)", WORLD)

    def test_event_prompt_requires_active_nearby_event(self):
        self.assertIn("if (!hasActiveEvent", EVENTS)
        self.assertIn("eventContact.position", EVENTS)

    def test_interior_prompt_uses_registered_portal(self):
        self.assertIn("public string GetInteractionPrompt(Transform actor)", INTERIORS)
        self.assertIn("FindNearest(actor.position", INTERIORS)
        self.assertNotIn("private void OnGUI()", INTERIORS)

    def test_workshop_prompt_checks_vehicle_bay(self):
        self.assertIn("public string GetInteractionPrompt(AurexPlayerMotor actor)", WORKSHOP)
        self.assertIn("vehicleBayDistance", WORKSHOP)

    def test_fuel_pump_prompt_reflects_fuel_state(self):
        self.assertIn("public string GetInteractionPrompt(AurexPlayerMotor player", PUMP)
        self.assertIn("REFUEL VEHICLE", PUMP)

    def test_exploration_hud_displays_interaction_line(self):
        self.assertIn("interactionText = world != null ? world.GetInteractionPrompt(player)", HUD)
        self.assertIn("top + 65f * scale", HUD)
        self.assertIn("width * 0.58f", HUD)

    def test_player_exposes_facing_rotation(self):
        self.assertIn("public Quaternion FacingRotation", PLAYER)

    def test_editor_selftest_covers_v9_contract(self):
        self.assertIn("LtaSaveData.IsValid(new LtaSaveData { schemaVersion = 9", EDITOR)

    def test_editor_selftest_covers_autosave_bounds(self):
        self.assertIn("AurexPlaySessionController.ClampAutosaveInterval(1f)", EDITOR)


if __name__ == "__main__":
    unittest.main(verbosity=2)
