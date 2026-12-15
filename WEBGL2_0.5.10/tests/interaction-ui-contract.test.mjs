import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8');
const ui = readFileSync(new URL('../src/ui/ui.ts', import.meta.url), 'utf8');
const app = readFileSync(new URL('../src/app.ts', import.meta.url), 'utf8');
const input = readFileSync(new URL('../src/input/input.ts', import.meta.url), 'utf8');

test('HUD interaction and touch Use controls are real actionable buttons', () => {
  assert.match(html, /id="hud-interact-btn"[^>]*type="button"/);
  assert.match(html, /id="touch-use-button"[^>]*data-action="use"/);
  assert.match(ui, /interactButton\.addEventListener\("click", handlers\.onInteract\)/);
  assert.match(ui, /touchUseButton\.textContent = d\.interactionActionLabel/);
});

test('visible context prompts and keyboard/touch controls converge on the same app interaction dispatcher', () => {
  assert.match(app, /onInteract: \(\) => this\.interact\(\)/);
  assert.match(input, /if \(e\.code === "KeyE"\) this\.onInteract\?\.\(\)/);
  assert.match(input, /if \(action === "use"\) this\.useEdge = true/);
});

test('Task control now dispatches land activity/service interactions as well as boat challenges', () => {
  assert.match(app, /onActivityInteract = \(\) => this\.interactActivityAction\(\)/);
  assert.match(app, /private interactActivityAction\(\): void/);
  assert.match(app, /if \(this\.sim\.mode === "boating"\) \{/);
  assert.match(app, /if \(!this\.tryActivityInteraction\(\)\)/);
});

test('NPC conversation is read-only until a dedicated acceptance action is chosen', () => {
  assert.match(app, /showNpcConversation\(/);
  assert.match(app, /questMissions\.start\(conversation\.questId/);
  assert.match(ui, /textContent = "Hear them out"/);
  assert.match(ui, /textContent = "Maybe later"/);
});

test('a modal opened from a touch edge halts the current fixed step before movement advances', () => {
  assert.match(app, /if \(this\.ui\.isQuestSceneOpen \|\| this\.ui\.isJournalOpen \|\| this\.ui\.isFieldGuideOpen \|\| this\.ui\.isGarageOpen\) return;[\s\S]*?const ctl: Controls/);
});


test('garage tuning is a selectable modal that pauses gameplay until dismissed', () => {
  assert.match(html, /id="garage-panel"[^>]*role="dialog"[^>]*aria-modal="true"/);
  assert.match(html, /id="garage-offers"/);
  assert.match(ui, /showGarage\(offers: readonly UpgradeOffer\[\]/);
  assert.match(ui, /button\.disabled = offer\.maxed \|\| credits < offer\.cost/);
  assert.match(app, /this\.ui\.showGarage\(offers, this\.worldActivities\.credits/);
  assert.match(app, /this\.ui\.isGarageOpen\) return/);
  assert.match(app, /private purchaseGarageUpgrade\(upgrade: UpgradeKey\)/);
});
