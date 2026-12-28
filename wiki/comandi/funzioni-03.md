# Tasti, tocco, movimento e vibrazione: funzioni, parte 3 di 3

[Inizio](../README.md) · [Tasti, tocco, movimento e vibrazione](README.md) · [precedente](funzioni-02.md)

## Vibrazione (Immersion VibeTonz)

217 funzioni, da `808331ec` a `8083de80`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808331ec` | `ImmVibeInitialize` | 128 | Dati: `g_nVibeAPIReferenceCount` | `VibeDriverInitialize`, `VibeAPIInternalGetDevices` | `VTMInitializeAPI` |
| `8083326c` | `ImmVibeTerminate` | 104 | Dati: `g_nVibeAPIReferenceCount` | `VibeDriverTerminate` | `VTMTerminateAPI` |
| `808332d4` | `ImmVibeStopPlayingEffect` | 176 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverStopEffect` | — |
| `80833384` | `ImmVibeStopAllPlayingEffects` | 164 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverStopAllEffects` | `Haptic_Control`, `VTMPlayMagSweepEffect`, `VTMPlayPeriodicEffect`, `VTMPlayTimelineEffect`, `VTMCycleBuiltinEffect` +2 |
| `80833428` | `ImmVibeGetDeviceCount` | 20 | Dati: `g_nVibeAPIReferenceCount`, `g_uiDeviceNumber` | — | `VibeAPIInternalIsValidDeviceIndex`, `VibeAPIInternalGetDeviceIndexByHandle` |
| `8083343c` | `ImmVibeOpenDevice` | 692 | Testi: `Vibe Invalid License Key`, `Invalid License Key`, `alid License Key` +3. Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalIsValidDeviceIndex`, `VibeAPIInternalGenerateNewDeviceHandle`, `VibeDriverOpenDevice`, `VibeDriverCloseDevice`, `memset` | `VTMInitializeAPI` |
| `808336f0` | `ImmVibeCloseDevice` | 320 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeDriverStopAllEffects`, `VibeDriverCloseDevice` | `VTMTerminateAPI` |
| `80833830` | `ImmVibeGetDeviceState` | 136 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalIsValidDeviceIndex`, `VibeDriverGetDeviceState` | — |
| `808338b8` | `ImmVibeGetDeviceCapabilityInt32` | 60 |  | `VibeAPIInternalGetDeviceCapabilities` | `VTMInitializeAPI` |
| `808338f4` | `ImmVibeGetDeviceCapabilityString` | 196 |  | `memset`, `VibeAPIInternalGetDeviceCapabilities`, `strlen`, `strcpy` | — |
| `808339b8` | `ImmVibeGetDeviceCapabilityBool` | 68 | Dati: `g_nVibeAPIReferenceCount` | `VibeAPIInternalIsValidDeviceIndex` | — |
| `808339fc` | `ImmVibePlayPeriodicEffect` | 96 |  | `VibeAPIInternalPlaySimpleEffect` | `VTMPlayPeriodicEffect` |
| `80833a5c` | `ImmVibePlayMagSweepEffect` | 84 |  | `VibeAPIInternalPlaySimpleEffect` | `VTMPlayMagSweepEffect` |
| `80833ab0` | `ImmVibePlayIVTEffectRepeat` | 684 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `GetNumEffects`, `VibeAPIInternalGetDeviceMode`, `VibeDriverStopAllEffects`, `VibeDriverPlayEffect` +2 | `Haptic_Control`, `ImmVibePlayIVTEffect` |
| `80833d5c` | `ImmVibePlayIVTEffect` | 32 | Breve; unica chiamata a `ImmVibePlayIVTEffectRepeat` | `ImmVibePlayIVTEffectRepeat` | `VTMPlayTimelineEffect`, `VTMCycleBuiltinEffect` |
| `80833d7c` | `ImmVibeGetDevicePropertyBool` | 52 |  | `VibeAPIInternalGetDeviceProperty` | — |
| `80833db0` | `ImmVibeGetDevicePropertyInt32` | 64 |  | `VibeAPIInternalGetDeviceProperty` | — |
| `80833df0` | `ImmVibeGetDevicePropertyString` | 36 |  | `VibeAPIInternalGetDeviceProperty` | — |
| `80833e14` | `ImmVibeSetDevicePropertyBool` | 60 |  | `VibeAPIInternalSetDeviceProperty` | — |
| `80833e50` | `ImmVibeSetDevicePropertyInt32` | 92 |  | `VibeAPIInternalSetDeviceProperty` | `Haptic_Control` |
| `80833eac` | `ImmVibeSetDevicePropertyString` | 112 |  | `strlen`, `VibeAPIInternalSetDeviceProperty` | `VTMInitializeAPI` |
| `80833f1c` | `ImmVibeModifyPlayingPeriodicEffect` | 96 |  | `VibeAPIInternalModifySimpleEffect` | `VTMModifyMagnitude`, `VTMModifyFrequency`, `VTMCycleStyle` |
| `80833f7c` | `ImmVibeModifyPlayingMagSweepEffect` | 92 |  | `VibeAPIInternalModifySimpleEffect` | `VTMModifyMagnitude`, `VTMCycleStyle` |
| `80833fd8` | `ImmVibeSaveIVTFile` | 116 | Dati: `g_nVibeAPIReferenceCount` | `GetIVTSize`, `ImmVibeSPI_IVTFile_Save` | — |
| `8083404c` | `ImmVibeDeleteIVTFile` | 36 | Dati: `g_nVibeAPIReferenceCount` | `ImmVibeSPI_IVTFile_Delete` | — |
| `80834070` | `ImmVibeGetDeviceKernelParameter` | 296 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalIsValidDeviceIndex`, `VibeDriverGetDeviceKernelParameter`, `VibeGetKernelParameterType` | — |
| `80834198` | `ImmVibeSetDeviceKernelParameter` | 160 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalIsValidDeviceIndex`, `IsValidKernelParameter`, `VibeDriverSetDeviceKernelParameter` | — |
| `80834238` | `ImmVibeDownloadIVTData` | 108 | Dati: `g_nVibeAPIReferenceCount` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeDriverDownloadIVTData` | — |
| `808342a4` | `ImmVibeCreateStreamingEffect` | 240 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverCreateStreamingEffect` | — |
| `80834394` | `ImmVibeDestroyStreamingEffect` | 192 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverDestroyStreamingEffect` | — |
| `80834454` | `ImmVibePlayStreamingSampleWithOffset` | 560 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverPlayStreamingSample`, `VibeDriverStopAllEffects`, `VibeOSGetTimeMs` +1 | `ImmVibePlayStreamingSample` |
| `80834684` | `ImmVibePlayStreamingSample` | 28 | Breve; unica chiamata a `ImmVibePlayStreamingSampleWithOffset` | `ImmVibePlayStreamingSampleWithOffset` | — |
| `808346a0` | `ImmVibePausePlayingEffect` | 192 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverPausePlayingEffect` | — |
| `80834760` | `ImmVibeResumePausedEffect` | 552 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverGetEffectState`, `VibeDriverStopAllEffects`, `VibeDriverResumePausedEffect` +2 | — |
| `80834988` | `ImmVibeGetEffectState` | 220 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeDriverGetEffectState` | — |
| `80834a64` | `VibeAPIInternalGetDevices` | 136 | Dati: `g_uiDeviceNumber`, `g_DeviceList` | `VibeDriverGetNumDevices`, `VibeDriverGetDeviceCapabilities` | `ImmVibeInitialize` |
| `80834aec` | `VibeAPIInternalGenerateNewDeviceHandle` | 72 | Dati: `g_uiNewDeviceID` | — | `ImmVibeOpenDevice` |
| `80834b34` | `VibeAPIInternalIsValidDeviceIndex` | 64 |  | `ImmVibeGetDeviceCount` | `ImmVibeOpenDevice`, `ImmVibeGetDeviceState`, `ImmVibeGetDeviceCapabilityBool`, `ImmVibeGetDeviceKernelParameter`, `ImmVibeSetDeviceKernelParameter` +1 |
| `80834b74` | `VibeAPIInternalGetDeviceIndexByHandle` | 244 | Dati: `g_DeviceList` | `ImmVibeGetDeviceCount` | `ImmVibeStopPlayingEffect`, `ImmVibeStopAllPlayingEffects`, `ImmVibeCloseDevice`, `ImmVibePlayIVTEffectRepeat`, `ImmVibeDownloadIVTData` +11 |
| `80834c68` | `VibeAPIInternalGetDeviceMode` | 92 | Dati: `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle` | `ImmVibeStopPlayingEffect`, `ImmVibeStopAllPlayingEffects`, `ImmVibePlayIVTEffectRepeat`, `ImmVibeCreateStreamingEffect`, `ImmVibeDestroyStreamingEffect` +8 |
| `80834cc4` | `VibeAPIInternalValidateVibeEffectDefinition` | 632 | Dati: `g_DeviceList` | — | `VibeAPIInternalPlaySimpleEffect`, `VibeAPIInternalModifySimpleEffect` |
| `80834f3c` | `VibeAPIInternalGetDeviceCapabilities` | 752 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalIsValidDeviceIndex`, `strcpy` | `ImmVibeGetDeviceCapabilityInt32`, `ImmVibeGetDeviceCapabilityString` |
| `8083522c` | `VibeAPIInternalSetDeviceProperty` | 900 | Dati: `g_nVibeAPIReferenceCount`, `g_PlatformConfigKey`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `strncpy`, `Square8BitCipher_Check16`, `VibeDriverSetControl` +1 | `ImmVibeSetDevicePropertyBool`, `ImmVibeSetDevicePropertyInt32`, `ImmVibeSetDevicePropertyString` |
| `808355b0` | `VibeAPIInternalGetDeviceProperty` | 400 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode` | `ImmVibeGetDevicePropertyBool`, `ImmVibeGetDevicePropertyInt32`, `ImmVibeGetDevicePropertyString` |
| `80835740` | `VibeAPIInternalPlaySimpleEffect` | 604 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalGetDeviceMode`, `VibeAPIInternalValidateVibeEffectDefini…`, `VibeDriverPlayBasisEffect`, `VibeDriverStopAllEffects` +2 | `ImmVibePlayPeriodicEffect`, `ImmVibePlayMagSweepEffect` |
| `8083599c` | `VibeAPIInternalModifySimpleEffect` | 228 | Dati: `g_nVibeAPIReferenceCount`, `g_DeviceList` | `VibeAPIInternalGetDeviceIndexByHandle`, `VibeAPIInternalValidateVibeEffectDefini…`, `VibeAPIInternalGetDeviceMode`, `VibeDriverModifyBasisEffect` | `ImmVibeModifyPlayingPeriodicEffect`, `ImmVibeModifyPlayingMagSweepEffect` |
| `80835a80` | `s_xtime` | 28 |  | — | `s_theta`, `s_keysched` |
| `80835a9c` | `s_theta` | 352 |  | `s_xtime` | `Square8BitCipher_Make16` |
| `80835bfc` | `s_gamma` | 52 | Dati: `S_GAMMA` | — | `Square8BitCipher_Make16` |
| `80835c30` | `s_pi` | 100 |  | — | `Square8BitCipher_Make16` |
| `80835c94` | `s_sigma` | 52 |  | — | `Square8BitCipher_Make16` |
| `80835cc8` | `s_keysched` | 272 |  | `s_xtime` | `Square8BitCipher_Make16` |
| `80835dd8` | `Square8BitCipher_Make16` | 348 | Testi: `ZYXWVUTSRQPNMLKJHGFEDCBA23456789` | `s_theta`, `s_sigma`, `s_gamma`, `s_pi`, `s_keysched` | `Square8BitCipher_Check16` |
| `80835f34` | `Square8BitCipher_Check16` | 104 |  | `Square8BitCipher_Make16` | `VibeAPIInternalSetDeviceProperty` |
| `80835f9c` | `GetIVTHeader` | 8 |  | — | `GetNumEffects`, `GetStorageBlockSize`, `GetNameBlockSize`, `GetStorageBlock` |
| `80835fa4` | `GetNumEffects` | 56 |  | `GetIVTHeader` | `ImmVibePlayIVTEffectRepeat`, `IsEmpty`, `GetStorageDataSubBlock`, `GetNameDataSubBlock`, `GetEffectStorage` +1 |
| `80835fdc` | `IsEmpty` | 40 |  | `GetNumEffects` | `GetStorageBlockSize`, `GetNameBlockSize`, `GetStorageBlock`, `GetStorageDataSubBlock`, `GetNameBlock` +2 |
| `80836004` | `GetStorageBlockSize` | 80 |  | `IsEmpty`, `GetIVTHeader` | `GetNameBlock` |
| `80836054` | `GetNameBlockSize` | 80 |  | `IsEmpty`, `GetIVTHeader` | `HasNameBlock` |
| `808360a4` | `HasNameBlock` | 32 | Breve; unica chiamata a `GetNameBlockSize` | `GetNameBlockSize` | `GetEffectNameData` |
| `808360c4` | `GetStorageBlock` | 64 |  | `IsEmpty`, `GetIVTHeader` | `GetStorageOffsetSubBlock`, `GetNameBlock` |
| `80836104` | `GetStorageOffsetSubBlock` | 8 | Breve; unica chiamata a `GetStorageBlock` | `GetStorageBlock` | `GetStorageDataSubBlock`, `GetEffectStorage` |
| `8083610c` | `GetStorageDataSubBlock` | 88 |  | `IsEmpty`, `GetStorageOffsetSubBlock`, `GetNumEffects` | `GetEffectStorage`, `IsValidIVTAddress` |
| `80836164` | `GetNameBlock` | 84 |  | `IsEmpty`, `GetStorageBlock`, `GetStorageBlockSize` | `GetNameOffsetSubBlock` |
| `808361b8` | `GetNameOffsetSubBlock` | 8 | Breve; unica chiamata a `GetNameBlock` | `GetNameBlock` | `GetNameDataSubBlock`, `GetEffectNameData` |
| `808361c0` | `GetNameDataSubBlock` | 88 |  | `IsEmpty`, `GetNameOffsetSubBlock`, `GetNumEffects` | `GetEffectNameData` |
| `80836218` | `GetEffectStorage` | 144 |  | `IsEmpty`, `GetNumEffects`, `GetStorageDataSubBlock`, `GetStorageOffsetSubBlock` | — |
| `808362a8` | `GetEffectNameData` | 120 |  | `HasNameBlock`, `GetNameDataSubBlock`, `GetNameOffsetSubBlock` | — |
| `80836320` | `IsValidIVTAddress` | 132 |  | `GetNumEffects`, `GetStorageDataSubBlock` | — |
| `808363a4` | `ConvertEffectDefinition` | 752 |  | `VibeIVTSetPeriodicModifier`, `VibeIVTSetPeriodic` | `VibeDriverModifyBasisEffect`, `VibeDriverPlayBasisEffect` |
| `80836694` | `ExtractEnvelopeFromPacket` | 160 |  | `VibeIVTGetPeriodicModifier` | — |
| `80836734` | `ExtractEffectDefinitionFromPacket` | 492 |  | `VibeIVTGetPeriodic` | — |
| `80836920` | `GetIVTSize` | 44 |  | — | `ImmVibeSaveIVTFile`, `VibeDriverPlayEffect` |
| `8083694c` | `TimelineDurationProcessEvent` | 756 |  | `VibeIVTGetEffectID`, `VibeIVTGetTimeOffset`, `VibeIVTGetCount`, `VibeIVTGetFreqPer`, `VibeIVTGetMagnitude` +1 | `GetIVTEffectDuration` |
| `80836c40` | `TimelineDurationProcessRepeatInStack` | 132 |  | — | `GetIVTEffectDuration` |
| `80836cc4` | `GetIVTEffectDuration` | 540 |  | `memset`, `TimelineDurationProcessEvent`, `TimelineDurationProcessRepeatInStack`, `VibeIVTGetEventTimeOffset` | — |
| `80836ee0` | `VibeIVTGetPeriodic` | 216 |  | — | `ExtractEffectDefinitionFromPacket` |
| `80836fb8` | `VibeIVTGetPeriodicModifier` | 112 |  | — | `ExtractEnvelopeFromPacket` |
| `80837028` | `VibeIVTSetPeriodic` | 140 |  | — | `ConvertEffectDefinition` |
| `808370b4` | `VibeIVTSetPeriodicModifier` | 136 |  | — | `ConvertEffectDefinition` |
| `8083713c` | `VibeIVTSetControlEffect` | 20 |  | — | `bepInternalSendControlEffect` |
| `80837150` | `VibeIVTGetEffectID` | 72 |  | — | `TimelineDurationProcessEvent`, `VibeIVTGetLaunchPlaybackEventTimeOffset`, `VibeIVTGetLaunchPlayback`, `hpeInternalProcessEvent` |
| `80837198` | `VibeIVTGetTimeOffset` | 128 |  | — | `TimelineDurationProcessEvent`, `VibeIVTGetLaunchPlaybackEventTimeOffset`, `VibeIVTGetRepeatBarEventTimeOffset`, `VibeIVTGetLaunchPlayback`, `VibeIVTGetRepeatBar` +1 |
| `80837218` | `VibeIVTGetCount` | 48 |  | — | `TimelineDurationProcessEvent`, `VibeIVTGetRepeatBar`, `hpeInternalProcessEvent` |
| `80837248` | `VibeIVTGetDuration` | 60 |  | — | `TimelineDurationProcessEvent`, `VibeIVTGetOverrides`, `hpeInternalProcessEvent` |
| `80837284` | `VibeIVTGetMagnitude` | 48 |  | — | `TimelineDurationProcessEvent`, `VibeIVTGetOverrides`, `hpeInternalProcessEvent` |
| `808372b4` | `VibeIVTGetFreqPer` | 60 |  | — | `TimelineDurationProcessEvent`, `VibeIVTGetOverrides`, `hpeInternalProcessEvent` |
| `808372f0` | `VibeIVTGetOverrides` | 312 |  | `VibeIVTGetFreqPer`, `VibeIVTGetMagnitude`, `VibeIVTGetDuration` | `VibeIVTGetLaunchPlayback` |
| `80837428` | `VibeIVTGetLaunchPlaybackEventTimeOffset` | 48 |  | `VibeIVTGetEffectID`, `VibeIVTGetTimeOffset` | `VibeIVTGetEventTimeOffset` |
| `80837458` | `VibeIVTGetRepeatBarEventTimeOffset` | 12 | Breve; unica chiamata a `VibeIVTGetTimeOffset` | `VibeIVTGetTimeOffset` | `VibeIVTGetEventTimeOffset` |
| `80837464` | `VibeIVTGetEventTimeOffset` | 48 |  | `VibeIVTGetRepeatBarEventTimeOffset`, `VibeIVTGetLaunchPlaybackEventTimeOffset` | `GetIVTEffectDuration`, `hpeInternalGetEventTime` |
| `80837494` | `VibeIVTGetLaunchPlayback` | 152 |  | `VibeIVTGetEffectID`, `VibeIVTGetTimeOffset`, `VibeIVTGetOverrides` | — |
| `8083752c` | `VibeIVTGetRepeatBar` | 132 |  | `VibeIVTGetTimeOffset`, `VibeIVTGetCount` | — |
| `808375b0` | `VibeDriverEnableAmp` | 68 |  | `VibeDFFGetDeviceState`, `VibeDFFSetDeviceState` | `VibeDriverPlayBasisEffect`, `VibeDriverPlayEffect`, `VibeDriverPlayStreamingSample`, `VibeDriverResumePausedEffect` |
| `808375f4` | `VibeDriverDisableAmp` | 72 |  | `VibeDFFGetDeviceState`, `VibeDFFSetDeviceState` | `VibeDriverUpdateMutex`, `VibeDriverPlayBasisEffect`, `VibeDriverPlayEffect`, `VibeDriverPlayStreamingSample`, `VibeDriverResumePausedEffect` |
| `8083763c` | `VibeDriverInitialize` | 1004 | Testi: `ImmVibeMutex`. Dati: `g_hVibeDriverMutex`, `g_aBepPausedEffectSlots`, `g_SPEDeviceEffectContextList` +9 | `VibeOSCreateMutex`, `VibeOSAcquireMutex`, `VibeDFFInitialize`, `VibeHKInit`, `bepInit` +10 | `ImmVibeInitialize` |
| `80837a2c` | `VibeDriverTerminate` | 348 | Dati: `g_bVibeDriverInitialized`, `g_hVibeDriverMutex`, `g_hVibeDriverTimer` +1 | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeHPEStopAllEffects`, `VibeSPEStopAllEffects`, `bepTerminateDevice` +8 | `ImmVibeTerminate` |
| `80837b88` | `VibeDriverModifyBasisEffect` | 208 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `memset`, `VibeOSAcquireMutex`, `ConvertEffectDefinition`, `VibeOSGetTimeMs`, `bepModifyEffect` +1 | `VibeAPIInternalModifySimpleEffect` |
| `80837c58` | `VibeDriverStopEffect` | 416 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeOSReleaseMutex`, `VibeSPEStopEffect`, `bepStopEffect` +1 | `ImmVibeStopPlayingEffect` |
| `80837df8` | `VibeDriverStopAllEffects` | 444 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeHPEStopAllEffects`, `VibeSPEStopAllEffects`, `bepStopAllEffects` +1 | `ImmVibeStopAllPlayingEffects`, `ImmVibeCloseDevice`, `ImmVibePlayIVTEffectRepeat`, `ImmVibePlayStreamingSampleWithOffset`, `ImmVibeResumePausedEffect` +1 |
| `80837fb4` | `VibeDriverCloseDevice` | 148 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSAcquireMutex`, `bepTerminateDevice`, `VibeDFFCloseDevice`, `VibeOSReleaseMutex` | `ImmVibeOpenDevice`, `ImmVibeCloseDevice` |
| `80838048` | `VibeDriverGetDeviceCapabilities` | 108 | Dati: `g_hVibeDriverMutex` | `memset`, `VibeOSAcquireMutex`, `VibeDFFGetDeviceCapabilities`, `VibeOSReleaseMutex` | `VibeAPIInternalGetDevices` |
| `808380b4` | `VibeDriverGetDeviceState` | 96 | Dati: `g_hVibeDriverMutex` | `VibeOSAcquireMutex`, `VibeDFFGetDeviceState`, `VibeOSReleaseMutex` | `ImmVibeGetDeviceState` |
| `80838114` | `VibeDriverGetNumDevices` | 72 | Dati: `g_hVibeDriverMutex` | `VibeOSAcquireMutex`, `VibeDFFGetNumDevices`, `VibeOSReleaseMutex` | `VibeAPIInternalGetDevices` |
| `8083815c` | `VibeDriverUpdateMutex` | 1740 | Dati: `g_DriverDeviceList`, `g_IVTBuffer`, `g_hVibeDriverTimer` | `VibeOSGetTimeMs`, `VibeDFFGetNumDevices`, `VibeHPEIsPlaying`, `VibeDFFSendComputedForceOutput`, `bepIsPlaying` +11 | `VibeDriverPlayBasisEffect`, `VibeDriverPlayEffect`, `VibeDriverUpdate`, `VibeDriverPlayStreamingSample`, `VibeDriverResumePausedEffect` |
| `80838828` | `VibeDriverPlayBasisEffect` | 352 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList`, `g_hVibeDriverTimer` | `memset`, `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `ConvertEffectDefinition`, `bepPlayEffect` +5 | `VibeAPIInternalPlaySimpleEffect` |
| `8083898c` | `VibeDriverPlayEffect` | 556 | Dati: `g_hVibeDriverMutex`, `g_IVTBuffer`, `g_DriverDeviceList` +1 | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `GetIVTSize`, `memcpy`, `VibeOSReleaseMutex` +6 | `ImmVibePlayIVTEffectRepeat` |
| `80838bbc` | `VibeDriverUpdate` | 124 | Dati: `g_hVibeDriverMutex`, `g_bVibeDriverInitialized` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeOSReleaseMutex`, `VibeDriverUpdateMutex` | `TX_TimerProc` |
| `80838c38` | `VibeDriverIsEffectPlaying` | 188 | Dati: `g_DriverDeviceList` | `bepIsPlaying`, `VibeHPEIsPlaying`, `VibeSPEIsPlaying` | `ImmVibePlayIVTEffectRepeat`, `ImmVibePlayStreamingSampleWithOffset`, `ImmVibeResumePausedEffect`, `VibeAPIInternalPlaySimpleEffect` |
| `80838cf4` | `VibeDriverSetControl` | 104 | Dati: `msg.1` | `VibeHKHandleMessage` | `VibeAPIInternalSetDeviceProperty`, `VibeDriverOpenDevice`, `VibeDriverSetDeviceKernelParameter` |
| `80838d5c` | `VibeDriverOpenDevice` | 408 | Dati: `g_DriverDeviceList`, `g_hVibeDriverMutex` | `VibeOSAcquireMutex`, `VibeDFFOpenDevice`, `VibeOSReleaseMutex`, `VibeDriverSetControl` | `ImmVibeOpenDevice` |
| `80838ef4` | `VibeDriverGetControl` | 148 | Dati: `msg.0` | `VibeHKHandleMessage` | `VibeDriverGetDeviceKernelParameter` |
| `80838f88` | `VibeDriverSetDeviceKernelParameter` | 64 |  | `VibeDriverSetControl` | `ImmVibeSetDeviceKernelParameter` |
| `80838fc8` | `VibeDriverGetDeviceKernelParameter` | 108 |  | `VibeDriverGetControl` | `ImmVibeGetDeviceKernelParameter` |
| `80839034` | `VibeDriverDownloadIVTData` | 8 | Restituisce sempre 0 | — | `ImmVibeDownloadIVTData` |
| `8083903c` | `VibeDriverPlayStreamingSample` | 292 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList`, `g_hVibeDriverTimer` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeSPEPlayEffect`, `VibeOSReleaseMutex`, `VibeDriverEnableAmp` +3 | `ImmVibePlayStreamingSampleWithOffset` |
| `80839164` | `VibeDriverCreateStreamingEffect` | 128 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSAcquireMutex`, `VibeSPECreateEffect`, `VibeOSReleaseMutex` | `ImmVibeCreateStreamingEffect` |
| `808391e4` | `VibeDriverDestroyStreamingEffect` | 140 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeSPEDestroyEffect`, `VibeOSReleaseMutex` | `ImmVibeDestroyStreamingEffect` |
| `80839270` | `VibeDriverPausePlayingEffect` | 576 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeOSReleaseMutex`, `VibeSPEPausePlayingEffect`, `bepStopEffect` +2 | `ImmVibePausePlayingEffect` |
| `808394b4` | `VibeDriverResumePausedEffect` | 616 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList`, `g_hVibeDriverTimer` | `VibeOSGetTimeMs`, `VibeOSAcquireMutex`, `VibeOSReleaseMutex`, `VibeSPEResumePausedEffect`, `VibeDriverEnableAmp` +5 | `ImmVibeResumePausedEffect` |
| `8083971c` | `VibeDriverGetEffectState` | 392 | Dati: `g_hVibeDriverMutex`, `g_DriverDeviceList` | `VibeOSAcquireMutex`, `VibeOSReleaseMutex`, `VibeSPEGetEffectState`, `bepGetEffectState`, `VibeHPEGetEffectState` | `ImmVibeResumePausedEffect`, `ImmVibeGetEffectState` |
| `808398a4` | `VibeDFFOpenDevice` | 16 |  | — | `VibeDriverOpenDevice` |
| `808398b4` | `VibeDFFCloseDevice` | 8 | Restituisce sempre 0 | — | `VibeDriverCloseDevice` |
| `808398bc` | `VibeDFFSendComputedForceOutput` | 12 | Breve; unica chiamata a `ImmVibeSPI_ForceOut_Set` | `ImmVibeSPI_ForceOut_Set` | `VibeDriverUpdateMutex`, `VibeDFFResetForce` |
| `808398c8` | `VibeDFFModifyEffect` | 8 | Restituisce sempre 0 | — | — |
| `808398d0` | `VibeDFFPlayEffect` | 8 | Restituisce sempre 0 | — | — |
| `808398d8` | `VibeDFFStopEffect` | 8 | Restituisce sempre 0 | — | — |
| `808398e0` | `VibeDFFGetDeviceCapabilities` | 232 | Testi: `Generic Device` | `memset`, `ImmVibeSPI_Device_GetName`, `strcpy` | `VibeDriverGetDeviceCapabilities` |
| `808399c8` | `VibeDFFGetDeviceState` | 16 | Dati: `g_nDevState` | — | `VibeDriverEnableAmp`, `VibeDriverDisableAmp`, `VibeDriverGetDeviceState` |
| `808399d8` | `VibeDFFSetDeviceState` | 60 | Dati: `g_nDevState` | `ImmVibeSPI_ForceOut_AmpEnable`, `ImmVibeSPI_ForceOut_AmpDisable` | `VibeDriverEnableAmp`, `VibeDriverDisableAmp` |
| `80839a14` | `VibeDFFGetNumDevices` | 8 | Restituisce sempre 1 | — | `VibeDriverGetNumDevices`, `VibeDriverUpdateMutex` |
| `80839a1c` | `VibeDFFInitialize` | 8 | Breve; unica chiamata a `ImmVibeSPI_ForceOut_Initialize` | `ImmVibeSPI_ForceOut_Initialize` | `VibeDriverInitialize` |
| `80839a24` | `VibeDFFTerminate` | 8 | Breve; unica chiamata a `ImmVibeSPI_ForceOut_Terminate` | `ImmVibeSPI_ForceOut_Terminate` | `VibeDriverInitialize`, `VibeDriverTerminate` |
| `80839a2c` | `VibeDFFResetForce` | 12 | Breve; unica chiamata a `VibeDFFSendComputedForceOutput` | `VibeDFFSendComputedForceOutput` | `VibeDriverUpdateMutex` |
| `80839a38` | `VibeHKInit` | 40 | Breve; unica chiamata a `hkInit` | `hkInit` | `VibeDriverInitialize` |
| `80839a60` | `VibeHKEnd` | 40 | Breve; unica chiamata a `hkEnd` | `hkEnd` | `VibeDriverInitialize`, `VibeDriverTerminate` |
| `80839a88` | `VibeHKHandleMessage` | 40 | Breve; unica chiamata a `hkHandleMessage` | `hkHandleMessage` | `VibeDriverSetControl`, `VibeDriverGetControl`, `bepInternalSendControlEffect`, `bepInternalSendEffect` |
| `80839ab0` | `VibeHKComputeForce` | 40 | Breve; unica chiamata a `hkComputeForce` | `hkComputeForce` | `VibeDriverUpdateMutex` |
| `80839ad8` | `VibeHKDone` | 8 | Restituisce sempre 0 | — | — |
| `80839ae0` | `VibeHKRemainingTime` | 32 | Breve; unica chiamata a `hkKernelEffRemainingTime` | `hkKernelEffRemainingTime` | `bepPlayEffect`, `bepModifyEffect`, `bepPausePlayingEffect`, `bepGetEffectState`, `bepResumePausedEffect` +1 |
| `80839b00` | `VibeHPEInitialize` | 8 | Restituisce sempre 0 | — | `VibeDriverInitialize` |
| `80839b08` | `VibeHPETerminate` | 8 | Restituisce sempre 0 | — | `VibeDriverInitialize`, `VibeDriverTerminate` |
| `80839b10` | `VibeHPEGetEffectState` | 64 |  | — | `VibeDriverGetEffectState` |
| `80839b50` | `VibeHPEStopEffect` | 280 |  | `bepStopEffect`, `hpeInternalStopEffect` | `VibeDriverStopEffect`, `VibeHPEResumePausedEffect`, `VibeHPEPausePlayingEffect`, `VibeHPEPlayEffect`, `VibeHPEStopAllEffects` |
| `80839c68` | `VibeHPEResumePausedEffect` | 388 |  | `bepResumePausedEffect`, `VibeHPEStopEffect` | `VibeDriverResumePausedEffect` |
| `80839dec` | `VibeHPEPausePlayingEffect` | 392 |  | `bepPausePlayingEffect`, `VibeHPEStopEffect` | `VibeDriverPausePlayingEffect` |
| `80839f74` | `VibeHPEPlayEffect` | 316 |  | `hpeInternalPlayEffect`, `VibeHPEStopEffect` | `VibeDriverUpdateMutex`, `VibeDriverPlayEffect` |
| `8083a0b0` | `VibeHPEStopAllEffects` | 280 |  | `VibeHPEStopEffect` | `VibeDriverTerminate`, `VibeDriverStopAllEffects` |
| `8083a1c8` | `VibeHPEUpdate` | 412 |  | `hpeInternalProcessEvent`, `hpeInternalGetEventTime`, `hpeInternalGetRepeatInStackTime`, `hpeInternalProcessRepeatInStack`, `bepGetEffectState` | `VibeDriverUpdateMutex` |
| `8083a364` | `VibeHPEIsPlaying` | 92 |  | — | `VibeDriverUpdateMutex`, `VibeDriverIsEffectPlaying` |
| `8083a3c4` | `hpeInternalGetEventTime` | 8 | Breve; unica chiamata a `VibeIVTGetEventTimeOffset` | `VibeIVTGetEventTimeOffset` | `VibeHPEUpdate`, `hpeInternalPlayEffect` |
| `8083a3cc` | `hpeInternalGetRepeatInStackTime` | 40 |  | — | `VibeHPEUpdate`, `hpeInternalPlayEffect` |
| `8083a3f4` | `hpeInternalProcessEvent` | 484 |  | `VibeIVTGetTimeOffset`, `VibeIVTGetCount`, `VibeIVTGetEffectID`, `VibeIVTGetDuration`, `VibeIVTGetFreqPer` +1 | `VibeHPEUpdate` |
| `8083a5d8` | `hpeInternalProcessRepeatInStack` | 116 |  | — | `VibeHPEUpdate` |
| `8083a64c` | `hpeInternalPlayEffect` | 336 | Dati: `g_nHpeEffectID` | `hpeInternalGetEventTime`, `hpeInternalGetRepeatInStackTime` | `VibeHPEPlayEffect` |
| `8083a79c` | `hpeInternalStopEffect` | 20 |  | — | `VibeHPEStopEffect` |
| `8083a7b0` | `VibeSPEInitialize` | 8 | Restituisce sempre 0 | — | `VibeDriverInitialize` |
| `8083a7b8` | `VibeSPETerminate` | 8 | Restituisce sempre 0 | — | `VibeDriverTerminate` |
| `8083a7c0` | `VibeSPECreateEffect` | 184 | Dati: `g_nSPEEffectID` | — | `VibeDriverCreateStreamingEffect` |
| `8083a878` | `VibeSPEGetEffectState` | 64 |  | — | `VibeDriverGetEffectState` |
| `8083a8b8` | `VibeSPEStopEffect` | 316 |  | `speInternalStopEffect`, `bepStopEffect` | `VibeDriverStopEffect`, `VibeSPEResumePausedEffect`, `VibeSPEPausePlayingEffect`, `VibeSPEPlayEffect`, `VibeSPEDestroyEffect` +1 |
| `8083a9f4` | `VibeSPEResumePausedEffect` | 384 |  | `bepResumePausedEffect`, `VibeSPEStopEffect` | `VibeDriverResumePausedEffect` |
| `8083ab74` | `VibeSPEPausePlayingEffect` | 448 |  | `bepPausePlayingEffect`, `VibeSPEStopEffect` | `VibeDriverPausePlayingEffect` |
| `8083ad34` | `VibeSPEPlayEffect` | 376 |  | `speInternalPlayEffect`, `VibeSPEStopEffect` | `VibeDriverPlayStreamingSample` |
| `8083aeac` | `VibeSPEDestroyEffect` | 104 |  | `VibeSPEStopEffect` | `VibeDriverDestroyStreamingEffect`, `VibeSPEStopAllEffects` |
| `8083af14` | `VibeSPEStopAllEffects` | 316 |  | `VibeSPEDestroyEffect`, `VibeSPEStopEffect` | `VibeDriverTerminate`, `VibeDriverStopAllEffects` |
| `8083b050` | `VibeSPEUpdate` | 388 |  | `speInternalProcessEvent`, `bepGetEffectState` | `VibeDriverUpdateMutex` |
| `8083b1d8` | `VibeSPEIsPlaying` | 56 |  | — | `VibeDriverUpdateMutex`, `VibeDriverIsEffectPlaying` |
| `8083b210` | `speInternalProcessEvent` | 316 |  | — | `VibeSPEUpdate` |
| `8083b34c` | `speInternalPlayEffect` | 952 |  | — | `VibeSPEPlayEffect` |
| `8083b704` | `speInternalStopEffect` | 68 |  | `memset` | `VibeSPEStopEffect` |
| `8083b748` | `VibeGetKernelParameterType` | 64 | Chiama tramite puntatore | — | `ImmVibeGetDeviceKernelParameter`, `IsValidKernelParameter` |
| `8083b788` | `IsValidKernelParameter` | 208 |  | `VibeGetKernelParameterType` | `ImmVibeSetDeviceKernelParameter` |
| `8083b858` | `hkInit` | 68 | Dati: `hkForce`, `hkInitialized` | `fgenInit`, `fmgrInit` | `VibeHKInit` |
| `8083b89c` | `hkEnd` | 44 | Dati: `hkInitialized`, `hkForce` | `fgenEnd`, `fmgrDeleteAll` | `VibeHKEnd` |
| `8083b8c8` | `hkComputeForce` | 60 | Dati: `hkInitialized`, `fgenWrkFrc`, `hkForce` | `fgenUpdate` | `VibeHKComputeForce` |
| `8083b904` | `hkHandleMessage` | 48 | Dati: `hkInitialized` | — | `VibeHKHandleMessage` |
| `8083b934` | `hkKernelEffRemainingTime` | 132 | Dati: `hkInitialized`, `fmgrEffects`, `fmgrPausedEffects` | `fgenIsEffectPlaying` | `VibeHKRemainingTime` |
| `8083b9b8` | `bepInit` | 8 | Restituisce sempre 0 | — | `VibeDriverInitialize` |
| `8083b9c0` | `bepInitializeDevice` | 64 |  | — | `VibeDriverInitialize` |
| `8083ba00` | `bepGetEffectSlot` | 108 |  | — | `bepModifyEffect`, `bepPausePlayingEffect`, `bepGetEffectState`, `bepStopEffect` |
| `8083ba6c` | `bepGetPausedEffectSlot` | 108 |  | — | `bepModifyEffect`, `bepPausePlayingEffect`, `bepGetEffectState`, `bepResumePausedEffect`, `bepStopEffect` |
| `8083bad8` | `bepEnd` | 8 | Restituisce sempre 0 | — | `VibeDriverInitialize`, `VibeDriverTerminate` |
| `8083bae0` | `bepPlayEffect` | 588 |  | `VibeHKRemainingTime`, `bepInternalGetApproximateTimeEnd`, `bepInternalCanPreempt`, `bepInternalStopEffect`, `bepInternalPlayEffect` | `VibeDriverUpdateMutex`, `VibeDriverPlayBasisEffect`, `VibeDriverPlayEffect` |
| `8083bd2c` | `bepModifyEffect` | 356 |  | `bepGetEffectSlot`, `VibeHKRemainingTime`, `bepInternalSendEffect`, `bepGetPausedEffectSlot` | `VibeDriverModifyBasisEffect` |
| `8083be90` | `bepPausePlayingEffect` | 188 |  | `bepGetEffectSlot`, `VibeHKRemainingTime`, `bepInternalPausePlayingEffect`, `bepGetPausedEffectSlot` | `VibeDriverPausePlayingEffect`, `VibeHPEPausePlayingEffect`, `VibeSPEPausePlayingEffect` |
| `8083bf4c` | `bepGetEffectState` | 168 |  | `bepGetEffectSlot`, `VibeHKRemainingTime`, `bepGetPausedEffectSlot` | `VibeDriverGetEffectState`, `VibeHPEUpdate`, `VibeSPEUpdate`, `bepResumePausedEffect` |
| `8083bff4` | `bepStopAllEffects` | 316 |  | `bepInternalStopPausedEffect`, `bepInternalStopEffect` | `VibeDriverStopAllEffects`, `bepTerminateDevice` |
| `8083c130` | `bepTerminateDevice` | 108 |  | `bepStopAllEffects` | `VibeDriverInitialize`, `VibeDriverTerminate`, `VibeDriverCloseDevice` |
| `8083c19c` | `bepResumePausedEffect` | 568 |  | `bepGetEffectState`, `VibeHKRemainingTime`, `bepGetPausedEffectSlot`, `bepInternalCanPreempt`, `bepInternalStopEffect` +2 | `VibeDriverResumePausedEffect`, `VibeHPEResumePausedEffect`, `VibeSPEResumePausedEffect` |
| `8083c3d4` | `bepStopEffect` | 144 |  | `bepGetEffectSlot`, `bepInternalStopEffect`, `bepGetPausedEffectSlot`, `bepInternalStopPausedEffect` | `VibeDriverStopEffect`, `VibeDriverUpdateMutex`, `VibeDriverPausePlayingEffect`, `VibeHPEStopEffect`, `VibeSPEStopEffect` |
| `8083c464` | `bepIsPlaying` | 180 |  | `VibeHKRemainingTime` | `VibeDriverUpdateMutex`, `VibeDriverIsEffectPlaying` |
| `8083c518` | `bepInternalSendControlEffect` | 164 |  | `VibeIVTSetControlEffect`, `VibeHKHandleMessage` | `bepInternalStopEffect`, `bepInternalStopPausedEffect`, `bepInternalPausePlayingEffect`, `bepInternalResumePausedEffect` |
| `8083c5bc` | `bepInternalStopEffect` | 84 |  | `bepInternalSendControlEffect` | `bepPlayEffect`, `bepStopAllEffects`, `bepResumePausedEffect`, `bepStopEffect`, `bepInternalPausePlayingEffect` |
| `8083c610` | `bepInternalStopPausedEffect` | 84 |  | `bepInternalSendControlEffect` | `bepStopAllEffects`, `bepResumePausedEffect`, `bepStopEffect` |
| `8083c664` | `bepInternalSendEffect` | 872 |  | `VibeHKHandleMessage` | `bepModifyEffect`, `bepInternalPlayEffect` |
| `8083c9cc` | `bepInternalGetApproximateTimeEnd` | 128 |  | — | `bepPlayEffect` |
| `8083ca4c` | `bepInternalPlayEffect` | 376 | Dati: `g_nBepEffectID` | `bepInternalSendEffect` | `bepPlayEffect` |
| `8083cbc4` | `bepInternalCanPreempt` | 12 |  | — | `bepPlayEffect`, `bepResumePausedEffect` |
| `8083cbd0` | `bepInternalPausePlayingEffect` | 320 |  | `bepInternalSendControlEffect`, `bepInternalStopEffect` | `bepPausePlayingEffect` |
| `8083cd10` | `bepInternalResumePausedEffect` | 288 |  | `bepInternalSendControlEffect` | `bepResumePausedEffect` |
| `8083ce30` | `fgenMapper` | 8 | Restituisce sempre 0 | — | — |
| `8083ce38` | `fgenGetCtrlrParam` | 856 | Dati: `g_vibeKernelParams` | — | `fgenComputeBrakeTime`, `fgenUpdate` |
| `8083d190` | `fgenMultDiv` | 60 |  | — | `fgenInterpolatePerc`, `fgenUpdate` |
| `8083d1cc` | `fgenInterpolatePerc` | 84 |  | `fgenMultDiv` | `fgenUpdate` |
| `8083d220` | `fgenGetBrakeDuration` | 140 | Dati: `g_vibeKernelParams` | — | `fgenComputeBrakeTime` |
| `8083d2ac` | `fgenComputeBrakeTime` | 172 |  | `fgenGetCtrlrParam`, `fgenGetBrakeDuration` | `fgenUpdate` |
| `8083d358` | `fgenInit` | 8 | Azzera `fgenWrkFrc` | — | `hkInit` |
| `8083d360` | `fgenEnd` | 8 | Azzera `fgenWrkFrc` | — | `hkEnd` |
| `8083d368` | `fgenIsEffectPlaying` | 148 |  | — | `hkKernelEffRemainingTime` |
| `8083d3fc` | `fgenUpdate` | 2352 | Dati: `fmgrEffects`, `fgenOverdriveFlag`, `fgenWrkFrc` +1 | `fgenMultDiv`, `fgenComputeBrakeTime`, `fgenGetCtrlrParam`, `fgenInterpolatePerc` | `hkComputeForce` |
| `8083dd2c` | `fmgrDeleteEffect` | 32 |  | — | `fmgrDeleteAll` |
| `8083dd4c` | `fmgrDeleteAll` | 76 | Dati: `fmgrEffects` | `fmgrDeleteEffect` | `hkEnd`, `fmgrInit` |
| `8083dd98` | `fmgrInit` | 32 | Breve; unica chiamata a `fmgrDeleteAll`. Dati: `fgenMode` | `fmgrDeleteAll` | `hkInit` |
| `8083ddb8` | `fmgrRead16` | 24 |  | — | — |
| `8083ddd0` | `fmgrStartEffect` | 176 |  | — | — |
| `8083de80` | `fmgrStopAll` | 52 | Dati: `fmgrEffects` | — | — |
