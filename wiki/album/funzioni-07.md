# Database degli album: funzioni, parte 7 di 8

[Inizio](../README.md) · [Database degli album](README.md) · [precedente](funzioni-06.md) · [successiva](funzioni-08.md)

## Database: interfaccia SQL e sistema

400 funzioni, da `805d206c` a `8061f260`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `805d206c` | `DCMSync::getDBHandle()` | 12 |  | — | `dcm_get_db_handle` |
| `805d2078` | `acedb_load_buffer_state` | 88 | Dati: `yy_buffer_stack_top`, `yy_buffer_stack`, `yy_n_chars` +4 | — | `acedb_flush_buffer`, `acedbpush_buffer_state`, `acedb_switch_to_buffer`, `acedbrestart`, `acedblex` +1 |
| `805d20d0` | `yy_flex_strlen` | 36 |  | — | `acedblex` |
| `805d20f4` | `yy_get_previous_state` | 316 | Dati: `yy_more_len`, `acedbtext`, `yy_c_buf_p` +10 | — | `acedblex` |
| `805d2230` | `acedbwrap` | 8 | Restituisce sempre 1 | — | `acedblex` |
| `805d2238` | `acedb_flush_buffer` | 100 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top` | `acedb_load_buffer_state` | `acedb_init_buffer` |
| `805d229c` | `acedb_init_buffer` | 112 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top` | `acedb_flush_buffer` | `acedb_create_buffer`, `acedbrestart` |
| `805d230c` | `yy_fatal_error` | 44 | Dati: `_libc_data` | `fprintf`, `exit` | `acedb_create_buffer`, `acedb_scan_buffer`, `acedb_scan_bytes`, `acedblex` |
| `805d2338` | `acedbget_lineno` | 12 | Restituisce `acedblineno` | — | — |
| `805d2344` | `acedbget_in` | 12 | Restituisce `acedbin` | — | — |
| `805d2350` | `acedbget_out` | 12 | Restituisce `acedbout` | — | — |
| `805d235c` | `acedbget_leng` | 12 | Restituisce `acedbleng` | — | — |
| `805d2368` | `acedbget_text` | 12 | Restituisce `acedbtext` | — | — |
| `805d2374` | `acedbset_lineno` | 12 | Imposta `acedblineno` | — | — |
| `805d2380` | `acedbset_in` | 12 | Imposta `acedbin` | — | — |
| `805d238c` | `acedbset_out` | 12 | Imposta `acedbout` | — | — |
| `805d2398` | `acedbget_debug` | 12 | Restituisce `acedb_flex_debug` | — | — |
| `805d23a4` | `acedbset_debug` | 12 | Imposta `acedb_flex_debug` | — | — |
| `805d23b0` | `acedballoc` | 8 | Breve; unica chiamata a `M_MemAllocC` | `M_MemAllocC` | `acedb_create_buffer`, `acedbensure_buffer_stack`, `acedb_scan_buffer`, `acedb_scan_bytes` |
| `805d23b8` | `acedb_create_buffer` | 200 | Testi: `out of dynamic memory in acedb_create_buffer()` | `acedballoc`, `acedb_init_buffer`, `yy_fatal_error` | `acedbrestart`, `acedblex` |
| `805d2480` | `acedbrealloc` | 8 | Breve; unica chiamata a `M_MemReallocC` | `M_MemReallocC` | `acedbensure_buffer_stack`, `acedblex` |
| `805d2488` | `acedbensure_buffer_stack` | 232 | Dati: `yy_buffer_stack`, `yy_buffer_stack_max`, `yy_buffer_stack_top` | `acedbrealloc`, `memset`, `acedballoc` | `acedbpush_buffer_state`, `acedb_switch_to_buffer`, `acedbrestart`, `acedblex` |
| `805d2570` | `acedbpush_buffer_state` | 216 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top`, `yy_did_buffer_switch_on_eof` +3 | `acedbensure_buffer_stack`, `acedb_load_buffer_state` | — |
| `805d2648` | `acedb_switch_to_buffer` | 240 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top`, `yy_hold_char` +3 | `acedbensure_buffer_stack`, `acedb_load_buffer_state` | `acedb_scan_buffer` |
| `805d2738` | `acedb_scan_buffer` | 224 | Testi: `out of dynamic memory in acedb_scan_buffer()` | `acedballoc`, `acedb_switch_to_buffer`, `yy_fatal_error` | `acedb_scan_bytes` |
| `805d2818` | `acedb_scan_bytes` | 204 | Testi: `bad buffer in acedb_scan_bytes()`, `out of dynamic memory in acedb_scan_bytes()` | `acedballoc`, `acedb_scan_buffer`, `yy_fatal_error` | `acedb_scan_string` |
| `805d28e4` | `acedb_scan_string` | 44 |  | `strlen`, `acedb_scan_bytes` | `parseSQL` |
| `805d2910` | `acedbrestart` | 168 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top`, `acedbin` | `acedbensure_buffer_stack`, `acedb_create_buffer`, `acedb_init_buffer`, `acedb_load_buffer_state` | `acedblex` |
| `805d29b8` | `acedblex` | 4344 | Testi: `ore`, `fatal flex scanner internal error--no action fou…`, `fatal error - scanner input buffer overflow` +1. Dati: `yy_init`, `yy_start`, `acedbin` +19 | `acedbensure_buffer_stack`, `acedb_create_buffer`, `acedb_load_buffer_state`, `yy_flex_strlen`, `M_StrcpyC` +9 | `acedbparse` |
| `805d3ab0` | `acedbfree` | 8 | Breve; unica chiamata a `M_MemFreeC` | `M_MemFreeC` | `acedb_delete_buffer`, `acedblex_destroy` |
| `805d3ab8` | `acedb_delete_buffer` | 140 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top` | `acedbfree` | `acedbpop_buffer_state`, `acedblex_destroy` |
| `805d3b44` | `acedbpop_buffer_state` | 176 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top`, `yy_did_buffer_switch_on_eof` | `acedb_delete_buffer`, `acedb_load_buffer_state` | `acedblex_destroy` |
| `805d3bf4` | `acedblex_destroy` | 344 | Dati: `yy_buffer_stack`, `yy_buffer_stack_top`, `yy_buffer_stack_max` +5 | `acedb_delete_buffer`, `acedbpop_buffer_state`, `acedbfree` | `parseSQL` |
| `805d3d4c` | `parseSQL` | 116 | Dati: `g_pParseBuffer`, `g_nParseIdx`, `g_bParseError` | `acedb_scan_string`, `acedbparse`, `acedblex_destroy` | `MCDBMgr::execSQL(char const*, MIStateme…` |
| `805d3dc0` | `M_Print(char const*, ...)` | 72 |  | `Printf_B`, `vprintf` | `MCBufferMgr::doShadowPaging(long, bool)`, `MCDBMgr::PutError(char*)` |
| `805d3e08` | `M_SPrint(char*, char const*, ...)` | 80 |  | `vsprintf`, `Printf_B` | `M_GetFormat(char*, MSTDateTime*, char*)`, `MCBufferMgr::initializeDBDescriptionPag…`, `MCBufferMgr::createPhysicalTempFile(lon…`, `MCBufferMgr::DropTempFile(long)`, `MCCatalogMgr::AddTable(long, char const…` +6 |
| `805d3e58` | `M_GetErrorCode()` | 124 |  | `CCError::Num()` | `M_Open`, `M_Close`, `M_Lseek`, `M_Rmdir`, `M_Read` +10 |
| `805d3ed4` | `M_MemFree(void*)` | 24 |  | `operator delete[](void*)` | `MCFITMgr::putLog(long, MSTFiTxnLogInfo&…`, `M_MemRealloc(void*, int)`, `M_MemFreeC` |
| `805d3eec` | `M_MemAlloc(int)` | 24 |  | `operator new[](unsigned long)` | `MCFITMgr::putLog(long, MSTFiTxnLogInfo&…`, `M_MemRealloc(void*, int)`, `M_Strdup(char const*)`, `M_MemAllocC` |
| `805d3f04` | `M_Memcpy(void*, void const*, unsigned long)` | 40 | Breve; unica chiamata a `PCMem::Copy(void*, void const*, unsigned long)` | `PCMem::Copy(void*, void const*, unsigne…` | `M_EndianConvertSTR16(void*, long)`, `M_EndianConvertSTR32(void*, long)`, `M_CompareInt1(long, long, void*, void*)`, `M_CompareInt2(long, long, void*, void*)`, `M_CompareInt4(long, long, void*, void*)` +246 |
| `805d3f2c` | `M_MemRealloc(void*, int)` | 100 |  | `M_MemAlloc(int)`, `M_Memcpy(void*, void const*, unsigned l…`, `M_MemFree(void*)` | `M_MemReallocC` |
| `805d3f90` | `M_Memset(void*, int, unsigned long)` | 40 | Breve; unica chiamata a `PCMem::Set(void*, int, unsigned long)` | `PCMem::Set(void*, int, unsigned long)` | `M_Int64ToMSTDate(long, char*, MSTDateTi…`, `M_CalcTime(long, long, long*, void*, vo…`, `M_PartTime(void*, void*)`, `M_DiffTime(void*, long, void*, void*)`, `M_FormatTime(char*, long, void*, void*,…` +68 |
| `805d3fb8` | `M_Memcmp(void const*, void const*, unsigned long)` | 8 | Breve; unica chiamata a `PCMem::Diff(void const*, void const*, unsigned long)` | `PCMem::Diff(void const*, void const*, u…` | `M_CompareDefault(long, long, void*, voi…`, `MCBTreeIter::IsSameKey(MSTValue**)`, `MCBufferMgr::getLastAllocatePageOfCell(…`, `MCDBMgr::checkCompatibility(char const*…`, `MCFITMgr::setFiTxnLockListW(long, unsig…` +5 |
| `805d3fc0` | `M_Strcpy(char*, char const*)` | 40 | Breve; unica chiamata a `PCString::Copy(char*, char const*)` | `PCString::Copy(char*, char const*)` | `MCCatalogMgr::AddVTable(char const*)`, `MCCursor::SetInsertTarget(char const*)`, `MCField::CopyClone()`, `MIFunction_Arithmetic::CopyClone()`, `MCCorrAttr::CopyClone()` +29 |
| `805d3fe8` | `M_Strncpy(char*, char const*, unsigned long)` | 40 | Breve; unica chiamata a `PCString::Copy(char*, char const*, unsigned long)` | `PCString::Copy(char*, char const*, unsi…` | `MCBufferMgr::OpenDBFiles(char const*, c…`, `MCBufferMgr::CreateDBFiles(char const*,…`, `MCCursor::DeleteCurrentRec()`, `MCCursor::UpdateCurrentRec(long, char (…`, `MCCursor::InsertRec(MSTValue*, MSTFOffs…` +26 |
| `805d4010` | `M_Strcat(char*, char const*)` | 40 | Breve; unica chiamata a `PCString::Concate(char*, char const*)` | `PCString::Concate(char*, char const*)` | `M_FormatTime(char*, long, void*, void*,…`, `MCFITMgr::PutMoveFileLogA(long, char co…`, `MCFITMgr::PutCopyFileLogA(long, char co…`, `MCFITMgr::RenameFileA(long, char const*…`, `MCFITMgr::MoveFileA(long, char const*, …` +10 |
| `805d4038` | `M_Strncat(char*, char const*, unsigned long)` | 40 | Breve; unica chiamata a `PCString::Concate(char*, char const*, unsigned long)` | `PCString::Concate(char*, char const*, u…` | `M_FormatTime(char*, long, void*, void*,…`, `MCBufferMgr::OpenDBFiles(char const*, c…`, `MCBufferMgr::CreateDBFiles(char const*,…`, `MCDBMgr::DropDB(char const*, char const…`, `MCDBMgr::checkCompatibility(char const*…` +13 |
| `805d4060` | `M_Strcmp(char const*, char const*)` | 8 | Breve; unica chiamata a `PCString::Diff(char const*, char const*)` | `PCString::Diff(char const*, char const*)` | `MCCatalogMgr::getVTableID(char const*, …`, `MCCatalogMgr::compareTableSchema(long, …`, `MCCatalogMgr::errorCheck_AddMultiColumn…`, `MCCatalogMgr::AddIndex(long, char const…`, `MCCatalogMgr::errorCheck_AddTable(char …` +20 |
| `805d4068` | `M_Strncmp(char const*, char const*, unsigned long)` | 8 | Breve; unica chiamata a `PCString::Diff(char const*, char const*, unsigned long)` | `PCString::Diff(char const*, char const*…` | `MCCatalogMgr::ConvertNameToID2(long, ch…`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetIndexID(char const*, c…`, `MCCatalogMgr::errorCheck_AddTable(char …`, `MCCatalogMgr::GetIndexIDFromTableID(lon…` +11 |
| `805d4070` | `M_Strlen(char const*)` | 8 | Breve; unica chiamata a `PCString::Length(char const*)` | `PCString::Length(char const*)` | `M_FormatTime(char*, long, void*, void*,…`, `MCBufferMgr::OpenDBFiles(char const*, c…`, `MCBufferMgr::initializeDBDescriptionPag…`, `MCBufferMgr::CreateDBFiles(char const*,…`, `MCCatalogMgr::AddTable(long, char const…` +22 |
| `805d4078` | `M_Strdup(char const*)` | 72 |  | `M_Strlen(char const*)`, `M_MemAlloc(int)`, `M_Strcpy(char*, char const*)` | `M_StrdupC` |
| `805d40c0` | `M_Open` | 508 | Testi: `file`, `directory`, `file://100`. Dati: `_ZTV6CCFile` | `operator new(unsigned long)`, `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `CCFile::Create(char const*, int)`, `M_GetErrorCode()` +2 | `MCBufferMgr::OpenDBFiles(char const*, c…`, `MCBufferMgr::CreateDBFiles(char const*,…`, `MCBufferMgr::createPhysicalTempFile(lon…`, `MCBufferMgr::GetDBDescription(char cons…`, `MCLobStorage::RetrieveLob(char const*, …` +5 |
| `805d42bc` | `M_Close` | 108 | Chiama tramite puntatore | `M_GetErrorCode()` | `MCBufferMgr::DropTempFile(long)`, `MCBufferMgr::CloseDBFiles()`, `MCBufferMgr::GetDBDescription(char cons…`, `MCLobStorage::RetrieveLob(char const*, …`, `MCLobStorage::StoreLob(long, char const…` +4 |
| `805d4328` | `M_Tell` | 92 | Chiama tramite puntatore | — | `MCBufferMgr::getLastPhysicalPageNum()`, `MCBufferMgr::ClearLogFile()`, `MCLobStorage::RetrieveLob(char const*, …`, `MCLobStorage::StoreLob(long, char const…`, `CheckDBCorruption(char const*, char con…` +1 |
| `805d4384` | `M_Lseek` | 108 | Chiama tramite puntatore | `M_GetErrorCode()` | `MCBufferMgr::readPage(long, long, long,…`, `MCBufferMgr::ReadMasterLogPage(MSTMaste…`, `MCBufferMgr::WriteMasterLogPage(MSTMast…`, `MCBufferMgr::writeSeqNewPages(long, lon…`, `MCBufferMgr::writePage(long, long, long…` +7 |
| `805d43f0` | `M_Rmdir` | 212 | Testi: `file`, `directory`, `directory://100` | `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `M_Strcat(char*, char const*)`, `CCDirectory::RemoveContent(char const*)`, `M_GetErrorCode()` | — |
| `805d44c4` | `M_Read` | 108 | Chiama tramite puntatore | `M_GetErrorCode()` | `MCBufferMgr::readPage(long, long, long,…`, `MCBufferMgr::ReadMasterLogPage(MSTMaste…`, `MCBufferMgr::GetDBDescription(char cons…`, `MCLobStorage::RetrieveLob(char const*, …`, `MCLobStorage::StoreLob(long, char const…` +2 |
| `805d4530` | `M_Write` | 52 | Chiama tramite puntatore | `M_GetErrorCode()` | `MCBufferMgr::WriteMasterLogPage(MSTMast…`, `MCBufferMgr::initializeDBDescriptionPag…`, `MCBufferMgr::initializePageTablePages()`, `MCBufferMgr::initializeFPMapPages()`, `MCBufferMgr::CreateDBFiles(char const*,…` +7 |
| `805d4564` | `M_Unlink` | 184 | Testi: `file`, `directory`, `file://100` | `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `CCDirectory::RemoveContent(char const*)`, `M_GetErrorCode()`, `M_Strcat(char*, char const*)` | `MCBufferMgr::DropTempFile(long)`, `MCLobStorage::DeleteLobItem(char*)`, `M_TruncateDir`, `M_MoveFileA`, `M_DeleteFileA` |
| `805d461c` | `M_Mkdir` | 212 | Testi: `file`, `directory`, `directory://100` | `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `M_Strcat(char*, char const*)`, `CCDirectory::MakeContent(char const*)`, `M_GetErrorCode()` | `MCBufferMgr::CreateDBFiles(char const*,…`, `MCLobStorage::createDir(long, char cons…` |
| `805d46f0` | `M_RemoveDir` | 476 | Testi: `directory`, `directory://100`, `file`. Dati: `_ZTV11CCDirectory`, `_ZTV8CCDevice`, `_ZTV12CCDispatcher` | `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `CCDirectory::Create(char const*)`, `CCDirectory::SetFirstContent()`, `CCDirectory::Destroy()` +7 | `MCDBMgr::DropDB(char const*, char const…`, `MCDBMgr::CreateDB(char const*, char con…`, `MCLobStorage::DeleteLobItem(char*)`, `DropDB(char const*, char const*)`, `M_TruncateDir` |
| `805d48cc` | `M_TruncateDir` | 480 | Testi: `file`, `directory`, `directory://100`. Dati: `_ZTV11CCDirectory`, `_ZTV8CCDevice`, `_ZTV12CCDispatcher` | `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `CCDirectory::Create(char const*)`, `CCDirectory::SetFirstContent()`, `CCDirectory::ContentURILength()` +6 | `MCLobStorage::DeleteLobItem(char*)` |
| `805d4aac` | `M_FTruncate` | 80 |  | `CCFile::Resize(unsigned long, unsigned …`, `M_GetErrorCode()` | `MCBufferMgr::TruncateLogFile(long)`, `MCBufferMgr::TruncateFile(long, long)` |
| `805d4afc` | `M_Atof(char const*)` | 68 | Testi: `%lf` | `sscanf` | `M_AtofC` |
| `805d4b40` | `_M_DbgPrint` | 16 |  | — | `M_DiffTime(void*, long, void*, void*)`, `MCCatalogMgr::loadATableProperty(long)`, `MCLogMgr::readEntry(char*, long, MSTLSN…`, `MCRIDIter::getMatchedRec()`, `MCTBLMgr::CreateTable(char const*, MSTF…` +4 |
| `805d4b50` | `M_Sleep(long)` | 8 | Breve; unica chiamata a `PCTime::Sleep(unsigned long)` | `PCTime::Sleep(unsigned long)` | — |
| `805d4b58` | `_M_FiTxnPrintA` | 92 | Testi: `errno=%d,errMsg=%s`. Dati: `_libc_data` | `sprintf`, `fprintf`, `fflush` | — |
| `805d4bb4` | `_M_FiTxnPrintW` | 8 | Vuota: non fa nulla | — | — |
| `805d4bbc` | `M_WSPrint` | 16 |  | — | — |
| `805d4bcc` | `M_CreateFileA` | 76 |  | `M_Open`, `M_Close`, `M_GetErrorCode()` | `MCFITMgr::redoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::CreateFileA(long, char const*…` |
| `805d4c18` | `M_CopyFileA` | 324 | Chiama tramite puntatore | `M_Open`, `M_Tell`, `M_Lseek`, `M_Read`, `M_Write` +2 | `MCFITMgr::redoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::CopyFileA(long, char const*, …`, `M_MoveFileA` |
| `805d4d5c` | `M_MoveFileA` | 84 |  | `M_CopyFileA`, `M_Unlink`, `M_GetErrorCode()` | `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::MoveFileA(long, char const*, …` |
| `805d4db0` | `M_DeleteFileA` | 40 |  | `M_Unlink`, `M_GetErrorCode()` | `MCFITMgr::DeleteFiTxnDelFileList(long)`, `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::undoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…` |
| `805d4dd8` | `M_RenameFileA` | 316 | Testi: `file`, `directory`, `file://100` | `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `CCDirectory::RenameContent(char const*,…`, `M_GetErrorCode()`, `M_Strcat(char*, char const*)` | `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::RenameFileA(long, char const*…` |
| `805d4f14` | `M_AccessFileA` | 320 | Testi: `file`, `directory`, `file://100`. Dati: `_ZTV6CCFile` | `operator new(unsigned long)`, `M_Strncmp(char const*, char const*, uns…`, `M_Strcpy(char*, char const*)`, `CCFile::Create(char const*, int)`, `M_GetErrorCode()` +1 | `MCFITMgr::redoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::redoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::redoDelFiTxn(MSTFiTxnLogInfo*…`, `MCFITMgr::undoCreateFiTxn(MSTFiTxnLogIn…` +10 |
| `805d5054` | `M_CreateFileW` | 8 | Restituisce sempre 0 | — | `MCFITMgr::redoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::CreateFileW(long, unsigned sh…` |
| `805d505c` | `M_CopyFileW` | 8 | Restituisce sempre 0 | — | `MCFITMgr::redoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::CopyFileW(long, unsigned shor…` |
| `805d5064` | `M_MoveFileW` | 8 | Restituisce sempre 0 | — | `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::MoveFileW(long, unsigned shor…` |
| `805d506c` | `M_AccessFileW` | 8 | Restituisce sempre 0 | — | `MCFITMgr::redoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::redoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::redoDelFiTxn(MSTFiTxnLogInfo*…`, `MCFITMgr::undoCreateFiTxn(MSTFiTxnLogIn…` +10 |
| `805d5074` | `M_RenameFileW` | 8 | Restituisce sempre 0 | — | `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::RenameFileW(long, unsigned sh…` |
| `805d507c` | `M_DeleteFileW` | 8 | Restituisce sempre 0 | — | `MCFITMgr::DeleteFiTxnDelFileList(long)`, `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::undoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…` |
| `805d5084` | `M_WStrcpy` | 32 |  | — | — |
| `805d50a4` | `M_WStrcat` | 52 |  | — | `MCFITMgr::PutMoveFileLogW(long, unsigne…`, `MCFITMgr::PutCopyFileLogW(long, unsigne…`, `MCFITMgr::RenameFileW(long, unsigned sh…`, `MCFITMgr::MoveFileW(long, unsigned shor…`, `MCFITMgr::CopyFileW(long, unsigned shor…` |
| `805d50d8` | `M_WStrlen` | 32 |  | — | `MCFITMgr::AddFiTxnDelFileListW(long, un…`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `MCFITMgr::PutMoveFileLogW(long, unsigne…`, `MCFITMgr::PutCopyFileLogW(long, unsigne…`, `MCFITMgr::RenameFileW(long, unsigned sh…` +5 |
| `805d50f8` | `M_UnicodeToMultiByte(void*, void*, int)` | 404 | Dati: `KSC5601_TABLE`, `KSC5601MAX` | — | — |
| `805d528c` | `M_MultiByteToUnicode(void*, void*, int)` | 480 | Dati: `KSC5601MAX`, `KSC5601_TABLE` | — | `convert_Value_UTF16` |
| `805d546c` | `M_AtoInt64(char const*)` | 200 |  | — | `M_TokenString(long*, char*, MSTDateTime…`, `M_AtoInt64C` |
| `805d5534` | `M_GetTime(MSTDateTime*)` | 112 |  | `time`, `localtime` | `M_GetCurrentTime(char*)` |
| `805d55a4` | `M_TokenString(long*, char*, MSTDateTime*)` | 656 |  | `M_Memset(void*, int, unsigned long)`, `M_Strlen(char const*)`, `strtok`, `M_AtoInt64(char const*)` | `M_ConvertStr2Time(long*, void*, long)` |
| `805d5834` | `acedberror` | 16 | Dati: `g_bParseError` | — | `acedbparse` |
| `805d5844` | `yydestruct` | 56 | Dati: `yypact` | `deleteFunc` | `acedbparse` |
| `805d587c` | `acedbparse` | 6260 | Testi: `Error: discarding`, `Error: popping`, `Cleanup: popping` +6. Dati: `acedbchar`, `acedbnerrs`, `yypact` +14 | `malloc`, `memcpy`, `free`, `yydestruct`, `createFieldMergeList` +74 | `parseSQL` |
| `805d70f0` | `convert_Value_NULL` | 12 | Breve; unica chiamata a `MCDBMgr::Convert_Value_NULL()`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Value_NULL()` | `acedbparse` |
| `805d70fc` | `convert_Value_Int` | 20 | Breve; unica chiamata a `MCDBMgr::Convert_Value_Int(long long)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Value_Int(long long)` | `acedbparse`, `convert_DateDiff`, `convert_DatePart`, `convert_DateDiff_Prj`, `convert_DatePart_Prj` |
| `805d7110` | `convert_Value_Double` | 20 | Breve; unica chiamata a `MCDBMgr::Convert_Value_Double(double)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Value_Double(double)` | `acedbparse` |
| `805d7124` | `convert_Value_Str` | 64 | Dati: `g_pQueryInternal` | `M_Strlen(char const*)`, `MCDBMgr::Convert_Value_Str(char*, long)` | `acedbparse` |
| `805d7164` | `convert_Value_Param` | 16 | Breve; unica chiamata a `MCDBMgr::Convert_Value_Param(char*)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Value_Param(char*)` | `acedbparse` |
| `805d7174` | `convert_Value_UTF8` | 64 | Dati: `g_pQueryInternal` | `M_Strlen(char const*)`, `MCDBMgr::Convert_Value_Str(char*, long)` | `acedbparse` |
| `805d71b4` | `convert_Value_UTF16` | 168 | Dati: `g_pQueryInternal` | `M_Strlen(char const*)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_MultiByteToUnicode(void*, void*, int)`, `M_WStrlen` +2 | `acedbparse` |
| `805d725c` | `convert_Table` | 32 | Breve; unica chiamata a `MCDBMgr::Convert_Table(char*, void*, char*)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Table(char*, void*, ch…` | `acedbparse` |
| `805d727c` | `convert_Field` | 24 | Breve; unica chiamata a `MCDBMgr::Convert_Field(char*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Field(char*, void**)` | `acedbparse` |
| `805d7294` | `convert_Virtual_Field` | 32 | Breve; unica chiamata a `MCDBMgr::Convert_Virtual_Field(char*, long, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Virtual_Field(char*, l…` | `acedbparse` |
| `805d72b4` | `convert_Func` | 64 | Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Func(void*, long, void…` | `acedbparse` |
| `805d72f4` | `convert_UMINUS` | 24 | Breve; unica chiamata a `MCDBMgr::Convert_UMINUS(void*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_UMINUS(void*, void**)` | `acedbparse` |
| `805d730c` | `convert_Aggregate` | 64 | Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Aggregate(long, void*,…` | `acedbparse` |
| `805d734c` | `convert_Now` | 16 | Breve; unica chiamata a `MCDBMgr::Convert_Now(void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Now(void**)` | `acedbparse` |
| `805d735c` | `convert_DateCalc` | 72 | Dati: `g_pQueryInternal` | `MCDBMgr::Convert_DateCalc(long, long, v…` | `acedbparse` |
| `805d73a4` | `convert_DateDiff` | 96 | Dati: `g_pQueryInternal` | `convert_Value_Int`, `MCDBMgr::Convert_DateDiff(void*, void*,…` | `acedbparse` |
| `805d7404` | `convert_DatePart` | 96 | Dati: `g_pQueryInternal` | `convert_Value_Int`, `MCDBMgr::Convert_DatePart(void*, void*,…` | `acedbparse` |
| `805d7464` | `convert_DateFormat` | 32 | Breve; unica chiamata a `MCDBMgr::Convert_DateFormat(void*, void*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_DateFormat(void*, void…` | — |
| `805d7484` | `convert_Func_Prj` | 64 | Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Func_Prj(void*, long, …` | `acedbparse` |
| `805d74c4` | `convert_UMINUS_Prj` | 24 | Breve; unica chiamata a `MCDBMgr::Convert_UMINUS_Prj(void*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_UMINUS_Prj(void*, void…` | `acedbparse` |
| `805d74dc` | `convert_Aggregate_Prj` | 64 | Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Aggregate_Prj(long, vo…` | `acedbparse` |
| `805d751c` | `convert_Now_Prj` | 16 | Breve; unica chiamata a `MCDBMgr::Convert_Now_Prj(void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Now_Prj(void**)` | `acedbparse` |
| `805d752c` | `convert_DateCalc_Prj` | 72 | Dati: `g_pQueryInternal` | `MCDBMgr::Convert_DateCalc_Prj(long, lon…` | `acedbparse` |
| `805d7574` | `convert_DateDiff_Prj` | 96 | Dati: `g_pQueryInternal` | `convert_Value_Int`, `MCDBMgr::Convert_DateDiff_Prj(void*, vo…` | `acedbparse` |
| `805d75d4` | `convert_DatePart_Prj` | 96 | Dati: `g_pQueryInternal` | `convert_Value_Int`, `MCDBMgr::Convert_DatePart_Prj(void*, vo…` | `acedbparse` |
| `805d7634` | `convert_DateFormat_Prj` | 32 | Breve; unica chiamata a `MCDBMgr::Convert_DateFormat_Prj(void*, void*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_DateFormat_Prj(void*, …` | `acedbparse` |
| `805d7654` | `addWhereConds` | 16 | Breve; unica chiamata a `MCDBMgr::AddWhereConds(void*)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddWhereConds(void*)` | `acedbparse` |
| `805d7664` | `addOnConds` | 16 | Breve; unica chiamata a `MCDBMgr::AddOnConds(void*)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddOnConds(void*)` | `acedbparse` |
| `805d7674` | `convert_PrjField` | 24 | Breve; unica chiamata a `MCDBMgr::Convert_PrjField(void*, char*)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_PrjField(void*, char*)` | `acedbparse` |
| `805d768c` | `convert_Order` | 24 | Breve; unica chiamata a `MCDBMgr::Convert_Order(void*, long)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Order(void*, long)` | `acedbparse` |
| `805d76a4` | `convert_Group` | 16 | Breve; unica chiamata a `MCDBMgr::Convert_Group(void*)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_Group(void*)` | `acedbparse` |
| `805d76b4` | `addHavingConds` | 16 | Breve; unica chiamata a `MCDBMgr::AddHavingConds(void*)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddHavingConds(void*)` | `acedbparse` |
| `805d76c4` | `convert_SetValue` | 24 | Breve; unica chiamata a `MCDBMgr::Convert_SetValue(void*, void*)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_SetValue(void*, void*)` | `acedbparse` |
| `805d76dc` | `convert_InsertValue` | 16 | Breve; unica chiamata a `MCDBMgr::Convert_InsertValue(void*)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_InsertValue(void*)` | `acedbparse` |
| `805d76ec` | `enableDistinctRow` | 8 | Vuota: non fa nulla | — | `acedbparse` |
| `805d76f4` | `addFTSSearchConds` | 8 | Vuota: non fa nulla | — | `acedbparse` |
| `805d76fc` | `buildRetrieve` | 8 | Restituisce sempre -19998 | — | `acedbparse` |
| `805d7704` | `convert_FTSSearchKeyword` | 8 | Restituisce sempre -19998 | — | `acedbparse` |
| `805d770c` | `convert_FTSSearchField` | 8 | Restituisce sempre -19998 | — | `acedbparse` |
| `805d7714` | `createFieldMergeList` | 8 | Restituisce sempre -19998 | — | `acedbparse` |
| `805d771c` | `addFieldMergeList` | 8 | Restituisce sempre -19998 | — | `acedbparse` |
| `805d7724` | `deleteFunc` | 32 | Chiama tramite puntatore | — | `yydestruct` |
| `805d7744` | `createSubQueryObject` | 12 | Breve; unica chiamata a `MCDBMgr::CreateSubQueryObject()`. Dati: `g_pQueryInternal` | `MCDBMgr::CreateSubQueryObject()` | `acedblex` |
| `805d7750` | `addSubQuery` | 16 | Breve; unica chiamata a `MCDBMgr::AddSubQuery(void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddSubQuery(void**)` | `acedbparse` |
| `805d7760` | `buildSelect` | 12 | Breve; unica chiamata a `MCDBMgr::Select()`. Dati: `g_pQueryInternal` | `MCDBMgr::Select()` | `acedbparse` |
| `805d776c` | `addOrder` | 24 | Breve; unica chiamata a `MCDBMgr::AddOrder(char*, long)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddOrder(char*, long)` | `acedbparse` |
| `805d7784` | `addTable` | 16 | Breve; unica chiamata a `MCDBMgr::AddTable(char*)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddTable(char*)` | — |
| `805d7794` | `putError` | 8 | Vuota: non fa nulla | — | — |
| `805d779c` | `enableDistinct` | 12 | Breve; unica chiamata a `MCDBMgr::EnableDistinct()`. Dati: `g_pQueryInternal` | `MCDBMgr::EnableDistinct()` | `acedbparse` |
| `805d77a8` | `disableOptimizer` | 12 | Breve; unica chiamata a `MCDBMgr::DisableOptimizer()`. Dati: `g_pQueryInternal` | `MCDBMgr::DisableOptimizer()` | `acedbparse` |
| `805d77b4` | `addHintIndex` | 16 | Breve; unica chiamata a `MCDBMgr::AddHintIndex(char*)`. Dati: `g_pQueryInternal` | `MCDBMgr::AddHintIndex(char*)` | `acedbparse` |
| `805d77c4` | `createTable` | 24 | Breve; unica chiamata a `MCDBMgr::CreateTable(char const*, bool)`. Dati: `g_pQueryInternal` | `MCDBMgr::CreateTable(char const*, bool)` | `acedbparse` |
| `805d77dc` | `dropTable` | 16 | Breve; unica chiamata a `MCDBMgr::PrepareDropTable(char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareDropTable(char const*)` | `acedbparse` |
| `805d77ec` | `createVTable` | 16 | Breve; unica chiamata a `MCDBMgr::CreateVTable(char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::CreateVTable(char const*)` | `acedbparse` |
| `805d77fc` | `dropVTable` | 16 | Breve; unica chiamata a `MCDBMgr::PrepareDropVTable(char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareDropVTable(char const*)` | `acedbparse` |
| `805d780c` | `truncateTable` | 16 | Breve; unica chiamata a `MCDBMgr::PrepareTruncateTable(char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareTruncateTable(char cons…` | `acedbparse` |
| `805d781c` | `addColumnDDL` | 8 | Restituisce sempre 0 | — | `acedbparse` |
| `805d7824` | `dropColumnDDL` | 8 | Restituisce sempre 0 | — | `acedbparse` |
| `805d782c` | `insertRecord` | 16 | Breve; unica chiamata a `MCDBMgr::InsertRecord(char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::InsertRecord(char const*)` | `acedbparse` |
| `805d783c` | `updateRecord` | 12 | Breve; unica chiamata a `MCDBMgr::UpdateRecord()`. Dati: `g_pQueryInternal` | `MCDBMgr::UpdateRecord()` | `acedbparse` |
| `805d7848` | `deleteRecord` | 12 | Breve; unica chiamata a `MCDBMgr::DeleteRecord()`. Dati: `g_pQueryInternal` | `MCDBMgr::DeleteRecord()` | `acedbparse` |
| `805d7854` | `listTables` | 8 | Vuota: non fa nulla | — | `acedbparse` |
| `805d785c` | `descTable` | 8 | Vuota: non fa nulla | — | `acedbparse` |
| `805d7864` | `createIndex` | 60 | Dati: `g_pQueryInternal` | `MCDBMgr::CreateIndex(char const*, char …` | `acedbparse` |
| `805d78a0` | `dropIndex` | 16 | Breve; unica chiamata a `MCDBMgr::PrepareDropIndex(char const*, char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareDropIndex(char const*, …` | `acedbparse` |
| `805d78b0` | `addFieldSchema` | 64 | Dati: `g_pQueryInternal` | `MCDBMgr::AddColumnSchema(char const*, l…` | `acedbparse` |
| `805d78f0` | `setCollateFunc` | 36 | Breve; unica chiamata a `MCDBMgr::PrepareSetCollateFunc(char const*, char const*, sh…`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareSetCollateFunc(char con…` | `acedbparse` |
| `805d7914` | `beginBulk` | 32 | Breve; unica chiamata a `MCDBMgr::PrepareBeginBulk(long, char const*, long)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareBeginBulk(long, char co…` | `acedbparse` |
| `805d7934` | `endBulk` | 16 | Breve; unica chiamata a `MCDBMgr::PrepareEndBulk(char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareEndBulk(char const*)` | `acedbparse` |
| `805d7944` | `beginTxn` | 12 | Breve; unica chiamata a `MCDBMgr::PrepareBeginTxn()`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareBeginTxn()` | `acedbparse` |
| `805d7950` | `commitTxn` | 12 | Breve; unica chiamata a `MCDBMgr::PrepareCommitTxn()`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareCommitTxn()` | `acedbparse` |
| `805d795c` | `abortTxn` | 12 | Breve; unica chiamata a `MCDBMgr::PrepareAbortTxn()`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareAbortTxn()` | `acedbparse` |
| `805d7968` | `linkTable` | 24 | Breve; unica chiamata a `MCDBMgr::PrepareLinkTable(char const*, char const*, long)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareLinkTable(char const*, …` | `acedbparse` |
| `805d7980` | `unlinkTable` | 16 | Breve; unica chiamata a `MCDBMgr::PrepareUnlinkTable(char const*, char const*)`. Dati: `g_pQueryInternal` | `MCDBMgr::PrepareUnlinkTable(char const*…` | `acedbparse` |
| `805d7990` | `M_StrdupC` | 8 | Breve; unica chiamata a `M_Strdup(char const*)` | `M_Strdup(char const*)` | — |
| `805d7998` | `M_MemAllocC` | 8 | Breve; unica chiamata a `M_MemAlloc(int)` | `M_MemAlloc(int)` | `acedballoc` |
| `805d79a0` | `M_MemFreeC` | 8 | Breve; unica chiamata a `M_MemFree(void*)` | `M_MemFree(void*)` | `acedbfree` |
| `805d79a8` | `M_MemReallocC` | 8 | Breve; unica chiamata a `M_MemRealloc(void*, int)` | `M_MemRealloc(void*, int)` | `acedbrealloc` |
| `805d79b0` | `M_AtofC` | 8 | Breve; unica chiamata a `M_Atof(char const*)` | `M_Atof(char const*)` | `acedblex` |
| `805d79b8` | `M_AtoInt64C` | 68 |  | `M_AtoInt64(char const*)`, `M_Memcpy(void*, void const*, unsigned l…` | `acedblex` |
| `805d79fc` | `M_StrlenC` | 8 | Breve; unica chiamata a `M_Strlen(char const*)` | `M_Strlen(char const*)` | — |
| `805d7a04` | `M_StrcpyC` | 8 | Breve; unica chiamata a `M_Strcpy(char*, char const*)` | `M_Strcpy(char*, char const*)` | `acedblex` |
| `805d7a0c` | `M_MemsetC` | 8 | Breve; unica chiamata a `M_Memset(void*, int, unsigned long)` | `M_Memset(void*, int, unsigned long)` | `acedblex` |
| `805d7a14` | `convert_List` | 32 | Breve; unica chiamata a `MCDBMgr::Convert_List(void*, void*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_List(void*, void*, voi…` | `acedbparse` |
| `805d7a34` | `create_List` | 16 | Breve; unica chiamata a `MCDBMgr::Create_List(void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Create_List(void**)` | `acedbparse` |
| `805d7a44` | `convert_AliasName` | 32 | Breve; unica chiamata a `MCDBMgr::Convert_AliasName(void*, char*, void**)`. Dati: `g_pQueryInternal` | `MCDBMgr::Convert_AliasName(void*, char*…` | `acedbparse` |
| `805d7a64` | `init_StrName` | 12 | Breve; unica chiamata a `M_Memset(void*, int, unsigned long)` | `M_Memset(void*, int, unsigned long)` | `acedbparse` |
| `8061a558` | `PCMutex::~PCMutex()` | 28 | Dati: `_ZTV11PCSemaphore`, `_ZTV7PCMutex` | — | in tabella: `_ZTV7PCMutex` |
| `8061a574` | `PCMutex::~PCMutex()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11PCSemaphore`, `_ZTV7PCMutex` | `operator delete(void*)` | in tabella: `_ZTV7PCMutex` |
| `8061a590` | `PCMutex::Destroy()` | 8 | Breve; unica chiamata a `PCSemaphore::Destroy()` | `PCSemaphore::Destroy()` | in tabella: `_ZTV7CCMutex`, `_ZTV7PCMutex` |
| `8061a6b8` | `_CCDeviceMonitor::~_CCDeviceMonitor()` | 16 | Dati: `_ZTV16_CCDeviceMonitor` | — | in tabella: `_ZTV16_CCDeviceMonitor` |
| `8061a6c8` | `_CCDeviceMonitor::~_CCDeviceMonitor()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV16_CCDeviceMonitor` | `operator delete(void*)` | in tabella: `_ZTV16_CCDeviceMonitor` |
| `8061a6d8` | `_CCDeviceMonitor::FlagCreate()` | 8 |  | — | in tabella: `_ZTV16_CCDeviceMonitor`, `_ZTV19_CCUSBDeviceMonitor` |
| `8061a6e0` | `_CCLocalDeviceMonitor::~_CCLocalDeviceMonitor()` | 16 | Dati: `_ZTV16_CCDeviceMonitor` | — | in tabella: `_ZTV21_CCLocalDeviceMonitor` |
| `8061a6f0` | `_CCLocalDeviceMonitor::~_CCLocalDeviceMonitor()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV16_CCDeviceMonitor` | `operator delete(void*)` | in tabella: `_ZTV21_CCLocalDeviceMonitor` |
| `8061a700` | `_CC1394DeviceMonitor::~_CC1394DeviceMonitor()` | 16 | Dati: `_ZTV16_CCDeviceMonitor` | — | in tabella: `_ZTV20_CC1394DeviceMonitor` |
| `8061a710` | `_CC1394DeviceMonitor::~_CC1394DeviceMonitor()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV16_CCDeviceMonitor` | `operator delete(void*)` | in tabella: `_ZTV20_CC1394DeviceMonitor` |
| `8061a720` | `_CCUSBDeviceMonitor::~_CCUSBDeviceMonitor()` | 16 | Dati: `_ZTV16_CCDeviceMonitor` | — | in tabella: `_ZTV19_CCUSBDeviceMonitor` |
| `8061a730` | `_CCUSBDeviceMonitor::~_CCUSBDeviceMonitor()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV16_CCDeviceMonitor` | `operator delete(void*)` | in tabella: `_ZTV19_CCUSBDeviceMonitor` |
| `8061a7c8` | `CCDispatcher::~CCDispatcher()` | 16 | Dati: `_ZTV12CCDispatcher` | — | in tabella: `_ZTV12CCDispatcher` |
| `8061a7d8` | `CCDispatcher::~CCDispatcher()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV12CCDispatcher` | `operator delete(void*)` | in tabella: `_ZTV12CCDispatcher` |
| `8061a7e8` | `CCDevice::~CCDevice()` | 16 | Dati: `_ZTV8CCDevice` | — | in tabella: `_ZTV8CCDevice` |
| `8061a7f8` | `CCDevice::~CCDevice()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV8CCDevice` | `operator delete(void*)` | in tabella: `_ZTV8CCDevice` |
| `8061a808` | `non-virtual thunk to CCDirectory::~CCDirectory()` | 8 | Breve; unica chiamata a `CCDirectory::~CCDirectory()` | `CCDirectory::~CCDirectory()` | in tabella: `_ZTV11CCDirectory` |
| `8061a810` | `CCDirectory::~CCDirectory()` | 28 | Dati: `_ZTV12CCDispatcher`, `_ZTV8CCDevice` | — | `non-virtual thunk to CCDirectory::~CCDi…` |
| `8061a82c` | `non-virtual thunk to CCDirectory::~CCDirectory()` | 8 | Breve; unica chiamata a `CCDirectory::~CCDirectory()` | `CCDirectory::~CCDirectory()` | in tabella: `_ZTV11CCDirectory` |
| `8061a834` | `CCDirectory::~CCDirectory()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV12CCDispatcher`, `_ZTV8CCDevice` | `operator delete(void*)` | `non-virtual thunk to CCDirectory::~CCDi…` |
| `8061a850` | `smPCDir::~smPCDir()` | 16 | Dati: `_ZTV5PCDir` | — | in tabella: `_ZTV7smPCDir` |
| `8061a860` | `smPCDir::~smPCDir()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV5PCDir` | `operator delete(void*)` | in tabella: `_ZTV7smPCDir` |
| `8061a870` | `non-virtual thunk to CCDirectory::SubscribeEvent(int, CTEvent const*, bool)` | 8 | Breve; unica chiamata a `CCDirectory::SubscribeEvent(int, CTEvent const*, bool)` | `CCDirectory::SubscribeEvent(int, CTEven…` | in tabella: `_ZTV11CCDirectory` |
| `8061a878` | `non-virtual thunk to CCDirectory::UnsubscribeEvent(int, CTEvent const*)` | 8 | Breve; unica chiamata a `CCDirectory::UnsubscribeEvent(int, CTEvent const*)` | `CCDirectory::UnsubscribeEvent(int, CTEv…` | in tabella: `_ZTV11CCDirectory` |
| `8061a898` | `CCURIString::~CCURIString()` | 16 | Dati: `_ZTV11CCURIString` | — | in tabella: `_ZTV11CCURIString` |
| `8061a8a8` | `CCURIString::~CCURIString()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11CCURIString` | `operator delete(void*)` | in tabella: `_ZTV11CCURIString` |
| `8061a9f8` | `MCMetadata::SetClusterStaticRuleForText(long (*)(unsigned short, unsigned short*, unsigned short*))` | 8 |  | — | in tabella: `_ZTV10MCMetadata`, `_ZTV11MCTableLife` |
| `8061aa50` | `CCList::~CCList()` | 28 | Dati: `_ZTV11PCSemaphore`, `_ZTV7PCMutex` | — | in tabella: `_ZTV6CCList` |
| `8061aa6c` | `CCList::~CCList()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11PCSemaphore`, `_ZTV7PCMutex` | `operator delete(void*)` | in tabella: `_ZTV6CCList` |
| `8061ab20` | `CCIODevice::~CCIODevice()` | 16 | Dati: `_ZTV8CCDevice` | — | in tabella: `_ZTV10CCIODevice` |
| `8061ab30` | `CCIODevice::~CCIODevice()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV8CCDevice` | `operator delete(void*)` | in tabella: `_ZTV10CCIODevice` |
| `8061ab40` | `CCBlockDevice::~CCBlockDevice()` | 16 | Dati: `_ZTV8CCDevice` | — | in tabella: `_ZTV13CCBlockDevice` |
| `8061ab50` | `CCBlockDevice::~CCBlockDevice()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV8CCDevice` | `operator delete(void*)` | in tabella: `_ZTV13CCBlockDevice` |
| `8061ab60` | `MCThread::ThreadMain(void*)` | 16 | Chiama tramite puntatore | — | via puntatore: `MCThread::Create(void*)` |
| `8061ab70` | `MCThread::~MCThread()` | 100 | Dati: `_ZTV8PCThread` | — | in tabella: `_ZTV8MCThread` |
| `8061abd4` | `MCThread::~MCThread()` | 116 | Dati: `_ZTV8PCThread` | `operator delete(void*)` | in tabella: `_ZTV8MCThread` |
| `8061ac48` | `CCSemaphore::~CCSemaphore()` | 16 | Dati: `_ZTV11PCSemaphore` | — | in tabella: `_ZTV11CCSemaphore` |
| `8061ac58` | `CCSemaphore::~CCSemaphore()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11PCSemaphore` | `operator delete(void*)` | in tabella: `_ZTV11CCSemaphore` |
| `8061aca8` | `CCMutex::~CCMutex()` | 28 | Dati: `_ZTV11PCSemaphore`, `_ZTV7PCMutex` | — | in tabella: `_ZTV7CCMutex` |
| `8061acc4` | `CCMutex::~CCMutex()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11PCSemaphore`, `_ZTV7PCMutex` | `operator delete(void*)` | in tabella: `_ZTV7CCMutex` |
| `8061ad88` | `MintUmsSyncTrace::~MintUmsSyncTrace()` | 40 | Breve; unica chiamata a `MCSyncTrace::~MCSyncTrace()`. Dati: `_ZTV16MintUmsSyncTrace` | `MCSyncTrace::~MCSyncTrace()` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `8061adb0` | `MintUmsSyncTrace::~MintUmsSyncTrace()` | 52 | Dati: `_ZTV16MintUmsSyncTrace` | `MCSyncTrace::~MCSyncTrace()`, `operator delete(void*)` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `8061ae18` | `PCFile::~PCFile()` | 28 | Dati: `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | — | in tabella: `_ZTV6PCFile` |
| `8061ae34` | `PCFile::~PCFile()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | `operator delete(void*)` | in tabella: `_ZTV6PCFile` |
| `8061ae50` | `PCDir::~PCDir()` | 16 | Dati: `_ZTV5PCDir` | — | in tabella: `_ZTV5PCDir` |
| `8061ae60` | `PCDir::~PCDir()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV5PCDir` | `operator delete(void*)` | in tabella: `_ZTV5PCDir` |
| `8061ae88` | `PCList::~PCList()` | 28 | Dati: `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | — | in tabella: `_ZTV6PCList` |
| `8061aea4` | `PCList::~PCList()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | `operator delete(void*)` | in tabella: `_ZTV6PCList` |
| `8061aef0` | `PCSemaphore::~PCSemaphore()` | 16 | Dati: `_ZTV11PCSemaphore` | — | in tabella: `_ZTV11PCSemaphore` |
| `8061af00` | `PCSemaphore::~PCSemaphore()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11PCSemaphore` | `operator delete(void*)` | in tabella: `_ZTV11PCSemaphore` |
| `8061af10` | `PCThread::~PCThread()` | 100 | Dati: `_ZTV8PCThread` | — | in tabella: `_ZTV8PCThread` |
| `8061af74` | `PCThread::~PCThread()` | 116 | Dati: `_ZTV8PCThread` | `operator delete(void*)` | in tabella: `_ZTV8PCThread` |
| `8061b050` | `non-virtual thunk to CCFile::~CCFile()` | 8 | Breve; unica chiamata a `CCFile::~CCFile()` | `CCFile::~CCFile()` | in tabella: `_ZTV6CCFile` |
| `8061b058` | `CCFile::~CCFile()` | 28 | Dati: `_ZTV12CCDispatcher`, `_ZTV8CCDevice` | — | `non-virtual thunk to CCFile::~CCFile()` |
| `8061b074` | `non-virtual thunk to CCFile::~CCFile()` | 8 | Breve; unica chiamata a `CCFile::~CCFile()` | `CCFile::~CCFile()` | in tabella: `_ZTV6CCFile` |
| `8061b07c` | `CCFile::~CCFile()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV12CCDispatcher`, `_ZTV8CCDevice` | `operator delete(void*)` | `non-virtual thunk to CCFile::~CCFile()` |
| `8061b098` | `smPCFile::~smPCFile()` | 28 | Dati: `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | — | in tabella: `_ZTV8smPCFile` |
| `8061b0b4` | `smPCFile::~smPCFile()` | 28 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | `operator delete(void*)` | in tabella: `_ZTV8smPCFile` |
| `8061b0d0` | `non-virtual thunk to CCFile::SubscribeEvent(int, CTEvent const*, bool)` | 8 | Breve; unica chiamata a `CCFile::SubscribeEvent(int, CTEvent const*, bool)` | `CCFile::SubscribeEvent(int, CTEvent con…` | in tabella: `_ZTV6CCFile` |
| `8061b0d8` | `non-virtual thunk to CCFile::UnsubscribeEvent(int, CTEvent const*)` | 8 | Breve; unica chiamata a `CCFile::UnsubscribeEvent(int, CTEvent const*)` | `CCFile::UnsubscribeEvent(int, CTEvent c…` | in tabella: `_ZTV6CCFile` |
| `8061b138` | `non-virtual thunk to CCTask::~CCTask()` | 8 | Breve; unica chiamata a `CCTask::~CCTask()` | `CCTask::~CCTask()` | in tabella: `_ZTV6CCTask` |
| `8061b140` | `non-virtual thunk to CCTask::~CCTask()` | 8 | Breve; unica chiamata a `CCTask::~CCTask()` | `CCTask::~CCTask()` | in tabella: `_ZTV6CCTask` |
| `8061b148` | `CCTask::~CCTask()` | 192 | Dati: `_ZTV8PCThread`, `_ZTV6CCTask`, `_ZTV7CCQueue` +1 | `_Unwind_Resume` | `non-virtual thunk to CCTask::~CCTask()`, `non-virtual thunk to CCTask::~CCTask()` |
| `8061b208` | `non-virtual thunk to CCTask::~CCTask()` | 8 | Breve; unica chiamata a `CCTask::~CCTask()` | `CCTask::~CCTask()` | in tabella: `_ZTV6CCTask` |
| `8061b210` | `non-virtual thunk to CCTask::~CCTask()` | 8 | Breve; unica chiamata a `CCTask::~CCTask()` | `CCTask::~CCTask()` | in tabella: `_ZTV6CCTask` |
| `8061b218` | `CCTask::~CCTask()` | 196 | Dati: `_ZTV8PCThread`, `_ZTV6CCTask`, `_ZTV9CCHandler` +1 | `operator delete(void*)`, `_Unwind_Resume` | `non-virtual thunk to CCTask::~CCTask()`, `non-virtual thunk to CCTask::~CCTask()` |
| `8061b2dc` | `non-virtual thunk to CCTask::Destroy()` | 8 | Breve; unica chiamata a `CCTask::Destroy()` | `CCTask::Destroy()` | in tabella: `_ZTV6CCTask` |
| `8061b2e4` | `non-virtual thunk to CCTask::Destroy()` | 8 | Breve; unica chiamata a `CCTask::Destroy()` | `CCTask::Destroy()` | in tabella: `_ZTV6CCTask` |
| `8061b308` | `CCThread::~CCThread()` | 100 | Dati: `_ZTV8PCThread` | — | in tabella: `_ZTV8CCThread` |
| `8061b36c` | `CCThread::~CCThread()` | 116 | Dati: `_ZTV8PCThread` | `operator delete(void*)` | in tabella: `_ZTV8CCThread` |
| `8061b638` | `MIDB::~MIDB()` | 16 | Dati: `_ZTV4MIDB` | — | in tabella: `_ZTV4MIDB` |
| `8061b648` | `MIDB::~MIDB()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV4MIDB` | `operator delete(void*)` | in tabella: `_ZTV4MIDB` |
| `8061b658` | `MCDBMgr::GetTxnID()` | 16 |  | — | in tabella: `_ZTV7MCDBMgr` |
| `8061b998` | `MIValue::~MIValue()` | 16 | Dati: `_ZTV7MIValue` | — | in tabella: `_ZTV7MIValue` |
| `8061b9a8` | `MIValue::~MIValue()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV7MIValue` | `operator delete(void*)` | in tabella: `_ZTV7MIValue` |
| `8061b9b8` | `MIValue::GetType()` | 8 |  | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_AVG` |
| `8061b9c0` | `MIValue::CheckType()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCValue`, `_ZTV7MIValue` |
| `8061b9c8` | `MIValue::ConvertType(long)` | 8 | Restituisce sempre -17001 | — | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_AVG` |
| `8061b9d0` | `MIValue::GetSize()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery`, `_ZTV7MCTable` |
| `8061b9d8` | `MIValue::GetListCnt()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCField`, `_ZTV7MCTable` |
| `8061b9e0` | `MIValue::GetList(long)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCField`, `_ZTV7MCTable` |
| `8061b9e8` | `MIValue::SetAliasName(char*)` | 8 | Breve; unica chiamata a `M_Strcpy(char*, char const*)` | `M_Strcpy(char*, char const*)` | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_ADD` |
| `8061b9f0` | `MIValue::GetAliasName()` | 8 |  | — | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_ADD` |
| `8061b9f8` | `MIValue::GetTableID()` | 8 | Restituisce sempre 40 | — | in tabella: `_ZTV10MCSubQuery`, `_ZTV7MCTable` |
| `8061ba00` | `MCTable::~MCTable()` | 112 | Dati: `_ZTV7MIValue`, `_ZTV7MCTable` | — | in tabella: `_ZTV7MCTable` |
| `8061ba70` | `MCTable::~MCTable()` | 120 | Dati: `_ZTV7MIValue`, `_ZTV7MCTable` | `operator delete(void*)` | in tabella: `_ZTV7MCTable` |
| `8061bae8` | `MCTable::GetValue()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCTable` |
| `8061baf0` | `MCTable::GetValue(MSTValue*, bool)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCTable` |
| `8061baf8` | `MCTable::GetValue(MSTValue**, MSTValue**)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCTable` |
| `8061bb00` | `MCTable::GetType()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCTable` |
| `8061bb08` | `MCTable::GetClassType()` | 8 | Restituisce sempre 3 | — | in tabella: `_ZTV7MCTable` |
| `8061bb10` | `MCTable::CheckType()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCTable` |
| `8061bb18` | `MCTable::CopyClone()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCTable` |
| `8061bb20` | `MCTable::GetAliasName()` | 24 |  | — | in tabella: `_ZTV7MCTable` |
| `8061bb38` | `MCSubQuery::~MCSubQuery()` | 112 | Dati: `_ZTV7MIValue`, `_ZTV10MCSubQuery` | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bba8` | `MCSubQuery::~MCSubQuery()` | 120 | Dati: `_ZTV7MIValue`, `_ZTV10MCSubQuery` | `operator delete(void*)` | in tabella: `_ZTV10MCSubQuery` |
| `8061bc20` | `MCSubQuery::GetValue()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc28` | `MCSubQuery::GetValue(MSTValue*, bool)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc30` | `MCSubQuery::GetValue(MSTValue**, MSTValue**)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc38` | `MCSubQuery::GetType()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc40` | `MCSubQuery::GetClassType()` | 8 | Restituisce sempre 5 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc48` | `MCSubQuery::CheckType()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc50` | `MCSubQuery::CopyClone()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc58` | `MCSubQuery::GetListCnt()` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bc6c` | `MCSubQuery::GetList(long)` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCSubQuery` |
| `8061bcd0` | `MIStatement::~MIStatement()` | 16 | Dati: `_ZTV11MIStatement` | — | in tabella: `_ZTV11MIStatement` |
| `8061bce0` | `MIStatement::~MIStatement()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11MIStatement` | `operator delete(void*)` | in tabella: `_ZTV11MIStatement` |
| `8061bd18` | `CCErrorManager::~CCErrorManager()` | 48 | Dati: `_ZTV14CCErrorManager`, `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | — | in tabella: `_ZTV14CCErrorManager` |
| `8061bd48` | `CCErrorManager::~CCErrorManager()` | 48 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV14CCErrorManager`, `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | `operator delete(void*)` | in tabella: `_ZTV14CCErrorManager` |
| `8061bd90` | `CCHandler::~CCHandler()` | 16 | Dati: `_ZTV9CCHandler` | — | in tabella: `_ZTV9CCHandler` |
| `8061bda0` | `CCHandler::~CCHandler()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV9CCHandler` | `operator delete(void*)` | in tabella: `_ZTV9CCHandler` |
| `8061bdc8` | `CCQueue::~CCQueue()` | 16 | Dati: `_ZTV7CCQueue` | — | in tabella: `_ZTV7CCQueue` |
| `8061bdd8` | `CCQueue::~CCQueue()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV7CCQueue` | `operator delete(void*)` | in tabella: `_ZTV7CCQueue` |
| `8061c1a0` | `MICursor::~MICursor()` | 16 | Dati: `_ZTV8MICursor` | — | in tabella: `_ZTV8MICursor` |
| `8061c1b0` | `MICursor::~MICursor()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV8MICursor` | `operator delete(void*)` | in tabella: `_ZTV8MICursor` |
| `8061c1c0` | `MCCursor::IsHoldCursor()` | 20 |  | — | in tabella: `_ZTV8MCCursor` |
| `8061c1d4` | `MCCursor::IsModified(long)` | 44 |  | — | in tabella: `_ZTV8MCCursor` |
| `8061c200` | `MCCursor::IsFromBTreeIter()` | 48 | Chiama tramite puntatore | — | in tabella: `_ZTV8MCCursor` |
| `8061c230` | `MCCursor::GetTableID()` | 8 |  | — | in tabella: `_ZTV8MCCursor` |
| `8061cad8` | `MCValue::~MCValue()` | 164 | Dati: `_ZTV7MCValue`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV7MCValue` |
| `8061cb7c` | `MCValue::~MCValue()` | 172 | Dati: `_ZTV7MCValue`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV7MCValue` |
| `8061cc28` | `MCValue::GetClassType()` | 8 | Restituisce sempre 1 | — | in tabella: `_ZTV7MCValue` |
| `8061cc30` | `MCValue::GetSize()` | 24 |  | — | in tabella: `_ZTV7MCValue` |
| `8061cc48` | `MCField::~MCField()` | 16 | Dati: `_ZTV7MIValue` | — | in tabella: `_ZTV7MCField` |
| `8061cc58` | `MCField::~MCField()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV7MIValue` | `operator delete(void*)` | in tabella: `_ZTV7MCField` |
| `8061cc68` | `MCField::GetValue()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV7MCField` |
| `8061cc70` | `MCField::GetClassType()` | 8 | Restituisce sempre 2 | — | in tabella: `_ZTV7MCField` |
| `8061cc78` | `MCField::GetSize()` | 12 |  | — | in tabella: `_ZTV7MCField` |
| `8061cc84` | `MCField::GetAliasName()` | 24 |  | — | in tabella: `_ZTV7MCField` |
| `8061cc9c` | `MCField::GetType()` | 28 |  | — | in tabella: `_ZTV7MCField` |
| `8061ccb8` | `MCField::GetTableID()` | 8 |  | — | in tabella: `_ZTV7MCField` |
| `8061ccc0` | `MIFunction::~MIFunction()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | `MIFunction_Datetime::~MIFunction_Dateti…`, `MIFunction_Datetime::~MIFunction_Dateti…`, `MCFunc_Now::~MCFunc_Now()`, `MCFunc_Now::~MCFunc_Now()`, `MCFunc_DateAdd::~MCFunc_DateAdd()` +19 |
| `8061cda8` | `MIFunction::~MIFunction()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV10MIFunction` |
| `8061ce90` | `MIFunction::~MIFunction()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MIFunction` |
| `8061cf80` | `MIFunction::GetClassType()` | 8 | Restituisce sempre 16 | — | in tabella: `_ZTV10MIFunction` |
| `8061cf88` | `MIFunction::GetSize()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MIFunction`, `_ZTV14MCFunc_Compare` |
| `8061cf90` | `MIFunction::CheckType()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MIFunction` |
| `8061cf98` | `MIFunction::GetListCnt()` | 8 |  | — | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_ADD` |
| `8061cfa0` | `MIFunction::GetList(long)` | 20 |  | — | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_ADD` |
| `8061cfb4` | `MIFunction_Arithmetic::~MIFunction_Arithmetic()` | 288 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue`, `_ZTV21MIFunction_Arithmetic` | `operator delete[](void*)` | in tabella: `_ZTV21MIFunction_Arithmetic` |
| `8061d0d4` | `MIFunction_Arithmetic::~MIFunction_Arithmetic()` | 296 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue`, `_ZTV21MIFunction_Arithmetic` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV21MIFunction_Arithmetic` |
| `8061d1fc` | `MIFunction_Arithmetic::GetClassType()` | 8 | Restituisce sempre 20 | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8061d204` | `MIFunction_Arithmetic::GetSize()` | 8 |  | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8061d20c` | `MIFunction_Arithmetic::GetValue()` | 8 |  | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8061d214` | `MIFunction_Datetime::~MIFunction_Datetime()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV19MIFunction_Datetime` |
| `8061d278` | `MIFunction_Datetime::~MIFunction_Datetime()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV19MIFunction_Datetime` |
| `8061d2e4` | `MIFunction_Datetime::GetType()` | 8 |  | — | in tabella: `_ZTV10MCFunc_Now`, `_ZTV14MCFunc_DateAdd` |
| `8061d2ec` | `MIFunction_Datetime::ConvertType(long)` | 16 |  | — | in tabella: `_ZTV10MCFunc_Now`, `_ZTV14MCFunc_DateAdd` |
| `8061d2fc` | `MIFunction_Datetime::calculate(MSTValue**, long*)` | 8 | Vuota: non fa nulla | — | in tabella: `_ZTV19MIFunction_Datetime` |
| `8061d304` | `MCFunc_Now::~MCFunc_Now()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_Now` |
| `8061d368` | `MCFunc_Now::~MCFunc_Now()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_Now` |
| `8061d3d4` | `MCFunc_DateAdd::~MCFunc_DateAdd()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_DateAdd` |
| `8061d438` | `MCFunc_DateAdd::~MCFunc_DateAdd()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_DateAdd` |
| `8061d4a4` | `MCFunc_DateSub::~MCFunc_DateSub()` | 124 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV14MCFunc_DateSub` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_DateSub` |
| `8061d520` | `MCFunc_DateSub::~MCFunc_DateSub()` | 132 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV14MCFunc_DateSub` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_DateSub` |
| `8061d5a4` | `MCFunc_DateDiff::~MCFunc_DateDiff()` | 124 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV15MCFunc_DateDiff` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV15MCFunc_DateDiff` |
| `8061d620` | `MCFunc_DateDiff::~MCFunc_DateDiff()` | 132 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV15MCFunc_DateDiff` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV15MCFunc_DateDiff` |
| `8061d6a4` | `MCFunc_DateFormat::~MCFunc_DateFormat()` | 152 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV17MCFunc_DateFormat` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV17MCFunc_DateFormat` |
| `8061d73c` | `MCFunc_DateFormat::~MCFunc_DateFormat()` | 160 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV17MCFunc_DateFormat` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV17MCFunc_DateFormat` |
| `8061d7dc` | `MCFunc_DateFormat::GetSize()` | 8 |  | — | in tabella: `_ZTV17MCFunc_DateFormat` |
| `8061d7e4` | `MCFunc_DatePart::~MCFunc_DatePart()` | 124 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV15MCFunc_DatePart` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV15MCFunc_DatePart` |
| `8061d860` | `MCFunc_DatePart::~MCFunc_DatePart()` | 132 | Dati: `_ZTV21MIFunction_Arithmetic`, `_ZTV15MCFunc_DatePart` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV15MCFunc_DatePart` |
| `8061d8e4` | `MCFunc_DatePart::GetSize()` | 8 |  | — | in tabella: `_ZTV15MCFunc_DatePart` |
| `8061d8ec` | `MIFunction_Aggregate::~MIFunction_Aggregate()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV20MIFunction_Aggregate` |
| `8061d9d4` | `MIFunction_Aggregate::~MIFunction_Aggregate()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV20MIFunction_Aggregate` |
| `8061dac4` | `MIFunction_Aggregate::GetClassType()` | 8 | Restituisce sempre 19 | — | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `8061dacc` | `MIFunction_Aggregate::GetValue()` | 8 |  | — | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `8061dad4` | `MIFunction_Aggregate::GetValue(MSTValue*, bool)` | 8 |  | — | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `8061dadc` | `MIFunction_Aggregate::GetValue(MSTValue**, MSTValue**)` | 8 |  | — | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `8061dae4` | `MIFunction_Aggregate::SetDistinct(bool)` | 8 |  | — | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `8061daec` | `MIFunction_Aggregate::prepare()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCFunc_SUM`, `_ZTV12MCFunc_COUNT` |
| `8061daf4` | `MCFunc_UMINUS::~MCFunc_UMINUS()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV13MCFunc_UMINUS` |
| `8061db58` | `MCFunc_UMINUS::~MCFunc_UMINUS()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV13MCFunc_UMINUS` |
| `8061dbc4` | `MCFunc_ADD::~MCFunc_ADD()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_ADD` |
| `8061dc28` | `MCFunc_ADD::~MCFunc_ADD()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_ADD` |
| `8061dc94` | `MCFunc_SUB::~MCFunc_SUB()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_SUB` |
| `8061dcf8` | `MCFunc_SUB::~MCFunc_SUB()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_SUB` |
| `8061dd64` | `MCFunc_MUL::~MCFunc_MUL()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_MUL` |
| `8061ddc8` | `MCFunc_MUL::~MCFunc_MUL()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_MUL` |
| `8061de34` | `MCFunc_DIV::~MCFunc_DIV()` | 100 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_DIV` |
| `8061de98` | `MCFunc_DIV::~MCFunc_DIV()` | 108 | Dati: `_ZTV21MIFunction_Arithmetic` | `MIFunction::~MIFunction()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_DIV` |
| `8061df04` | `MCFunc_SUM::~MCFunc_SUM()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_SUM` |
| `8061dfec` | `MCFunc_SUM::~MCFunc_SUM()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_SUM` |
| `8061e0dc` | `MCFunc_AVG::~MCFunc_AVG()` | 288 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue`, `_ZTV10MCFunc_AVG` | `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_AVG` |
| `8061e1fc` | `MCFunc_AVG::~MCFunc_AVG()` | 296 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue`, `_ZTV10MCFunc_AVG` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_AVG` |
| `8061e324` | `MCFunc_MIN::~MCFunc_MIN()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_MIN` |
| `8061e40c` | `MCFunc_MIN::~MCFunc_MIN()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_MIN` |
| `8061e4fc` | `MCFunc_MAX::~MCFunc_MAX()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_MAX` |
| `8061e5e4` | `MCFunc_MAX::~MCFunc_MAX()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_MAX` |
| `8061e6d4` | `MCFunc_COUNT::~MCFunc_COUNT()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV12MCFunc_COUNT` |
| `8061e7bc` | `MCFunc_COUNT::~MCFunc_COUNT()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV12MCFunc_COUNT` |
| `8061e8ac` | `MCFunc_Compare::~MCFunc_Compare()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_Compare` |
| `8061e994` | `MCFunc_Compare::~MCFunc_Compare()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_Compare` |
| `8061ea84` | `MCFunc_Compare::GetValue()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Compare` |
| `8061ea8c` | `MCFunc_Compare::GetValue(MSTValue*, bool)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Compare` |
| `8061ea94` | `MCFunc_Compare::GetValue(MSTValue**, MSTValue**)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Compare` |
| `8061ea9c` | `MCFunc_Compare::GetClassType()` | 8 | Restituisce sempre 17 | — | in tabella: `_ZTV14MCFunc_Compare` |
| `8061eaa4` | `MCFunc_Compare::CopyClone()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Compare` |
| `8061eaac` | `MCFunc_Logical::~MCFunc_Logical()` | 232 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_Logical` |
| `8061eb94` | `MCFunc_Logical::~MCFunc_Logical()` | 240 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_Logical` |
| `8061ec84` | `MCFunc_Logical::GetValue()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Logical` |
| `8061ec8c` | `MCFunc_Logical::GetValue(MSTValue*, bool)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Logical` |
| `8061ec94` | `MCFunc_Logical::GetValue(MSTValue**, MSTValue**)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Logical` |
| `8061ec9c` | `MCFunc_Logical::GetClassType()` | 8 | Restituisce sempre 18 | — | in tabella: `_ZTV14MCFunc_Logical` |
| `8061eca4` | `MCFunc_Logical::CopyClone()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCFunc_Logical` |
| `8061ecac` | `MCList::~MCList()` | 316 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue`, `_ZTV8MCQPJoin` | `operator delete[](void*)` | in tabella: `_ZTV6MCList` |
| `8061ede8` | `MCList::~MCList()` | 324 | Dati: `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV6MCList` |
| `8061ef2c` | `MCList::GetValue()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV6MCList` |
| `8061ef34` | `MCList::GetValue(MSTValue*, bool)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV6MCList` |
| `8061ef3c` | `MCList::GetValue(MSTValue**, MSTValue**)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV6MCList` |
| `8061ef44` | `MCList::GetClassType()` | 8 | Restituisce sempre 4 | — | in tabella: `_ZTV6MCList` |
| `8061ef4c` | `MCList::CopyClone()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV6MCList` |
| `8061ef54` | `MCList::GetListCnt()` | 8 |  | — | in tabella: `_ZTV6MCList` |
| `8061ef5c` | `MCList::GetList(long)` | 20 |  | — | in tabella: `_ZTV6MCList` |
| `8061ef70` | `MCCorrAttr::~MCCorrAttr()` | 324 | Dati: `_ZTV10MCCorrAttr`, `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete[](void*)` | in tabella: `_ZTV10MCCorrAttr` |
| `8061f0b4` | `MCCorrAttr::~MCCorrAttr()` | 332 | Dati: `_ZTV10MCCorrAttr`, `_ZTV10MIFunction`, `_ZTV7MIValue` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCCorrAttr` |
| `8061f200` | `MCCorrAttr::GetValue()` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCCorrAttr` |
| `8061f214` | `MCCorrAttr::GetValue(MSTValue*, bool)` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCCorrAttr` |
| `8061f228` | `MCCorrAttr::GetValue(MSTValue**, MSTValue**)` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCCorrAttr` |
| `8061f23c` | `MCCorrAttr::GetType()` | 36 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCCorrAttr` |
| `8061f260` | `MCCorrAttr::GetClassType()` | 8 | Restituisce sempre 21 | — | in tabella: `_ZTV10MCCorrAttr` |
