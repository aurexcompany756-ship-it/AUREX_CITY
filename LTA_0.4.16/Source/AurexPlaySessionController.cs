using UnityEngine;

namespace AUREX.Engine
{
    /// <summary>Owns the first-playable pause flow and safe lifecycle autosaves.</summary>
    [DisallowMultipleComponent]
    public sealed class AurexPlaySessionController : MonoBehaviour
    {
        [SerializeField, Min(30f)] private float autosaveIntervalSeconds = 180f;
        [SerializeField] private bool autosaveEnabled = true;
        private AurexPlayerMotor player;
        private AurexSessionService session;
        private AurexSaveService save;
        private AurexPhoneService phone;
        private AurexTownServices townServices;
        private AurexWorldEventDirector worldEvents;
        private AurexVehicleWorkshopService workshop;
        private bool paused;
        private float nextAutosaveAt;
        private float priorTimeScale = 1f;
        private bool priorAudioPause;
        private float lastLifecycleSaveAt = -1000f;
        private GUIStyle headingStyle;
        private GUIStyle bodyStyle;

        public bool IsPaused => paused;
        public float AutosaveIntervalSeconds => ClampAutosaveInterval(autosaveIntervalSeconds);

        public static float ClampAutosaveInterval(float seconds)
        {
            if (float.IsNaN(seconds) || float.IsInfinity(seconds)) return 180f;
            return Mathf.Clamp(seconds, 30f, 3600f);
        }

        public void Initialize(AurexPlayerMotor playerMotor, AurexSessionService sessionService, AurexSaveService saveService,
            AurexPhoneService phoneService, AurexTownServices townService, AurexWorldEventDirector eventDirector,
            AurexVehicleWorkshopService workshopService)
        {
            player = playerMotor;
            session = sessionService;
            save = saveService;
            phone = phoneService;
            townServices = townService;
            worldEvents = eventDirector;
            workshop = workshopService;
            autosaveIntervalSeconds = ClampAutosaveInterval(autosaveIntervalSeconds);
            nextAutosaveAt = Time.unscaledTime + autosaveIntervalSeconds;
        }

        private void Update()
        {
            if (Input.GetKeyDown(KeyCode.Escape))
            {
                if (paused) SetPaused(false);
                else if (!HasModalOverlayOpen()) SetPaused(true);
            }

            if (paused || !autosaveEnabled || save == null) return;
            if (Time.unscaledTime < nextAutosaveAt) return;
            bool saved = TryLifecycleAutosave();
            // If the player is airborne, swimming, inside or driving, retry soon instead of
            // silently waiting a full interval while the save was blocked by the safety gate.
            nextAutosaveAt = Time.unscaledTime + (saved ? AutosaveIntervalSeconds : 15f);
        }

        private bool HasModalOverlayOpen()
        {
            return (phone != null && phone.IsOpen)
                || (townServices != null && townServices.IsModalOpen)
                || (worldEvents != null && worldEvents.IsDialogueOpen)
                || (workshop != null && workshop.IsPanelOpen);
        }

        public void SetPaused(bool value)
        {
            if (paused == value) return;
            if (value)
            {
                priorTimeScale = Time.timeScale;
                priorAudioPause = AudioListener.pause;
                Time.timeScale = 0f;
                AudioListener.pause = true;
                paused = true;
                bool saved = TryLifecycleAutosave();
                if (session != null) session.ShowMessage(saved
                    ? "Game paused. Progress autosaved."
                    : "Game paused. Auto-save will retry when you are on safe ground.", 2.8f);
            }
            else
            {
                paused = false;
                Time.timeScale = Mathf.Max(0f, priorTimeScale);
                AudioListener.pause = priorAudioPause;
                if (session != null) session.ShowMessage("Welcome back. Continue exploring LTA.", 2f);
                nextAutosaveAt = Time.unscaledTime + AutosaveIntervalSeconds;
            }
        }

        private bool TryLifecycleAutosave()
        {
            if (!autosaveEnabled || save == null || Time.unscaledTime - lastLifecycleSaveAt < 4f) return false;
            if (!save.AutoSaveIfSafe()) return false;
            lastLifecycleSaveAt = Time.unscaledTime;
            return true;
        }

        private void OnApplicationPause(bool isPaused)
        {
            if (isPaused) TryLifecycleAutosave();
        }

        private void OnApplicationFocus(bool hasFocus)
        {
            if (!hasFocus && Application.isMobilePlatform) TryLifecycleAutosave();
        }

        private void OnApplicationQuit()
        {
            TryLifecycleAutosave();
        }

        private void EnsureStyles()
        {
            if (headingStyle != null) return;
            headingStyle = new GUIStyle(GUI.skin.label)
            {
                alignment = TextAnchor.MiddleCenter,
                fontSize = Mathf.Clamp(Screen.width / 44, 20, 32),
                fontStyle = FontStyle.Bold,
                normal = { textColor = Color.white }
            };
            bodyStyle = new GUIStyle(GUI.skin.label)
            {
                alignment = TextAnchor.MiddleCenter,
                fontSize = Mathf.Clamp(Screen.width / 90, 12, 18),
                wordWrap = true,
                normal = { textColor = new Color(0.82f, 0.86f, 0.87f) }
            };
        }

        private void OnGUI()
        {
            float scale = Mathf.Clamp(Screen.width / 1200f, 0.76f, 1.1f);
            Rect pauseRect = new Rect(Screen.width - 104f * scale, 112f * scale, 88f * scale, 38f * scale);
            GUI.depth = -30;
            if (GUI.Button(pauseRect, paused ? "RESUME" : "PAUSE")) SetPaused(!paused);
            if (!paused) return;

            EnsureStyles();
            Color old = GUI.color;
            GUI.color = new Color(0.015f, 0.025f, 0.03f, 0.82f);
            GUI.DrawTexture(new Rect(0f, 0f, Screen.width, Screen.height), Texture2D.whiteTexture);
            GUI.color = Color.white;
            float width = Mathf.Min(460f * scale, Screen.width - 32f);
            float height = 310f * scale;
            float left = (Screen.width - width) * 0.5f;
            float top = (Screen.height - height) * 0.5f;
            GUI.color = new Color(0.035f, 0.055f, 0.065f, 0.98f);
            GUI.Box(new Rect(left, top, width, height), GUIContent.none);
            GUI.color = Color.white;
            GUI.Label(new Rect(left + 20f, top + 20f, width - 40f, 50f), "LTA  /  PAUSED", headingStyle);
            GUI.Label(new Rect(left + 28f, top + 76f, width - 56f, 54f),
                "Your world is paused. Save on safe ground or load your last profile.", bodyStyle);
            float buttonWidth = (width - 54f) * 0.5f;
            float x1 = left + 18f;
            float x2 = x1 + buttonWidth + 18f;
            float y = top + 148f;
            if (GUI.Button(new Rect(x1, y, buttonWidth, 48f), "RESUME GAME")) SetPaused(false);
            if (GUI.Button(new Rect(x2, y, buttonWidth, 48f), "QUICK SAVE"))
            {
                if (save != null) save.Save();
            }
            y += 60f;
            if (GUI.Button(new Rect(x1, y, buttonWidth, 44f), "LOAD PROFILE"))
            {
                if (save != null) save.Load();
            }
            if (GUI.Button(new Rect(x2, y, buttonWidth, 44f), "BACK TO GAME")) SetPaused(false);
            GUI.Label(new Rect(left + 18f, top + height - 36f, width - 36f, 22f),
                "AUTO-SAVE  " + (autosaveEnabled ? "ON  /  SAFE GROUND ONLY" : "OFF"), bodyStyle);
            GUI.color = old;
        }

        private void OnDestroy()
        {
            if (paused)
            {
                Time.timeScale = Mathf.Max(0f, priorTimeScale);
                AudioListener.pause = priorAudioPause;
            }
        }
    }
}
