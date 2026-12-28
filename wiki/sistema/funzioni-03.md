# Sistema operativo e hardware: funzioni, parte 3 di 3

[Inizio](../README.md) · [Sistema operativo e hardware](README.md) · [precedente](funzioni-02.md)

## Tra Os/Cop/Go.c e Os/Display/VopuDisplay.c

17 funzioni, da `80096498` a `80096acc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80096498` | `CopSetDramPriority` | 28 |  | — | — |
| `800964b4` | `CopGetClockState` | 48 | Testi: `Off`. Dati: `bCopClockState` | `PowerSendData` | `PowerStateStart` |
| `800964e4` | `CopSaveRegisters` | 52 | Dati: `psCpuRequest`, `puiCopFreeThread` | — | `CopGoAndWait` |
| `80096518` | `CopRestoreRegisters` | 40 | Dati: `psCpuRequest` | — | `CopUtilityThreadEntry`, `CopThreadEntry` |
| `80096540` | `CopSaveCpuRegisters` | 56 | Dati: `psCopRequest`, `puiCopUseCpuThread` | `CopEnd` | — |
| `80096578` | `CopRestoreAllCpuRegisters` | 64 |  | — | — |
| `800965b8` | `CopRestoreCpuRegisters` | 52 | Dati: `psCopRequest`, `puiCopUseCpuThread` | — | `CpuThreadEntry` |
| `800965ec` | `CopRtosRestoreSp` | 32 | Dati: `psCopRequest` | — | — |
| `8009660c` | `CopCallerContinue` | 76 | Dati: `psCopRequest`, `CopContinueInternalCaller` | — | via puntatore: `CpuThreadEntry` |
| `80096694` | `CopCaller` | 72 | Dati: `pbyCopSp`, `CopInternalCaller` | — | via puntatore: `PrepareCopStackPointer` |
| `800968d4` | `CecSfwChangeState` | 192 | Chiama tramite puntatore | — | `CecHandleFrameReceived`, `CecHandleFrameSent`, `CecHandleFrameRejected`, `CecCommonHandleHdmiOff`, `CecInitHandleHdmiOn` +4 |
| `80096994` | `CecSfwGetEvHandler` | 52 |  | — | `CecSfwPostEvent` |
| `800969c8` | `CecSfwPostEvent` | 148 | Chiama tramite puntatore | `CecSfwGetEvHandler` | `CecSrvThread` |
| `80096a5c` | `CecSfwCheckState` | 16 |  | — | `CecSrvThread` |
| `80096a6c` | `CecSfwCheckNextState` | 16 |  | — | `CecIdleExit` |
| `80096a7c` | `CecSfwPostEventAtPos` | 80 | Chiama tramite puntatore | — | `CecGenericPwmTimerIsr`, `CecGenericGpioIsr` |
| `80096acc` | `VOPU_RegisterIsr` | 236 | Testi: `ThrVopuServer`. Dati: `txVopuIsr`, `ptxVopuServerThread` | `_tx_isr_register`, `OsThreadCreateEx` | `VOPU_InitDisplay` |

## FPilot: adattamento ThreadX

32 funzioni, da `808a9714` a `808ad998`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808a9714` | `fs_check_disk_type` | 44 | Dati: `extern_disk` | — | `_fs_open`, `_fs_create`, `_fs_lstat`, `_fs_opendir`, `_fs_mkdir` +6 |
| `808a9740` | `_os_zoran_mutex_create` | 100 |  | `_tx_mutex_create` | — |
| `808a97a4` | `_os_zoran_semaphore_create` | 100 |  | `_tx_semaphore_create` | — |
| `808a9808` | `_os_zoran_queue_create` | 132 |  | `_tx_queue_create` | — |
| `808a988c` | `_os_zoran_queue_front_send` | 108 |  | `_tx_queue_front_send` | `_os_zoran_queue_peek` |
| `808a98f8` | `_os_zoran_queue_view_all` | 252 | Testi: `THE QUEUE IS EMPTY`, `*********** MESSAGE HEADER ***********`, `MESSAGE DATA: 0x%x` +1 | `_tx_queue_receive`, `_fw_printf`, `_tx_queue_send` | — |
| `808a99f4` | `_os_zoran_queue_peek` | 116 |  | `_tx_queue_receive`, `_os_zoran_queue_front_send` | — |
| `808a9a68` | `_fw_get_elapsed_ticks` | 88 | Dati: `ticks_per_milisec.0` | `_tx_counter_get`, `__udivdi3` | `_fw_debug`, `_fw_trace_mark`, `_fw_trace_reset` |
| `808aaf08` | `_fs_sync` | 180 | Testi: `_fs_sync`, `FS SYNC FAILED : %s, %s, %d` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_media_flush`, `_fw_printf` | `_fs_create`, `_fs_write` |
| `808aafbc` | `_fs_remove` | 188 | Testi: `_fs_remove`, `FS REMOVE FAILED : %s, %s, %d` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_file_delete`, `_fw_printf` | — |
| `808ab078` | `_fs_get_rwspeed` | 52 |  | — | — |
| `808ab0ac` | `_fs_chmod` | 200 | Testi: `_fs_chmod`, `FS CHMOD FAILED : %s, %s, %d ( err %d )` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_file_attributes_set`, `_fw_printf` | — |
| `808ab174` | `_fs_getmod` | 216 | Testi: `_fs_getmod`, `FS GETMOD FAILED : %s, %s, %d ( err %d )` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_file_attributes_read`, `_fw_printf` | — |
| `808ab24c` | `_fw_debug_init` | 424 | Testi: `====================================`, `=       Current Debug Style        =`, `=        Debug Component Set       =`. Dati: `_fw_debug_style`, `_fw_debug_mask`, `debug_style_names` +1 | `_fw_printf` | — |
| `808ab3f4` | `_fw_debug` | 984 | Testi: `[%s %s %s %u %6llu] %s`, `%6llu`. Dati: `_fw_debug_mask`, `_fw_framework_mask`, `_fw_debug_style` | `_fw_vsnprintf`, `_fw_basename`, `_fw_get_elapsed_ticks`, `__udivdi3`, `_fw_snprintf` +1 | `_os_thread_delete`, `_os_thread_terminate`, `_os_thread_sleep`, `_os_thread_activate`, `_fs_readdir` +6 |
| `808ab7cc` | `fw_log` | 152 | Dati: `_fw_debug_mask`, `_fw_framework_mask` | `_fw_vsnprintf`, `_fw_printf` | — |
| `808ab864` | `_fw_debug_library_real` | 172 | Testi: `[ %s ] is called from %s %s %u`. Dati: `_fw_debug_mask`, `_fw_framework_mask` | `_fw_basename`, `_fw_snprintf`, `_fw_printf` | `_os_thread_create`, `_os_thread_delete`, `_os_thread_terminate`, `_os_thread_sleep`, `_os_thread_activate` +18 |
| `808ab910` | `_fw_trace_init` | 424 | Testi: `====================================`, `=       Current Trace Style        =`, `=        Trace Component Set       =`. Dati: `_fw_trace_style`, `_fw_trace_mask`, `trace_style_names` +1 | `_fw_printf` | — |
| `808abab8` | `_fw_trace_out` | 592 | Testi: `TIME RECORD: %s`, `================================================…`, `IDX :   TIME :                    PATH/FILENAME …` +1. Dati: `trace_title`, `trace_record_overlapped`, `trace_index` +4 | `_fw_printf` | `_fw_trace_mark` |
| `808abd08` | `_fw_trace_mark` | 436 | Dati: `_fw_trace_mask`, `trace_index`, `_fw_trace_style` +7 | `_fw_trace_out`, `_fw_get_elapsed_ticks`, `_fw_basename`, `_fw_snprintf` | `_fw_trace_mark_star` |
| `808abebc` | `_fw_trace_mark_star` | 88 | Testi: `*************` | `_fw_trace_mark` | — |
| `808abf14` | `_fw_trace_reset` | 252 | Testi: `*** %s`. Dati: `trace_record_offset`, `trace_record`, `trace_record_line` +5 | `_fw_get_elapsed_ticks`, `_fw_snprintf`, `_fw_basename` | — |
| `808ac978` | `_fw_strrchr` | 160 |  | `_strlen` | `_fw_basename` |
| `808aca18` | `_fw_basename` | 140 |  | `_fw_strrchr` | `_fw_debug`, `_fw_debug_library_real`, `_fw_trace_mark`, `_fw_trace_reset`, `create_blockinfo` |
| `808acaa4` | `_fw_printf` | 244 | Dati: `printf_buf.0`, `_libc_data` | `_fw_vsnprintf`, `fputc` | `_os_zoran_queue_view_all`, `_fs_mount`, `_fs_umount`, `_fs_open`, `_fs_create` +20 |
| `808acb98` | `_fw_vsnprintf` | 3008 | Testi: `<NULL>`. Dati: `_ctype` | `_skip_atoi`, `_strnlen`, `_number` | `_fw_debug`, `fw_log`, `_fw_printf`, `_fw_snprintf` |
| `808ad758` | `_fw_snprintf` | 96 |  | `_fw_vsnprintf` | `_fw_debug`, `_fw_debug_library_real`, `_fw_trace_mark`, `_fw_trace_reset` |
| `808ad7b8` | `_skip_atoi` | 148 | Dati: `_ctype` | — | `_fw_vsnprintf` |
| `808ad84c` | `__fw_do_div` | 116 |  | — | `_number` |
| `808ad8c0` | `_strnlen` | 124 |  | — | `_fw_vsnprintf` |
| `808ad93c` | `_strlen` | 92 |  | — | `_fw_strrchr` |
| `808ad998` | `_number` | 1440 | Dati: `large_digits.2`, `small_digits.1` | `__fw_do_div` | `_fw_vsnprintf` |

## /cygdrive/d/project/c10\_mot\_core\_team/FPilot/Framework/src/lib/platform/fw\_platform\_zoran.c

21 funzioni, da `808a9ac0` a `808aaca8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808a9ac0` | `_os_thread_create` | 188 | Testi: `_os_thread_create` | `_fw_debug_library_real`, `_fw_malloc`, `OsThreadCreateEx` | — |
| `808a9b7c` | `_os_thread_delete` | 220 | Testi: `_os_thread_delete`, `FW_DEBUG_ERROR`, `- %s` +1 | `_fw_debug_library_real`, `_tx_thread_delete`, `_fw_debug`, `_fw_free` | — |
| `808a9c58` | `_os_thread_terminate` | 188 | Testi: `_os_thread_terminate`, `FW_DEBUG_ERROR`, `- %s` +1 | `_fw_debug_library_real`, `_tx_thread_terminate`, `_fw_debug` | — |
| `808a9d14` | `_os_thread_sleep` | 188 | Testi: `_os_thread_sleep`, `FW_DEBUG_ERROR`, `- %s` +1 | `_fw_debug_library_real`, `_tx_thread_sleep`, `_fw_debug` | `Category_Process`, `ViewImage_ShiftImage`, `ViewImage_NextGroup`, `ViewImage_PrevGroup`, `HCE_OnViewImageProcessKeys` +6 |
| `808a9dd0` | `_os_thread_activate` | 188 | Testi: `_os_thread_activate`, `FW_DEBUG_ERROR`, `- %s` +1 | `_fw_debug_library_real`, `_tx_thread_resume_api`, `_fw_debug` | — |
| `808a9e8c` | `_fs_mount` | 464 | Testi: `_fs_mount`, `INTERN DISK`, `EXTERN DISK` +1. Dati: `g_internal_mem`, `internal_disk`, `g_external_mem` +1 | `_fw_debug_library_real`, `_fw_malloc`, `_fx_media_open`, `_fw_free`, `_fw_printf` | — |
| `808aa05c` | `_fs_umount` | 252 | Testi: `_fs_umount`, `FS UMOUNT FAILED : %s, %s, %d`. Dati: `internal_disk`, `extern_disk` | `_fw_debug_library_real`, `_fx_media_close`, `_fw_printf` | — |
| `808aa158` | `_fs_format` | 52 |  | — | — |
| `808aa18c` | `_fs_get_freespace` | 52 |  | — | — |
| `808aa1c0` | `_fs_open` | 356 | Testi: `_fs_open`, `UNKNOWN OPEN FLAGS : %s, %s, %d`, `FS FILE OPEN FAILED : %s, %s, %d`. Dati: `my_file` | `_fw_debug_library_real`, `_fw_printf`, `fs_check_disk_type`, `_fx_file_open` | — |
| `808aa324` | `_fs_create` | 216 | Testi: `_fs_create`, `FS FILE CREATE FAILED : %s, %s, %d` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_file_create`, `_fw_printf`, `_fs_sync` | — |
| `808aa3fc` | `_fs_close` | 172 | Testi: `_fs_close`, `FS FILE CLOSE FAILED : %s, %s, %d` | `_fw_debug_library_real`, `_fx_file_close`, `_fw_printf` | — |
| `808aa4a8` | `_fs_write` | 200 | Testi: `_fs_write`, `FS FILE WRITE FAILED : %s, %s, %d` | `_fw_debug_library_real`, `_fx_file_write`, `_fw_printf`, `_fs_sync` | — |
| `808aa570` | `_fs_read` | 192 | Testi: `_fs_read`, `FS FILE READ FAILED : %s, %s, %d` | `_fw_debug_library_real`, `_fx_file_read`, `_fw_printf` | — |
| `808aa630` | `_fs_lseek` | 312 | Testi: `_fs_lseek`, `INVALID SEEK FORM : %s, %s, %d`, `FS FILE LSEEK FAILED : %s, %s, %d` | `_fw_debug_library_real`, `_fw_printf`, `_fx_file_relative_seek` | — |
| `808aa768` | `_fs_lstat` | 240 | Testi: `_fs_lstat`, `FS FILE LSTAT FAILED : %s, %s, %d`. Dati: `g_stat` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_directory_information_get`, `_fw_printf` | — |
| `808aa858` | `_fs_fstat` | 52 |  | — | — |
| `808aa88c` | `_fs_opendir` | 460 | Testi: `_fs_opendir`, `FS OPENDIR FAILED( fx_directory_default_get ) : …`, `[%s, %d] prev. dir is root` +4. Dati: `cur_dir`, `first_dir_read` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_directory_default_get`, `strlen`, `strncpy` +2 | — |
| `808aaa58` | `_fs_mkdir` | 196 | Testi: `_fs_mkdir`, `FS MKDIR FAILED : %s, %s, %d` | `_fw_debug_library_real`, `fs_check_disk_type`, `_fx_directory_create`, `_fw_printf` | — |
| `808aab1c` | `_fs_closedir` | 396 | Testi: `_fs_closedir`, `[%s, %d] dir is null pointer`, `_fs_closedir` +3 | `_fw_debug_library_real`, `_fw_printf`, `fs_check_disk_type`, `_fx_directory_default_set` | — |
| `808aaca8` | `_fs_readdir` | 608 | Testi: `FW_DEBUG_ERROR`, `- %s`, `_fs_readdiar #0` +4. Dati: `first_dir_read`, `g_dirname`, `g_dentry` | `_fw_debug`, `fs_check_disk_type`, `_fx_directory_first_full_entry_find`, `_fx_directory_next_full_entry_find`, `_fw_printf` | — |

## /cygdrive/d/project/c10\_mot\_core\_team/FPilot/Framework/src/lib/fw\_memory.c

7 funzioni, da `808ac010` a `808ac878`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808ac010` | `_fw_malloc` | 476 | Testi: `_fw_malloc`, `FW_DEBUG_ERROR`, `- %s` +3 | `_fw_debug_library_real`, `_fw_debug`, `DirectPoolAllocEx`, `create_blockinfo`, `DirectPoolFreeEx` | `_os_thread_create`, `_fs_mount` |
| `808ac1ec` | `_fw_free` | 316 | Testi: `_fw_free`, `FW_DEBUG_ERROR`, `- %s` +2 | `_fw_debug_library_real`, `_fw_debug`, `block_size`, `free_blockinfo`, `DirectPoolFreeEx` | `_os_thread_delete`, `_fs_mount` |
| `808ac328` | `_fw_memstat` | 280 | Testi: `MEMORY USAGE STATISTICS`, `================================================…`, `IDX      SIZE                    PATH/FILENAME …` +2. Dati: `block_head` | `_fw_printf` | — |
| `808ac440` | `create_blockinfo` | 436 | Testi: `FW_DEBUG_ERROR`, `- %s`, `BLOCKINFO CREATION` +2. Dati: `block_head` | `_fw_debug`, `DirectPoolAllocEx`, `_fw_basename`, `strncpy` | `_fw_malloc` |
| `808ac5f4` | `free_blockinfo` | 284 | Testi: `FW_DEBUG_ERROR`, `- %s`, `BLOCKINFO NOT FOUND` +1. Dati: `block_head` | `_fw_debug`, `DirectPoolFreeEx` | `_fw_free` |
| `808ac710` | `block_size` | 360 | Testi: `FW_DEBUG_ERROR`, `- %s`, `INPUT NOT VALID` +3 | `_fw_debug`, `get_blockinfo` | `_fw_free` |
| `808ac878` | `get_blockinfo` | 256 | Testi: `FW_DEBUG_ERROR`, `- %s`, `BLOCKINFO NOT FOUND` +1. Dati: `block_head` | `_fw_debug` | `block_size` |

## Porta seriale GSIU

39 funzioni, da `808afe38` a `808b34d4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808afe38` | `GsiuDirectSrWrite` | 264 |  | `GsiuGenericGetPort` | `DirectGsiuSrWrite` |
| `808aff40` | `GsiuDirectSrRead` | 284 |  | `GsiuGenericGetPort` | `DirectGsiuSrRead` |
| `808b005c` | `GsiuDirectClkWrite` | 124 |  | `GsiuGenericGetPort` | `DirectGsiuClkWrite` |
| `808b00d8` | `GsiuDirectSrStatusGet` | 96 |  | `GsiuGenericGetPort` | `DirectGsiuSrStatusGet` |
| `808b0138` | `GsiuDirectClkStatusGet` | 104 |  | `GsiuGenericGetPort` | `DirectGsiuClkStatusGet` |
| `808b01a0` | `GsiuGenericCpuRespond` | 140 | Dati: `uiPolarity` | `_tx_thread_interrupt_control` | `GsiuGenericRead`, `GsiuGenericReadBurst`, `GsiuGenericPollingWrite`, `GsiuGenericWrite`, `GsiuGenericReadWrite` +1 |
| `808b022c` | `GsiuGenericWaitForV8` | 88 | Dati: `gtxGsiuEvent` | `_tx_event_flags_get`, `GsiuIsrReset` | `GsiuGenericRead`, `GsiuGenericWrite`, `GsiuSpecial2WD`, `GsiuSpecialSPI`, `GsiuSpecialReadWrite` |
| `808b0284` | `GsiuGenericWaitForV8WithTimeout` | 156 | Dati: `gtxGsiuEvent` | `_tx_event_flags_get`, `GsiuIsrReset` | `GsiuSpecial2WD` |
| `808b0320` | `GsiuGenericPinEnabled` | 72 |  | — | `GsiuGenericPinIsInput`, `GsiuGenericSetPortEx`, `GsiuGenericUpdateClockFreq`, `GsiuGenericPortGetPinRegisters` |
| `808b0368` | `GsiuGenericPinEnabledSr` | 76 |  | — | `GsiuGenericSetPortEx`, `GsiuGenericUpdateDataPolarity`, `GsiuGenericPortGetPinRegisters` |
| `808b03b4` | `GsiuGenericPinIsInput` | 140 |  | `GsiuGenericPinEnabled` | `GsiuGenericSetPortEx`, `GsiuGenericUpdateDataPolarity`, `GsiuGenericPortGetPinRegisters` |
| `808b0440` | `GsiuGenericPollingRead` | 8 | Restituisce sempre 1 | — | — |
| `808b0448` | `GsiuGenericRead` | 732 | Dati: `byGsiValState`, `txGsiuGenericMutex`, `gsIsrGsiuEnd` | `_tx_mutex_get`, `GsiuGo`, `GsiuGenericWaitForV8`, `GsiuGenericCpuRespond`, `memset` +1 | — |
| `808b0724` | `GsiuGenericReadBurst` | 404 | Dati: `txGsiuGenericMutex`, `byGsiValState` | `_tx_mutex_get`, `GsiuGo`, `GsiuGenericCpuRespond`, `_tx_counter_get`, `OsThreadSleepMS` +1 | — |
| `808b08b8` | `GsiuGenericPollingWrite` | 556 |  | `_tx_mutex_get`, `GsiuGo`, `_tx_thread_interrupt_control`, `GsiuGenericCpuRespond`, `_tx_counter_get` +1 | — |
| `808b0ae4` | `GsiuGenericPrepare` | 200 | Dati: `txGsiuGenericMutex`, `byByteInvert` | `_tx_mutex_get`, `_tx_mutex_put`, `GsiuLoadProgram` | — |
| `808b0bac` | `GsiuGenericWrite` | 788 | Testi: `%02x`. Dati: `byGsiValState`, `txGsiuGenericMutex`, `gsIsrGsiuEnd` | `_tx_mutex_get`, `Printf_B`, `GsiuGo`, `GsiuGenericWaitForV8`, `GsiuGenericCpuRespond` +2 | — |
| `808b0ec0` | `GsiuGenericReadWrite` | 1716 |  | `_tx_mutex_get`, `_tx_thread_interrupt_control`, `GsiuGo`, `HceGsiuGenericTransmissionCB`, `GsiuGenericCpuRespond` +1 | `GsiuGenericRun` |
| `808b1574` | `GsiuGenericSetPortEx` | 1340 | Dati: `bFirstTime.0`, `psCurrentPort`, `byGsiValState` | `GsiuGenericPinEnabled`, `GsiuGenericPinEnabledSr`, `GsiuGenericPinIsInput`, `_tx_isr_mask`, `GpioGroupSelect` +1 | `GsiuGenericSetPort` |
| `808b1ab0` | `GsiuGenericUpdateClockFreq` | 192 |  | `_tx_thread_interrupt_control`, `GsiuGenericPinEnabled` | — |
| `808b1b70` | `GsiuGenericUpdateDataPolarity` | 184 |  | `_tx_thread_interrupt_control`, `GsiuGenericPinEnabledSr`, `GsiuGenericPinIsInput` | — |
| `808b1c28` | `GsiuGenericUpdateBitOrder` | 88 |  | `_tx_thread_interrupt_control` | — |
| `808b1c80` | `GsiuGenericIsrMaskUpdate` | 172 |  | `READ_HW_VER_C10` | — |
| `808b1d2c` | `GsiuGenericIsrCbEnable` | 136 |  | `GsiuIsrReset`, `READ_HW_VER_C10`, `GsiuGo`, `_tx_isr_mask` | — |
| `808b1db4` | `GsiuGenericSetPort` | 184 | Testi: `GsiuGenericMutex`. Dati: `psCurrentPort`, `txGsiuGenericMutex` | `GsiuGenericSetPortEx`, `_tx_mutex_put`, `_tx_mutex_get`, `_tx_mutex_create`, `_tx_mutex_delete` | `GsiuGenericRun` |
| `808b1e6c` | `GsiuGenericGetPort` | 12 | Restituisce `psCurrentPort` | — | `GsiuDirectSrWrite`, `GsiuDirectSrRead`, `GsiuDirectClkWrite`, `GsiuDirectSrStatusGet`, `GsiuDirectClkStatusGet` +1 |
| `808b1e78` | `GsiuGenericWriteBurst` | 296 | Dati: `txGsiuGenericMutex` | `_tx_mutex_get`, `GsiuGo`, `GsiuGenericCpuRespond`, `_tx_mutex_put` | — |
| `808b1fa0` | `GsiuGenericRun` | 708 | Testi: `GSIU Generic Driver: Trying simple port`, `GSIU Generic Driver: SetPort Successful`, `GSIU Generic Driver: SetPort Unsuccessful` +4. Dati: `byByteInvert` | `memset`, `Printf_B`, `GsiuGenericSetPort`, `GsiuGenericReadWrite` | — |
| `808b2264` | `GsiuTimerExpire` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `gtxGsiuEvent` | `_tx_event_flags_set` | via puntatore: `GsiuSpecial2WD` |
| `808b2278` | `GsiuGenericPortGetPinRegisters` | 392 |  | `GsiuGenericPinEnabledSr`, `GsiuGenericPinEnabled`, `GsiuGenericPinIsInput` | `GsiuSpecial2WD`, `GsiuSpecialSPI` |
| `808b3118` | `GsiuLoadProgram` | 164 | Dati: `uwCurrentProgramId`, `guiGsiuProgramStart`, `guiGsiuProgramSize` +1 | — | `GsiuGenericPrepare`, `GsiuInit`, `GsiuGo` |
| `808b31bc` | `IsrGsiuHwInt` | 112 | Dati: `gtxGsiuEvent` | `HceGsiuDirectIsr`, `_tx_event_flags_set`, `_tx_isr_clear`, `_tx_isr_mask` | via puntatore: `GsiuInit` |
| `808b322c` | `GsiuHwIsrReset` | 32 |  | `_tx_isr_clear`, `_tx_isr_unmask` | — |
| `808b324c` | `GsiuIsrReset` | 32 |  | `_tx_isr_clear`, `_tx_isr_unmask` | `GsiuGenericWaitForV8`, `GsiuGenericWaitForV8WithTimeout`, `GsiuGenericIsrCbEnable`, `GsiuSpecial2WD`, `GsiuSpecialSPI` +1 |
| `808b326c` | `GsiuInit` | 240 | Testi: `GsiuEvents`. Dati: `gtxGsiuEvent`, `gsIsrGsiuEnd`, `gsIsrGsiuHwInt` | `CguUnitSetEnabled`, `READ_HW_VER_C10`, `GsiuLoadProgram`, `_tx_event_flags_create`, `_tx_isr_register` +1 | `GsiuGenericSetPortEx` |
| `808b335c` | `GsiuGo` | 96 |  | `GsiuLoadProgram`, `_tx_thread_interrupt_control` | `GsiuGenericRead`, `GsiuGenericReadBurst`, `GsiuGenericPollingWrite`, `GsiuGenericWrite`, `GsiuGenericReadWrite` +6 |
| `808b33bc` | `IsrGsiuEnd` | 196 | Dati: `gtxGsiuEvent`, `uwCurrentProgramId` | `HceGsiuDirectIsr`, `_tx_event_flags_set`, `READ_HW_VER_C10`, `_tx_isr_mask`, `GsiuGo` | via puntatore: `GsiuInit` |
| `808b3480` | `GsiuCheckStatus` | 84 | Testi: `V8 has requested data.`, `V8 run has timed out.`, `Unknown V8 status.` +1 | `Printf_B` | — |
| `808b34d4` | `GsiuStop` | 104 |  | `READ_HW_VER_C10`, `CguUnitSetEnabled` | — |

## Os/Gsiu/Generic/GsiuGeneric.c

4 funzioni, da `808b2400` a `808b2f24`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808b2400` | `GsiuSpecial2WD` | 960 | Testi: `Gsiu2WDTimer`, `Wrong GSIU status`, `gsiu timeout!`. Dati: `byGsiValState` | `_tx_mutex_get`, `GsiuGenericPortGetPinRegisters`, `_tx_timer_create`, `GsiuIsrReset`, `GsiuGo` +9 | `GsiuGenericSpecialSpOperation` |
| `808b27c0` | `GsiuSpecialSPI` | 828 | Testi: `Exceeded max data size: %d > %d`, `GSIU SPI Max Transfer Size exceeded.`. Dati: `byByteInvert`, `byGsiValState`, `_libc_data` | `_tx_mutex_get`, `GsiuGenericPortGetPinRegisters`, `GsiuIsrReset`, `GsiuGo`, `GsiuGenericWaitForV8` +3 | `GsiuGenericSpecialSpOperation` |
| `808b2afc` | `GsiuSpecialReadWrite` | 1064 | Testi: `ERROR: incorrect TX register number`, `ERROR: incorrect RX register number` | `_tx_mutex_get`, `Printf_B`, `GsiuGo`, `GsiuIsrReset`, `GsiuGenericWaitForV8` +2 | `GsiuGenericSpecialSpOperation` |
| `808b2f24` | `GsiuGenericSpecialSpOperation` | 500 | Testi: `GSIU Error! uninitialized parameters.`. Dati: `uc_property_trie` | `GsiuGenericGetPort`, `GsiuSpecialSPI`, `GsiuSpecial2WD`, `GsiuSpecialReadWrite`, `OsSysHaltEx` +1 | — |
