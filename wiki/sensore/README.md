# Sensor

[Home](../README.md)

CCD setup and readout, frame queues, and collection of the statistics used by exposure, focus and white balance.

**308 functions**, 102 KB of code.

## Most called functions

`SensorGetCaps` (79), `SensorWaitForEvent` (23), `StatisticsGetNextType` (15), `SensorGetExposure` (13), `StatisticsRead` (11), `SensorClearEvent` (11), `SensorGetFields` (11), `SensorSetCaps` (10), `SensorGetGain` (10), `SensorGetCurrentFrame` (10), `StatisticsGetIpsData` (9), `SensorSetMode` (9)

## Largest functions

`StatisticsActivateCapture` (9,528 bytes), `StatisticsActivate` (8,824 bytes), `BuildZoomGeometryCalculate` (7,160 bytes), `BuildSensorGeometryCalculate` (6,428 bytes), `SdiModeStill` (4,960 bytes), `SdiConfigVideo` (1,896 bytes), `StatisticsActivatePlayback` (1,808 bytes), `SensorAeProcessLine` (1,636 bytes), `StatisticsInit` (1,632 bytes), `SensorAe` (1,612 bytes), `SensorSetActiveWindow` (1,420 bytes), `StatisticsSetImageProcessing` (1,240 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Os/Sensor/Driver/ConfigSensorC10.c | certain | 9 | `8013bea8`–`8013f5b4` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Driver/ConfigSensorC10.c and Os/Sensor/Driver/CustomSensor/CustomSensor.c | deduced | 33 | `8013f64c`–`80140de4` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Driver/CustomSensor/CustomSensor.c | certain | 2 | `80140f8c`–`80141250` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Driver/CustomSensor/CustomSensor.c and Os/Sensor/Statistics/StatisticsC10.c | deduced | 2 | `80141380`–`801413b4` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Statistics/StatisticsC10.c | certain | 67 | `801413c0`–`80147f44` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Statistics/StatisticsC10.c and Os/Sensor/Sensor.c | deduced | 19 | `8014a1bc`–`8014ad3c` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Sensor.c | certain | 20 | `8014b0c0`–`8014c00c` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Sensor.c and Os/Sensor/Queue.c | deduced | 40 | `8014c1ec`–`8014d94c` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Queue.c | certain | 22 | `8014d96c`–`8014eacc` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Queue.c and Os/Sensor/Statistics/Ae.c | deduced | 13 | `8014eb38`–`8014ec24` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Statistics/Ae.c | certain | 5 | `8014ec40`–`8014f550` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Statistics/Ae.c and Os/Sensor/Init.c | deduced | 53 | `8014fb9c`–`8015251c` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Init.c | certain | 2 | `8015252c`–`801529a8` | [funzioni-01](funzioni-01.md) |
| Between Os/Sensor/Init.c and Os/Effect/PipHwRender.c | deduced | 21 | `80152a54`–`80155a30` | [funzioni-01](funzioni-01.md) |
