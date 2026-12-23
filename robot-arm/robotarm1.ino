#include <Servo.h>

Servo servo1;
Servo servo2;
Servo servo3;
Servo servo4;
Servo servo5;

int pot1pin = A0;
int pot2pin = A1;
int pot3pin = A2;
int pot4pin = A3;
int pot5pin = A4;
int val1;
int val2;
int val3;
int val4;
int val5;

void setup() {
  Serial.begin(9600);
  servo1.attach(5);
  servo2.attach(6);
  servo3.attach(7);
  servo4.attach(8);
  servo5.attach(9);
}

void loop() {
  val1 = analogRead(pot1pin);
  val1 = map(val1, 0, 1023, 0, 180);
  servo1.write(val1);

  val2 = analogRead(pot2pin);
  val2 = map(val2, 0, 1023, 0, 180);
  servo2.write(val2);

  val3 = analogRead(pot3pin);
  val3 = map(val3, 0, 1023, 0, 180);
  val3 = 180 - val3;
  servo3.write(val3);
  Serial.println(val3);

  val4 = analogRead(pot4pin);
  val4 = map(val4, 0, 1023, 0, 180);
  servo4.write(val4);

  val5 = analogRead(pot5pin);
  val5 = map(val5, 0, 1023, 0, 180);
  servo5.write(val5);
  delay(20);
}
