// --- Configuration & Calibration ---
const int TEMP_SENSOR_PIN = A0; // LM35 Output Pin
const float ADC_RESOLUTION = 1023.0;
const float OPERATING_VOLTAGE = 5.0;
const int SAMPLE_COUNT = 10; // Number of readings to average for stability
const int UPDATE_INTERVAL = 1000; // Delay between updates (ms)

void setup() {
    Serial.begin(9600);
}
void loop() {
    // 1. Get smoothed data
    float currentTemp = getStableTemperature();
    // 2. Output data
    logToSerial(currentTemp);
    delay(UPDATE_INTERVAL);
}

/**
* Reads the sensor multiple times and returns the average.
* This prevents "jittery" readings caused by electrical noise.
*/
float getStableTemperature() {
    float totalCelsius = 0;
    for (int i = 0; i < SAMPLE_COUNT; i++) {
        int rawADC = analogRead(TEMP_SENSOR_PIN);
        // Conversion Logic:
        // Voltage (mV) = (ADC * (5000mV / 1024))
        // Temp (C) = Voltage (mV) / 10
        float voltageMV = (rawADC * (OPERATING_VOLTAGE * 1000.0 /
        ADC_RESOLUTION));
        totalCelsius += (voltageMV / 10.0);
    }
    return (totalCelsius / SAMPLE_COUNT);
}
/**
* Output function.
*/
void logToSerial(float temp) {
    Serial.print("Current Temp: ");
    Serial.print(temp, 1); // Rounds to 1 decimal place
}