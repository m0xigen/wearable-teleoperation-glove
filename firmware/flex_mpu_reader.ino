#include <Wire.h>
#include <MPU6050.h>

MPU6050 mpu;

const int flex1 = A0;
const int flex2 = A1;
const int flex3 = A2;
const int NUM_SAMPLES = 5;

int16_t ax, ay, az, gx, gy, gz;

void readMPU() {
  mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
  mpu.initialize();
}

void loop() {
  readMPU();

  long s1=0, s2=0, s3=0;
  for(int i=0; i<NUM_SAMPLES; i++){
    s1 += analogRead(flex1);
    s2 += analogRead(flex2);
    s3 += analogRead(flex3);
    delay(1);
  }

  Serial.print(s1/NUM_SAMPLES); Serial.print(",");
  Serial.print(s2/NUM_SAMPLES); Serial.print(",");
  Serial.print(s3/NUM_SAMPLES); Serial.print(",");
  Serial.print(ax); Serial.print(",");
  Serial.print(ay); Serial.print(",");
  Serial.println(az);

  delay(5);
}
