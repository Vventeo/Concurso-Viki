const int btn1 = 2;
const int btn2 = 10;

const int btnReset = 5;

const int led1 = 6;
const int led2 = 7;


int resul = 0;  

void setup() {
  pinMode(btn1, INPUT_PULLUP);
  pinMode(btn2, INPUT_PULLUP);

  pinMode(btnReset, INPUT_PULLUP);

  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);


  digitalWrite(led1, LOW);
  digitalWrite(led2, LOW);
  Serial.println("0");

}

void loop() {
  if (resul == 0) {

    // --- BOTÓN 1 ---
    if (digitalRead(btn1) == LOW) {
      delay(30); // debounce
      if (digitalRead(btn1) == LOW) {
        resul = 1;
        digitalWrite(led1, HIGH);
        Serial.println("1");
      }
    }

    // --- BOTÓN 2 ---
    else if (digitalRead(btn2) == LOW) {
      delay(30); // debounce
      if (digitalRead(btn2) == LOW) {
        resul = 2;
        digitalWrite(led2, HIGH);
        Serial.println("2");
      }
    }

  } 
  else {
    // Reset con el cuarto botón
    if (digitalRead(btnReset) == LOW) {
      delay(30); // debounce también aquí
      if (digitalRead(btnReset) == LOW) {
        resul = 0;
        Serial.println("0");
        digitalWrite(led1, LOW);
        digitalWrite(led2, LOW);

      }
    }
  }
}
