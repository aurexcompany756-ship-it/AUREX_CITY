import test from "node:test";
import assert from "node:assert/strict";
import { WorldProgressionSystem } from "../dist/js/sim/world-progression.js";

const garage = { x: 32, z: 32 };

test("garage presents all four upgrade tracks with current levels and clear prices", () => {
  const progress = new WorldProgressionSystem();
  const offers = progress.getUpgradeOffers(garage);
  assert.equal(offers.length, 4);
  assert.deepEqual(offers.map((offer) => offer.key), ["engine", "tyres", "brakes", "suspension"]);
  assert.deepEqual(offers.map((offer) => offer.cost), [180, 205, 230, 255]);
  assert.ok(offers.every((offer) => offer.level === 0 && offer.nextLevel === 1 && !offer.maxed));
});

test("player can buy a chosen upgrade instead of an automatic track", () => {
  const progress = new WorldProgressionSystem();
  const result = progress.purchaseUpgrade(garage, "tyres", 300);
  assert.equal(result.ok, true);
  assert.equal(result.upgrade, "tyres");
  assert.equal(result.cost, 205);
  assert.equal(progress.upgrades.tyres, 1);
  assert.equal(progress.upgrades.engine, 0);
});

test("upgrade purchase rejects insufficient credits without mutating progress", () => {
  const progress = new WorldProgressionSystem();
  const result = progress.purchaseUpgrade(garage, "brakes", 229);
  assert.equal(result.ok, false);
  assert.equal(progress.upgrades.brakes, 0);
});

test("upgrade shop is available only at an authored garage", () => {
  const progress = new WorldProgressionSystem();
  assert.equal(progress.getUpgradeOffers({ x: 500, z: 500 }), null);
  assert.equal(progress.purchaseUpgrade({ x: 500, z: 500 }, "engine", 1000), null);
});

test("maxed upgrade tracks cannot be bought again", () => {
  const progress = new WorldProgressionSystem();
  progress.upgrades.engine = 3;
  const result = progress.purchaseUpgrade(garage, "engine", 9999);
  assert.equal(result.ok, false);
  assert.equal(progress.upgrades.engine, 3);
  assert.equal(progress.getUpgradeOffers(garage).find((offer) => offer.key === "engine").maxed, true);
});
