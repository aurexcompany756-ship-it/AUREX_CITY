using UnityEngine;

namespace AUREX.Engine
{
    /// <summary>
    /// Estimates sprung-mass longitudinal and lateral load transfer per wheel.
    /// This complements, rather than replaces, the suspension spring/damper solution.
    /// Wheel order: front-left, front-right, rear-left, rear-right.
    /// </summary>
    public static class AurexVehicleLoadTransferMath
    {
        public static float LongitudinalPerWheel(float massKg, float cgHeightMetres, float wheelbaseMetres, float longitudinalG)
        {
            float mass = Mathf.Max(0f, massKg);
            float height = Mathf.Clamp(cgHeightMetres, 0.1f, 2f);
            float wheelbase = Mathf.Max(1f, wheelbaseMetres);
            float acceleration = Mathf.Clamp(longitudinalG, -4f, 4f) * 9.81f;
            return mass * acceleration * height / wheelbase * 0.5f;
        }

        public static float LateralPerWheel(float massKg, float cgHeightMetres, float trackWidthMetres, float lateralG)
        {
            float mass = Mathf.Max(0f, massKg);
            float height = Mathf.Clamp(cgHeightMetres, 0.1f, 2f);
            float track = Mathf.Max(0.8f, trackWidthMetres);
            float acceleration = Mathf.Clamp(lateralG, -4f, 4f) * 9.81f;
            return mass * acceleration * height / track * 0.5f;
        }

        public static float StaticWheelLoad(float massKg, int wheelIndex, float frontWeightBias01)
        {
            float totalWeight = Mathf.Max(0f, massKg) * 9.81f;
            float frontBias = Mathf.Clamp(frontWeightBias01, 0.30f, 0.70f);
            return totalWeight * (wheelIndex < 2 ? frontBias : 1f - frontBias) * 0.5f;
        }

        public static float WheelNormalLoad(float staticWheelLoadN, int wheelIndex, float longitudinalTransferN, float lateralTransferN)
        {
            float load = Mathf.Max(0f, staticWheelLoadN);
            bool frontAxle = wheelIndex < 2;
            bool leftSide = wheelIndex == 0 || wheelIndex == 2;
            // Positive longitudinal G transfers load rearward. Positive lateral G transfers it left.
            float longitudinalDelta = frontAxle ? -longitudinalTransferN : longitudinalTransferN;
            float lateralDelta = leftSide ? lateralTransferN : -lateralTransferN;
            return Mathf.Max(0f, load + longitudinalDelta + lateralDelta);
        }

        public static float LoadTransferFraction(float transferN, float staticAxleLoadN)
        {
            return Mathf.Clamp01(Mathf.Abs(transferN) / Mathf.Max(1f, staticAxleLoadN));
        }
    }
}
