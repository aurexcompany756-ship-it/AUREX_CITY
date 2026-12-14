using UnityEngine;

namespace AUREX.Engine
{
    /// <summary>
    /// First-run front end for the prototype. The generated harbour remains visible behind the
    /// menu, while simulation, player input and touch actions stay locked until the player enters.
    /// </summary>
    [DisallowMultipleComponent]
    public sealed class AurexFirstRunController : MonoBehaviour
    {
        private enum MenuPage { Main, Settings, Controls }

        private AurexPlayerMotor player;
        private AurexSaveService save;
        private AurexSessionService session;
        private AurexPlaySessionController playSession;
        private AurexPerformanceGovernor performance;
        private AurexWorldStreamingDirector streaming;
        private AurexThirdPersonCamera cameraRig;
        private Vector3 startPosition;
        private Quaternion startRotation;
        private MenuPage page;
        private bool menuOpen;
        private float masterVolume = 1f;
        private GUIStyle logoStyle;
        private GUIStyle subtitleStyle;
        private GUIStyle sectionStyle;
        private GUIStyle bodyStyle;
        private GUIStyle footerStyle;
        private GUIStyle buttonStyle;
        private Texture2D panelTexture;
        private Texture2D backdropTexture;
        private float scale = 1f;
        private Vector2 controlsScrollPosition;
        private string statusMessage;

        public bool IsOpen => menuOpen;

        public static float ClampMasterVolume(float value)
        {
            return float.IsNaN(value) || float.IsInfinity(value) ? 1f : Mathf.Clamp01(value);
        }

        public void Initialize(AurexPlayerMotor playerMotor, AurexSaveService saveService,
            AurexSessionService sessionService, AurexPlaySessionController pauseController,
            AurexPerformanceGovernor performanceGovernor, AurexWorldStreamingDirector streamingDirector)
        {
            player = playerMotor;
            save = saveService;
            session = sessionService;
            playSession = pauseController;
            performance = performanceGovernor;
            streaming = streamingDirector;
            cameraRig = player != null ? player.CameraRig : null;
            startPosition = player != null ? player.Position : Vector3.zero;
            startRotation = player != null ? player.FacingRotation : Quaternion.identity;
            masterVolume = ClampMasterVolume(PlayerPrefs.GetFloat("LTA_MASTER_VOLUME", 1f));
            AudioListener.volume = masterVolume;
            menuOpen = true;
            page = MenuPage.Main;
            if (player != null) player.SetControlsEnabled(false);
            AurexTouchHud.SetInputSuppressed(true);
            if (playSession != null)
            {
                playSession.SetFrontEndOpen(true);
                playSession.SetPaused(true, false);
            }
            Debug.Log("[AUREX Front End] LTA first-run menu opened. Player, world simulation and touch controls remain locked until Enter World.");
        }

        private void Update()
        {
            if (!menuOpen) return;
            if (Input.GetKeyDown(KeyCode.Escape) && page != MenuPage.Main)
                page = MenuPage.Main;
        }

        private void EnterWorld(bool continueSavedJourney)
        {
            PlayerPrefs.Save();
            if (continueSavedJourney)
            {
                if (save == null || !save.Load())
                {
                    statusMessage = "The saved profile could not be loaded. You can still enter the harbour from its starting point.";
                    return;
                }
            }
            else if (player != null)
            {
                player.TeleportTo(startPosition, startRotation);
            }

            menuOpen = false;
            if (playSession != null)
            {
                playSession.SetFrontEndOpen(false);
                playSession.SetPaused(false);
            }
            if (player != null) player.SetControlsEnabled(true);
            AurexTouchHud.SetInputSuppressed(false);
            if (session != null)
                session.ShowMessage(continueSavedJourney
                    ? "Welcome back. Your saved journey has been restored."
                    : "Welcome to LTA. Explore the harbour, try the vehicle and discover the city.", 5f);
        }

        private void ApplyQuality(AurexDeviceTier tier)
        {
            if (performance != null) performance.ApplyUserTier(tier);
            if (streaming != null) streaming.SetDeviceTier(tier);
            if (session != null)
                session.ShowMessage("Graphics and world streaming updated. District population is recalculated on the next launch.", 3.8f);
        }

        private void UseRecommendedQuality()
        {
            if (performance != null) performance.UseRecommendedProfile();
            if (streaming != null && performance != null) streaming.SetDeviceTier(performance.SelectedTier);
            if (session != null) session.ShowMessage("Automatic device quality restored.", 2.5f);
        }

        private void EnsureStyles()
        {
            if (logoStyle != null) return;
            int baseFont = Mathf.RoundToInt(Mathf.Clamp(Screen.width / 24f, 28f, 54f));
            logoStyle = new GUIStyle(GUI.skin.label)
            {
                fontSize = baseFont,
                fontStyle = FontStyle.Bold,
                alignment = TextAnchor.MiddleLeft,
                normal = { textColor = new Color(0.94f, 0.95f, 0.93f) }
            };
            subtitleStyle = new GUIStyle(GUI.skin.label)
            {
                fontSize = Mathf.RoundToInt(Mathf.Clamp(Screen.width / 88f, 12f, 17f)),
                alignment = TextAnchor.MiddleLeft,
                normal = { textColor = new Color(0.72f, 0.78f, 0.78f) }
            };
            sectionStyle = new GUIStyle(GUI.skin.label)
            {
                fontSize = Mathf.RoundToInt(Mathf.Clamp(Screen.width / 60f, 16f, 23f)),
                fontStyle = FontStyle.Bold,
                normal = { textColor = Color.white }
            };
            bodyStyle = new GUIStyle(GUI.skin.label)
            {
                fontSize = Mathf.RoundToInt(Mathf.Clamp(Screen.width / 100f, 11f, 15f)),
                wordWrap = true,
                richText = true,
                normal = { textColor = new Color(0.82f, 0.86f, 0.86f) }
            };
            footerStyle = new GUIStyle(subtitleStyle) { fontSize = Mathf.RoundToInt(Mathf.Clamp(Screen.width / 125f, 9f, 12f)) };
            buttonStyle = new GUIStyle(GUI.skin.button)
            {
                fontSize = Mathf.RoundToInt(Mathf.Clamp(Screen.width / 86f, 12f, 17f)),
                fontStyle = FontStyle.Bold,
                wordWrap = true,
                alignment = TextAnchor.MiddleCenter
            };

            panelTexture = CreateTexture(new Color(0.035f, 0.055f, 0.061f, 0.96f));
            backdropTexture = CreateTexture(new Color(0.012f, 0.022f, 0.027f, 0.72f));
        }

        private static Texture2D CreateTexture(Color color)
        {
            Texture2D texture = new Texture2D(1, 1, TextureFormat.RGBA32, false);
            texture.hideFlags = HideFlags.HideAndDontSave;
            texture.SetPixel(0, 0, color);
            texture.Apply(false, true);
            return texture;
        }

        private void DrawButton(Rect rect, string label, System.Action action, bool enabled = true)
        {
            bool previous = GUI.enabled;
            GUI.enabled = enabled;
            if (GUI.Button(rect, label, buttonStyle) && enabled && action != null) action();
            GUI.enabled = previous;
        }

        private void OnGUI()
        {
            if (!menuOpen) return;
            EnsureStyles();
            scale = Mathf.Clamp(Screen.width / 1280f, 0.72f, 1.15f);
            GUI.depth = -100;
            GUI.color = Color.white;
            GUI.DrawTexture(new Rect(0f, 0f, Screen.width, Screen.height), backdropTexture);

            float panelWidth = Mathf.Min(760f * scale, Screen.width - 28f);
            float panelHeight = Mathf.Min(560f * scale, Screen.height - 24f);
            float panelX = (Screen.width - panelWidth) * 0.5f;
            float panelY = (Screen.height - panelHeight) * 0.5f;
            Rect panel = new Rect(panelX, panelY, panelWidth, panelHeight);
            GUI.DrawTexture(panel, panelTexture);

            float pad = 28f * scale;
            float left = panel.x + pad;
            float top = panel.y + 22f * scale;
            GUI.Label(new Rect(left, top, panelWidth - pad * 2f, 68f * scale), "LTA", logoStyle);
            GUI.Label(new Rect(left + 4f * scale, top + 58f * scale, panelWidth - pad * 2f, 25f * scale),
                "LEGENDS THROUGH ADVENTURES", subtitleStyle);
            GUI.Label(new Rect(left + 4f * scale, top + 91f * scale, panelWidth - pad * 2f, 28f * scale),
                "HARBOUR CITY  /  OPEN WORLD PROTOTYPE", footerStyle);
            GUI.Label(new Rect(left + 4f * scale, top + 119f * scale, panelWidth - pad * 2f, 30f * scale),
                "AUREX ENGINE     •     ANDROID FIRST", footerStyle);

            float contentTop = top + 164f * scale;
            float buttonW = Mathf.Min(420f * scale, panelWidth - pad * 2f);
            float buttonH = 46f * scale;
            float gap = 12f * scale;
            float buttonX = left + (panelWidth - pad * 2f - buttonW) * 0.5f;

            if (page == MenuPage.Main)
            {
                GUI.Label(new Rect(left, contentTop, panelWidth - pad * 2f, 32f * scale), "YOUR JOURNEY STARTS HERE", sectionStyle);
                float y = contentTop + 46f * scale;
                bool hasSave = save != null && save.HasSavedProfile;
                DrawButton(new Rect(buttonX, y, buttonW, buttonH), "CONTINUE LAST JOURNEY", () => EnterWorld(true), hasSave);
                y += buttonH + gap;
                DrawButton(new Rect(buttonX, y, buttonW, buttonH), "START EXPLORING FROM THE HARBOUR", () => EnterWorld(false), true);
                y += buttonH + gap;
                DrawButton(new Rect(buttonX, y, buttonW, buttonH), "SETTINGS  /  GRAPHICS & CAMERA", () => page = MenuPage.Settings);
                y += buttonH + gap;
                DrawButton(new Rect(buttonX, y, buttonW, buttonH), "CONTROLS & FIELD GUIDE", () => page = MenuPage.Controls);
                string saveLine = hasSave ? "A saved journey is available on this device." : "No saved journey yet. Your first safe save will appear here.";
                GUI.Label(new Rect(buttonX, y + buttonH + 5f * scale, buttonW, 36f * scale), saveLine, bodyStyle);
            }
            else if (page == MenuPage.Settings)
            {
                GUI.Label(new Rect(left, contentTop, panelWidth - pad * 2f, 32f * scale), "PLAYER SETTINGS", sectionStyle);
                float y = contentTop + 42f * scale;
                AurexDeviceTier current = performance != null ? performance.SelectedTier : AurexDeviceTier.Balanced;
                GUI.Label(new Rect(left, y, panelWidth - pad * 2f, 24f * scale), "GRAPHICS / STREAMING PRESET     CURRENT: " + current.ToString().ToUpperInvariant(), bodyStyle);
                y += 30f * scale;
                float tierW = (panelWidth - pad * 2f - 3f * gap) / 4f;
                DrawButton(new Rect(left, y, tierW, 42f * scale), "BATTERY", () => ApplyQuality(AurexDeviceTier.Entry));
                DrawButton(new Rect(left + (tierW + gap), y, tierW, 42f * scale), "BALANCED", () => ApplyQuality(AurexDeviceTier.Balanced));
                DrawButton(new Rect(left + (tierW + gap) * 2f, y, tierW, 42f * scale), "PERFORMANCE", () => ApplyQuality(AurexDeviceTier.Performance));
                DrawButton(new Rect(left + (tierW + gap) * 3f, y, tierW, 42f * scale), "ULTRA", () => ApplyQuality(AurexDeviceTier.Flagship));
                y += 52f * scale;
                DrawButton(new Rect(left, y, buttonW, 38f * scale), "USE AUTOMATIC DEVICE PROFILE", UseRecommendedQuality);
                y += 48f * scale;
                bool firstPerson = cameraRig != null && cameraRig.IsFirstPerson;
                DrawButton(new Rect(left, y, buttonW, 40f * scale), "CAMERA VIEW: " + (firstPerson ? "FIRST PERSON" : "THIRD PERSON"),
                    () => { if (cameraRig != null) cameraRig.ToggleView(); });
                y += 48f * scale;
                float sensitivity = cameraRig != null ? cameraRig.LookSensitivity : 0.16f;
                GUI.Label(new Rect(left, y, 190f * scale, 24f * scale), "CAMERA SENSITIVITY", bodyStyle);
                float newSensitivity = GUI.HorizontalSlider(new Rect(left + 196f * scale, y + 9f * scale, buttonW - 204f * scale, 18f * scale), sensitivity, 0.05f, 0.5f);
                if (cameraRig != null && Mathf.Abs(newSensitivity - sensitivity) > 0.001f) cameraRig.SetLookSensitivity(newSensitivity);
                y += 36f * scale;
                GUI.Label(new Rect(left, y, 190f * scale, 24f * scale), "MASTER VOLUME", bodyStyle);
                float newVolume = GUI.HorizontalSlider(new Rect(left + 196f * scale, y + 9f * scale, buttonW - 204f * scale, 18f * scale), masterVolume, 0f, 1f);
                if (Mathf.Abs(newVolume - masterVolume) > 0.005f)
                {
                    masterVolume = ClampMasterVolume(newVolume);
                    AudioListener.volume = masterVolume;
                    PlayerPrefs.SetFloat("LTA_MASTER_VOLUME", masterVolume);
                }
                GUI.Label(new Rect(left, y + 29f * scale, panelWidth - pad * 2f, 28f * scale),
                    "Graphics and cell streaming update now. District pedestrian density is recalculated on next launch.", footerStyle);
                DrawButton(new Rect(panel.xMax - pad - 150f * scale, panel.yMax - pad - 42f * scale, 150f * scale, 38f * scale), "BACK", () => { PlayerPrefs.Save(); page = MenuPage.Main; });
            }
            else
            {
                GUI.Label(new Rect(left, contentTop, panelWidth - pad * 2f, 32f * scale), "CONTROLS & FIELD GUIDE", sectionStyle);
                float y = contentTop + 43f * scale;
                float line = 30f * scale;
                string[] rows =
                {
                    "ON FOOT  /  WASD OR LEFT JOYSTICK TO MOVE",
                    "CAMERA  /  HOLD RIGHT MOUSE OR DRAG THE RIGHT SIDE",
                    "SPRINT  /  LEFT SHIFT OR RUN BUTTON",
                    "JUMP  /  SPACE OR JUMP BUTTON",
                    "INTERACT  /  E OR F, OR USE BUTTON",
                    "VEHICLES  /  APPROACH A STOPPED CAR AND PRESS INTERACT",
                    "DRIVING  /  W ACCELERATE, S BRAKE, A/D STEER",
                    "EXIT VEHICLE  /  STOP COMPLETELY, THEN INTERACT",
                    "VIEW  /  V OR VIEW BUTTON  •  RECOVER VEHICLE  /  R",
                    "PAUSE  /  ESCAPE OR ON-SCREEN PAUSE BUTTON",
                    "EXPLORE  /  FOLLOW THE COMPASS AND DISCOVER LANDMARKS"
                };
                Rect scrollRect = new Rect(left, y, panelWidth - pad * 2f,
                    Mathf.Max(80f * scale, panel.yMax - pad - 58f * scale - y));
                Rect contentRect = new Rect(0f, 0f, scrollRect.width - 18f * scale, rows.Length * line + 12f * scale);
                controlsScrollPosition = GUI.BeginScrollView(scrollRect, controlsScrollPosition, contentRect, false, true);
                float rowY = 0f;
                for (int i = 0; i < rows.Length; i++)
                {
                    GUI.Label(new Rect(0f, rowY, contentRect.width, line), rows[i], bodyStyle);
                    rowY += line;
                }
                GUI.EndScrollView();
                DrawButton(new Rect(panel.xMax - pad - 150f * scale, panel.yMax - pad - 42f * scale, 150f * scale, 38f * scale), "BACK", () => { PlayerPrefs.Save(); page = MenuPage.Main; });
            }

            if (!string.IsNullOrEmpty(statusMessage))
                GUI.Label(new Rect(left + 4f * scale, panel.yMax - 36f * scale, panelWidth - pad * 2f, 26f * scale), statusMessage, footerStyle);
            GUI.Label(new Rect(left + 4f * scale, panel.yMax - 18f * scale, panelWidth - pad * 2f, 16f * scale),
                "EARLY PLAYABLE FOUNDATION  •  VISUALS STILL PROTOTYPE GREYBOX", footerStyle);
        }

        private void OnApplicationPause(bool paused)
        {
            if (paused) PlayerPrefs.Save();
        }

        private void OnApplicationQuit()
        {
            PlayerPrefs.Save();
        }

        private void OnDestroy()
        {
            PlayerPrefs.Save();
            if (panelTexture != null) Destroy(panelTexture);
            if (backdropTexture != null) Destroy(backdropTexture);
            if (menuOpen)
            {
                AurexTouchHud.SetInputSuppressed(false);
                if (player != null) player.SetControlsEnabled(true);
                if (playSession != null)
                {
                    playSession.SetFrontEndOpen(false);
                    playSession.SetPaused(false);
                }
            }
        }
    }
}
