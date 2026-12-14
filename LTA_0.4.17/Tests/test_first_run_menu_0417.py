#!/usr/bin/env python3
"""Static contract tests for LTA 0.4.17 first-run, adaptive settings and input gating."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "LTA_Unity_Project" / "Assets" / "AUREX"
FRONT = (ASSETS / "Core" / "Runtime" / "AurexFirstRunController.cs").read_text(encoding="utf-8")
ENTRY = (ASSETS / "Core" / "Runtime" / "AurexRuntimeEntry.cs").read_text(encoding="utf-8")
PAUSE = (ASSETS / "Core" / "Runtime" / "AurexPlaySessionController.cs").read_text(encoding="utf-8")
MOTOR = (ASSETS / "Characters" / "AurexPlayerMotor.cs").read_text(encoding="utf-8")
TOUCH = (ASSETS / "Input" / "AurexTouchHud.cs").read_text(encoding="utf-8")
PHONE = (ASSETS / "Core" / "Runtime" / "AurexPhoneService.cs").read_text(encoding="utf-8")
ROOM_HUD = (ASSETS / "Multiplayer" / "AurexLocalRoomHud.cs").read_text(encoding="utf-8")
EVENT_HUD = (ASSETS / "Activities" / "AurexWorldEventDirector.cs").read_text(encoding="utf-8")
TOWN_HUD = (ASSETS / "Activities" / "AurexTownServices.cs").read_text(encoding="utf-8")
WORKSHOP_HUD = (ASSETS / "Activities" / "AurexVehicleWorkshopService.cs").read_text(encoding="utf-8")
FUEL_HUD = (ASSETS / "Vehicles" / "AurexFuelPump.cs").read_text(encoding="utf-8")
MISSION_HUD = (ASSETS / "Missions" / "AurexStoryMissionService.cs").read_text(encoding="utf-8")
CAMERA = (ASSETS / "Camera" / "AurexThirdPersonCamera.cs").read_text(encoding="utf-8")
GOVERNOR = (ASSETS / "Core" / "Runtime" / "AurexPerformanceGovernor.cs").read_text(encoding="utf-8")
STREAMING = (ASSETS / "Streaming" / "AurexWorldStreamingDirector.cs").read_text(encoding="utf-8")
SAVE = (ASSETS / "Save" / "AurexSaveService.cs").read_text(encoding="utf-8")
HUD = (ASSETS / "UI" / "AurexExplorationHud.cs").read_text(encoding="utf-8")
EDITOR = (ASSETS / "Editor" / "AurexCoreSystemsSelfTest.cs").read_text(encoding="utf-8")
TOOLS = (ASSETS / "Editor" / "AurexProductionTools.cs").read_text(encoding="utf-8")


class FirstRunBootstrapTests(unittest.TestCase):
    def test_front_end_script_is_runtime_component(self):
        self.assertIn("class AurexFirstRunController : MonoBehaviour", FRONT)

    def test_runtime_adds_front_end_after_core_session_setup(self):
        self.assertIn("AddComponent<AurexFirstRunController>()", ENTRY)
        self.assertIn("frontEnd.Initialize(player, save, session, playSession, performance, streaming)", ENTRY)

    def test_front_end_captures_default_player_spawn(self):
        self.assertIn("startPosition = player != null ? player.Position : Vector3.zero", FRONT)
        self.assertIn("startRotation = player != null ? player.FacingRotation : Quaternion.identity", FRONT)

    def test_front_end_locks_player_controls(self):
        self.assertIn("player.SetControlsEnabled(false)", FRONT)

    def test_front_end_suppresses_touch_input(self):
        self.assertIn("AurexTouchHud.SetInputSuppressed(true)", FRONT)

    def test_front_end_uses_pause_without_writing_an_initial_save(self):
        self.assertIn("playSession.SetPaused(true, false)", FRONT)

    def test_continue_button_checks_for_saved_profile(self):
        self.assertIn("bool hasSave = save != null && save.HasSavedProfile", FRONT)
        self.assertIn("EnterWorld(true), hasSave", FRONT)

    def test_continue_loads_profile_before_resuming(self):
        block = FRONT.split("private void EnterWorld", 1)[1].split("private void ApplyQuality", 1)[0]
        self.assertIn("save.Load()", block)
        self.assertIn("return;", block)

    def test_start_from_harbour_uses_initial_spawn(self):
        self.assertIn("player.TeleportTo(startPosition, startRotation)", FRONT)

    def test_enter_world_closes_front_end(self):
        self.assertIn("menuOpen = false", FRONT)
        self.assertIn("playSession.SetFrontEndOpen(false)", FRONT)

    def test_enter_world_resumes_time_and_audio(self):
        self.assertIn("playSession.SetPaused(false)", FRONT)

    def test_enter_world_unlocks_player(self):
        self.assertIn("player.SetControlsEnabled(true)", FRONT)

    def test_enter_world_restores_touch_controls(self):
        self.assertIn("AurexTouchHud.SetInputSuppressed(false)", FRONT)

    def test_front_end_has_continue_and_start_options(self):
        self.assertIn("CONTINUE LAST JOURNEY", FRONT)
        self.assertIn("START EXPLORING FROM THE HARBOUR", FRONT)

    def test_front_end_has_settings_and_field_guide(self):
        self.assertIn("SETTINGS  /  GRAPHICS & CAMERA", FRONT)
        self.assertIn("CONTROLS & FIELD GUIDE", FRONT)

    def test_controls_guide_covers_interaction_and_vehicle_entry(self):
        self.assertIn("APPROACH A STOPPED CAR AND PRESS INTERACT", FRONT)
        self.assertIn("STOP COMPLETELY, THEN INTERACT", FRONT)

    def test_controls_guide_covers_touch_and_keyboard_layout(self):
        self.assertIn("LEFT JOYSTICK", FRONT)
        self.assertIn("WASD", FRONT)
        self.assertIn("RIGHT MOUSE OR DRAG THE RIGHT SIDE", FRONT)

    def test_main_menu_declares_early_prototype_status(self):
        self.assertIn("EARLY PLAYABLE FOUNDATION", FRONT)
        self.assertIn("VISUALS STILL PROTOTYPE GREYBOX", FRONT)


class RuntimeInputGateTests(unittest.TestCase):
    def test_player_has_control_lock_state(self):
        self.assertIn("private bool controlsEnabled = true", MOTOR)
        self.assertIn("public bool ControlsEnabled => controlsEnabled", MOTOR)

    def test_player_update_returns_while_controls_are_locked(self):
        block = MOTOR.split("private void Update()", 1)[1].split("private float ReadHorizontal", 1)[0]
        self.assertIn("if (!controlsEnabled)", block)
        self.assertIn("return;", block)

    def test_player_simulation_returns_while_controls_are_locked(self):
        block = MOTOR.split("private void Simulate(float dt)", 1)[1].split("private void SampleCharacterSurface", 1)[0]
        self.assertIn("if (!controlsEnabled) return", block)

    def test_vehicle_drive_input_is_cleared_when_controls_lock(self):
        self.assertIn("vehicle.SetDriveInput(0f, 0f, 0f, true)", MOTOR)

    def test_touch_suppression_resets_all_actions(self):
        block = TOUCH.split("public static void SetInputSuppressed", 1)[1].split("[SerializeField]", 1)[0]
        for item in ("MoveAxis = Vector2.zero", "JumpHeld", "SprintHeld", "AccelerateHeld", "BrakeHeld", "InteractPressed", "ViewPressed", "RecoveryPressed", "CameraLookDelta"):
            self.assertIn(item, block)

    def test_touch_update_returns_while_suppressed(self):
        block = TOUCH.split("private void Update()", 1)[1].split("private static bool IsPauseButtonZone", 1)[0]
        self.assertIn("if (InputSuppressed)", block)
        self.assertIn("return;", block)

    def test_touch_overlay_is_hidden_while_front_end_open(self):
        self.assertIn("if (InputSuppressed || (!Application.isMobilePlatform && !showInEditor)) return;", TOUCH)

    def test_phone_shortcut_is_blocked_behind_front_end(self):
        block = PHONE.split("private void Update()", 1)[1].split("private void OnGUI", 1)[0]
        self.assertIn("if (AurexTouchHud.InputSuppressed) return", block)
        self.assertIn("Input.GetKeyDown(KeyCode.P)", block)

    def test_phone_ui_is_hidden_behind_front_end(self):
        block = PHONE.split("private void OnGUI()", 1)[1].split("private void Label", 1)[0]
        self.assertIn("if (AurexTouchHud.InputSuppressed) return", block)

    def test_camera_mouse_input_is_suppressed_in_menu(self):
        block = CAMERA.split("private void Update()", 1)[1].split("private void LateUpdate", 1)[0]
        self.assertIn("if (AurexTouchHud.InputSuppressed) return", block)

    def test_save_hotkeys_do_not_fire_while_paused(self):
        block = SAVE.split("private void Update()", 1)[1].split("public bool Save()", 1)[0]
        self.assertIn("if (Time.timeScale <= 0f) return", block)

    def test_exploration_hud_is_hidden_under_front_end(self):
        block = HUD.split("private void OnGUI()", 1)[1].split("private void OnDestroy", 1)[0]
        self.assertIn("AurexTouchHud.InputSuppressed", block)

    def test_pause_controller_does_not_capture_escape_behind_front_end(self):
        block = PAUSE.split("private void Update()", 1)[1].split("private bool HasModalOverlayOpen", 1)[0]
        self.assertIn("if (frontEndOpen) return", block)

    def test_pause_controller_hides_pause_ui_behind_front_end(self):
        block = PAUSE.split("private void OnGUI()", 1)[1].split("private void OnDestroy", 1)[0]
        self.assertIn("if (frontEndOpen) return", block)

    def test_front_end_suppresses_lifecycle_autosave(self):
        block = PAUSE.split("private bool TryLifecycleAutosave()", 1)[1].split("private void OnApplicationPause", 1)[0]
        self.assertIn("frontEndOpen", block)


class AdaptiveSettingsTests(unittest.TestCase):
    def test_quality_choice_is_persisted(self):
        self.assertIn('PlayerPrefs.SetInt("AUREX_USER_QUALITY_TIER", (int)tier)', GOVERNOR)
        self.assertIn('PlayerPrefs.SetInt("AUREX_USER_QUALITY_LOCK", 1)', GOVERNOR)

    def test_startup_reads_user_quality_choice(self):
        self.assertIn('PlayerPrefs.GetInt("AUREX_USER_QUALITY_LOCK", 0)', GOVERNOR)
        self.assertIn('PlayerPrefs.GetInt("AUREX_USER_QUALITY_TIER"', GOVERNOR)

    def test_recommended_profile_removes_user_override(self):
        self.assertIn('PlayerPrefs.DeleteKey("AUREX_USER_QUALITY_TIER")', GOVERNOR)
        self.assertIn('PlayerPrefs.DeleteKey("AUREX_USER_QUALITY_LOCK")', GOVERNOR)

    def test_quality_presets_are_all_exposed(self):
        for tier in ("Entry", "Balanced", "Performance", "Flagship"):
            self.assertIn("AurexDeviceTier." + tier, FRONT)

    def test_quality_menu_updates_streaming_budget(self):
        self.assertIn("streaming.SetDeviceTier(tier)", FRONT)

    def test_streaming_tier_recalculates_cell_budget(self):
        block = STREAMING.split("public void SetDeviceTier", 1)[1].split("private void Update", 1)[0]
        self.assertIn("GetRecommendedCellBudget(deviceTier)", block)
        self.assertIn("RefreshCells(true)", block)

    def test_android_frame_rate_caps_are_tiered(self):
        self.assertIn("tier == AurexDeviceTier.Entry ? 30", GOVERNOR)
        self.assertIn("tier == AurexDeviceTier.Balanced ? 45", GOVERNOR)
        self.assertIn(": 60", GOVERNOR)

    def test_first_person_preference_is_persisted(self):
        self.assertIn('PlayerPrefs.SetInt("LTA_FIRST_PERSON_VIEW"', CAMERA)
        self.assertIn('PlayerPrefs.GetInt("LTA_FIRST_PERSON_VIEW"', CAMERA)

    def test_sensitivity_preference_is_persisted(self):
        self.assertIn('PlayerPrefs.SetFloat("LTA_CAMERA_SENSITIVITY"', CAMERA)
        self.assertIn('PlayerPrefs.GetFloat("LTA_CAMERA_SENSITIVITY"', CAMERA)

    def test_sensitivity_is_applied_to_touch_and_mouse(self):
        self.assertIn("CameraLookSensitivity", TOUCH)
        self.assertIn("lookSensitivity / 0.16f", CAMERA)

    def test_master_volume_is_persisted(self):
        self.assertIn('PlayerPrefs.SetFloat("LTA_MASTER_VOLUME", masterVolume)', FRONT)
        self.assertIn('PlayerPrefs.GetFloat("LTA_MASTER_VOLUME", 1f)', FRONT)

    def test_master_volume_is_clamped(self):
        self.assertIn("public static float ClampMasterVolume(float value)", FRONT)
        self.assertIn("Mathf.Clamp01(value)", FRONT)

    def test_save_profile_presence_includes_backup(self):
        self.assertIn("public bool HasSavedProfile", SAVE)
        self.assertIn('File.Exists(path + ".bak")', SAVE)

    def test_quality_density_recalibration_is_disclosed(self):
        self.assertIn("District population is recalculated on the next launch", FRONT)

    def test_editor_self_test_covers_tiered_fps_and_ui_clamps(self):
        self.assertIn("GetRequestedFrameRateForTier", EDITOR)
        self.assertIn("ClampMasterVolume", EDITOR)
        self.assertIn("ClampLookSensitivity", EDITOR)

    def test_foundation_audit_checks_first_run_controller(self):
        self.assertIn("AurexFirstRunController.cs", TOOLS)


class FrontEndOverlayAndLayoutTests(unittest.TestCase):
    def test_local_room_hud_is_hidden_behind_first_run_menu(self):
        self.assertIn("AurexTouchHud.InputSuppressed || rooms == null", ROOM_HUD)

    def test_local_room_hotkey_is_blocked_behind_first_run_menu(self):
        block = ROOM_HUD.split("private void Update()", 1)[1].split("private void OnGUI", 1)[0]
        self.assertIn("if (AurexTouchHud.InputSuppressed) return", block)

    def test_world_event_overlay_is_hidden_behind_first_run_menu(self):
        self.assertIn("AurexTouchHud.InputSuppressed || !hasActiveEvent", EVENT_HUD)

    def test_town_service_dialogues_are_hidden_behind_first_run_menu(self):
        self.assertIn("AurexTouchHud.InputSuppressed || (!shopOpen && !dialogueOpen)", TOWN_HUD)

    def test_workshop_panel_is_hidden_behind_first_run_menu(self):
        self.assertIn("AurexTouchHud.InputSuppressed || !panelOpen", WORKSHOP_HUD)

    def test_fuel_station_prompt_is_hidden_behind_first_run_menu(self):
        self.assertIn("AurexTouchHud.InputSuppressed || localPlayer == null", FUEL_HUD)

    def test_mission_overlay_is_hidden_behind_first_run_menu(self):
        self.assertIn("AurexTouchHud.InputSuppressed || !AurexProductionPlan.StoryMissionsEnabled", MISSION_HUD)

    def test_controls_guide_uses_a_vertical_scroll_view(self):
        self.assertIn("GUI.BeginScrollView(scrollRect, controlsScrollPosition, contentRect, false, true)", FRONT)
        self.assertIn("GUI.EndScrollView();", FRONT)

    def test_controls_back_button_remains_outside_scroll_area(self):
        self.assertIn("panel.yMax - pad - 42f * scale", FRONT)

    def test_pending_preferences_flush_when_app_is_paused_or_quit(self):
        self.assertIn("private void OnApplicationPause(bool paused)", FRONT)
        self.assertIn("private void OnApplicationQuit()", FRONT)
        self.assertIn("PlayerPrefs.Save();", FRONT)


if __name__ == "__main__":
    unittest.main(verbosity=2)
