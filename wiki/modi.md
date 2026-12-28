# Modi della macchina

[Inizio](README.md)

Tabella `asHCEModes`: ogni modo ha una funzione di avvio, una di ingresso e una di uscita. L'ultimo modo usato è salvato nella voce di configurazione `0x3c`. Ogni riga della tabella contiene anche due tabelle dei tasti, descritte nello [studio dell'interfaccia](../analisi/studio/interfaccia.md) insieme ai menu.

| Modo | Avvio | Ingresso | Uscita | Nota |
|---|---|---|---|---|
| `01` | — | [`HCE_PowerOff`](modi/funzioni-01.md) | — | Spegnimento |
| `02` | [`HCE_EasyInit`](modi/funzioni-01.md) | [`HCE_EasyConstructor`](modi/funzioni-01.md) | [`HCE_EasyDestructor`](modi/funzioni-01.md) |  |
| `03` | [`HCE_ProgramInit`](modi/funzioni-01.md) | [`HCE_ProgramConstructor`](modi/funzioni-01.md) | [`HCE_ProgramDestructor`](modi/funzioni-01.md) |  |
| `04` | [`HCE_ShakeFreeInit`](modi/funzioni-01.md) | [`HCE_ShakeFreeConstructor`](modi/funzioni-01.md) | [`HCE_ShakeFreeDestructor`](modi/funzioni-01.md) |  |
| `05` | [`HCE_SmartAutoInit`](modi/funzioni-01.md) | [`HCE_SmartAutoConstructor`](modi/funzioni-01.md) | [`HCE_SmartAutoDestructor`](modi/funzioni-01.md) |  |
| `06` | [`HCE_BeautyShotInit`](modi/funzioni-01.md) | [`HCE_BeautyShotConstructor`](modi/funzioni-01.md) | [`HCE_BeautyShotDestructor`](modi/funzioni-01.md) |  |
| `07` | [`HCE_AngleShotInit`](modi/funzioni-01.md) | [`HCE_AngleShotConstructor`](modi/funzioni-01.md) | [`HCE_AngleShotDestructor`](modi/funzioni-01.md) |  |
| `08` | [`HCE_NightSceneInit`](modi/funzioni-01.md) | [`HCE_NightSceneConstructor`](modi/funzioni-01.md) | [`HCE_NightSceneDestructor`](modi/funzioni-01.md) |  |
| `09` | [`HCE_PortSceneInit`](modi/funzioni-01.md) | [`HCE_PortSceneConstructor`](modi/funzioni-01.md) | [`HCE_PortSceneDestructor`](modi/funzioni-01.md) |  |
| `0a` | [`HCE_ChildrenInit`](modi/funzioni-01.md) | [`HCE_ChildrenConstructor`](modi/funzioni-01.md) | [`HCE_ChildrenDestructor`](modi/funzioni-01.md) |  |
| `0b` | [`HCE_LandscapeInit`](modi/funzioni-01.md) | [`HCE_LandscapeConstructor`](modi/funzioni-01.md) | [`HCE_LandscapeDestructor`](modi/funzioni-01.md) |  |
| `0c` | [`HCE_Close_upInit`](modi/funzioni-01.md) | [`HCE_Close_upConstructor`](modi/funzioni-01.md) | [`HCE_Close_upDestructor`](modi/funzioni-01.md) |  |
| `0d` | [`HCE_TextInit`](modi/funzioni-01.md) | [`HCE_TextConstructor`](modi/funzioni-01.md) | [`HCE_TextDestructor`](modi/funzioni-01.md) |  |
| `0e` | [`HCE_SunsetInit`](modi/funzioni-01.md) | [`HCE_SunsetConstructor`](modi/funzioni-01.md) | [`HCE_SunsetDestructor`](modi/funzioni-01.md) |  |
| `0f` | [`HCE_DawnInit`](modi/funzioni-01.md) | [`HCE_DawnConstructor`](modi/funzioni-01.md) | [`HCE_DawnDestructor`](modi/funzioni-01.md) |  |
| `10` | [`HCE_BacklightInit`](modi/funzioni-01.md) | [`HCE_BacklightConstructor`](modi/funzioni-01.md) | [`HCE_BacklightDestructor`](modi/funzioni-01.md) |  |
| `11` | [`HCE_FireworksInit`](modi/funzioni-01.md) | [`HCE_FireworksConstructor`](modi/funzioni-01.md) | [`HCE_FireworksDestructor`](modi/funzioni-01.md) |  |
| `12` | [`HCE_BeachSnowInit`](modi/funzioni-01.md) | [`HCE_BeachSnowConstructor`](modi/funzioni-01.md) | [`HCE_BeachSnowDestructor`](modi/funzioni-01.md) |  |
| `13` | [`HCE_SelfshotInit`](modi/funzioni-01.md) | [`HCE_SelfshotConstructor`](modi/funzioni-01.md) | [`HCE_SelfshotDestructor`](modi/funzioni-01.md) | Autoritratto, nascosto |
| `17` | [`HCE_GuideInit`](modi/funzioni-01.md) | [`HCE_GuideConstructor`](modi/funzioni-01.md) | [`HCE_GuideDestructor`](modi/funzioni-01.md) | Guida, nascosto |
| `18` | [`HCE_VideoClipInit`](modi/funzioni-01.md) | [`HCE_VideoClipConstructor`](modi/funzioni-01.md) | [`HCE_VideoClipDestructor`](modi/funzioni-01.md) |  |
| `19` | [`HCE_VoiceRECInit`](modi/funzioni-01.md) | [`HCE_VoiceRECConstructor`](modi/funzioni-01.md) | [`HCE_VoiceRECDestructor`](modi/funzioni-01.md) | Registratore vocale |
| `1f` | [`HCE_PlaybackInit`](riproduzione/funzioni-02.md) | [`HCE_PlaybackConstructor`](riproduzione/funzioni-02.md) | [`HCE_PlaybackDestructor`](riproduzione/funzioni-02.md) | Riproduzione |
| `20` | [`HCE_ViewImageInit`](riproduzione/funzioni-01.md) | [`HCE_ViewImageConstructor`](riproduzione/funzioni-01.md) | [`HCE_ViewImageDestructor`](riproduzione/funzioni-01.md) | Vista immagine |
| `21` | — | [`HCE_PZoomConstructor`](riproduzione/funzioni-02.md) | [`HCE_PZoomDestructor`](riproduzione/funzioni-02.md) | Zoom in riproduzione |
| `22` | — | [`HCE_PAviConstructor`](riproduzione/funzioni-02.md) | [`HCE_PAviDestructor`](riproduzione/funzioni-02.md) | Riproduzione video |
| `23` | — | [`HCE_PCConstructor`](usb/funzioni-01.md) | [`HCE_PCDestructor`](usb/funzioni-01.md) | Collegamento al computer |
| `24` | [`HCE_SetupInit`](modi/funzioni-01.md) | [`HCE_SetupConstructor`](modi/funzioni-01.md) | [`HCE_SetupDestructor`](modi/funzioni-01.md) | Impostazioni |
| `25` | [`HCE_SetupTestInit`](modi/funzioni-01.md) | [`HCE_SetupTestConstructor`](modi/funzioni-01.md) | [`HCE_SetupTestDestructor`](modi/funzioni-01.md) | Prova di produzione |
| `26` | — | [`HCE_TestConstructor`](fabbrica/funzioni-01.md) | — | Prova |

## Cosa decide il modo all'accensione

[`S_CheckMode`](avvio/funzioni-01.md):

- cavo USB collegato → `23` ([`HCE_ChangeHCEMode4Bootup`](modi/funzioni-01.md) passa prima da `26`);
- voci di configurazione `0x5b` = `51` e `0x5c` = `ae` → `25`, prova di produzione;
- altrimenti l'ultimo modo di scatto (`02`–`18` o `1b`–`1d`), oppure `02` se non valido.

## Combinazioni di tasti da evitare

| Quando | Tasti | Effetto nel codice |
|---|---|---|
| Accensione con scheda | Zoom tele + mezzo scatto | [`RestoreADJData`](aggiornamento/funzioni-01.md): tenta di sostituire la taratura con i file della scheda, poi **cancella quei file dalla scheda** |
| Accensione | Mezzo scatto + zoom grandangolo | Menu di servizio: può aggiornare subito o cambiare la taratura. Vedi [configurazione](../analisi/studio/configurazione.md) |
| Accensione con Play, senza scheda | Zoom grandangolo + mezzo scatto | **Formatta la memoria interna** |
| Spegnimento | Zoom grandangolo + mezzo scatto | [`HCE_PowerOff`](modi/funzioni-01.md): attiva la prova di produzione, **azzera le impostazioni e cancella le foto dalla memoria interna** |
| Spegnimento | Zoom tele + mezzo scatto | [`HCE_PowerOff`](modi/funzioni-01.md): disattiva la dimostrazione dello schermo frontale |

Le combinazioni allo spegnimento non valgono quando la macchina è stata accesa direttamente in riproduzione (`gSYSTEM+0x14` = 4, interpretazione mia).
