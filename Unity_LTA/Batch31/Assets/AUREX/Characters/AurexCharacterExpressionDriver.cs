using UnityEngine;

namespace AUREX.Engine
{
    /// <summary>Subtle involuntary eye motion and natural blinking for the player prototype.</summary>
    [DisallowMultipleComponent]
    public sealed class AurexCharacterExpressionDriver : MonoBehaviour
    {
        private Transform leftLid;
        private Transform rightLid;
        private Transform leftPupil;
        private Transform rightPupil;
        private Transform leftIris;
        private Transform rightIris;
        private Vector3 leftLidOpen;
        private Vector3 rightLidOpen;
        private Vector3 leftPupilHome;
        private Vector3 rightPupilHome;
        private Vector3 leftIrisHome;
        private Vector3 rightIrisHome;
        private float nextBlink;
        private float blinkTimer;
        private float blinkDuration = 0.15f;
        private float glanceTimer;
        private Vector2 glance;

        public void Initialize(AurexCharacterDetailBuilder details)
        {
            if (details == null) return;
            leftLid = details.LeftEyelid;
            rightLid = details.RightEyelid;
            leftPupil = details.LeftPupil;
            rightPupil = details.RightPupil;
            leftIris = details.LeftIris;
            rightIris = details.RightIris;
            if (leftLid != null) leftLidOpen = leftLid.localScale;
            if (rightLid != null) rightLidOpen = rightLid.localScale;
            if (leftPupil != null) leftPupilHome = leftPupil.localPosition;
            if (rightPupil != null) rightPupilHome = rightPupil.localPosition;
            if (leftIris != null) leftIrisHome = leftIris.localPosition;
            if (rightIris != null) rightIrisHome = rightIris.localPosition;
            ScheduleBlink();
            glanceTimer = Random.Range(1.3f, 3.4f);
        }

        private void LateUpdate()
        {
            if (leftLid == null || rightLid == null) return;
            float dt = Mathf.Clamp(Time.deltaTime, 0f, 0.05f);
            nextBlink -= dt;
            if (nextBlink <= 0f && blinkTimer <= 0f) blinkTimer = blinkDuration;
            if (blinkTimer > 0f)
            {
                blinkTimer -= dt;
                float p = 1f - Mathf.Clamp01(blinkTimer / blinkDuration);
                float close = p < 0.5f ? p * 2f : (1f - p) * 2f;
                SetLid(leftLid, leftLidOpen, close);
                SetLid(rightLid, rightLidOpen, close);
                if (blinkTimer <= 0f)
                {
                    leftLid.localScale = leftLidOpen;
                    rightLid.localScale = rightLidOpen;
                    ScheduleBlink();
                }
            }
            glanceTimer -= dt;
            if (glanceTimer <= 0f)
            {
                glance = Random.insideUnitCircle * 0.0032f;
                glanceTimer = Random.Range(1.0f, 3.0f);
            }
            if (leftPupil != null) leftPupil.localPosition = Vector3.Lerp(leftPupil.localPosition, leftPupilHome + new Vector3(glance.x, glance.y, 0f), 1f - Mathf.Exp(-8f * dt));
            if (rightPupil != null) rightPupil.localPosition = Vector3.Lerp(rightPupil.localPosition, rightPupilHome + new Vector3(glance.x, glance.y, 0f), 1f - Mathf.Exp(-8f * dt));
            if (leftIris != null) leftIris.localPosition = Vector3.Lerp(leftIris.localPosition, leftIrisHome + new Vector3(glance.x, glance.y, 0f), 1f - Mathf.Exp(-8f * dt));
            if (rightIris != null) rightIris.localPosition = Vector3.Lerp(rightIris.localPosition, rightIrisHome + new Vector3(glance.x, glance.y, 0f), 1f - Mathf.Exp(-8f * dt));
        }

        private static void SetLid(Transform lid, Vector3 openScale, float amount)
        {
            if (lid == null) return;
            Vector3 closed = new Vector3(openScale.x, 0.043f, openScale.z * 1.35f);
            lid.localScale = Vector3.Lerp(openScale, closed, amount);
        }

        private void ScheduleBlink() { nextBlink = Random.Range(2.2f, 5.4f); }
    }
}
