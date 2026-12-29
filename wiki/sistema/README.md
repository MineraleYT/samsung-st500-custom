# Operating system and hardware

[Home](../README.md)

ThreadX, memory, clocks, DMA, interrupts, coprocessor, serial ports, motors and timers. This is Zoran's `Os/` layer, plus Samsung's FPilot adapter.

**916 functions**, 217 KB of code.

## Most called functions

`PoolFreeEx` (783), `PoolAllocEx` (693), `OsSysHaltEx` (607), `OsThreadSleepMS` (482), `_tx_event_flags_set` (260), `_tx_thread_interrupt_control` (249), `_tx_mutex_get` (181), `_tx_mutex_put` (180), `PoolCallocEx` (172), `_tx_event_flags_get` (142), `READ_HW_VER_C10` (135), `OsThreadCreateEx` (121)

## Largest functions

`DcuClientSubmit` (3,932 bytes), `PowerStateParse` (3,688 bytes), `_fw_vsnprintf` (3,008 bytes), `CguClkConfig` (2,748 bytes), `Dump` (2,124 bytes), `handle_exception` (2,088 bytes), `TimingCreateTimeScript` (1,720 bytes), `GsiuGenericReadWrite` (1,716 bytes), `OsDumpThreadTable` (1,516 bytes), `_tx_isr_handle_interrupt` (1,512 bytes), `_number` (1,440 bytes), `_tx_queue_front_send` (1,404 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Scattered functions | deduced | 7 | `8000026c`–`bfc089ec` | [funzioni-01](funzioni-01.md) |
| Peripheral initialization | deduced | 8 | `800069b0`–`80007778` | [funzioni-01](funzioni-01.md) |
| Os/Adc/Adc.c | certain | 5 | `800078cc`–`80007cc0` | [funzioni-01](funzioni-01.md) |
| Between Os/Adc/Adc.c and Os/Allocator/Virtual/Virtual.c | deduced | 1 | `80007d20`–`80007d20` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Virtual/Virtual.c | certain | 8 | `80007e90`–`800080bc` | [funzioni-01](funzioni-01.md) |
| Between Os/Allocator/Virtual/Virtual.c and Os/Allocator/Page/Page.c | deduced | 10 | `80008100`–`800087c4` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Page/Page.c | certain | 2 | `80008828`–`80008924` | [funzioni-01](funzioni-01.md) |
| Between Os/Allocator/Page/Page.c and Os/Allocator/Statistics.c | deduced | 13 | `80008960`–`800097a4` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Statistics.c | certain | 4 | `80009840`–`80009b3c` | [funzioni-01](funzioni-01.md) |
| Between Os/Allocator/Statistics.c and Os/Allocator/Allocator.c | deduced | 10 | `80009ba8`–`8000a260` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Allocator.c | certain | 9 | `8000a340`–`8000b1f0` | [funzioni-01](funzioni-01.md) |
| Between Os/Allocator/Allocator.c and Os/Allocator/Byte/Byte.c | deduced | 28 | `8000b300`–`8000c3ac` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Byte/Byte.c | certain | 6 | `8000c40c`–`8000cc0c` | [funzioni-01](funzioni-01.md) |
| Between Os/Allocator/Byte/Byte.c and Os/Allocator/Fix/Fix.c | deduced | 11 | `8000cc48`–`8000dbf4` | [funzioni-01](funzioni-01.md) |
| Os/Allocator/Fix/Fix.c | certain | 1 | `8000dccc`–`8000dccc` | [funzioni-01](funzioni-01.md) |
| Between Os/Allocator/Fix/Fix.c and Os/Cgu/Cgu.c | deduced | 4 | `8000dd08`–`8000de70` | [funzioni-01](funzioni-01.md) |
| Os/Cgu/Cgu.c | certain | 9 | `8000debc`–`8000f8b4` | [funzioni-01](funzioni-01.md) |
| Between Os/Cgu/Cgu.c and Os/Dcu/Set.c | deduced | 6 | `8000fa60`–`8000fc7c` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Set.c | certain | 3 | `8000fd6c`–`8000ff78` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Set.c and Os/Dcu/Start.c | deduced | 2 | `8001000c`–`80010078` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Start.c | certain | 1 | `8001010c`–`8001010c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Start.c and Os/Dcu/Slotmac.c | deduced | 5 | `800101f0`–`80010290` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Slotmac.c | certain | 11 | `800102f0`–`80010b3c` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Virtual.c | certain | 5 | `80010c3c`–`8001103c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Virtual.c and Os/Dcu/Submit.c | deduced | 8 | `8001116c`–`800116a4` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Submit.c | certain | 2 | `800116b0`–`8001260c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Submit.c and Os/Dcu/Dram.c | deduced | 6 | `800126f0`–`80012bcc` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Dram.c | certain | 1 | `80012c1c`–`80012c1c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Dram.c and Os/Dcu/Init.c | deduced | 9 | `80012c80`–`80012f74` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Init.c | certain | 1 | `80013040`–`80013040` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Init.c and Os/Dcu/MemoryProtection.c | deduced | 3 | `800134e8`–`80013774` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/MemoryProtection.c | certain | 1 | `80013784`–`80013784` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/MemoryProtection.c and Os/Dcu/Clients.c | deduced | 1 | `800138d8`–`800138d8` | [funzioni-01](funzioni-01.md) |
| Os/Dcu/Clients.c | certain | 1 | `800139d8`–`800139d8` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcu/Clients.c and Os/SMDB/SMDB.c | deduced | 2 | `80013ae4`–`80013f1c` | [funzioni-01](funzioni-01.md) |
| Os/SMDB/SMDB.c | certain | 11 | `80013fac`–`80014c9c` | [funzioni-01](funzioni-01.md) |
| Os/Dma/FastCopy.c | certain | 21 | `80015aa4`–`80016808` | [funzioni-01](funzioni-01.md) |
| Between Os/Dma/FastCopy.c and Os/Fs/Fcu/FcuMediaInfo.c | deduced | 41 | `80016920`–`8001a03c` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fcu/Nand\_/Fcu\_nand.c and Os/Misc/Debug.c | deduced | 27 | `8001e7d0`–`80028fbc` | [funzioni-01](funzioni-01.md) |
| Os/Misc/Debug.c | certain | 5 | `80029480`–`80029a14` | [funzioni-01](funzioni-01.md) |
| Between Os/Misc/Debug.c and Os/Misc/Timing.c | deduced | 7 | `80029bfc`–`80029c48` | [funzioni-01](funzioni-01.md) |
| Os/Misc/Timing.c | certain | 25 | `80029c58`–`8002bc58` | [funzioni-01](funzioni-01.md) |
| Os/Misc/Cpu.c | certain | 22 | `8002bcbc`–`8002d4e8` | [funzioni-01](funzioni-01.md) |
| Between Os/Misc/Cpu.c and Os/Misc/List.c | deduced | 35 | `8002d794`–`8002e48c` | [funzioni-01](funzioni-01.md) |
| Os/Misc/List.c | certain | 1 | `8002e5b8`–`8002e5b8` | [funzioni-01](funzioni-01.md) |
| Between Os/Misc/List.c and Os/Misc/PowerState.c | deduced | 5 | `8002e6ac`–`8002e80c` | [funzioni-02](funzioni-02.md) |
| Os/Misc/PowerState.c | certain | 7 | `8002e83c`–`8002f950` | [funzioni-02](funzioni-02.md) |
| Os/Misc/Math.c | certain | 1 | `8002fb78`–`8002fb78` | [funzioni-02](funzioni-02.md) |
| Between Os/Misc/Math.c and Os/Motor/MotorC10.c | deduced | 30 | `8002fc34`–`800303f0` | [funzioni-02](funzioni-02.md) |
| Os/Motor/MotorC10.c | certain | 9 | `8003041c`–`80031040` | [funzioni-02](funzioni-02.md) |
| Os/Pwm/PwmTimer.c | certain | 22 | `800310b8`–`80031af0` | [funzioni-02](funzioni-02.md) |
| Between Os/Pwm/PwmTimer.c and Os/Rtos/OsTimer.c | deduced | 53 | `80031bb8`–`800343b0` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/OsTimer.c | certain | 1 | `800344c4`–`800344c4` | [funzioni-02](funzioni-02.md) |
| Between Os/Rtos/OsTimer.c and Os/Rtos/OsThread.c | deduced | 42 | `80034658`–`80037ee4` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/OsThread.c | certain | 15 | `80037ef8`–`80039600` | [funzioni-02](funzioni-02.md) |
| Between Os/Rtos/OsThread.c and Os/Rtos/OsSysCheck.c | deduced | 11 | `800396e4`–`80039b8c` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/OsSysCheck.c | certain | 16 | `80039e38`–`8003ba88` | [funzioni-02](funzioni-02.md) |
| Between Os/Rtos/OsSysCheck.c and Os/Rtos/Tx/tx\_isrhi.c | deduced | 13 | `8003bb8c`–`8003ce18` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/Tx/tx\_isrhi.c | certain | 4 | `8003d064`–`8003d964` | [funzioni-02](funzioni-02.md) |
| Between Os/Rtos/Tx/tx\_isrhi.c and Os/Rtos/Tx/gdb-stub.c | deduced | 22 | `8003da38`–`8003ee3c` | [funzioni-02](funzioni-02.md) |
| Os/Rtos/Tx/gdb-stub.c | certain | 1 | `8003ee74`–`8003ee74` | [funzioni-02](funzioni-02.md) |
| Between Os/Rtos/Tx/gdb-stub.c and Os/Sp/Sp.c | deduced | 50 | `8003f69c`–`80045948` | [funzioni-02](funzioni-02.md) |
| Os/Sp/Sp.c | certain | 2 | `800459a4`–`80045b28` | [funzioni-02](funzioni-02.md) |
| Between Os/Sp/Sp.c and Os/Uart/UartFifo.c | deduced | 14 | `80045f88`–`80046838` | [funzioni-02](funzioni-02.md) |
| Os/Uart/UartFifo.c | certain | 2 | `800468ac`–`80046bcc` | [funzioni-02](funzioni-02.md) |
| Between Os/Uart/UartFifo.c and Zcam/Zboot/Boot.c | deduced | 12 | `80046cb0`–`800476c4` | [funzioni-02](funzioni-02.md) |
| Os/Z2c/Z2cHW.c | certain | 2 | `80053704`–`800537b0` | [funzioni-02](funzioni-02.md) |
| Z2C serial bus | deduced | 22 | `800537f8`–`80054dc4` | [funzioni-02](funzioni-02.md) |
| Coprocessor | deduced | 1 | `80083e68`–`80083e68` | [funzioni-02](funzioni-02.md) |
| Os/Cop/Init.c | certain | 1 | `80093be0`–`80093be0` | [funzioni-02](funzioni-02.md) |
| Between Os/Cop/Init.c and Os/Cop/Cop.c | deduced | 4 | `8009414c`–`80094310` | [funzioni-02](funzioni-02.md) |
| Os/Cop/Cop.c | certain | 19 | `80094364`–`80095688` | [funzioni-02](funzioni-02.md) |
| Between Os/Cop/Cop.c and Os/Cop/Go.c | deduced | 5 | `80095ba0`–`80095e44` | [funzioni-02](funzioni-02.md) |
| Os/Cop/Go.c | certain | 11 | `80095e60`–`80096354` | [funzioni-02](funzioni-02.md) |
| Between Os/Cop/Go.c and Os/Display/VopuDisplay.c | deduced | 17 | `80096498`–`80096acc` | [funzioni-03](funzioni-03.md) |
| FPilot: ThreadX adapter | deduced | 32 | `808a9714`–`808ad998` | [funzioni-03](funzioni-03.md) |
| /cygdrive/d/project/c10\_mot\_core\_team/FPilot/Framework/src/lib/platform/fw\_platform\_zoran.c | certain | 21 | `808a9ac0`–`808aaca8` | [funzioni-03](funzioni-03.md) |
| /cygdrive/d/project/c10\_mot\_core\_team/FPilot/Framework/src/lib/fw\_memory.c | certain | 7 | `808ac010`–`808ac878` | [funzioni-03](funzioni-03.md) |
| GSIU serial port | deduced | 39 | `808afe38`–`808b34d4` | [funzioni-03](funzioni-03.md) |
| Os/Gsiu/Generic/GsiuGeneric.c | certain | 4 | `808b2400`–`808b2f24` | [funzioni-03](funzioni-03.md) |
