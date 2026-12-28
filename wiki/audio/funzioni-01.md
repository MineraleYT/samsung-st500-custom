# Audio: funzioni, parte 1 di 2

[Inizio](../README.md) · [Audio](README.md) · [successiva](funzioni-02.md)

## Audio di sistema e suoni

72 funzioni, da `8071c00c` a `808afcf4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8071c00c` | `Audio_CheckGPIOPort` | 64 |  | `IsTVConnected`, `IsHPConnected` | — |
| `8071c04c` | `Audio_CtrlDACVolume` | 8 | Vuota: non fa nulla | — | — |
| `8071c054` | `Audio_CtrlHpAmp` | 8 | Vuota: non fa nulla | — | `AudioComm_CtrlHpPower` |
| `8071c05c` | `Audio_CtrlSpkAmp` | 20 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `AudioComm_CtrlSpkPower` |
| `8071c070` | `Audio_AudioIint` | 228 |  | `I43_SetParam`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `AudioComm_CtrlSpkPower`, `DirectEnableMic` +3 | `AudioComm_Init` |
| `8071c154` | `Audio_SetOutGain` | 304 | Dati: `sAudioCommVol`, `gModeStatus`, `gFileDef` +4 | `I43_SetParam`, `GetHceStatus`, `IsTVConnected` | `AudioComm_CtrlGain` |
| `8071c284` | `Audio_SetVolume` | 292 | Dati: `sAudioCommVol`, `gModeStatus`, `gFileDef` +3 | `I43_SetParam`, `GetHceStatus`, `IsTVConnected` | `AudioComm_CtrlVol` |
| `8071c3a8` | `AudioComm_Init` | 32 | Dati: `audio_init.0` | `Audio_AudioIint` | `Init_HceProc` |
| `8071c3c8` | `AudioComm_CtrlVol` | 8 | Breve; unica chiamata a `Audio_SetVolume` | `Audio_SetVolume` | `AudioComm_CtrlSound` |
| `8071c3d0` | `AudioComm_CtrlGain` | 8 | Breve; unica chiamata a `Audio_SetOutGain` | `Audio_SetOutGain` | `AudioComm_CtrlSound` |
| `8071c3d8` | `AudioComm_CtrlSpkPower` | 48 | Breve; unica chiamata a `Audio_CtrlSpkAmp`. Dati: `sAudioCommVol` | `Audio_CtrlSpkAmp` | `ConnectComputer`, `HCE_PCConstructor`, `Audio_AudioIint`, `AudioComm_PowerCtrl`, `AudioComm_Close` +3 |
| `8071c408` | `AudioComm_CtrlHpPower` | 48 | Breve; unica chiamata a `Audio_CtrlHpAmp`. Dati: `sAudioCommVol` | `Audio_CtrlHpAmp` | `ConnectComputer`, `HCE_PCConstructor`, `AudioComm_PowerCtrl`, `AudioComm_Close`, `AudioComm_OnOffCtrl` +3 |
| `8071c438` | `AudioComm_PowerCtrl` | 80 | Dati: `sAudioCommVol` | `AudioComm_CtrlSpkPower`, `AudioComm_CtrlHpPower` | `HceMain`, `AudioComm_CLK`, `AudioComm_PlayClip`, `AudioComm_RecordPlay`, `AudioComm_PlayAudioMessage` +7 |
| `8071c488` | `AudioComm_CtrlMicPower` | 8 | Vuota: non fa nulla | — | `VoiceMemo_StartRec`, `VoiceMemo_StopRec`, `WavFile_Close`, `BatteryExceptionHandler`, `BatReCheck` +9 |
| `8071c490` | `AudioComm_SelectPort` | 44 | Dati: `sAudioCommVol` | `I43_SetParam` | `AudioComm_SetOutPort`, `AudioComm_SetOutPort4BootUp` |
| `8071c4bc` | `AudioComm_Close` | 32 |  | `AudioComm_CtrlSpkPower`, `AudioComm_CtrlHpPower` | `PowerOffCoach` |
| `8071c4dc` | `AudioComm_OnOffCtrl` | 40 | Dati: `sAudioCommVol` | `AudioComm_CtrlSpkPower`, `AudioComm_CtrlHpPower` | `audio_ctrlpower`, `FromWhereToPB`, `AudioComm_CLK`, `HCE_OnWavOperationComplete`, `HCE_OnVoiceRECProcessKeys` |
| `8071c504` | `AudioComm_CLK` | 124 | Dati: `sAudioCommVol` | `AudioComm_OnOffCtrl`, `AscPortDisable`, `AscPortEnable`, `AudioComm_PowerCtrl` | — |
| `8071c580` | `AudioComm_DirectPlay` | 112 |  | `GetIsSoundFinished`, `SetIsSoundFinished`, `DirectPlayWav` | `PM_WavInteractiveTest`, `AudioComm_DirectPlayWav`, `HapticSound_Play` |
| `8071c5f0` | `AudioComm_DirectPlayRepeat` | 132 |  | `GetIsSoundFinished`, `SetIsSoundFinished`, `DirectPlayWavRepeat` | `SlideMusic_Control` |
| `8071c674` | `AudioComm_PlayClip` | 128 | Dati: `gSYSTEM` | `GetIsSoundFinished`, `SetIsSoundFinished`, `I43_RecordPlayAudioByName`, `AudioComm_PowerCtrl` | `Cmd_Play`, `PlaySound_StartUpOnBoot`, `PlaySound_StartUp`, `PlaySound_PowerOff`, `PlaySound_BatteryWarning` +1 |
| `8071c6f4` | `AudioComm_RecordPlay` | 88 |  | `GetIsSoundFinished`, `SetIsSoundFinished`, `I43_RecordPlayAudio`, `AudioComm_PowerCtrl` | `WavFile_Control`, `Cmd_Capture`, `DirectionButtonPressedForVoiceMode`, `Sh2ButtonPressedForVoiceMode`, `HCE_OnVoiceRECProcessKeys` +2 |
| `8071c74c` | `AuidoComm_RecordStop` | 40 |  | `GetIsSoundFinished`, `I43_StopRecording` | `VoiceMemo_StopRec`, `WavFile_Close`, `StopVoiceRecording`, `StopVoiceMemo`, `stop_wav_recording` +6 |
| `8071c774` | `AudioComm_RecordAudioMessage` | 60 |  | `GetIsSoundFinished`, `SetIsSoundFinished`, `I43_CaptureAudioMessage` | `VoiceMemo_StartRec`, `VoiceMemo` |
| `8071c7b0` | `AudioComm_PlayAudioMessage` | 72 |  | `GetIsSoundFinished`, `SetIsSoundFinished`, `I43_PlayAudioMessage`, `AudioComm_PowerCtrl` | `WavFile_Control` |
| `8071c7f8` | `AudioComm_CtrlEQ` | 8 | Vuota: non fa nulla | — | — |
| `8071c800` | `AudioComm_CtrlNF` | 8 | Vuota: non fa nulla | — | — |
| `8071c808` | `AudioComm_SettingNF` | 8 | Vuota: non fa nulla | — | — |
| `8071c810` | `AudioComm_GetSystemVol_Return_Status` | 60 | Dati: `sAudioCommVol`, `gSystemVolumeIndex_Hp`, `gSystemVolumeIndex_Spk` | — | `AudioComm_GetSystemVol` |
| `8071c84c` | `AudioComm_GetSystemVol` | 136 |  | `ConfigGet`, `Get_soundnhaptic_use_tmp_setting`, `AudioComm_GetSystemVol_Return_Status`, `UI_Get_Setup_Item`, `ui_osd_level2_get_setupid` | `Sub_Wait_Touch`, `TM_AdjFailure`, `TM_CheckSupportChinese`, `AudioComm_SoundOn`, `PlaySound_ShutterOnCapture` +1 |
| `8071c8d4` | `AudioComm_SetVol_Mode` | 36 | Dati: `gModeStatus` | — | `AudioComm_CtrlSound`, `AudioComm_SoundOff`, `AudioComm_SoundOn` |
| `8071c8f8` | `AudioComm_CtrlSound` | 200 | Dati: `sAudioCommVol` | `AudioComm_CtrlVol`, `AudioComm_CtrlGain`, `AudioComm_SetVol_Mode`, `ConfigGet` | `volume_set`, `Sub_Wait_Touch`, `TM_AdjFailure`, `TM_CheckSupportChinese`, `HCE_TestConstructor` +7 |
| `8071c9c0` | `AudioComm_SoundOff` | 128 | Dati: `sAudioCommVol` | `AudioComm_CtrlSound`, `AudioComm_SetVol_Mode` | `avi_pause`, `Avi_CurrentChunk`, `avi_play`, `HCE_PAviDestructor`, `HCE_PlaybackConstructor` +22 |
| `8071ca40` | `AudioComm_SoundOn` | 500 | Dati: `sAudioCommVol`, `gSYSTEM`, `gModeStatus` +2 | `AudioComm_GetSystemVol`, `AudioComm_CtrlSound`, `AudioComm_SetVol_Mode`, `GetIsSoundFinished`, `ConfigGet` +1 | `avi_play`, `FromWhereToPB`, `HCE_PlaybackConstructor`, `WavFile_Control`, `Cmd_Play` +31 |
| `8071cc34` | `AudioComm_Beep` | 108 |  | `GetIsSoundFinished`, `SetIsSoundFinished`, `AudioComm_SoundOn`, `I43_Beep`, `AudioComm_PowerCtrl` | `OIS_Download`, `Sub_Wait_Touch`, `Cmd_UserArea_CompareFile`, `TM_AdjFailure`, `PM_SerialCheck` +6 |
| `8071cca0` | `AudioComm_CtrlMicMute` | 156 | Dati: `sAudioCommVol` | `I43_SetParam`, `OsThreadSleepMS`, `AudioComm_SoundOn` | `VoiceMemo_StartRec`, `VoiceMemo_StopRec`, `WavFile_Close`, `WavFile_Control`, `CaptureVideoClip` +9 |
| `8071cd3c` | `AudioComm_SetOutPort` | 304 | Dati: `sSysSet`, `sAudioCommVol`, `gSYSTEM` +3 | `IsTVConnected`, `OsThreadSleepMS`, `IsHPConnected`, `AudioComm_CtrlSpkPower`, `AudioComm_CtrlHpPower` +3 | `Audio_AudioIint`, `SetDisplayOut` |
| `8071ce6c` | `AudioComm_GetVol_Mode` | 12 | Restituisce `sAudioCommVol` | — | — |
| `8071ce78` | `AudioComm_GetVol` | 12 | Restituisce `sAudioCommVol+0x2` | — | — |
| `8071ce84` | `AudioComm_PlayStartDelay` | 120 | Dati: `gSYSTEM`, `gModeStatus`, `audio_delay` | `OsThreadSleepMS`, `AudioComm_SoundOn` | — |
| `8071cefc` | `AudioComm_SetOutPort4BootUp` | 136 | Dati: `sAudioCommVol`, `sSysSet` | `IsHPConnected`, `AudioComm_CtrlSpkPower`, `AudioComm_CtrlHpPower`, `AudioComm_SelectPort`, `AudioComm_SoundOn` +1 | — |
| `8071cf84` | `PreloadWav` | 524 | Testi: `B:\wave\`, `.wav`. Dati: `first_load.2`, `gWavID`, `gSoundPoolID` | `DirectDestroyWav`, `memset`, `strcpy`, `strcat`, `DirectPoolGetCurrent` +2 | `AudioComm_DirectLoadWave`, `AudioComm_DirectPlayWav` |
| `8071d190` | `AudioComm_DirectLoadWave` | 92 |  | `ConfigGet`, `PreloadWav` | `Init_LoadResource` |
| `8071d1ec` | `AudioComm_DirectPlayWav` | 104 | Dati: `gWavID`, `stemp_touch` | `PreloadWav`, `AudioComm_DirectPlay`, `AudioComm_PowerCtrl` | `Sub_Wait_Touch`, `FD_AFSound`, `FD_SelfShotTimerHandler`, `PlaySound_MenuInOut`, `PlaySound_UpDown` +16 |
| `8071d254` | `PlaySound_WaitComplete` | 72 |  | `GetIsSoundFinished`, `HCE_WaitForMsg` | `Sub_Wait_Touch`, `PlaySound_UpDown`, `PlaySound_Gesture`, `PlaySound_MenuBack`, `PlaySound_StartUpOnBoot` +17 |
| `8071d2f0` | `PlaySound_MenuInOut` | 192 | Dati: `sActionButtons`, `sAudioCommVol` | `HapticSound_StopWav`, `ConfigGet`, `GetIsSoundFinished`, `AudioComm_SoundOff`, `AudioComm_SoundOn` +3 | — |
| `8071d3b0` | `PlaySound_UpDown` | 952 | Testi: `++++ else==> WAV_SOUND_HAPTIC_BASIC_TOUCH++++`, `++++WAV_SOUND_HAPTIC_DOWN_LEFT++++`, `++++WAV_SOUND_HAPTIC_UP_RIGHT++++` +3. Dati: `stemp_touch`, `path` | `HapticSound_StopWav`, `ConfigGet`, `GetIsSoundFinished`, `GetHceStatus`, `AudioComm_SoundOn` +4 | — |
| `8071d768` | `PlaySound_Gesture` | 356 | Testi: `++++GESTURE++++` | `HapticSound_StopWav`, `ConfigGet`, `GetIsSoundFinished`, `GetHceStatus`, `AudioComm_SoundOn` +4 | — |
| `8071d8cc` | `PlaySound_MultiMedia` | 108 |  | `HapticSound_StopWav`, `ConfigGet`, `Haptic_Operation` | — |
| `8071d938` | `PlaySound_MenuBack` | 204 |  | `HapticSound_StopWav`, `ConfigGet`, `GetIsSoundFinished`, `GetHceStatus`, `AudioComm_SoundOff` +3 | — |
| `8071da04` | `PlaySound_StartUpOnBoot` | 156 | Dati: `gszStartupSound` | `HapticSound_StopWav`, `IsHPConnected`, `AudioComm_PlayClip`, `PlaySound_WaitComplete`, `OsThreadSleepMS` | `Init_HmCreate` |
| `8071daa0` | `PlaySound_StartUp` | 148 | Dati: `gszStartupSound` | `ConfigGet`, `AudioComm_SoundOff`, `AudioComm_PlayClip`, `AudioComm_SoundOn`, `PlaySound_WaitComplete` | `SetStartUpSound`, `UI_Setup_fh_handler` |
| `8071db34` | `PlaySound_PowerOff` | 140 | Dati: `gszEnddownSound` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_PlayClip`, `PlaySound_WaitComplete` | `SetPowerOffSound` |
| `8071dbc0` | `PlaySound_BatteryWarning` | 84 | Testi: `B:\WAVE\batwarn.wav` | `HapticSound_StopWav`, `AudioComm_PlayClip`, `PlaySound_WaitComplete` | `HCE_PowerOff` |
| `8071dc14` | `PlaySound_LensWarning` | 84 | Testi: `B:\WAVE\Warning.wav` | `HapticSound_StopWav`, `AudioComm_PlayClip`, `PlaySound_WaitComplete` | `PowerOffCoach` |
| `8071dc68` | `PlaySound_Shutter` | 196 |  | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOff`, `AudioComm_SoundOn`, `PlaySound_WaitComplete` +1 | `SetShutterSound`, `UI_Setup_fh_handler` |
| `8071dd2c` | `PlaySound_ShutterOnCapture` | 244 | Dati: `gSYSTEM` | `HapticSound_StopWav`, `GetHceStatus`, `GetIsSoundFinished`, `ConfigGet`, `GetSysShootMode` +4 | `Capture_Shutter2`, `HCE_OnUserMsg` |
| `8071de20` | `PlaySound_Picture_Move` | 320 | Testi: `++++PlaySound_Picture_Move++++`, `++++WAV_SOUND_HAPTIC_DOWN_LEFT++++` | `HapticSound_StopWav`, `ConfigGet`, `GetIsSoundFinished`, `PlaySound_WaitComplete`, `Haptic_Operation` +3 | — |
| `8071df60` | `PlaySound_UpRight` | 324 | Testi: `++++PlaySound_UpRight++++`, `++++WAV_SOUND_HAPTIC_UP_RIGHT++++`, `++++BEEP sound up right++++`. Dati: `touch_released` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOn`, `PlaySound_WaitComplete`, `Haptic_Operation` +2 | — |
| `8071e0a4` | `PlaySound_DownLeft` | 324 | Testi: `++++PlaySound_DownLeft++++`, `++++WAV_SOUND_HAPTIC_DOWN_LEFT++++`, `++++BEEP sound down left++++`. Dati: `touch_released` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOn`, `PlaySound_WaitComplete`, `Haptic_Operation` +2 | — |
| `8071e1e8` | `PlaySound_Function_Draft_Closed` | 412 | Testi: `++++Function_Draft_Closed++++`, `++++WAV_SOUND_HAPTIC_TRAY_MEMU_HIDE++++`, `++++WAV_SOUND_HAPTIC_TRAY_MEMU_POPUP++++` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOn`, `PlaySound_WaitComplete`, `Haptic_Operation` +3 | — |
| `8071e384` | `PlaySound_Playback_DCM` | 412 | Testi: `++++PlaySound_Playback_DCM++++`, `++++WAV_SOUND_HAPTIC_TRAY_MEMU_HIDE++++`, `++++WAV_SOUND_HAPTIC_TRAY_MEMU_POPUP++++` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOn`, `PlaySound_WaitComplete`, `Haptic_Operation` +3 | — |
| `8071e520` | `PlaySound_Picture_Fast_Move` | 336 | Testi: `++++PlaySound_Picture_Fast_Move=>WAV_SOUND_HAPTI…` | `HapticSound_StopWav`, `ConfigGet`, `GetIsSoundFinished`, `PlaySound_WaitComplete`, `Haptic_Operation` +3 | — |
| `8071e670` | `PlaySound_CheckBox` | 316 | Testi: `++++WAV_SOUND_HAPTIC_CHECKBOX_CLICK++++`. Dati: `touch_released` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOn`, `PlaySound_WaitComplete`, `Haptic_Operation` +2 | — |
| `8071e7ac` | `PlaySound_Beep` | 492 | Dati: `sSysSet` | `HapticSound_StopWav`, `ConfigGet`, `ConfigSet`, `GetHceStatus`, `GetIsSoundFinished` +4 | — |
| `8071e998` | `PlaySound_StartRec` | 128 |  | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOff`, `AudioComm_SoundOn`, `AudioComm_DirectPlayWav` +1 | `CaptureVideoClip` |
| `8071ea18` | `PlaySound_AF` | 200 | Dati: `gModeStatus`, `sAudioCommVol` | `HapticSound_StopWav`, `ConfigGet`, `AudioComm_SoundOff`, `AudioComm_SoundOn`, `AudioComm_DirectPlayWav` +1 | `AF_SetAFSoundBeep` |
| `8071eae0` | `PlaySound_Touch_Select` | 688 | Testi: `++PlaySound_Touch_Select-->WAV_SOUND_HAPTIC_CANC…`, `++PlaySound_Touch_Select-->WAV_SOUND_HAPTIC_OK_S…`, `2++PlaySound_Touch_Select-->WAV_SOUND_HAPTIC_CAN…` +1 | `HapticSound_StopWav`, `ConfigGet`, `GetHceStatus`, `GetIsSoundFinished`, `PlaySound_WaitComplete` +4 | — |
| `8071f320` | `SoundTest` | 48 |  | `HapticSound_Play`, `OsThreadSleepMS` | `HCE_OnUserMsg` |
| `8071f350` | `SoundTimerExpiration` | 72 | Testi: `----------------SoundTimerExpiration`. Dati: `gSoundTimer`, `_libc_data` | `TimerDestroy`, `Escape_MessageLoop`, `fwrite` | via puntatore: `SoundTimerCreate` |
| `8071f398` | `SoundTimerCreate` | 184 | Testi: `----------------SoundTimerCreate`, `SoundTimer`. Dati: `_libc_data`, `gSoundTimer` | `fwrite`, `ConfigGet`, `TimerDestroy`, `TimerCreate` | — |
| `808afcf4` | `AudioWait` | 324 | Dati: `hSecondaryAudio`, `txAudioEvents`, `hCurrentAudio` | `_tx_event_flags_get` | `DirectAudioPlayBuffer`, `ApsWavPlay`, `ApsBeep`, `ApsWavPlayPreloadedEx`, `ApsWavDoRecording` +7 |

## Codec ASC

15 funzioni, da `807b42b4` a `807b48d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b42b4` | `Init` | 8 | Vuota: non fa nulla | — | in tabella: `sAscCodec` |
| `807b42bc` | `Enable` | 692 | Testi: `ASC Enable()`. Dati: `bASCPortOn`, `psCodec` | `Printf_B`, `SetAttribute`, `CodecCustomEnable`, `CguClkSetEnabled`, `OsThreadSleepMS` | `Play`, `Record` |
| `807b4570` | `AscPortEnable` | 204 | Testi: `ASC Port Enable`. Dati: `bASCPortOn` | `Printf_B`, `CguUnitSetEnabled`, `CguClkSetEnabled` | `Audio_AudioIint`, `AudioComm_CLK` |
| `807b463c` | `AscPortDisable` | 88 | Testi: `ASC Port Disable`. Dati: `bASCPortOn` | `Printf_B`, `CguClkSetEnabled` | `ConnectComputer`, `HCE_PCConstructor`, `AudioComm_CLK` |
| `807b4694` | `AscPlayMode` | 24 |  | — | `CaptureVideoClip` |
| `807b46ac` | `Play` | 8 | Breve; unica chiamata a `Enable` | `Enable` | in tabella: `sAscCodec` |
| `807b46b4` | `Record` | 8 | Breve; unica chiamata a `Enable` | `Enable` | in tabella: `sAscCodec` |
| `807b46bc` | `Stop` | 140 | Dati: `bASCPortOn`, `psCodec` | `CodecCustomDisable`, `CguClkSetEnabled` | in tabella: `sAscCodec` |
| `807b4748` | `Pause` | 36 | Dati: `bASCPortOn` | `CguClkSetEnabled` | in tabella: `sAscCodec` |
| `807b476c` | `Resume` | 36 | Dati: `bASCPortOn` | `CguClkSetEnabled` | in tabella: `sAscCodec` |
| `807b4790` | `ConfigCodec` | 16 | Dati: `sAscCodec` | — | in tabella: `sAscCodec` |
| `807b48c0` | `CodecCustomEnable` | 8 | Restituisce sempre 1 | — | `Enable` |
| `807b48c8` | `CodecCustomDisable` | 8 | Restituisce sempre 1 | — | `Stop` |
| `807b48d0` | `CodecCustomPlayStartStop` | 8 | Restituisce sempre 1 | — | `IsrPlayBufferEnd`, `ThreadPlay` |
| `807b48d8` | `AudioInit` | 320 | Testi: `AudioEvent`, `AudioMutex`, `AudioPrimary` +1. Dati: `txAudioEvents`, `txAudioMutex`, `txAudioPrimaryResource` +6 | `_tx_event_flags_create`, `_tx_mutex_create`, `CguUnitSetEnabled` | in tabella: `sSectionInit` |

## Os/Audio/Codec/Asc/Asc.c

1 funzioni, da `807b47a0` a `807b47a0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b47a0` | `AudioCodecRegisterAsc` | 288 | Dati: `psCodec`, `sAscCodec`, `guiAudioNumOfRegisteredCodecs` +3 | `PoolAllocEx` | `HceRegisterAudioCodec` |

## Os/Audio/Open.c

16 funzioni, da `807b4a18` a `807b59ac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b4a18` | `AudioSelectCodec` | 292 | Testi: `FATAL ERROR: Cannot change audio unit when audio…`. Dati: `psCurrentCodec`, `hCurrentAudio`, `guiAudioNumOfRegisteredCodecs` +2 | `OsSysHaltEx`, `CguUnitSetEnabled` | `AppSelectAudioUnit` |
| `807b4b3c` | `AudioResetCodec` | 60 | Chiama tramite puntatore | — | `AudioPrepareCodec`, `AudioClose`, `AudioSwitchSettings` |
| `807b4b78` | `AudioFileFormatSupported` | 72 |  | — | `AudioOpen`, `AudioSwitchSettings` |
| `807b4bc0` | `AudioPrepareCodec` | 288 | Testi: `The file sample rate %d isn't supported by codec…`. Dati: `bAudioForceMono` | `AudioResetCodec`, `AudioQuery`, `AudioConstructSampleRateFilter`, `Printf_B` | `AudioOpen`, `AudioSwitchSettings` |
| `807b4ce0` | `AudioConfigDcu` | 168 |  | `DcuClientOpen` | `AudioOpen`, `AudioSwitchSettings` |
| `807b4d88` | `AudioPreparePackedBuffers` | 368 | Testi: `AudioPreparePackedBuffers`, `PackedAudioQueue`, `PackedHandledAudioQueue` +1 | `Printf_B`, `PoolAllocEx`, `_tx_queue_create`, `AudioSetPackedBuffer` | `StillPackAudioChunk` |
| `807b4ef8` | `AudioPrepareBuffers` | 576 | Testi: `AudioQueue`, `HandledAudioQueue`, `AudioDumpQueue` +1. Dati: `guiAudioDataOutput`, `hSecondaryAudio` | `PoolAllocEx`, `memset`, `_tx_queue_create`, `ApsWavIsAudioRecording` | `AudioOpen`, `AudioSwitchSettings` |
| `807b5138` | `AudioInitParameters` | 124 | Dati: `gulRecLeadingNoiseSamples`, `guwPlaybackHeaderCount`, `gsChannelStatus` | `AudioCalcSpeed` | `AudioOpen`, `AudioSwitchSettings` |
| `807b51b4` | `AudioOpen` | 816 | Testi: `Audio Openned:`, `%s: Rate - %d, Compression - %d, Channels - %…`, `File: Rate - %d, Compression - %d, Channels -…` +2. Dati: `txAudioPrimaryResource`, `psCurrentCodec`, `hSecondaryAudio` +3 | `_tx_mutex_get`, `CguUnitSetEnabled`, `PoolCallocEx`, `AudioFileFormatSupported`, `AudioPrepareBuffers` +7 | `DirectAudioPlayBuffer`, `ApsWavPlay`, `ApsBeep`, `ApsWavPlayPreloadedEx`, `ApsWavOpenAudio` +7 |
| `807b54e4` | `AudioClosePackedBuffers` | 196 | Testi: `AudioClosePackedBuffers`, `Closing PackedAudioBuffer 0x%08X`, `AudioClosePackedBuffers END`. Dati: `hCurrentAudio` | `Printf_B`, `PoolFreeEx`, `_tx_queue_delete` | `StillPackAudioChunk` |
| `807b55a8` | `AudioClose` | 576 | Dati: `hSecondaryAudio`, `txAudioEvents`, `guiAudioDataOutput` +5 | `_tx_event_flags_get`, `AudioResetCodec`, `DcuClientClose`, `PoolFreeEx`, `_tx_queue_delete` +3 | `DirectAudioPlayBuffer`, `ApsWavPlay`, `ApsBeep`, `ApsWavPrepareRiffFile`, `ApsWavCommitFile` +9 |
| `807b57e8` | `AudioConfigCodec` | 80 | Dati: `psCurrentCodec` | — | `AppUnitsSetEnabled`, `AppAudioConfig` |
| `807b5838` | `AudioSetMonoOutputForce` | 16 | Dati: `bAudioForceMono` | — | `AppAudioSetMonoOutputForce` |
| `807b5848` | `AudioHandleCreate` | 256 | Testi: `ORK_MENU_USB_COMPUTER` | `PoolCallocEx` | `ApsEditMovieConfigAviAudio` |
| `807b5948` | `AudioGetCurrentSettings` | 100 | Dati: `hCurrentAudio` | — | `ApsWavPlayPreloadedEx` |
| `807b59ac` | `AudioSwitchSettings` | 712 | Testi: `File compression format unsupported: %d`, `Rate %d, Compression %d and %d Channels are not …`, `Audio Openned:` +7. Dati: `txAudioEvents`, `guiAudioDataOutput` | `_tx_event_flags_get`, `AudioResetCodec`, `PoolFreeEx`, `_tx_queue_delete`, `DcuClientClose` +9 | `ApsWavPlayPreloadedEx` |

## Tra Os/Audio/Open.c e Os/Audio/Query.c

3 funzioni, da `807b5c74` a `807b5d5c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b5c74` | `AudioGetFactor` | 80 |  | — | `AudioGetBlockAlign`, `AudioGetBytesPerSec`, `AudioQuery` |
| `807b5cc4` | `AudioGetBlockAlign` | 152 |  | `AudioGetFactor`, `MsAdpcmGetBlockAlign`, `IMAAdpcmGetBlockAlign` | `AudioQuery` |
| `807b5d5c` | `AudioGetBytesPerSec` | 328 |  | `AudioGetFactor`, `MsAdpcmGetBlockAlign`, `IMAAdpcmGetBlockAlign` | `AudioQuery` |

## Os/Audio/Query.c

2 funzioni, da `807b5ea4` a `807b60a0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b5ea4` | `AudioQuery` | 508 | Testi: `OWER_OFF`. Dati: `hCurrentAudio`, `psCurrentCodec`, `trace_record_file` | `PoolFreeEx`, `PoolCallocEx`, `AudioGetFactor`, `AudioGetBlockAlign`, `AudioGetBytesPerSec` | `ApsWavConvMillisecToBytes`, `ApsWavPlay`, `ApsWavHeader`, `ApsWavCommitFile`, `ThreadAvAudioPlayDecoder` +21 |
| `807b60a0` | `AudioSetAttribute` | 1040 | Testi: `This parameter must not be used with ZAC`. Dati: `psCurrentCodec`, `hCurrentAudio`, `gpfWavCapStart` +3 | `AudioEventSet`, `OsSysHaltEx`, `AudioCalcSpeed` | `DirectAudioPlayBuffer`, `AppSetParamLong`, `ApsAudioPort`, `BrowseOnAudio`, `DirectEnableMic` +1 |

## Tra Os/Audio/Query.c e Os/Audio/DataProcessing.c

21 funzioni, da `807b64b0` a `807b729c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b64b0` | `AudioGetSilencePattern` | 96 |  | — | `ApsAviGetMutingParams` |
| `807b6510` | `AudioGetCurrentCodecType` | 68 | Testi: `No audio codecs have been registered`. Dati: `psCurrentCodec` | `Printf_NB` | `AppGetCurrentAudioUnit` |
| `807b6554` | `AudioEliminateNoise` | 160 |  | `memset` | `ThreadRecord` |
| `807b65f4` | `AudioGetSample` | 72 |  | — | `AudioVolumeMeter` |
| `807b663c` | `AudioSetSample` | 80 |  | — | — |
| `807b668c` | `AudioLimitSample` | 68 |  | — | — |
| `807b66d0` | `AudioEnableFilter` | 16 | Dati: `sFilter` | — | `AppSetParamLong` |
| `807b66e0` | `AudioInitFilter` | 20 | Dati: `sFilter` | — | `ThrAudioProcessing` |
| `807b66f4` | `AudioIsFilterActive` | 36 | Dati: `sFilter` | — | `AudioFilter`, `AudioDataProcessing` |
| `807b6718` | `AudioFilter` | 672 | Dati: `ulAudioVolume`, `sFilter`, `hCurrentAudio` | `AudioIsFilterActive` | `AudioDataProcessing` |
| `807b69b8` | `AudioIsMixActive` | 44 | Dati: `gpsAudioMix` | — | `AudioDataProcessing` |
| `807b69e4` | `AudioMixSample` | 400 |  | — | `AudioDataProcessing` |
| `807b6b74` | `AudioIsSecondaryMixActive` | 40 | Dati: `hCurrentAudio`, `hSecondaryAudio` | — | `AudioDataProcessing` |
| `807b6b9c` | `AudioCfgSrcBufferScanParams` | 248 |  | — | `Compress`, `Decompress`, `Compress`, `Decompress`, `CompressUnsigned` +2 |
| `807b6c94` | `AudioIsSwapChannelsActive` | 40 | Dati: `gbSwapChannels` | — | `AudioDataProcessing` |
| `807b6cbc` | `AudioCalcSpeed` | 8 |  | — | `AudioInitParameters`, `AudioSetAttribute`, `AudioDataProcessing`, `CopyBuffers` |
| `807b6cc4` | `AudioComDecomBuffer` | 948 | Dati: `sCopyProc`, `sMulawProc`, `sLowByteCopyProc` +6 | — | `AudioDataProcessing`, `PlayAudioStream`, `ThreadRecord` |
| `807b7078` | `AudioGetBytesPerSample` | 84 |  | — | `AudioConvCalcOutSize`, `AudioAlignInputBuffer`, `AudioConvCalcInpSize` |
| `807b70cc` | `AudioIsChangeSampleRate` | 12 |  | — | `AudioDataProcessing` |
| `807b70d8` | `AudioConvCalcOutSize` | 452 |  | `AudioGetBytesPerSample` | `AudioDataProcessing`, `AudioCalcOutSize` |
| `807b729c` | `AudioSrfCalcOutSize` | 32 |  | — | `AudioDataProcessing`, `AudioCalcOutSize` |

## Os/Audio/DataProcessing.c

1 funzioni, da `807b72bc` a `807b72bc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b72bc` | `AudioDataProcessing` | 2148 | Testi: `_OFF`, `S_AUTO_POWER_OFF_OFF`, `CodecQ full, stopping mixing` +2. Dati: `fnPreSampleRateFilterCb`, `fnPostSampleRateFilterCb`, `hSecondaryAudio` +3 | `AudioIsSwapChannelsActive`, `AudioIsVolumeAdjustActive`, `AudioIsVolumeMeterActive`, `AudioIsFilterActive`, `AudioIsChangeSampleRate` +19 | `PlayAudioStream`, `ThreadRecord` |

## Tra Os/Audio/DataProcessing.c e Os/Audio/Compress/Mulaw/Mulaw.c

15 funzioni, da `807b7b20` a `807b82cc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b7b20` | `AudioAlignInputBuffer` | 108 |  | `AudioGetBytesPerSample` | `PlayAudioStream` |
| `807b7b8c` | `AudioInitConvInfo` | 316 |  | `AudioQuery` | `PlayAudioStream`, `ThreadRecord` |
| `807b7cc8` | `AudioConvCalcInpSize` | 512 |  | `AudioGetBytesPerSample` | `AudioCalcInpSize` |
| `807b7ec8` | `AudioCalcOutSize` | 48 |  | `AudioConvCalcOutSize`, `AudioSrfCalcOutSize` | `PlayAudioStream`, `ThreadRecord` |
| `807b7ef8` | `AudioSrfCalcInpSize` | 32 |  | — | `AudioCalcInpSize` |
| `807b7f18` | `AudioCalcInpSize` | 48 |  | `AudioConvCalcInpSize`, `AudioSrfCalcInpSize` | `PlayAudioStream`, `ThreadRecord` |
| `807b7f48` | `AudioInstallCallback` | 44 | Dati: `fnPreSampleRateFilterCb`, `fnPostSampleRateFilterCb` | — | `AppAudioInstallCallbackPrefilter`, `AppAudioInstallCallbackPostfilter` |
| `807b7f74` | `IMAAdpcmExpandSample` | 204 | Dati: `step_table`, `index_table` | — | `IMAAdpcmCompressSample`, `Decompress` |
| `807b8040` | `IMAAdpcmCompressSample` | 164 | Dati: `step_table` | `IMAAdpcmExpandSample` | `Compress` |
| `807b80e4` | `Init` | 8 | Restituisce sempre 1 | — | in tabella: `sIMAAdpcmProc` |
| `807b80ec` | `Config` | 8 | Restituisce sempre 1 | — | in tabella: `sIMAAdpcmProc` |
| `807b80f4` | `Compress` | 252 | Dati: `gsChannelStatus` | `IMAAdpcmCompressSample` | in tabella: `sIMAAdpcmProc` |
| `807b81f0` | `Decompress` | 208 |  | `IMAAdpcmExpandSample` | in tabella: `sIMAAdpcmProc` |
| `807b82c0` | `SetSignedPcmStream` | 12 | Imposta `gbSignedPcmStream` | — | `InitSigned`, `InitUnsigned` |
| `807b82cc` | `IsSignedPcmStream` | 12 | Restituisce `gbSignedPcmStream` | — | `Compress`, `Decompress` |

## Os/Audio/Compress/Mulaw/Mulaw.c

1 funzioni, da `807b82d8` a `807b82d8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b82d8` | `Init` | 172 | Dati: `puiAudioMulawLut` | `PoolAllocEx` | `InitSigned`, `InitUnsigned` |

## Tra Os/Audio/Compress/Mulaw/Mulaw.c e Os/Audio/Buffer.c

12 funzioni, da `807b8384` a `807b8b38`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b8384` | `InitSigned` | 40 |  | `SetSignedPcmStream`, `Init` | in tabella: `sMulawProc` |
| `807b83ac` | `InitUnsigned` | 40 |  | `SetSignedPcmStream`, `Init` | in tabella: `sMulawUnsignedProc` |
| `807b83d4` | `Config` | 40 | Dati: `gsCmpParams` | — | in tabella: `sMulawProc`, `sMulawUnsignedProc` |
| `807b83fc` | `Compress` | 520 | Dati: `gsCmpParams`, `puiAudioMulawLut` | `IsSignedPcmStream`, `AudioCfgSrcBufferScanParams` | in tabella: `sMulawProc`, `sMulawUnsignedProc` |
| `807b8604` | `Decompress` | 380 | Dati: `gsCmpParams` | `IsSignedPcmStream`, `AudioCfgSrcBufferScanParams` | in tabella: `sMulawProc`, `sMulawUnsignedProc` |
| `807b8780` | `Clip` | 28 |  | — | `MsAdpcmCompressSample`, `Decompress` |
| `807b879c` | `MsAdpcmCompressSample` | 324 | Dati: `AdaptationTable` | `Clip` | `Compress` |
| `807b88e0` | `MsAdpcmExpandNibble` | 168 | Dati: `AdaptationTable` | — | `Decompress` |
| `807b8988` | `Init` | 8 | Restituisce sempre 1 | — | in tabella: `sMsAdpcmProc` |
| `807b8990` | `Config` | 8 | Restituisce sempre 1 | — | in tabella: `sMsAdpcmProc` |
| `807b8998` | `Compress` | 416 | Dati: `AdaptCoeff1`, `AdaptCoeff2` | `MsAdpcmCompressSample` | in tabella: `sMsAdpcmProc` |
| `807b8b38` | `Decompress` | 700 | Dati: `AdaptCoeff1`, `AdaptCoeff2` | `Clip`, `MsAdpcmExpandNibble` | in tabella: `sMsAdpcmProc` |

## Os/Audio/Buffer.c

8 funzioni, da `807b8df4` a `807b9218`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b8df4` | `AudioSetBuffer1` | 408 | Testi: `Illegal Audio Buffer Selected for AudioSetBuffer`. Dati: `hCurrentAudio` | `_tx_queue_info_get`, `_tx_queue_front_send`, `OsSysHaltEx`, `_tx_queue_send` | `AudioSetFrontBuffer`, `AudioSetBuffer`, `AudioSetDumpBuffer`, `AudioSetPackedBuffer`, `AudioSetPackedHandledBuffer` |
| `807b8f8c` | `AudioSetFrontBuffer` | 40 | Breve; unica chiamata a `AudioSetBuffer1` | `AudioSetBuffer1` | `BrowseReaderMain` |
| `807b8fb4` | `AudioSetBuffer` | 40 | Breve; unica chiamata a `AudioSetBuffer1` | `AudioSetBuffer1` | `DirectAudioPlayBuffer`, `ApsWavPlay`, `ApsBeep`, `ApsWavPlayPreloadedEx`, `ApsWavDoRecording` +15 |
| `807b8fdc` | `AudioSetDumpBuffer` | 36 | Breve; unica chiamata a `AudioSetBuffer1` | `AudioSetBuffer1` | `ApsWavDoRecording`, `ApsWavRecord` |
| `807b9000` | `AudioSetPackedBuffer` | 40 | Breve; unica chiamata a `AudioSetBuffer1` | `AudioSetBuffer1` | `DefaultWriterMain`, `AudioPreparePackedBuffers` |
| `807b9028` | `AudioSetPackedHandledBuffer` | 40 | Breve; unica chiamata a `AudioSetBuffer1` | `AudioSetBuffer1` | `StillPackAudioChunk` |
| `807b9050` | `AudioDumpQueues` | 456 | Testi: `Audio info: %d %d %d %d %d %d`, `Dump buffer info: %d %d`. Dati: `_libc_data`, `guiAudioDataOutput` | `_tx_queue_info_get`, `fprintf` | `ThreadPlay` |
| `807b9218` | `AudioGetBuffer1` | 372 | Testi: `Illegal Audio Buffer Selected for AudioGetBuffer`. Dati: `hCurrentAudio` | `_tx_queue_receive`, `OsSysHaltEx` | `AudioGetBuffer`, `AudioGetDumpBuffer`, `AudioGetPackedBuffer`, `AudioGetEmptyPackedBuffer` |

## Tra Os/Audio/Buffer.c e Os/Audio/Volume.c

13 funzioni, da `807b938c` a `807b97f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b938c` | `AudioGetBuffer` | 12 | Breve; unica chiamata a `AudioGetBuffer1` | `AudioGetBuffer1` | `ApsWavDoRecording`, `ThreadAvAudioPlayDecoder`, `Filter`, `Filter`, `StillVideoStop` +9 |
| `807b9398` | `AudioGetDumpBuffer` | 12 | Breve; unica chiamata a `AudioGetBuffer1` | `AudioGetBuffer1` | `ApsWavDoRecording` |
| `807b93a4` | `AudioGetPackedBuffer` | 12 | Breve; unica chiamata a `AudioGetBuffer1` | `AudioGetBuffer1` | `DefaultWriterMain` |
| `807b93b0` | `AudioGetEmptyPackedBuffer` | 12 | Breve; unica chiamata a `AudioGetBuffer1` | `AudioGetBuffer1` | `StillPackAudioChunk` |
| `807b93bc` | `AudioPushEmptyBuf` | 108 | Dati: `hCurrentAudio` | `_tx_queue_send` | `ThreadAvAudioPlayDecoder` |
| `807b9428` | `AudioQueueFlush` | 316 | Testi: `AudioQueueFlush NO PACKED QUEUE!`, `AudioQueueFlush PACKED QUEUE FOUND!`, `AudioQueueFlush PACKED QUEUE FLUSHED!`. Dati: `txAudioEvents`, `hCurrentAudio` | `_tx_queue_send`, `_tx_queue_receive`, `Printf_B`, `_tx_event_flags_set` | `IfAudioQueueFlush`, `BrowseReaderMain` |
| `807b9564` | `AudioSetInGain` | 44 | Dati: `hCurrentAudio`, `psCurrentCodec` | — | `AppSetParamLong` |
| `807b9590` | `AudioIsVolumeMeterActive` | 12 | Restituisce `sVolMeter` | — | `AudioDataProcessing`, `AudioVolumeMeter` |
| `807b959c` | `AudioVolumeMeter` | 260 | Dati: `sVolMeter` | `AudioIsVolumeMeterActive`, `AudioGetSample` | `AudioDataProcessing` |
| `807b96a0` | `AudioGetVolumeLevel` | 32 | Dati: `sVolMeter` | — | `AppGetParamLong` |
| `807b96c0` | `AudioEnableVolumeMeter` | 32 | Dati: `sVolMeter` | — | `AppSetParamLong` |
| `807b96e0` | `AudioSetVolumeMeterDecayCoeff` | 272 | Dati: `hCurrentAudio`, `psCurrentCodec`, `uwDecayCoeffs` +1 | — | `AppSetParamLong` |
| `807b97f0` | `AudioIsVolumeAdjustActive` | 20 | Dati: `ulAudioVolume` | — | `AudioDataProcessing` |

## Os/Audio/Volume.c

1 funzioni, da `807b9804` a `807b9804`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b9804` | `AudioAdjustVolume` | 380 | Testi: `AUDIO: wrong sample size`. Dati: `ulAudioVolume` | `OsSysHaltEx` | `AppPlayPriorityWav`, `AudioDataProcessing` |

## Tra Os/Audio/Volume.c e Os/Audio/SampleRateFilter.c

8 funzioni, da `807b9980` a `807ba1f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807b9980` | `AudioSetVolume` | 12 | Imposta `ulAudioVolume` | — | `DirectAudioPlayBuffer`, `AppSetParamLong` |
| `807b998c` | `AudioGetVolume` | 12 | Restituisce `ulAudioVolume` | — | `AppGetParamLong` |
| `807b9998` | `Srf2to1GetStereoSample` | 404 |  | — | via puntatore: `AudioSrfInit` |
| `807b9b2c` | `Srf2to1GetMonoSample` | 404 |  | — | via puntatore: `AudioSrfInit` |
| `807b9cc0` | `Srf1to2GetStereoSample` | 416 |  | — | via puntatore: `AudioSrfInit` |
| `807b9e60` | `Srf1to2GetMonoSample` | 416 |  | — | — |
| `807ba000` | `fnSrf2to1` | 500 | Dati: `psCurrSrfInfo` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put` | via puntatore: `AudioConstructSampleRateFilter` |
| `807ba1f4` | `fnSrf1to2` | 612 | Dati: `psCurrSrfInfo` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put` | via puntatore: `AudioConstructSampleRateFilter` |

## Os/Audio/SampleRateFilter.c

3 funzioni, da `807ba458` a `807ba6f0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ba458` | `AudioSrfInit` | 384 | Testi: `AudioSrfOp`. Dati: `plSrf2to1Filter` | `PoolAllocEx`, `memset`, `_tx_mutex_create` | `AudioConstructSampleRateFilter` |
| `807ba5d8` | `AudioConstructSampleRateFilter` | 280 | Dati: `psCurrSrfInfo` | `AudioSrfInit` | `AudioPrepareCodec` |
| `807ba6f0` | `AudioDestroySampleRateFilter` | 136 | Dati: `psCurrSrfInfo` | `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put`, `_tx_mutex_delete` | `AudioClose`, `AudioSwitchSettings` |

## Tra Os/Audio/SampleRateFilter.c e Os/Audio/Play.c

18 funzioni, da `807ba778` a `807bad54`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807ba778` | `AudioEventClear` | 92 | Dati: `txAudioMutex` | `_tx_mutex_get`, `_tx_mutex_put` | `ThreadPlay` |
| `807ba7d4` | `AudioEventSet` | 88 | Dati: `txAudioMutex` | `_tx_mutex_get`, `_tx_mutex_put` | `AudioSetAttribute` |
| `807ba82c` | `AudioEventGet` | 104 | Dati: `txAudioMutex` | `_tx_mutex_get`, `_tx_mutex_put` | `ThreadPlay` |
| `807ba894` | `AudioMuteCodec` | 116 | Chiama tramite puntatore | — | `AudioMute`, `ThreadPlay`, `AudioPause`, `AudioResume`, `AudioPlayPriorityBuffer` +2 |
| `807ba908` | `IsHighByteCopy` | 12 | Restituisce `gbIsHighByteCopy` | — | `Compress`, `Decompress`, `DecompressUnsigned` |
| `807ba914` | `SetHighByteCopy` | 12 | Imposta `gbIsHighByteCopy` | — | `InitLowByteCopy`, `InitHighByteCopy` |
| `807ba920` | `InitLowByteCopy` | 32 | Breve; unica chiamata a `SetHighByteCopy` | `SetHighByteCopy` | in tabella: `sLowByteCopyProc` |
| `807ba940` | `InitHighByteCopy` | 32 | Breve; unica chiamata a `SetHighByteCopy` | `SetHighByteCopy` | in tabella: `sHighByteCopyProc`, `sHighByteCopyUnsignedProc` |
| `807ba960` | `Config` | 40 | Dati: `gsCmpParams` | — | in tabella: `sHighByteCopyProc`, `sHighByteCopyUnsignedProc` |
| `807ba988` | `Compress` | 184 | Dati: `gsCmpParams` | `IsHighByteCopy`, `AudioCfgSrcBufferScanParams` | in tabella: `sHighByteCopyProc`, `sLowByteCopyProc` |
| `807baa40` | `Decompress` | 184 | Dati: `gsCmpParams` | `IsHighByteCopy`, `AudioCfgSrcBufferScanParams` | in tabella: `sHighByteCopyProc`, `sLowByteCopyProc` |
| `807baaf8` | `CompressUnsigned` | 160 | Dati: `gsCmpParams` | `AudioCfgSrcBufferScanParams` | in tabella: `sHighByteCopyUnsignedProc` |
| `807bab98` | `DecompressUnsigned` | 184 | Dati: `gsCmpParams` | `IsHighByteCopy`, `AudioCfgSrcBufferScanParams` | in tabella: `sHighByteCopyUnsignedProc` |
| `807bac50` | `IsrPlayBufferEnd` | 76 | Dati: `txAudioEvents`, `hCurrentAudio` | `_tx_event_flags_set`, `CodecCustomPlayStartStop` | `ThreadPlay` |
| `807bac9c` | `IsAudioPlaying` | 8 |  | — | `ThreadPlay`, `PlayAudioStream` |
| `807baca4` | `AudioSetPlaying` | 8 |  | — | `ThreadPlay`, `PlayAudioStream`, `ThrAudioProcessing`, `ThrAudioProcessingSecondary`, `AudioAbortSecondary` |
| `807bacac` | `AudioReleaseQueues` | 168 | Dati: `guiAudioDataOutput`, `hSecondaryAudio` | `_tx_queue_send` | `ThreadPlay`, `AudioAbortSecondary`, `AudioStopSecondary`, `AudioStop` |
| `807bad54` | `AudioSwitchCodecBuffers` | 300 |  | `DcuClientGet`, `DcuClientSet` | `ThreadPlay`, `AudioPlayPriorityBuffer`, `AudioPlayPriority` |

## Os/Audio/Play.c

16 funzioni, da `807bae80` a `807bcdbc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807bae80` | `AudioPlayCreateCodecQueues` | 624 | Testi: `AudioCodecReadyQ`, `AudioCodecHandledQ`. Dati: `guiAudioDataOutput`, `hSecondaryAudio` | `PoolAllocEx`, `_tx_queue_create`, `_tx_queue_send` | `ThrAudioProcessing`, `ThrAudioProcessingSecondary` |
| `807bb0f0` | `AudioPlayDestroyCodecQueues` | 300 | Dati: `guiAudioDataOutput`, `hSecondaryAudio` | `PoolFreeEx`, `_tx_queue_delete` | `ThrAudioProcessing`, `ThrAudioProcessingSecondary` |
| `807bb21c` | `AudioFlushCodecBuffers` | 248 |  | `_tx_queue_front_send`, `_tx_queue_send`, `_tx_queue_receive` | `AudioClear`, `ThreadPlay` |
| `807bb314` | `AudioClear` | 100 | Dati: `hSecondaryAudio`, `hCurrentAudio` | `AudioFlushCodecBuffers` | — |
| `807bb378` | `AudioMute` | 152 | Dati: `hSecondaryAudio`, `hCurrentAudio` | `AudioMuteCodec` | `BrowseOnAudio`, `Filter`, `IfAudioMute`, `AudioOpen`, `AudioSwitchSettings` +1 |
| `807bb410` | `ThreadPlay` | 2064 | Testi: `***DumpRaw no buf available!***`, `AUDIO:msg 2`, `Attempted to play audio while in PlayPriority mo…` +1. Dati: `guiAudioDataOutput`, `txAudioEvents`, `uiCodecBufferNextSize` +6 | `IsAudioPlaying`, `_tx_queue_receive`, `CPU_FlushDCacheRegion`, `AudioSwitchCodecBuffers`, `CodecCustomPlayStartStop` +21 | via puntatore: `ThrAudioProcessing` |
| `807bbc20` | `PlayAudioStream` | 1280 | Testi: `XX PLAY Incorrect audio buffer size alignment`, `XX2 PLAY Incorrect audio buffer size alignment`, `FLUSHING not supported!`. Dati: `hSecondaryAudio`, `txAudioEvents` | `AudioInitConvInfo`, `IsAudioPlaying`, `_tx_queue_receive`, `AudioCalcInpSize`, `AudioAlignInputBuffer` +8 | `ThrAudioProcessing`, `ThrAudioProcessingSecondary` |
| `807bc120` | `ThrAudioProcessing` | 252 | Testi: `AudioCodecPlay`. Dati: `txAudioEvents` | `AudioPlayCreateCodecQueues`, `AudioSetPlaying`, `AudioInitFilter`, `OsThreadCreateEx`, `PlayAudioStream` +3 | via puntatore: `AudioPlay` |
| `807bc21c` | `AudioPlay` | 512 | Testi: `AudioProc`, `AudioProc2nd`, `Attempt to play already playing audio`. Dati: `hSecondaryAudio`, `sIsrPlayBufferEnd`, `txAudioEvents` +4 | `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart`, `_tx_isr_register`, `_tx_isr_clear` +4 | `DirectAudioPlayBuffer`, `ApsWavPlay`, `ApsBeep`, `ApsWavPlayPreloadedEx`, `ThreadAvAudioPlayDecoder` +3 |
| `807bc41c` | `AudioPause` | 168 | Dati: `hSecondaryAudio`, `hCurrentAudio` | `AudioMuteCodec` | `BrowseOnAudio`, `IfAudioPause` |
| `807bc4c4` | `AudioResume` | 220 | Dati: `hSecondaryAudio`, `txAudioEvents`, `hCurrentAudio` | `AudioMuteCodec`, `_tx_event_flags_set` | `BrowseOnAudio`, `Filter`, `IfAudioResume` |
| `807bc5a0` | `AudioFlush` | 92 | Dati: `hSecondaryAudio`, `hCurrentAudio` | — | — |
| `807bc5fc` | `AudioPlayPriorityBuffer` | 344 | Dati: `txAudioEvents` | `CPU_FlushDCacheRegion`, `AudioSwitchCodecBuffers`, `_tx_event_flags_get`, `AudioMuteCodec` | `AudioPlayPriority` |
| `807bc754` | `AudioResetHWBuffers` | 272 | Chiama tramite puntatore | `DcuClientStop`, `DcuClientWaitComplete`, `AudioMuteCodec`, `DcuClientSet`, `DcuClientSubmit` +1 | `AudioPlayPriority` |
| `807bc864` | `AudioPlayPriority` | 1368 | Testi: `PlayPriority cannot play, state %d`, `GetCodecBuffer: Invalid mode`, `Audio not opened, cannot play`. Dati: `txAudioEvents`, `uiCodecBufferCurrentSize`, `pbyCodecBufferOriginalAddr` +4 | `Printf_B`, `PoolAllocEx`, `_tx_event_flags_set`, `DcuClientGet`, `AudioResetHWBuffers` +9 | `ApsWavPlayPriority` |
| `807bcdbc` | `ThrAudioProcessingSecondary` | 408 | Dati: `gpsAudioMix`, `hCurrentAudio`, `txAudioEvents` | `AudioSetPlaying`, `AudioPlayCreateCodecQueues`, `PoolAllocEx`, `PlayAudioStream`, `_tx_event_flags_get` +3 | via puntatore: `AudioPlay` |

## Tra Os/Audio/Play.c e Os/Audio/Record.c

10 funzioni, da `807bcf54` a `807bdafc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807bcf54` | `AudioAbortSecondary` | 80 | Dati: `txAudioEvents` | `AudioSetPlaying`, `AudioReleaseQueues`, `_tx_event_flags_set` | `AudioDataProcessing`, `AudioStop` |
| `807bcfa4` | `AudioGetCurrentDirection` | 76 | Testi: `Audio not opened, cannot find direction`. Dati: `hCurrentAudio` | `Printf_B` | — |
| `807bcff0` | `Init` | 8 | Restituisce sempre 1 | — | in tabella: `sCopyProc` |
| `807bcff8` | `Config` | 40 | Dati: `gsCmpParams` | — | in tabella: `sCopyProc` |
| `807bd020` | `CopyBuffers` | 280 | Dati: `gsCmpParams` | `memcpy`, `AudioCfgSrcBufferScanParams`, `AudioCalcSpeed` | in tabella: `sCopyProc` |
| `807bd138` | `AudioStopSecondary` | 156 | Dati: `txAudioEvents` | `_tx_event_flags_set`, `AudioReleaseQueues`, `AudioSetBuffer` | `AudioStop` |
| `807bd1d4` | `AudioStop` | 440 | Testi: `Waiting for PriorityPlay to finish`. Dati: `hSecondaryAudio`, `txAudioEvents`, `hCurrentAudio` | `_tx_event_flags_set`, `AudioSetBuffer`, `AudioReleaseQueues`, `Printf_B`, `_tx_event_flags_get` +3 | `AudioTimeout`, `ApsBeep`, `ApsWavPlayPreloadedEx`, `ApsWavStopRepeat`, `ApsWavDoRecording` +9 |
| `807bd38c` | `IsrRecordBufferEnd` | 208 | Dati: `hCurrentAudio`, `guiCurCodecBufStartTime`, `txAudioEvents` +1 | `_tx_counter_get`, `_tx_event_flags_set` | via puntatore: `AudioRecord` |
| `807bd45c` | `ThreadRecord` | 1696 | Testi: `Recording - wrapping around 1 (%d)`. Dati: `guiCurCodecBufStartTime`, `sVolMeter` | `AudioInitConvInfo`, `AudioMuteCodec`, `_tx_counter_get`, `_tx_event_flags_get`, `_tx_thread_interrupt_control` +15 | via puntatore: `AudioRecord` |
| `807bdafc` | `AudioRecord` | 272 | Testi: `Audio Convertor`. Dati: `sIsrRecordBufferEnd`, `txAudioEvents` | `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart`, `_tx_isr_register`, `_tx_isr_unmask` +3 | `ApsWavDoRecording`, `Filter`, `StillAudioMain`, `AAPreInit` |

## Os/Audio/Record.c

1 funzioni, da `807bdc0c` a `807bdc0c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807bdc0c` | `AudioFreeze` | 296 | Testi: `ZAC codec is not supported.`. Dati: `txAudioEvents` | `_tx_thread_interrupt_control`, `_tx_event_flags_set`, `OsSysHaltEx` | `StillAudioMain`, `AudioStop` |

## Tra Os/Audio/Record.c e Zcam/Zcapture/Capture/StillImageCompress.c

2 funzioni, da `807bdd34` a `807bdd68`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807bdd34` | `CalcMBCV` | 52 |  | — | `StillImageCompressStripStart`, `StillCreateFile` |
| `807bdd68` | `StillShowQuickPreview` | 724 | Dati: `gbStillQPPending` | `LayerGetHandle`, `StillPreviewTerminateQP`, `CaptureGetCaps`, `StillCaptureGetDisplayFrame`, `LayerGetGeometry` +11 | `StillHandleQuickPreview`, `StillCreateFile` |
