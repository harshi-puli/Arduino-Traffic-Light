const int LEDS[] = {13, 12, 11};
const int BUZZER = 8, BUTTON = 2, STOP = 3;

const int G4 = 392, LA4 = 440, B4 = 494, C = 523, D = 587,
          E = 659, F = 698, G = 784;

int jingle[] = {E,E,E, E,E,E, E,G,C,D,E,
                F,F,F,F, F,E,E,E,E, E,D,D,E,D,G};
float jingleBeats[] = {1,1,2, 1,1,2, 1,1,1.5,0.5,4,
                       1,1,1.5,0.5, 1,1,1,0.5,0.5, 1,1,1,1,2,2};

int birthday[] = {G4,G4,LA4,G4,C,B4, G4,G4,LA4,G4,D,C,
                  G4,G4,G,E,C,B4,LA4, F,F,E,C,D,C};
float birthdayBeats[] = {0.75,0.25,1,1,1,2, 0.75,0.25,1,1,1,2,
                         0.75,0.25,1,1,1,1,2, 0.75,0.25,1,1,1,2};

int mine[] = {C,E,G,E, D,F,LA4,D, E,G,D,B4, C,G,C};
float mineBeats[] = {1,1,1,1, 1,1,1,1, 1,1,1,1, 0.5,0.5,2};

void lightsOff() {
  for (int i = 0; i < 3; i++) digitalWrite(LEDS[i], LOW);
}

void playSong(const char* name, int notes[], float beats[], int count) {
  Serial.println(name);
  for (int i = 0; i < count; i++) {
    int length = beats[i] * 300;
    lightsOff();
    digitalWrite(LEDS[i % 3], HIGH);
    tone(BUZZER, notes[i], length * 0.9);
    unsigned long start = millis();
    while (millis() - start < length) {
      if (digitalRead(STOP) == LOW || Serial.available()) {
        noTone(BUZZER);
        lightsOff();
        Serial.println("Stopped");
        return;
      }
    }
  }
  lightsOff();
  Serial.println("Ready");
}

void play(char choice) {
  if (choice == '1') playSong("Jingle Bells", jingle, jingleBeats, sizeof(jingle) / sizeof(jingle[0]));
  if (choice == '2') playSong("Happy Birthday", birthday, birthdayBeats, sizeof(birthday) / sizeof(birthday[0]));
  if (choice == '3') playSong("Original tune", mine, mineBeats, sizeof(mine) / sizeof(mine[0]));
}

void setup() {
  Serial.begin(9600);
  for (int i = 0; i < 3; i++) pinMode(LEDS[i], OUTPUT);
  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(STOP, INPUT_PULLUP);
  Serial.println("Ready");
}

void loop() {
  if (Serial.available()) play(Serial.read());
  if (digitalRead(BUTTON) == LOW) {
    randomSeed(micros());
    play('1' + random(3));
  }
}