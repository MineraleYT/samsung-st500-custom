# Sistema operativo e hardware

[Inizio](../README.md)

ThreadX, memoria, orologi, DMA, interruzioni, coprocessore, porte seriali, motori e timer. È lo strato `Os/` di Zoran, più l'adattatore FPilot di Samsung.

**916 funzioni**, 217 KB di codice.

## Funzioni più richiamate

`PoolFreeEx` (783), `PoolAllocEx` (693), `OsSysHaltEx` (607), `OsThreadSleepMS` (482), `_tx_event_flags_set` (260), `_tx_thread_interrupt_control` (249), `_tx_mutex_get` (181), `_tx_mutex_put` (180), `PoolCallocEx` (172), `_tx_event_flags_get` (142), `READ_HW_VER_C10` (135), `OsThreadCreateEx` (121)

## Funzioni più grandi

`DcuClientSubmit` (3.932 byte), `PowerStateParse` (3.688 byte), `_fw_vsnprintf` (3.008 byte), `CguClkConfig` (2.748 byte), `Dump` (2.124 byte), `handle_exception` (2.088 byte), `TimingCreateTimeScript` (1.720 byte), `GsiuGenericReadWrite` (1.716 byte), `OsDumpThreadTable` (1.516 byte), `_tx_isr_handle_interrupt` (1.512 byte), `_number` (1.440 byte), `_tx_queue_front_send` (1.404 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Funzioni sparse | dedotto | 7 | `8000026c`–`bfc089ec` | [funzioni-01](funzioni-01.md) |
| Inizializzazione periferiche | dedotto | 8 | `800069b0`–`80007778` | [funzioni-01](funzioni-01.md) |
| Os/Adc/Adc.c | file certo | 5 | `800078cc`–`80007cc0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Adc/Adc.c e Os/Allocator/Virtual/Virtual.c | dedotto | 1 | `80007d20`–`80007d20` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Virtual/Virtual.c | file certo | 8 | `80007e90`–`800080bc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Allocator/Virtual/Virtual.c e Os/Allocator/Page/Page.c | dedotto | 10 | `80008100`–`800087c4` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Page/Page.c | file certo | 2 | `80008828`–`80008924` | [funzioni-01](funzioni-01.md) |
| Tra Os/Allocator/Page/Page.c e Os/Allocator/Statistics.c | dedotto | 13 | `80008960`–`800097a4` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Statistics.c | file certo | 4 | `80009840`–`80009b3c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Allocator/Statistics.c e Os/Allocator/Allocator.c | dedotto | 10 | `80009ba8`–`8000a260` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Allocator.c | file certo | 9 | `8000a340`–`8000b1f0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Allocator/Allocator.c e Os/Allocator/Byte/Byte.c | dedotto | 28 | `8000b300`–`8000c3ac` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Byte/Byte.c | file certo | 6 | `8000c40c`–`8000cc0c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Allocator/Byte/Byte.c e Os/Allocator/Fix/Fix.c | dedotto | 11 | `8000cc48`–`8000dbf4` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Fix/Fix.c | file certo | 1 | `8000dccc`–`8000dccc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Allocator/Fix/Fix.c e Os/Cgu/Cgu.c | dedotto | 4 | `8000dd08`–`8000de70` | [funzioni-01](funzioni-01.md) |
| Os/Cgu/Cgu.c | file certo | 9 | `8000debc`–`8000f8b4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Cgu/Cgu.c e Os/Dcu/Set.c | dedotto | 6 | `8000fa60`–`8000fc7c` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Set.c | file certo | 3 | `8000fd6c`–`8000ff78` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Set.c e Os/Dcu/Start.c | dedotto | 2 | `8001000c`–`80010078` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Start.c | file certo | 1 | `8001010c`–`8001010c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Start.c e Os/Dcu/Slotmac.c | dedotto | 5 | `800101f0`–`80010290` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Slotmac.c | file certo | 11 | `800102f0`–`80010b3c` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Virtual.c | file certo | 5 | `80010c3c`–`8001103c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Virtual.c e Os/Dcu/Submit.c | dedotto | 8 | `8001116c`–`800116a4` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Submit.c | file certo | 2 | `800116b0`–`8001260c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Submit.c e Os/Dcu/Dram.c | dedotto | 6 | `800126f0`–`80012bcc` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Dram.c | file certo | 1 | `80012c1c`–`80012c1c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Dram.c e Os/Dcu/Init.c | dedotto | 9 | `80012c80`–`80012f74` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Init.c | file certo | 1 | `80013040`–`80013040` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Init.c e Os/Dcu/MemoryProtection.c | dedotto | 3 | `800134e8`–`80013774` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/MemoryProtection.c | file certo | 1 | `80013784`–`80013784` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/MemoryProtection.c e Os/Dcu/Clients.c | dedotto | 1 | `800138d8`–`800138d8` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Clients.c | file certo | 1 | `800139d8`–`800139d8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcu/Clients.c e Os/SMDB/SMDB.c | dedotto | 2 | `80013ae4`–`80013f1c` | [funzioni-01](funzioni-01.md) |
| Os/SMDB/SMDB.c | file certo | 11 | `80013fac`–`80014c9c` | [funzioni-01](funzioni-01.md) |
| Os/Dma/FastCopy.c | file certo | 21 | `80015aa4`–`80016808` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dma/FastCopy.c e Os/Fs/Fcu/FcuMediaInfo.c | dedotto | 41 | `80016920`–`8001a03c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fcu/Nand\_/Fcu\_nand.c e Os/Misc/Debug.c | dedotto | 27 | `8001e7d0`–`80028fbc` | [funzioni-01](funzioni-01.md) |
| Os/Misc/Debug.c | file certo | 5 | `80029480`–`80029a14` | [funzioni-01](funzioni-01.md) |
| Tra Os/Misc/Debug.c e Os/Misc/Timing.c | dedotto | 7 | `80029bfc`–`80029c48` | [funzioni-01](funzioni-01.md) |
| Os/Misc/Timing.c | file certo | 25 | `80029c58`–`8002bc58` | [funzioni-01](funzioni-01.md) |
| Os/Misc/Cpu.c | file certo | 22 | `8002bcbc`–`8002d4e8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Misc/Cpu.c e Os/Misc/List.c | dedotto | 35 | `8002d794`–`8002e48c` | [funzioni-01](funzioni-01.md) |
| Os/Misc/List.c | file certo | 1 | `8002e5b8`–`8002e5b8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Misc/List.c e Os/Misc/PowerState.c | dedotto | 5 | `8002e6ac`–`8002e80c` | [funzioni-02](funzioni-02.md) |
| Os/Misc/PowerState.c | file certo | 7 | `8002e83c`–`8002f950` | [funzioni-02](funzioni-02.md) |
| Os/Misc/Math.c | file certo | 1 | `8002fb78`–`8002fb78` | [funzioni-02](funzioni-02.md) |
| Tra Os/Misc/Math.c e Os/Motor/MotorC10.c | dedotto | 30 | `8002fc34`–`800303f0` | [funzioni-02](funzioni-02.md) |
| Os/Motor/MotorC10.c | file certo | 9 | `8003041c`–`80031040` | [funzioni-02](funzioni-02.md) |
| Os/Pwm/PwmTimer.c | file certo | 22 | `800310b8`–`80031af0` | [funzioni-02](funzioni-02.md) |
| Tra Os/Pwm/PwmTimer.c e Os/Rtos/OsTimer.c | dedotto | 53 | `80031bb8`–`800343b0` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/OsTimer.c | file certo | 1 | `800344c4`–`800344c4` | [funzioni-02](funzioni-02.md) |
| Tra Os/Rtos/OsTimer.c e Os/Rtos/OsThread.c | dedotto | 42 | `80034658`–`80037ee4` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/OsThread.c | file certo | 15 | `80037ef8`–`80039600` | [funzioni-02](funzioni-02.md) |
| Tra Os/Rtos/OsThread.c e Os/Rtos/OsSysCheck.c | dedotto | 11 | `800396e4`–`80039b8c` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/OsSysCheck.c | file certo | 16 | `80039e38`–`8003ba88` | [funzioni-02](funzioni-02.md) |
| Tra Os/Rtos/OsSysCheck.c e Os/Rtos/Tx/tx\_isrhi.c | dedotto | 13 | `8003bb8c`–`8003ce18` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/Tx/tx\_isrhi.c | file certo | 4 | `8003d064`–`8003d964` | [funzioni-02](funzioni-02.md) |
| Tra Os/Rtos/Tx/tx\_isrhi.c e Os/Rtos/Tx/gdb-stub.c | dedotto | 22 | `8003da38`–`8003ee3c` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/Tx/gdb-stub.c | file certo | 1 | `8003ee74`–`8003ee74` | [funzioni-02](funzioni-02.md) |
| Tra Os/Rtos/Tx/gdb-stub.c e Os/Sp/Sp.c | dedotto | 50 | `8003f69c`–`80045948` | [funzioni-02](funzioni-02.md) |
| Os/Sp/Sp.c | file certo | 2 | `800459a4`–`80045b28` | [funzioni-02](funzioni-02.md) |
| Tra Os/Sp/Sp.c e Os/Uart/UartFifo.c | dedotto | 14 | `80045f88`–`80046838` | [funzioni-02](funzioni-02.md) |
| Os/Uart/UartFifo.c | file certo | 2 | `800468ac`–`80046bcc` | [funzioni-02](funzioni-02.md) |
| Tra Os/Uart/UartFifo.c e Zcam/Zboot/Boot.c | dedotto | 12 | `80046cb0`–`800476c4` | [funzioni-02](funzioni-02.md) |
| Os/Z2c/Z2cHW.c | file certo | 2 | `80053704`–`800537b0` | [funzioni-02](funzioni-02.md) |
| Bus seriale Z2C | dedotto | 22 | `800537f8`–`80054dc4` | [funzioni-02](funzioni-02.md) |
| Coprocessore | dedotto | 1 | `80083e68`–`80083e68` | [funzioni-02](funzioni-02.md) |
| Os/Cop/Init.c | file certo | 1 | `80093be0`–`80093be0` | [funzioni-02](funzioni-02.md) |
| Tra Os/Cop/Init.c e Os/Cop/Cop.c | dedotto | 4 | `8009414c`–`80094310` | [funzioni-02](funzioni-02.md) |
| Os/Cop/Cop.c | file certo | 19 | `80094364`–`80095688` | [funzioni-02](funzioni-02.md) |
| Tra Os/Cop/Cop.c e Os/Cop/Go.c | dedotto | 5 | `80095ba0`–`80095e44` | [funzioni-02](funzioni-02.md) |
| Os/Cop/Go.c | file certo | 11 | `80095e60`–`80096354` | [funzioni-02](funzioni-02.md) |
| Tra Os/Cop/Go.c e Os/Display/VopuDisplay.c | dedotto | 17 | `80096498`–`80096acc` | [funzioni-03](funzioni-03.md) |
| FPilot: adattamento ThreadX | dedotto | 32 | `808a9714`–`808ad998` | [funzioni-03](funzioni-03.md) |
| /cygdrive/d/project/c10\_mot\_core\_team/FPilot/Framework/src/lib/platform/fw\_platform\_zoran.c | file certo | 21 | `808a9ac0`–`808aaca8` | [funzioni-03](funzioni-03.md) |
| /cygdrive/d/project/c10\_mot\_core\_team/FPilot/Framework/src/lib/fw\_memory.c | file certo | 7 | `808ac010`–`808ac878` | [funzioni-03](funzioni-03.md) |
| Porta seriale GSIU | dedotto | 39 | `808afe38`–`808b34d4` | [funzioni-03](funzioni-03.md) |
| Os/Gsiu/Generic/GsiuGeneric.c | file certo | 4 | `808b2400`–`808b2f24` | [funzioni-03](funzioni-03.md) |
