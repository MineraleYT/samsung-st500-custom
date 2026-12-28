# Sensore

[Inizio](../README.md)

Configurazione e lettura del CCD, code dei fotogrammi e raccolta delle statistiche usate da esposizione, fuoco e bianco.

**308 funzioni**, 102 KB di codice.

## Funzioni più richiamate

`SensorGetCaps` (79), `SensorWaitForEvent` (23), `StatisticsGetNextType` (15), `SensorGetExposure` (13), `StatisticsRead` (11), `SensorClearEvent` (11), `SensorGetFields` (11), `SensorSetCaps` (10), `SensorGetGain` (10), `SensorGetCurrentFrame` (10), `StatisticsGetIpsData` (9), `SensorSetMode` (9)

## Funzioni più grandi

`StatisticsActivateCapture` (9.528 byte), `StatisticsActivate` (8.824 byte), `BuildZoomGeometryCalculate` (7.160 byte), `BuildSensorGeometryCalculate` (6.428 byte), `SdiModeStill` (4.960 byte), `SdiConfigVideo` (1.896 byte), `StatisticsActivatePlayback` (1.808 byte), `SensorAeProcessLine` (1.636 byte), `StatisticsInit` (1.632 byte), `SensorAe` (1.612 byte), `SensorSetActiveWindow` (1.420 byte), `StatisticsSetImageProcessing` (1.240 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Os/Sensor/Driver/ConfigSensorC10.c | file certo | 9 | `8013bea8`–`8013f5b4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Driver/ConfigSensorC10.c e Os/Sensor/Driver/CustomSensor/CustomSensor.c | dedotto | 33 | `8013f64c`–`80140de4` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Driver/CustomSensor/CustomSensor.c | file certo | 2 | `80140f8c`–`80141250` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Driver/CustomSensor/CustomSensor.c e Os/Sensor/Statistics/StatisticsC10.c | dedotto | 2 | `80141380`–`801413b4` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Statistics/StatisticsC10.c | file certo | 67 | `801413c0`–`80147f44` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Statistics/StatisticsC10.c e Os/Sensor/Sensor.c | dedotto | 19 | `8014a1bc`–`8014ad3c` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Sensor.c | file certo | 20 | `8014b0c0`–`8014c00c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Sensor.c e Os/Sensor/Queue.c | dedotto | 40 | `8014c1ec`–`8014d94c` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Queue.c | file certo | 22 | `8014d96c`–`8014eacc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Queue.c e Os/Sensor/Statistics/Ae.c | dedotto | 13 | `8014eb38`–`8014ec24` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Statistics/Ae.c | file certo | 5 | `8014ec40`–`8014f550` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Statistics/Ae.c e Os/Sensor/Init.c | dedotto | 53 | `8014fb9c`–`8015251c` | [funzioni-01](funzioni-01.md) |
| Os/Sensor/Init.c | file certo | 2 | `8015252c`–`801529a8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Sensor/Init.c e Os/Effect/PipHwRender.c | dedotto | 21 | `80152a54`–`80155a30` | [funzioni-01](funzioni-01.md) |
