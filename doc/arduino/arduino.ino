
int          pinLED = 13;
uint16_t   periodms = 500;

float t = 0.0;

void readmessages();

void setup()
{
  Serial.begin(9600);
  pinMode(pinLED,OUTPUT);
}


void loop()
{
  readmessages();

  t = millis();
    
  float signal = sin(6.28*t/periodms);
    
  Serial.print("<1,");
  Serial.print(t);
  Serial.print(",");
  Serial.print(signal);
  Serial.print(",");
  Serial.print(digitalRead(pinLED));
  Serial.println(">");

  delay(100);
}


void readmessages()
{
  if ( Serial.available() > 0 )
  {
    char cmd = Serial.read();

    if ( cmd == '1' ){
      digitalWrite(pinLED, HIGH);
    }

    if ( cmd == '2' ){
      digitalWrite(pinLED, LOW);
    }

    if ( cmd == '3' ){
      Serial.read(); // Reading the comma from '3,period'
      periodms = Serial.parseInt();
    }
  }
}
