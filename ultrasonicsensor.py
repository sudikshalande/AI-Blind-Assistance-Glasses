// ============================================================================
// PIN CONFIGURATION
// ============================================================================

#define TRIG_PIN 9
#define ECHO_PIN 10
#define BUZZ_PIN 8


// ============================================================================
// MEASURE DISTANCE
// Sends an ultrasonic pulse and calculates the distance in centimetres.
// ============================================================================

float getDistanceCm()
{
    digitalWrite(TRIG_PIN, LOW);
    delayMicroseconds(2);

    digitalWrite(TRIG_PIN, HIGH);
    delayMicroseconds(10);

    digitalWrite(TRIG_PIN, LOW);

    long duration = pulseIn(ECHO_PIN, HIGH, 30000);

    if (duration == 0)
    {
        return -1;
    }

    return (duration * 0.0343) / 2.0;
}


// ============================================================================
// SETUP
// ============================================================================

void setup()
{
    Serial.begin(115200);

    delay(1000);

    pinMode(TRIG_PIN, OUTPUT);
    pinMode(ECHO_PIN, INPUT);
    pinMode(BUZZ_PIN, OUTPUT);

    Serial.println("Sensor test starting...");
}


// ============================================================================
// MAIN LOOP
// ============================================================================

void loop()
{
    float dist = getDistanceCm();

    Serial.print("Distance: ");
    Serial.print(dist);
    Serial.println(" cm");

    if (dist > 0 && dist < 40)
    {
        digitalWrite(BUZZ_PIN, HIGH);
        delay(100);

        digitalWrite(BUZZ_PIN, LOW);
    }

    delay(500);
}