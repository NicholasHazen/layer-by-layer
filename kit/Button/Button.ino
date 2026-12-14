// Arduino Uno R3. Normally open button between D2 and GND.
const int button = 2;
unsigned long changed, toggled;
int raw, stable;
bool enabled = false, lit = false;
void setup() {
  pinMode(button, INPUT_PULLUP);
  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, LOW);
  raw = stable = digitalRead(button);
  changed = toggled = millis();
}
void loop() {
  unsigned long now = millis();
  int sample = digitalRead(button);
  if (sample != raw) { raw = sample; changed = now; }
  if (stable != raw && now - changed >= 20UL) {
    stable = raw;
    if (stable == LOW) {
      enabled = !enabled;
      lit = enabled;
      toggled = now;
    }
  }
  if (enabled && now - toggled >= 500UL) {
    lit = !lit;
    toggled = now;
  }
  digitalWrite(LED_BUILTIN, lit ? HIGH : LOW);
}
