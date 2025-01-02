#include "MessageParser.h"

MessageParser parser;
int           pinLED       = 13;
bool          enableBlink  = true;
int           pwm          = 255;
uint16_t      periodms     = 500;

float t = 0.0;

void setup()
{
  Serial.begin(115200);
  parser.begin();
}


void loop()
{

  if ( Serial.available() > 0 ){
    while (Serial.available()>0) 
    {
      parser.append(Serial.read());
      //Serial.print(".");
    }
    //Serial.println();
  }

  while (parser.hasMessage())
  {
    int cmd = parser.getEntryInt(0);
    switch (cmd)
    {
    case 1:
    {
      enableBlink = true;
      Serial.println("<CMD1>");
      break;
    }
    case 2:
    {
      enableBlink = false;
      analogWrite(pinLED,0);
      pwm=0;
      Serial.println("<CMD2>");
      break;
    }
    case 3:
    {
      periodms = parser.getEntryInt(1);
      if ( periodms < 50 ) periodms = 50;
      break;
    }
    default:
        break;
    }    
  }
  if ( enableBlink ) 
  {
    t = millis();
    
    pwm = 255 * 0.5 * ( sin(6.28*t/periodms) + 1.0);


    analogWrite(pinLED, pwm);
    
    Serial.print("<1,");
    Serial.print(t);
    Serial.print(",");
    Serial.print(pwm);
    Serial.print(",");
    Serial.print(pwm-127);
    Serial.print(",");
    Serial.print((pwm<127?0:1));
    Serial.print(",");
    Serial.print(10*pwm);
    Serial.print(",");
    Serial.print(-pwm);
    Serial.print(",");
    Serial.print((pwm-127)*(pwm-127));
    Serial.println(">");
    
    
  }
  //delay(50);
}
