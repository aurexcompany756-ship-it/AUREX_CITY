import test from "node:test";
import assert from "node:assert/strict";
import { applyRadialDeadzone, JOY_DEADZONE } from "../dist/js/input/input.js";

test("touch joystick deadzone removes resting drift", () => {
  assert.deepEqual(applyRadialDeadzone(0.03, -0.04), { x: 0, y: 0 });
  assert.deepEqual(applyRadialDeadzone(JOY_DEADZONE, 0), { x: 0, y: 0 });
});

test("touch joystick remaps the active range smoothly from zero to full deflection", () => {
  const half = applyRadialDeadzone(0.56, 0);
  assert.ok(half.x > 0.45 && half.x < 0.55);
  assert.equal(half.y, 0);
  assert.deepEqual(applyRadialDeadzone(1, 0), { x: 1, y: 0 });
});

test("radial deadzone preserves direction and clamps diagonal magnitude", () => {
  const intent = applyRadialDeadzone(0.8, 0.8);
  assert.ok(Math.abs(intent.x - intent.y) < 1e-9);
  assert.ok(Math.hypot(intent.x, intent.y) <= 1 + 1e-9);
});

test("invalid joystick samples safely become neutral input", () => {
  assert.deepEqual(applyRadialDeadzone(Number.NaN, 1), { x: 0, y: 0 });
  assert.deepEqual(applyRadialDeadzone(1, 1, Number.POSITIVE_INFINITY), { x: 0, y: 0 });
});
