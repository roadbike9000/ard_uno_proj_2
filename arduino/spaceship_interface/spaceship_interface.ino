/*
  Arduino Starter Kit example
  Project 2 - Spaceship Interface

  This sketch is written to accompany Project 2 in the Arduino Starter Kit

  Parts required:
  - one green LED
  - two red LEDs
  - pushbutton
  - 10 kilohm resistor (external pull-down for button)
  - three 220 ohm resistors

  created 13 Sep 2012
  by Scott Fitzgerald

  https://store.arduino.cc/genuino-starter-kit

  This example code is part of the public domain.
*/

// Pin constants
const int SWITCH_PIN = 2;
const int GREEN_LED_PIN = 3;
const int RED_LED_1_PIN = 4;
const int RED_LED_2_PIN = 5;

// Timing constants
const unsigned long BLINK_INTERVAL = 250;
const unsigned long DEBOUNCE_DELAY = 50;

// State variables
int switchState = 0;
int lastSwitchReading = LOW;
unsigned long lastDebounceTime = 0;

// LED blink state for non-blocking alternation
int redLedState = 0;
unsigned long previousBlinkTime = 0;

void setup() {
  // declare the LED pins as outputs
  pinMode(GREEN_LED_PIN, OUTPUT);
  pinMode(RED_LED_1_PIN, OUTPUT);
  pinMode(RED_LED_2_PIN, OUTPUT);

  // declare the switch pin as an input
  // Using INPUT (not INPUT_PULLUP) because external 10kΩ pull-down resistor
  // is specified in the circuit
  pinMode(SWITCH_PIN, INPUT);
}

void loop() {
  // Read the switch with debouncing
  int reading = digitalRead(SWITCH_PIN);

  // If the reading changed, reset the debounce timer
  if (reading != lastSwitchReading) {
    lastDebounceTime = millis();
  }

  // Only accept the reading if it's been stable for DEBOUNCE_DELAY
  if ((millis() - lastDebounceTime) > DEBOUNCE_DELAY) {
    switchState = reading;
  }

  lastSwitchReading = reading;

  // if the button is not pressed turn on the green LED and off the red LEDs
  if (switchState == LOW) {
    digitalWrite(GREEN_LED_PIN, HIGH);
    digitalWrite(RED_LED_1_PIN, LOW);
    digitalWrite(RED_LED_2_PIN, LOW);
    // Reset blink state when returning to normal mode
    redLedState = 0;
    previousBlinkTime = millis();
  }
  // if the switch is not LOW (the button is pressed) turn off the green LED
  // and blink alternatively the red LEDs using non-blocking timing
  else {
    digitalWrite(GREEN_LED_PIN, LOW);

    unsigned long currentTime = millis();
    if (currentTime - previousBlinkTime >= BLINK_INTERVAL) {
      previousBlinkTime = currentTime;
      // Toggle between the two red LEDs
      redLedState = 1 - redLedState;
    }

    if (redLedState == 0) {
      digitalWrite(RED_LED_1_PIN, LOW);
      digitalWrite(RED_LED_2_PIN, HIGH);
    } else {
      digitalWrite(RED_LED_1_PIN, HIGH);
      digitalWrite(RED_LED_2_PIN, LOW);
    }
  }
}
