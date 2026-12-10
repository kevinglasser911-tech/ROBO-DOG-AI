// Diagnostic only. No motor outputs.
void setup(){ Serial.begin(115200); Serial.setTimeout(100); }
void loop(){
 static unsigned long last=0;
 if(millis()-last>=2000){last=millis(); Serial.println("ROBO-DOG DIAG");}
 if(Serial.available()){String s=Serial.readStringUntil('\n'); s.trim(); if(s=="PING") Serial.println("PONG");}
 delay(5);
}
