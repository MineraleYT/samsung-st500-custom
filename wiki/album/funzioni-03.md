# Database degli album: funzioni, parte 3 di 8

[Inizio](../README.md) · [Database degli album](README.md) · [precedente](funzioni-02.md) · [successiva](funzioni-04.md)

## Database album (MintDB / Acebed) (continua)

400 funzioni, da `80563bdc` a `805845f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80563bdc` | `MCCursorNavigator::GetStringField16(int, MIRecordSet*)` | 200 | Chiama tramite puntatore | `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)` | `MCAceDBHandler::diffResultForString16(l…`, `MCAceDBHandler::GetCursorNavIdForString…`, `MCAceDBHandler::GetStringField16(int, i…`, `MCCursorNavigator::SetData(MCFieldIO*, …`, `MCCursorNavigator::GetDataFromDB(int, u…` |
| `80563ca4` | `MCCursorNavigator::GetFloatField(int, MIRecordSet*)` | 104 | Chiama tramite puntatore | — | `MCCursorNavigator::SetData(MCFieldIO*, …`, `MCCursorNavigator::GetDataFromDB(int, u…` |
| `80563d0c` | `MCCursorNavigator::ExecDML(char const*, MIRecordSet**)` | 388 | Chiama tramite puntatore | — | `MCAceDBHandler::CreateRIDIndex(int, cha…`, `MCAceDBHandler::LoadLastRID(int, char*,…`, `MCAceDBHandler::ExecDML(int, char const…`, `MCCursorNavigator::ExecuteQuery(MCField…` |
| `80563e90` | `MCCursorNavigator::ExecDML(MIRecordSet**)` | 376 | Chiama tramite puntatore | — | `MCAceDBHandler::ExecDML(int, void**)`, `MCCursorNavigator::MoveToRID(unsigned l…`, `MCCursorNavigator::MoveToRIDForCN(unsig…` |
| `80564008` | `MCDBEntirety::MCDBEntirety()` | 28 | Dati: `_ZTV12MCDBEntirety` | — | — |
| `80564024` | `MCDBEntirety::MCDBEntirety()` | 28 | Dati: `_ZTV12MCDBEntirety` | — | `MCSyncTrace::Create(char const*, char c…` |
| `80564040` | `MCDBEntirety::~MCDBEntirety()` | 16 | Dati: `_ZTV12MCDBEntirety` | — | — |
| `80564050` | `MCDBEntirety::~MCDBEntirety()` | 16 | Dati: `_ZTV12MCDBEntirety` | — | — |
| `80564060` | `MCDBEntirety::SaveState()` | 88 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCDBEntirety` |
| `805640b8` | `MCDBEntirety::LoadState(long, char*, char*, char*)` | 380 | Testi: `select %s from`, `hint index` | `PCString::Print(char*, char const*, ...)`, `PCString::Length(char const*)`, `PCString::Copy(char*, char const*)` | in tabella: `_ZTV12MCDBEntirety` |
| `80564234` | `MCDBEntirety::Create(MCDatabase*, char const*, char const*, char*, char*, char*)` | 428 | Testi: `select %s from`, `hint index` | `PCString::Print(char*, char const*, ...)`, `PCString::Length(char const*)`, `PCString::Copy(char*, char const*)`, `operator new[](unsigned long)`, `operator new(unsigned long)` | in tabella: `_ZTV12MCDBEntirety` |
| `805643e0` | `MCDBEntirety::Destroy()` | 244 | Chiama tramite puntatore | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV12MCDBEntirety` |
| `805644d4` | `MCDBEntirety::IsEOF()` | 68 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCDBEntirety` |
| `80564518` | `MCDBEntirety::MoveNext()` | 168 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCDBEntirety` |
| `805645c0` | `MCDBEntirety::GetUsrConst(unsigned long*)` | 12 |  | — | in tabella: `_ZTV12MCDBEntirety` |
| `805645cc` | `MCDBEntirety::GetPath(long, char*)` | 48 | Breve; unica chiamata a `PCString::Copy(char*, char const*)` | `PCString::Copy(char*, char const*)` | in tabella: `_ZTV12MCDBEntirety` |
| `805645fc` | `MCDBEntirety::GetName(char*)` | 44 | Breve; unica chiamata a `PCString::Copy(char*, char const*)` | `PCString::Copy(char*, char const*)` | in tabella: `_ZTV12MCDBEntirety` |
| `80564628` | `MCDBEntirety::GetDate(unsigned long*)` | 24 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCDBEntirety` |
| `80564640` | `MCDBEntirety::GetSize(unsigned long*)` | 24 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCDBEntirety` |
| `80564658` | `MCDBMgr::RemoveInstanceNotFree(MIDB*)` | 152 | Dati: `_ZN7MCDBMgr16m_nDBInstanceCntE`, `_ZN7MCDBMgr14m_pDBInstancesE` | `operator delete(void*)` | — |
| `805646f0` | `MCDBMgr::RemoveInstance(MIDB*)` | 312 | Dati: `_ZN7MCDBMgr16m_nDBInstanceCntE`, `_ZN7MCDBMgr14m_pDBInstancesE` | `operator delete[](void*)`, `operator delete(void*)` | `CreateDB(char const*, char const*, long…`, `DropDB(char const*, char const*)`, `OpenDB(char const*, char const*, long (…`, `CloseDB(MIDB**, bool)`, `GetLogHead(char const*, char const*)` |
| `80564828` | `MCDBMgr::DropDB(char const*, char const*)` | 172 |  | `M_Strncpy(char*, char const*, unsigned …`, `M_Strncat(char*, char const*, unsigned …`, `M_RemoveDir` | `DropDB(char const*, char const*)` |
| `805648d4` | `MCDBMgr::checkCompatibility(char const*, char const*)` | 288 | Testi: `/Ace.dat` | `M_Strncpy(char*, char const*, unsigned …`, `M_Strncat(char*, char const*, unsigned …`, `M_Strlen(char const*)`, `MCBufferMgr::GetDBDescription(char cons…`, `M_Memcmp(void const*, void const*, unsi…` | `MCDBMgr::OpenDB(char const*, char const…` |
| `805649f4` | `MCDBMgr::CloseDB(bool)` | 632 |  | `MCTxnMgr::GetTxnCnt()`, `MCBufferMgr::FlushAll(bool)`, `MCTxnMgr::Checkpoint()`, `MCBufferMgr::UpdateLogHead(MSTLSN)`, `MCBufferMgr::UpdateDBState(long)` +9 | `CloseDB(MIDB**, bool)`, `GetLogHead(char const*, char const*)` |
| `80564c6c` | `MCDBMgr::CreateTable(char const*, long, MSTFieldSchema*, bool)` | 292 |  | `MCTBLMgr::CreateTable(char const*, MSTF…` | in tabella: `_ZTV7MCDBMgr` |
| `80564d90` | `MCDBMgr::DropTable(char const*)` | 188 |  | `MCTBLMgr::DropTable(char const*)` | in tabella: `_ZTV7MCDBMgr` |
| `80564e4c` | `MCDBMgr::TruncateTable(char const*)` | 188 |  | `MCTBLMgr::TruncateTable(char const*)` | in tabella: `_ZTV7MCDBMgr` |
| `80564f08` | `MCDBMgr::CreateIndex(char const*, char const*, char const*, long, bool, long)` | 240 |  | `MCTBLMgr::CreateIndex(char const*, char…` | in tabella: `_ZTV7MCDBMgr` |
| `80564ff8` | `MCDBMgr::DropIndex(char const*, char const*)` | 168 |  | `MCTBLMgr::DropIndex(char const*, char c…` | in tabella: `_ZTV7MCDBMgr` |
| `805650a0` | `MCDBMgr::InsertRec(char const*, MSTValue*, MSTFOffset*)` | 284 |  | `MCTBLMgr::InsertRec(long, char const*, …` | in tabella: `_ZTV7MCDBMgr` |
| `805651bc` | `MCDBMgr::DeleteRec(char const*, MSTFOffset)` | 240 |  | `MCTBLMgr::DeleteRec(long, char const*, …` | in tabella: `_ZTV7MCDBMgr` |
| `805652ac` | `MCDBMgr::UpdateRec(char const*, MSTFOffset*, long, char (*) [40], MSTValue*)` | 300 |  | `MCTBLMgr::UpdateRec(long, char const*, …` | in tabella: `_ZTV7MCDBMgr` |
| `805653d8` | `MCDBMgr::FindRec(char const*, MSTFOffset, long, char (*) [40], MSTValue*)` | 204 |  | `MCTBLMgr::FindRec(long, char const*, MS…` | in tabella: `_ZTV7MCDBMgr` |
| `805654a4` | `MCDBMgr::BeginTxn()` | 128 |  | `MCTxnMgr::BeginTxn(long*)` | in tabella: `_ZTV7MCDBMgr` |
| `80565524` | `MCDBMgr::CommitTxn()` | 460 | Chiama tramite puntatore | `MCTBLMgr::IsBulkMode()`, `MCTxnMgr::CommitTxn(long)`, `MCCursor::Finalize()`, `MCTBLMgr::ReturnAllTables()` | in tabella: `_ZTV7MCDBMgr` |
| `805656f0` | `MCDBMgr::AbortTxn()` | 612 | Chiama tramite puntatore | `MCTBLMgr::IsBulkMode()`, `MCTBLMgr::ResetBulk(char const*)`, `MCTxnMgr::AbortTxn(long)`, `MCCursor::Finalize()`, `MCTBLMgr::ReturnAllTables()` +2 | in tabella: `_ZTV7MCDBMgr` |
| `80565954` | `MCDBMgr::Checkpoint()` | 148 |  | `MCBufferMgr::FlushAll(bool)`, `MCTxnMgr::Checkpoint()` | in tabella: `_ZTV7MCDBMgr` |
| `805659e8` | `MCDBMgr::CreateCursor(MCQueryTree*, long, MICursor**, bool)` | 816 | Chiama tramite puntatore | `MCTxnMgr::FindTxnID(long)`, `operator new(unsigned long)`, `MCCursor::MCCursor()`, `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCCursor::SetID(long)` | `MCDBMgr::doUpdate(MCParseData*)`, `MCDBMgr::doSelect(MCParseData*, MIRecor…` |
| `80565d18` | `MCDBMgr::DestroyCursor(MICursor**)` | 336 | Chiama tramite puntatore | `MCCursor::GetID()`, `MCCursor::Finalize()` | in tabella: `_ZTV7MCDBMgr` |
| `80565e68` | `MCDBMgr::GetTableCnt()` | 20 |  | — | in tabella: `_ZTV7MCDBMgr` |
| `80565e7c` | `MCDBMgr::GetTableNames(char (*) [40])` | 16 | Breve; unica chiamata a `MCCatalogMgr::GetTableNames(char (*) [40])` | `MCCatalogMgr::GetTableNames(char (*) [4…` | in tabella: `_ZTV7MCDBMgr` |
| `80565e8c` | `MCDBMgr::GetRecCnt(char const*)` | 176 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetTableProperty(long, MS…` | in tabella: `_ZTV7MCDBMgr` |
| `80565f3c` | `MCDBMgr::ConvertNameToID(char const*, char const*, long*, long*)` | 156 |  | `MCCatalogMgr::ConvertNameToID(char cons…` | in tabella: `_ZTV7MCDBMgr` |
| `80565fd8` | `MCDBMgr::GetTableProperty(long, MSTTableProperty**)` | 16 | Breve; unica chiamata a `MCCatalogMgr::GetTableProperty(long, MSTTableProperty**)` | `MCCatalogMgr::GetTableProperty(long, MS…` | in tabella: `_ZTV7MCDBMgr` |
| `80565fe8` | `MCDBMgr::GetFieldProperty(long, long, MSTFieldProperty**)` | 16 | Breve; unica chiamata a `MCCatalogMgr::GetFieldProperty(long, long, MSTFieldProperty…` | `MCCatalogMgr::GetFieldProperty(long, lo…` | in tabella: `_ZTV7MCDBMgr` |
| `80565ff8` | `MCDBMgr::SetCollateFunc(char const*, char const*, short)` | 24 | Breve; unica chiamata a `MCCatalogMgr::SetCollateFunc(char const*, char const*, shor…` | `MCCatalogMgr::SetCollateFunc(char const…` | in tabella: `_ZTV7MCDBMgr` |
| `80566010` | `MCDBMgr::LinkTable(char const*, char const*, long)` | 40 |  | `MCCatalogMgr::AddExtTable(char const*, …` | in tabella: `_ZTV7MCDBMgr` |
| `80566038` | `MCDBMgr::UnlinkTable(char const*, char const*)` | 16 | Breve; unica chiamata a `MCCatalogMgr::RemoveExtTable(char const*, char const*)` | `MCCatalogMgr::RemoveExtTable(char const…` | in tabella: `_ZTV7MCDBMgr` |
| `80566048` | `MCDBMgr::doCreateVTable(MCParseData*)` | 76 |  | `MCDBMgr::getTableName(MCParseData*)`, `MCCatalogMgr::AddVTable(char const*)` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `80566094` | `MCDBMgr::MCDBMgr()` | 272 | Dati: `_ZTV7MCDBMgr` | `MCBTree::MCBTree()`, `MCBufferMgr::MCBufferMgr()`, `MCCatalogMgr::MCCatalogMgr()`, `MCHeapFile::MCHeapFile()`, `MCLogMgr::MCLogMgr()` +8 | `MCDBMgr::GetInstance(char const*, char …` |
| `805661a4` | `MCDBMgr::GetInstance(char const*, char const*, bool, MCDBMgr**)` | 704 | Dati: `_ZN7MCDBMgr16m_nDBInstanceCntE`, `_ZN7MCDBMgr14m_pDBInstancesE` | `M_Strncmp(char const*, char const*, uns…`, `operator new(unsigned long)`, `MCDBMgr::MCDBMgr()`, `M_Strncpy(char*, char const*, unsigned …`, `operator delete(void*)` +2 | `CreateDB(char const*, char const*, long…`, `DropDB(char const*, char const*)`, `OpenDB(char const*, char const*, long (…`, `GetLogHead(char const*, char const*)` |
| `80566464` | `MCDBMgr::MCDBMgr()` | 272 | Dati: `_ZTV7MCDBMgr` | `MCBTree::MCBTree()`, `MCBufferMgr::MCBufferMgr()`, `MCCatalogMgr::MCCatalogMgr()`, `MCHeapFile::MCHeapFile()`, `MCLogMgr::MCLogMgr()` +8 | — |
| `80566574` | `MCDBMgr::~MCDBMgr()` | 316 | Dati: `_ZTV7MCDBMgr`, `_ZTV4MIDB` | `MCDBMgr::init()`, `MCFITMgr::~MCFITMgr()`, `MCLobMgr::~MCLobMgr()`, `MCTBLMgr::~MCTBLMgr()`, `MCTxnMgr::~MCTxnMgr()` +4 | — |
| `805666b0` | `MCDBMgr::~MCDBMgr()` | 316 | Dati: `_ZTV7MCDBMgr`, `_ZTV4MIDB` | `MCDBMgr::init()`, `MCFITMgr::~MCFITMgr()`, `MCLobMgr::~MCLobMgr()`, `MCTBLMgr::~MCTBLMgr()`, `MCTxnMgr::~MCTxnMgr()` +4 | in tabella: `_ZTV7MCDBMgr` |
| `805667ec` | `MCDBMgr::~MCDBMgr()` | 324 | Dati: `_ZTV7MCDBMgr`, `_ZTV4MIDB` | `MCDBMgr::init()`, `MCFITMgr::~MCFITMgr()`, `MCLobMgr::~MCLobMgr()`, `MCTBLMgr::~MCTBLMgr()`, `MCTxnMgr::~MCTxnMgr()` +5 | in tabella: `_ZTV7MCDBMgr` |
| `80566930` | `MCDBMgr::initDB(long (**)(long, long, void*, void*), char const*, char const*, bool)` | 1232 |  | `MCLogMgr::Initialize(MCDBMgr*)`, `MCTxnMgr::Initialize(MCDBMgr*)`, `MCFITMgr::Initialize(MCDBMgr*)`, `MCLobMgr::InitializeLobStorage(MCDBMgr*…`, `MCBufferMgr::GetDBState(long*)` +24 | `MCDBMgr::OpenDB(char const*, char const…`, `MCDBMgr::CreateDB(char const*, char con…` |
| `80566e00` | `MCDBMgr::OpenDB(char const*, char const*, long (**)(long, long, void*, void*))` | 564 |  | `MCBufferMgr::Initialize(MCDBMgr*)`, `MCDBMgr::checkCompatibility(char const*…`, `MCBufferMgr::OpenDBFiles(char const*, c…`, `MCDBMgr::initDB(long (**)(long, long, v…`, `MCBufferMgr::CloseDBFiles()` +1 | `OpenDB(char const*, char const*, long (…`, `GetLogHead(char const*, char const*)` |
| `80567034` | `MCDBMgr::CreateDB(char const*, char const*, long (**)(long, long, void*, void*))` | 524 |  | `MCBufferMgr::Initialize(MCDBMgr*)`, `MCBufferMgr::CreateDBFiles(char const*,…`, `MCDBMgr::initDB(long (**)(long, long, v…`, `MCBufferMgr::CloseDBFiles()`, `M_Strncpy(char*, char const*, unsigned …` +3 | `CreateDB(char const*, char const*, long…` |
| `80567240` | `MCDBMgr::GetLob(char const*, long, long, void*, long)` | 136 |  | `MCLobMgr::GetLob(char const*, long, lon…` | in tabella: `_ZTV7MCDBMgr` |
| `805672c8` | `MCDBMgr::CreateMultiColumnIndex(char const*, char const*, char (*) [40], long, long*, bool)` | 240 |  | `MCTBLMgr::CreateMultiColumnIndex(char c…` | in tabella: `_ZTV7MCDBMgr` |
| `805673b8` | `MCDBMgr::deleteRecWithCond(long, MCQueryTree*)` | 16 | Breve; unica chiamata a `MCTBLMgr::DeleteRecWithCond(long, MCQueryTree*)` | `MCTBLMgr::DeleteRecWithCond(long, MCQue…` | `MCDBMgr::DeleteRecWithCond(MCQueryTree*)` |
| `805673c8` | `MCDBMgr::DeleteRecWithCond(MCQueryTree*)` | 244 |  | `MCDBMgr::deleteRecWithCond(long, MCQuer…` | `MCDBMgr::doDelete(MCParseData*)` |
| `805674bc` | `MCDBMgr::BeginBulk(long, char const*, long)` | 668 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetExtTables(long, short*…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCTBLMgr::BeginBulk(long, long, char co…`, `MCTBLMgr::ResetBulk(char const*)` | in tabella: `_ZTV7MCDBMgr` |
| `80567758` | `MCDBMgr::EndBulk(char const*)` | 152 |  | `MCTBLMgr::EndBulk(char const*)` | in tabella: `_ZTV7MCDBMgr` |
| `805677f0` | `MCDBMgr::UpdateLobField(char const*, MSTFOffset, long, char (*) [40], char (*) [80])` | 276 |  | `MCLobMgr::UpdateLobField(long, char con…` | in tabella: `_ZTV7MCDBMgr` |
| `80567904` | `MCDBMgr::UpdateLobField(char const*, MSTFOffset, long, char (*) [40], void**, long*)` | 280 |  | `MCLobMgr::UpdateLobField(long, char con…` | in tabella: `_ZTV7MCDBMgr` |
| `80567a1c` | `MCDBMgr::SetFiTxnCallbackRoutine(long (*)(long, long))` | 16 | Breve; unica chiamata a `MCFITMgr::SetCMFunc(long (*)(long, long))` | `MCFITMgr::SetCMFunc(long (*)(long, long…` | in tabella: `_ZTV7MCDBMgr` |
| `80567a2c` | `MCDBMgr::CreateFileA(char const*, long)` | 44 | Breve; unica chiamata a `MCFITMgr::CreateFileA(long, char const*, long)` | `MCFITMgr::CreateFileA(long, char const*…` | in tabella: `_ZTV7MCDBMgr` |
| `80567a58` | `MCDBMgr::CreateFileW(unsigned short const*, long)` | 44 | Breve; unica chiamata a `MCFITMgr::CreateFileW(long, unsigned short const*, long)` | `MCFITMgr::CreateFileW(long, unsigned sh…` | in tabella: `_ZTV7MCDBMgr` |
| `80567a84` | `MCDBMgr::CopyFileA(char const*, char const*, long)` | 76 |  | `MCFITMgr::CopyFileA(long, char const*, …` | in tabella: `_ZTV7MCDBMgr` |
| `80567ad0` | `MCDBMgr::CopyFileW(unsigned short const*, unsigned short const*, long)` | 76 |  | `MCFITMgr::CopyFileW(long, unsigned shor…` | in tabella: `_ZTV7MCDBMgr` |
| `80567b1c` | `MCDBMgr::MoveFileA(char const*, char const*, long)` | 76 |  | `MCFITMgr::MoveFileA(long, char const*, …` | in tabella: `_ZTV7MCDBMgr` |
| `80567b68` | `MCDBMgr::MoveFileW(unsigned short const*, unsigned short const*, long)` | 76 |  | `MCFITMgr::MoveFileW(long, unsigned shor…` | in tabella: `_ZTV7MCDBMgr` |
| `80567bb4` | `MCDBMgr::RenameFileA(char const*, char const*, long)` | 76 |  | `MCFITMgr::RenameFileA(long, char const*…` | in tabella: `_ZTV7MCDBMgr` |
| `80567c00` | `MCDBMgr::RenameFileW(unsigned short const*, unsigned short const*, long)` | 76 |  | `MCFITMgr::RenameFileW(long, unsigned sh…` | in tabella: `_ZTV7MCDBMgr` |
| `80567c4c` | `MCDBMgr::DeleteFileA(char const*, long)` | 44 | Breve; unica chiamata a `MCFITMgr::DeleteFileA(long, char const*, long)` | `MCFITMgr::DeleteFileA(long, char const*…` | in tabella: `_ZTV7MCDBMgr` |
| `80567c78` | `MCDBMgr::DeleteFileW(unsigned short const*, long)` | 44 | Breve; unica chiamata a `MCFITMgr::DeleteFileW(long, unsigned short const*, long)` | `MCFITMgr::DeleteFileW(long, unsigned sh…` | in tabella: `_ZTV7MCDBMgr` |
| `80567ca4` | `MCDBMgr::PutCopyFileLogA(char const*, char const*, long)` | 76 |  | `MCFITMgr::PutCopyFileLogA(long, char co…` | in tabella: `_ZTV7MCDBMgr` |
| `80567cf0` | `MCDBMgr::PutCopyFileLogW(unsigned short const*, unsigned short const*, long)` | 76 |  | `MCFITMgr::PutCopyFileLogW(long, unsigne…` | in tabella: `_ZTV7MCDBMgr` |
| `80567d3c` | `MCDBMgr::PutMoveFileLogA(char const*, char const*, long)` | 76 |  | `MCFITMgr::PutMoveFileLogA(long, char co…` | in tabella: `_ZTV7MCDBMgr` |
| `80567d88` | `MCDBMgr::PutMoveFileLogW(unsigned short const*, unsigned short const*, long)` | 76 |  | `MCFITMgr::PutMoveFileLogW(long, unsigne…` | in tabella: `_ZTV7MCDBMgr` |
| `80567dd4` | `MCDBMgr::GetDistinctKeyCnt(char const*, char const*)` | 156 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetIndexID(char const*, c…`, `MCCatalogMgr::GetIndexKeyCnt(long, long)` | in tabella: `_ZTV7MCDBMgr` |
| `80567e70` | `MCDBMgr::SetCompactionThreshold(int)` | 32 |  | — | in tabella: `_ZTV7MCDBMgr` |
| `80567e90` | `MCDBMgr::GetDataSizeInUse()` | 44 | Breve; unica chiamata a `MCBufferMgr::GetDataSizeInUse(long*)` | `MCBufferMgr::GetDataSizeInUse(long*)` | in tabella: `_ZTV7MCDBMgr` |
| `80567ebc` | `MCDBMgr::IsCompactionNeeded()` | 72 |  | `MCBufferMgr::GetDataSizeInUse(long*)` | in tabella: `_ZTV7MCDBMgr` |
| `80567f04` | `MCDBMgr::GetDataFileSize()` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV7MCDBMgr` |
| `80567f0c` | `MCDBMgr::SetDataFileThreshold(long)` | 24 |  | `MCBufferMgr::SetDataFileThreshold(long)` | in tabella: `_ZTV7MCDBMgr` |
| `80567f24` | `MCDBMgr::DoCompaction(char*)` | 36 |  | `MCTBLMgr::DoCompaction(char*)` | in tabella: `_ZTV7MCDBMgr` |
| `80567f48` | `MCDBMgr::DoCompactionAll()` | 16 | Breve; unica chiamata a `MCTBLMgr::DoCompactionAll()` | `MCTBLMgr::DoCompactionAll()` | in tabella: `_ZTV7MCDBMgr` |
| `80567f58` | `MCDBMgr::ShrinkDB(long)` | 132 |  | `MCTBLMgr::ShrinkDB(long)` | in tabella: `_ZTV7MCDBMgr` |
| `80567fdc` | `MCDBMgr::GetShrinkablePageCount()` | 8 | Breve; unica chiamata a `MCBufferMgr::GetShrinkablePageCount()` | `MCBufferMgr::GetShrinkablePageCount()` | in tabella: `_ZTV7MCDBMgr` |
| `80567fe4` | `MCDBMgr::ReserveStorage(long)` | 36 |  | `MCTBLMgr::ReserveStorage(long)` | in tabella: `_ZTV7MCDBMgr` |
| `80568008` | `MCDBMgr::GetReservedSize()` | 68 |  | `MCBufferMgr::GetReserveInfo(long*, long…` | in tabella: `_ZTV7MCDBMgr` |
| `8056804c` | `MCDBSubset::MCDBSubset()` | 40 | Breve; unica chiamata a `PCMem::Set(void*, int, unsigned long)`. Dati: `_ZTV10MCDBSubset` | `PCMem::Set(void*, int, unsigned long)` | — |
| `80568074` | `MCDBSubset::MCDBSubset()` | 40 | Breve; unica chiamata a `PCMem::Set(void*, int, unsigned long)`. Dati: `_ZTV10MCDBSubset` | `PCMem::Set(void*, int, unsigned long)` | `MCSyncTrace::Create(char const*, char c…` |
| `8056809c` | `MCDBSubset::~MCDBSubset()` | 16 | Dati: `_ZTV10MCDBSubset` | — | — |
| `805680ac` | `MCDBSubset::~MCDBSubset()` | 16 | Dati: `_ZTV10MCDBSubset` | — | — |
| `805680bc` | `MCDBSubset::Create(MCDatabase*, char const*, char const*, char*, char*, char*)` | 664 | Testi: `select %s from`, `where`, `startwith "` +1 | `PCString::Print(char*, char const*, ...)`, `PCString::Length(char const*)`, `PCString::Copy(char*, char const*)`, `operator new[](unsigned long)`, `operator new(unsigned long)` | in tabella: `_ZTV10MCDBSubset` |
| `80568354` | `MCDBSubset::Destroy()` | 244 | Chiama tramite puntatore | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCDBSubset` |
| `80568448` | `MCDBSubset::SaveState()` | 76 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDBSubset` |
| `80568494` | `MCDBSubset::LoadState(long, char*, char*, char*)` | 196 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDBSubset` |
| `80568558` | `MCDBSubset::IsEOF()` | 68 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDBSubset` |
| `8056859c` | `MCDBSubset::MoveNext()` | 332 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDBSubset` |
| `805686e8` | `MCDBSubset::GetUsrConst(unsigned long*)` | 12 |  | — | in tabella: `_ZTV10MCDBSubset` |
| `805686f4` | `MCDBSubset::GetPath(long, char*)` | 48 | Breve; unica chiamata a `PCString::Copy(char*, char const*)` | `PCString::Copy(char*, char const*)` | in tabella: `_ZTV10MCDBSubset` |
| `80568724` | `MCDBSubset::GetName(char*)` | 44 | Breve; unica chiamata a `PCString::Copy(char*, char const*)` | `PCString::Copy(char*, char const*)` | in tabella: `_ZTV10MCDBSubset` |
| `80568750` | `MCDBSubset::GetDate(unsigned long*)` | 24 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDBSubset` |
| `80568768` | `MCDBSubset::GetSize(unsigned long*)` | 24 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDBSubset` |
| `80568780` | `MIValue::HasAggrFunc()` | 244 | Chiama tramite puntatore | — | `MCQueryNode::SetParseTreeInfo(bool)`, `MCQPGroupBy::AddFieldToBaseField(MIValu…`, `MCQPGroupBy::addAggrFuncToBaseField(MIV…`, `MCQPGroupBy::AddGrpField(MIValue*, long…` |
| `80568874` | `MCValue::GetValue()` | 8 |  | — | in tabella: `_ZTV7MCValue` |
| `8056887c` | `MCValue::GetValue(MSTValue*, bool)` | 8 |  | — | in tabella: `_ZTV7MCValue` |
| `80568884` | `MCValue::GetValue(MSTValue**, MSTValue**)` | 8 |  | — | in tabella: `_ZTV7MCValue` |
| `8056888c` | `MCValue::ConvertType(long)` | 716 | Dati: `_ZZN17MCCursorNavigator7ExecDMLEPP11MIRecordSetE12__FUNCTION__` | `M_ConvertStr2Time(long*, void*, long)`, `operator delete[](void*)`, `operator new[](unsigned long)`, `M_Int64ToMSTDate(long, char*, MSTDateTi…`, `M_CheckDateTime(MSTDateTime*)` +4 | in tabella: `_ZTV7MCValue` |
| `80568b58` | `MCField::GetValue(MSTValue*, bool)` | 40 |  | — | in tabella: `_ZTV7MCField` |
| `80568b80` | `MCField::GetValue(MSTValue**, MSTValue**)` | 52 |  | — | in tabella: `_ZTV7MCField` |
| `80568bb4` | `MCField::CheckType()` | 48 |  | — | in tabella: `_ZTV7MCField` |
| `80568be4` | `MIFunction::SetOperands(long, void*)` | 20 |  | — | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_ADD` |
| `80568bf8` | `MIFunction::GetTableID()` | 216 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCCorrAttr`, `_ZTV10MCFunc_ADD` |
| `80568cd0` | `MCFunc_Logical::CheckType()` | 116 | Chiama tramite puntatore | — | in tabella: `_ZTV14MCFunc_Logical` |
| `80568d44` | `MCFunc_UMINUS::CheckType()` | 472 | Chiama tramite puntatore | `operator new[](unsigned long)` | in tabella: `_ZTV13MCFunc_UMINUS` |
| `80568f1c` | `MCFunc_Compare::compareValueType(MIValue*, MIValue*)` | 812 | Chiama tramite puntatore | — | `MCFunc_Compare::CheckType()` |
| `80569248` | `MCFunc_Compare::CheckType()` | 1448 | Chiama tramite puntatore | `MCFunc_Compare::compareValueType(MIValu…` | in tabella: `_ZTV14MCFunc_Compare` |
| `805697f0` | `MIFunction_Aggregate::CheckType()` | 900 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCFunc_MAX`, `_ZTV10MCFunc_MIN` |
| `80569b74` | `MCFunc_AVG::CheckType()` | 764 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCFunc_AVG` |
| `80569e70` | `MIFunction_Aggregate::GetSize()` | 92 | Dati: `_ZZN17MCCursorNavigator7ExecDMLEPP11MIRecordSetE12__FUNCTION__` | — | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `80569ecc` | `MIFunction_Aggregate::AllocResult()` | 152 | Chiama tramite puntatore | `operator new(unsigned long)`, `operator new[](unsigned long)` | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `80569f64` | `MIFunction_Aggregate::FreeResult()` | 116 |  | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `80569fd8` | `MIFunction_Aggregate::HasField()` | 580 | Chiama tramite puntatore | `operator new(unsigned long)`, `operator delete(void*)` | `MCDBMgr::convert_Aggregate(long, void*,…` |
| `8056a21c` | `MIFunction_Arithmetic::ConvertType(long)` | 128 |  | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8056a29c` | `MIFunction_Arithmetic::CheckType()` | 3068 | Chiama tramite puntatore | `operator new[](unsigned long)` | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8056ae98` | `MCFunc_UMINUS::calculate(MSTValue**, long*)` | 648 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV13MCFunc_UMINUS` |
| `8056b120` | `MIFunction_Arithmetic::GetValue(MSTValue*, bool)` | 244 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8056b214` | `MIFunction_Arithmetic::GetValue(MSTValue**, MSTValue**)` | 224 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `8056b2f4` | `MIFunction_Datetime::GetValue()` | 200 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCFunc_Now`, `_ZTV14MCFunc_DateAdd` |
| `8056b3bc` | `MCFunc_Now::CheckType()` | 100 |  | `operator new[](unsigned long)` | in tabella: `_ZTV10MCFunc_Now` |
| `8056b420` | `MCFunc_Now::calculate(MSTValue**, long*)` | 8 | Breve; unica chiamata a `M_GetCurrentTime(char*)` | `M_GetCurrentTime(char*)` | in tabella: `_ZTV10MCFunc_Now` |
| `8056b428` | `MCFunc_DateAdd::CheckType()` | 456 | Chiama tramite puntatore | `M_ConvertStr2Time(long*, void*, long)`, `operator new[](unsigned long)`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_DateAdd` |
| `8056b5f0` | `MCFunc_DateAdd::calculate(MSTValue**, long*)` | 72 |  | `M_CalcTime(long, long, long*, void*, vo…` | in tabella: `_ZTV14MCFunc_DateAdd` |
| `8056b638` | `MCFunc_DateSub::CheckType()` | 456 | Chiama tramite puntatore | `M_ConvertStr2Time(long*, void*, long)`, `operator new[](unsigned long)`, `operator delete[](void*)` | in tabella: `_ZTV14MCFunc_DateSub` |
| `8056b800` | `MCFunc_DateSub::calculate(MSTValue**, long*)` | 72 |  | `M_CalcTime(long, long, long*, void*, vo…` | in tabella: `_ZTV14MCFunc_DateSub` |
| `8056b848` | `MCFunc_DateDiff::CheckType()` | 748 | Chiama tramite puntatore | `operator new[](unsigned long)`, `M_ConvertStr2Time(long*, void*, long)`, `operator delete[](void*)` | in tabella: `_ZTV15MCFunc_DateDiff` |
| `8056bb34` | `MCFunc_DateDiff::calculate(MSTValue**, long*)` | 76 |  | `M_DiffTime(void*, long, void*, void*)` | in tabella: `_ZTV15MCFunc_DateDiff` |
| `8056bb80` | `MCFunc_DatePart::CheckType()` | 488 | Chiama tramite puntatore | `operator new[](unsigned long)`, `M_ConvertStr2Time(long*, void*, long)`, `operator delete[](void*)` | in tabella: `_ZTV15MCFunc_DatePart` |
| `8056bd68` | `MCFunc_DatePart::calculate(MSTValue**, long*)` | 60 |  | `M_PartTime(void*, void*)` | in tabella: `_ZTV15MCFunc_DatePart` |
| `8056bda4` | `MCFunc_DateFormat::CheckType()` | 460 | Chiama tramite puntatore | `M_AnalysisFormat(void*, short)`, `operator new[](unsigned long)`, `M_ConvertStr2Time(long*, void*, long)`, `operator delete[](void*)` | in tabella: `_ZTV17MCFunc_DateFormat` |
| `8056bf70` | `MCFunc_DateFormat::calculate(MSTValue**, long*)` | 72 |  | `M_FormatTime(char*, long, void*, void*,…` | in tabella: `_ZTV17MCFunc_DateFormat` |
| `8056bfb8` | `MCFunc_ADD::calculate(MSTValue**, long*)` | 7124 |  | `M_Memcpy(void*, void const*, unsigned l…`, `__floatsidf`, `__adddf3`, `__floatdidf`, `__floatsisf` +3 | in tabella: `_ZTV10MCFunc_ADD` |
| `8056db8c` | `MCFunc_SUB::calculate(MSTValue**, long*)` | 7128 |  | `M_Memcpy(void*, void const*, unsigned l…`, `__floatsidf`, `__subdf3`, `__floatdidf`, `__floatsisf` +5 | in tabella: `_ZTV10MCFunc_SUB` |
| `8056f764` | `MCFunc_MUL::calculate(MSTValue**, long*)` | 7484 |  | `M_Memcpy(void*, void const*, unsigned l…`, `__floatsidf`, `__muldf3`, `__floatdidf`, `__floatsisf` +5 | in tabella: `_ZTV10MCFunc_MUL` |
| `805714a0` | `MCFunc_DIV::calculate(MSTValue**, long*)` | 7292 |  | `__divdf3`, `M_Memcpy(void*, void const*, unsigned l…`, `__eqdf2`, `__floatsidf`, `__floatdidf` +9 | in tabella: `_ZTV10MCFunc_DIV` |
| `8057311c` | `MCFunc_SUM::Aggregate(MSTValue**)` | 508 |  | `M_Memcpy(void*, void const*, unsigned l…`, `__adddf3`, `__addsf3` | in tabella: `_ZTV10MCFunc_SUM` |
| `80573318` | `MCFunc_SUM::Initialize()` | 304 |  | — | in tabella: `_ZTV10MCFunc_SUM` |
| `80573448` | `MCFunc_COUNT::Initialize()` | 40 |  | — | in tabella: `_ZTV12MCFunc_COUNT` |
| `80573470` | `MCFunc_COUNT::Aggregate(MSTValue**)` | 48 |  | — | in tabella: `_ZTV12MCFunc_COUNT` |
| `805734a0` | `MCFunc_AVG::Aggregate(MSTValue**)` | 940 | Dati: `_ZZN17MCCursorNavigator7ExecDMLEPP11MIRecordSetE12__FUNCTION__` | `M_Memcpy(void*, void const*, unsigned l…`, `__adddf3`, `__floatsidf`, `__divdf3`, `__floatdidf` +3 | in tabella: `_ZTV10MCFunc_AVG` |
| `8057384c` | `MCFunc_AVG::Initialize()` | 500 |  | — | in tabella: `_ZTV10MCFunc_AVG` |
| `80573a40` | `MCFunc_AVG::prepare()` | 164 | Dati: `_ZZN17MCCursorNavigator7ExecDMLEPP11MIRecordSetE12__FUNCTION__` | `operator new[](unsigned long)` | in tabella: `_ZTV10MCFunc_AVG` |
| `80573ae4` | `MCFunc_MAX::Aggregate(MSTValue**)` | 172 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV10MCFunc_MAX` |
| `80573b90` | `MCFunc_MAX::Initialize()` | 312 |  | — | in tabella: `_ZTV10MCFunc_MAX` |
| `80573cc8` | `MCFunc_MAX::prepare()` | 172 | Chiama tramite puntatore | `MCCatalogMgr::GetCollateFunc(long)` | in tabella: `_ZTV10MCFunc_MAX` |
| `80573d74` | `MCFunc_MIN::Aggregate(MSTValue**)` | 156 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV10MCFunc_MIN` |
| `80573e10` | `MCFunc_MIN::Initialize()` | 312 |  | — | in tabella: `_ZTV10MCFunc_MIN` |
| `80573f48` | `MCFunc_MIN::prepare()` | 172 | Chiama tramite puntatore | `MCCatalogMgr::GetCollateFunc(long)` | in tabella: `_ZTV10MCFunc_MIN` |
| `80573ff4` | `MCValue::CopyClone()` | 308 | Dati: `_ZTV7MCValue` | `operator new(unsigned long)`, `operator delete(void*)`, `operator new[](unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV7MCValue` |
| `80574128` | `MCField::CopyClone()` | 168 | Dati: `_ZTV7MCField` | `operator new(unsigned long)`, `M_Strcpy(char*, char const*)` | in tabella: `_ZTV7MCField` |
| `805741d0` | `MIFunction_Arithmetic::CopyClone()` | 1060 | Dati: `_ZZN17MCCursorNavigator7ExecDMLEPP11MIRecordSetE12__FUNCTION__`, `_ZTV15MCFunc_DatePart`, `_ZTV10MCFunc_ADD` +10 | `operator new(unsigned long)`, `operator new[](unsigned long)`, `M_Strcpy(char*, char const*)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV10MCFunc_ADD`, `_ZTV10MCFunc_DIV` |
| `805745f4` | `MIFunction_Aggregate::CopyClone()` | 908 | Dati: `_ZZN17MCCursorNavigator7ExecDMLEPP11MIRecordSetE12__FUNCTION__`, `_ZTV20MIFunction_Aggregate`, `_ZTV12MCFunc_COUNT` +4 | `operator new(unsigned long)`, `operator new[](unsigned long)` | in tabella: `_ZTV10MCFunc_AVG`, `_ZTV10MCFunc_MAX` |
| `80574980` | `MCCorrAttr::CopyClone()` | 172 | Dati: `_ZTV10MCCorrAttr` | `operator new(unsigned long)`, `M_Strcpy(char*, char const*)` | in tabella: `_ZTV10MCCorrAttr` |
| `80574a2c` | `MCList::AddList(MIValue*)` | 36 |  | — | `MCSubQuery::SetPrjField()`, `MCDBMgr::Convert_List(void*, void*, voi…` |
| `80574a50` | `MCList::CheckType()` | 116 | Chiama tramite puntatore | — | in tabella: `_ZTV6MCList` |
| `80574ac4` | `MCList::GetType()` | 24 | Chiama tramite puntatore | — | in tabella: `_ZTV6MCList` |
| `80574adc` | `MCSubQuery::SetPrjField()` | 124 |  | `MCList::AddList(MIValue*)` | `MCDBMgr::AddSubQuery(void**)` |
| `80574b58` | `MCSubQuery::GetValue(long)` | 20 |  | — | `MCListCompCond::Evaluate(MSTValue*)`, `MCListCompCond::Evaluate(MSTValue**, MS…` |
| `80574b6c` | `MCQueryNode::HasCorrAttr()` | 8 |  | — | `MCSubQuery::Move(long, bool)` |
| `80574b74` | `MCSubQuery::Move(long, bool)` | 192 | Chiama tramite puntatore | `MCQueryNode::HasCorrAttr()` | `MCListCompCond::Evaluate(MSTValue*)`, `MCListCompCond::Evaluate(MSTValue**, MS…` |
| `80574c34` | `MCCorrAttr::CheckType()` | 132 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCCorrAttr` |
| `80574cb8` | `MCCorrAttr::GetSize()` | 16 |  | — | in tabella: `_ZTV10MCCorrAttr` |
| `80574cc8` | `ptrGraph::ptrGraph()` | 72 |  | — | — |
| `80574d10` | `ptrGraph::ptrGraph()` | 72 |  | — | `MCQueryNode::MCQueryNode()`, `MCQueryNode::MCQueryNode()` |
| `80574d58` | `ptrGraph::~ptrGraph()` | 500 |  | `operator delete(void*)` | — |
| `80574f4c` | `ptrGraph::~ptrGraph()` | 500 |  | `operator delete(void*)` | `MCQueryNode::~MCQueryNode()`, `MCQueryNode::~MCQueryNode()` |
| `80575140` | `ptrGraph::insertVertex(MCTable*)` | 252 |  | `operator new(unsigned long)` | `MCQueryNode::MakeGraph()` |
| `8057523c` | `ptrGraph::insertEdge(MCTable*, MCTable*)` | 252 |  | `operator new(unsigned long)` | `MCQueryNode::FindCorrelatedAttribute(MC…` |
| `80575338` | `ptrGraph::findVertex(MCTable*, AdjList**)` | 76 |  | — | `ptrGraph::topologySort(AdjList*)` |
| `80575384` | `ptrGraph::topologySort(AdjList*)` | 404 |  | `ptrGraph::findVertex(MCTable*, AdjList*…`, `operator new(unsigned long)` | `ptrGraph::TableSort()` |
| `80575518` | `ptrGraph::TableSort()` | 240 |  | `operator delete(void*)`, `ptrGraph::topologySort(AdjList*)` | `MCQueryNode::CheckTableOrder()` |
| `80575608` | `ptrGraph::HasNode()` | 12 |  | — | `MCQueryNode::CheckTableOrder()` |
| `80575614` | `MCQueryNode::MCQueryNode()` | 380 |  | `ptrGraph::ptrGraph()`, `operator new(unsigned long)` | — |
| `80575790` | `MCQueryNode::MCQueryNode()` | 380 |  | `ptrGraph::ptrGraph()`, `operator new(unsigned long)` | `MCDBMgr::CreateSubQueryObject()` |
| `8057590c` | `MCQueryNode::~MCQueryNode()` | 3076 | Chiama tramite puntatore | `operator delete(void*)`, `ptrGraph::~ptrGraph()`, `MCQueryProc2::Finalize()`, `MCQueryProc2::~MCQueryProc2()`, `operator delete[](void*)` | `MCQueryNode::~MCQueryNode()`, `MCQueryTree::~MCQueryTree()`, `MCQueryTree::~MCQueryTree()` |
| `80576510` | `MCQueryNode::~MCQueryNode()` | 3076 | Chiama tramite puntatore | `MCQueryNode::~MCQueryNode()`, `operator delete(void*)`, `ptrGraph::~ptrGraph()`, `MCQueryProc2::Finalize()`, `MCQueryProc2::~MCQueryProc2()` +1 | — |
| `80577114` | `MCQueryNode::AddChildNode(MCQueryNode*)` | 172 |  | `operator new(unsigned long)` | `MCDBMgr::CreateSubQueryObject()` |
| `805771c0` | `MCQueryNode::SetParentNode(MCQueryNode*)` | 12 |  | — | `MCDBMgr::CreateSubQueryObject()` |
| `805771cc` | `MCQueryNode::QueryProcInit(MCQueryTree*)` | 196 |  | `operator new(unsigned long)`, `MCQueryProc2::MCQueryProc2()`, `MCQueryProc2::Initialize(MCQueryTree*, …`, `MCQueryProc2::MakePlanTree()` | `MCQueryTree::InitQueryProc()` |
| `80577290` | `MCQueryNode::GetTableIDs(long*, long*)` | 148 |  | `MCQueryProc2::GetTableIDs(long*, long*)` | `MCQueryTree::GetTableIDs(long*, long*)` |
| `80577324` | `MCQueryNode::LogicalPlan()` | 152 |  | `MCQueryProc2::MakeLogicalPlan()` | `MCQueryTree::LogicalPlan()` |
| `805773bc` | `MCQueryNode::PhysicalPlan()` | 156 |  | `MCQueryProc2::BuildPlan(MIIterator**)` | `MCQueryTree::PhysicalPlan()` |
| `80577458` | `MCQueryNode::IteratorOpen()` | 128 | Chiama tramite puntatore | — | `MCQueryTree::IteratorOpen()` |
| `805774d8` | `MCQueryNode::IteratorClose()` | 144 | Chiama tramite puntatore | — | `MCQueryTree::IteratorClose()` |
| `80577568` | `MCQueryNode::Finalize()` | 260 | Chiama tramite puntatore | `MCQueryProc2::Finalize()`, `MCQueryProc2::~MCQueryProc2()`, `operator delete(void*)` | `MCQueryTree::Finalize()` |
| `8057766c` | `MCQueryNode::AddToBaseField()` | 180 |  | `MCQueryProc2::AddAttribute(MIValue*)` | `MCQueryTree::AddToBaseField()` |
| `80577720` | `MCQueryNode::SetCorrAttr()` | 180 |  | `MCQueryProc2::SetAttributeInfo(MIValue*)` | `MCQueryTree::SetCorrelatedAttribute()` |
| `805777d4` | `MCQueryNode::CheckType()` | 464 | Chiama tramite puntatore | — | `MCQueryTree::InitQueryProc()` |
| `805779a4` | `MCQueryNode::MakeGraph()` | 124 |  | `ptrGraph::insertVertex(MCTable*)` | `MCQueryNode::FindCorrAttr()` |
| `80577a20` | `MCQueryNode::CheckTableOrder()` | 356 |  | `ptrGraph::HasNode()`, `ptrGraph::TableSort()`, `operator delete(void*)`, `operator new(unsigned long)` | `MCQueryProc2::MakePlanTree()` |
| `80577b84` | `MCQueryNode::splitColName(char*, char*, char*)` | 204 |  | `M_Strlen(char const*)`, `M_Strncpy(char*, char const*, unsigned …` | `MCQueryNode::getFieldInfoFromTable(MIVa…`, `MCQueryNode::FindCorrelatedAttribute(MC…`, `MCQueryNode::CheckAliasName(char*)`, `MCQueryNode::changeTableID(MIValue*, MC…`, `MCQueryNode::ChangeTable(MCTable*, char…` +1 |
| `80577c50` | `MCQueryNode::getFieldInfoFromTable(MIValue*)` | 708 | Chiama tramite puntatore | `MCQueryNode::splitColName(char*, char*,…`, `M_Strcmp(char const*, char const*)` | `MCQueryNode::FindCorrelatedAttribute(MC…`, `MCQueryNode::GetFieldInfo(MIValue**, bo…` |
| `80577f14` | `MCQueryNode::FindCorrelatedAttribute(MCQueryNode*, ptrList*)` | 1072 | Chiama tramite puntatore | `MCQueryNode::splitColName(char*, char*,…`, `M_Strcmp(char const*, char const*)`, `M_Strcpy(char*, char const*)`, `MCQueryNode::getFieldInfoFromTable(MIVa…`, `operator new(unsigned long)` +1 | `MCQueryNode::FindCorrAttr()` |
| `80578344` | `MCQueryNode::FindCorrAttr()` | 264 | Chiama tramite puntatore | `MCQueryNode::MakeGraph()`, `MCQueryNode::FindCorrelatedAttribute(MC…` | `MCQueryTree::InitQueryProc()` |
| `8057844c` | `MCQueryNode::SetCursorMode(long)` | 8 | Breve; unica chiamata a `MCQueryProc2::SetCursorMode(long)` | `MCQueryProc2::SetCursorMode(long)` | `MCQueryTree::SetCursorMode(long, MCQuer…` |
| `80578454` | `MCQueryNode::GetFieldInfo(MIValue**, bool)` | 1228 | Dati: `_ZTV10MCCorrAttr`, `_ZTV7MCField`, `_ZTV7MCValue` | `M_Strcmp(char const*, char const*)`, `MCQueryNode::getFieldInfoFromTable(MIVa…`, `operator new(unsigned long)`, `M_Strcpy(char*, char const*)`, `operator delete(void*)` | `MCQueryNode::SetFieldInfo(MIValue**, bo…` |
| `80578920` | `MCQueryNode::CheckAliasNameFromSchema(MIValue*)` | 312 | Chiama tramite puntatore | `M_Strcmp(char const*, char const*)` | `MCQueryNode::SetFieldInfo(MIValue**, bo…` |
| `80578a58` | `MCQueryNode::SetFieldInfo(MIValue**, bool)` | 732 | Chiama tramite puntatore | `MCQueryNode::CheckAliasNameFromSchema(M…`, `MCQueryNode::GetFieldInfo(MIValue**, bo…`, `operator new(unsigned long)` | `MCQueryNode::SetParseTreeInfo(bool)`, `MCDBMgr::UpdateRecord()` |
| `80578d34` | `MCQueryNode::SetParseTreeInfo(bool)` | 444 |  | `MCQueryNode::SetFieldInfo(MIValue**, bo…`, `MIValue::HasAggrFunc()` | `MCDBMgr::BuildExp()` |
| `80578ef0` | `MCQueryNode::ModifyAliasTableProperty(MSTTableInfo**, long)` | 604 | Chiama tramite puntatore | — | `MCQueryTree::InitQueryProc()` |
| `8057914c` | `MCQueryNode::CheckAliasName(char*)` | 204 | Chiama tramite puntatore | `MCQueryNode::splitColName(char*, char*,…`, `M_Strcmp(char const*, char const*)` | `MCDBMgr::Convert_AliasName(void*, char*…` |
| `80579218` | `MCQueryTree::MCQueryTree()` | 92 |  | `M_Memset(void*, int, unsigned long)` | — |
| `80579274` | `MCQueryTree::MCQueryTree()` | 92 |  | `M_Memset(void*, int, unsigned long)` | `MCDBMgr::CreateSubQueryObject()` |
| `805792d0` | `MCQueryTree::initMemberValiables()` | 216 |  | `operator delete(void*)` | `MCQueryTree::~MCQueryTree()`, `MCQueryTree::~MCQueryTree()` |
| `805793a8` | `MCQueryTree::~MCQueryTree()` | 164 |  | `MCQueryTree::initMemberValiables()`, `operator delete(void*)`, `MCQueryNode::~MCQueryNode()` | — |
| `8057944c` | `MCQueryTree::~MCQueryTree()` | 164 |  | `MCQueryTree::initMemberValiables()`, `operator delete(void*)`, `MCQueryNode::~MCQueryNode()` | `MCParseData::initExp()` |
| `805794f0` | `MCQueryTree::InitQueryProc()` | 136 |  | `MCQueryNode::CheckType()`, `MCQueryNode::QueryProcInit(MCQueryTree*)`, `MCQueryNode::FindCorrAttr()`, `MCQueryNode::ModifyAliasTableProperty(M…` | `MCCursor::Initialize(MCDBMgr*, long, MC…` |
| `80579578` | `MCQueryTree::LogicalPlan()` | 8 | Breve; unica chiamata a `MCQueryNode::LogicalPlan()` | `MCQueryNode::LogicalPlan()` | `MCCursor::Initialize(MCDBMgr*, long, MC…` |
| `80579580` | `MCQueryTree::PhysicalPlan()` | 8 | Breve; unica chiamata a `MCQueryNode::PhysicalPlan()` | `MCQueryNode::PhysicalPlan()` | `MCCursor::Initialize(MCDBMgr*, long, MC…` |
| `80579588` | `MCQueryTree::GetTableIDs(long*, long*)` | 8 | Breve; unica chiamata a `MCQueryNode::GetTableIDs(long*, long*)` | `MCQueryNode::GetTableIDs(long*, long*)` | `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCCursor::Finalize()` |
| `80579590` | `MCQueryTree::GetTablePhysicalID(long)` | 32 |  | — | `MCQPTable::MCQPTable(MCQueryProc2*, MCQ…`, `MCQPTable::MCQPTable(MCQueryProc2*, MCQ…`, `MCQPTable::BuildPlan(MIIterator**)`, `MCQueryProc2::convertTables()` |
| `805795b0` | `MCQueryTree::IteratorOpen()` | 8 | Breve; unica chiamata a `MCQueryNode::IteratorOpen()` | `MCQueryNode::IteratorOpen()` | `MCCursor::Open()` |
| `805795b8` | `MCQueryTree::IteratorClose()` | 8 | Breve; unica chiamata a `MCQueryNode::IteratorClose()` | `MCQueryNode::IteratorClose()` | `MCCursor::Close()` |
| `805795c0` | `MCQueryTree::Finalize()` | 8 | Breve; unica chiamata a `MCQueryNode::Finalize()` | `MCQueryNode::Finalize()` | `MCCursor::Finalize()` |
| `805795c8` | `MCQueryTree::SetDBMgr(MCDBMgr*)` | 24 |  | — | `MCDBMgr::CreateSubQueryObject()` |
| `805795e0` | `MCQueryTree::SetAliasTable(long, char*, long*)` | 220 |  | `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCCatalogMgr::GetExtTableID(long, long*)` | `MCDBMgr::Convert_Table(char*, void*, ch…` |
| `805796bc` | `MCQueryTree::SetAliasTable(MIValue*, char*, long*)` | 656 | Chiama tramite puntatore | `operator new(unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Strcpy(char*, char const*)` | `MCDBMgr::Convert_Table(char*, void*, ch…` |
| `8057994c` | `MCQueryTree::GetCollateFunc(long)` | 8 | Breve; unica chiamata a `MCCatalogMgr::GetCollateFunc(long)` | `MCCatalogMgr::GetCollateFunc(long)` | `MCQueryProc2::convertCond(MIFunction*, …` |
| `80579954` | `MCQueryTree::GetTableInfo(long, MSTTableInfo**)` | 160 |  | `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCCatalogMgr::GetExtTableID(long, long*)` | `MCQPTable::composeBTreeKeyConds(long, s…`, `MCQueryProc2::convertTables()`, `MCRecordSet::initSetFieldValue()`, `MCRecordSet::Init()`, `MCRecordSet::UpdateCurrentRec()` +2 |
| `805799f4` | `MCQueryTree::GetIndexInfo(long, long, MSTIndexInfo*)` | 96 |  | `MCCatalogMgr::GetIndexInfo(long, long, …` | `MCQPTable::SetHintIndex(long, bool)`, `MCQPTable::composeBTreeKeyConds(long, s…`, `MCQPTable::setIndexInfos()`, `MCQueryProc2::convertHint()` |
| `80579a54` | `MCQueryTree::GetIndexIDbyFields(long, long, signed char*, long, long*, bool)` | 120 |  | `MCCatalogMgr::GetIndexIDbyFields(long, …` | `MCQPJoin::isIdxJoinPossible(long, MCQPT…`, `MCQPTable::setHintIdxOnSort()`, `MCQPTable::SetDistinctIndex()` |
| `80579acc` | `MCQueryTree::GetFieldProperty(long, long, MSTFieldProperty**)` | 104 |  | `MCCatalogMgr::GetFieldProperty(long, lo…` | `MCQPTable::composeBTreeKeyConds(long, s…`, `MCRecordSet::initSetFieldValue()`, `MCRecordSet::Init()`, `MCRecordSet::UpdateCurrentRec()`, `MCDBMgr::clause_SELECT_cols()` +1 |
| `80579b34` | `MCQueryTree::GetIndexInfoSet(long, signed char*, long, MSTIndexInfo*, long*)` | 116 |  | `MCCatalogMgr::GetIndexInfoSet(long, sig…` | `MCQPTable::chooseIndex(long, signed cha…` |
| `80579ba8` | `MCQueryTree::GetIndexID(char const*, char const*, long*)` | 8 | Breve; unica chiamata a `MCCatalogMgr::GetIndexID(char const*, char const*, long*)` | `MCCatalogMgr::GetIndexID(char const*, c…` | `MCQPTable::composeBTreeKeyConds(long, s…` |
| `80579bb0` | `MCQueryTree::GetIndexProperty(long, long, MSTIndexProperty**)` | 96 |  | `MCCatalogMgr::GetIndexProperty(long, lo…` | `MCQPTable::setHintIdxOnSort()` |
| `80579c10` | `MCQueryTree::ConvertNameToID(char const*, char const*, long*, long*)` | 352 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `M_Strcmp(char const*, char const*)`, `M_Strncmp(char const*, char const*, uns…` | `MCRecordSet::initSetFieldValue()`, `MCRecordSet::UpdateCurrentRec()` |
| `80579d70` | `MCQueryTree::ConvertNameToID(long, char const*, long*)` | 352 |  | `M_Strncmp(char const*, char const*, uns…`, `MCCatalogMgr::GetExtTables(long, short*…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCCatalogMgr::ConvertNameToID2(long, ch…` | `MCDBMgr::getFieldInfo3(char*, long*, lo…` |
| `80579ed0` | `MCQueryTree::AddToBaseField()` | 8 | Breve; unica chiamata a `MCQueryNode::AddToBaseField()` | `MCQueryNode::AddToBaseField()` | `MCCursor::Initialize(MCDBMgr*, long, MC…` |
| `80579ed8` | `MCQueryTree::SetCorrelatedAttribute()` | 8 | Breve; unica chiamata a `MCQueryNode::SetCorrAttr()` | `MCQueryNode::SetCorrAttr()` | `MCCursor::Initialize(MCDBMgr*, long, MC…` |
| `80579ee0` | `MCQueryNode::GetChildNode(long)` | 68 |  | — | `MCQueryTree::SetCursorMode(long, MCQuer…` |
| `80579f24` | `MCQueryTree::SetCursorMode(long, MCQueryNode*)` | 296 |  | `MCQueryNode::GetChildNode(long)`, `MCQueryNode::SetCursorMode(long)` | `MCCursor::Initialize(MCDBMgr*, long, MC…` |
| `8057a04c` | `MCQueryNode::changeTableID(MIValue*, MCTable*, char*, long)` | 408 | Testi: `%s.%s` | `MCQueryNode::splitColName(char*, char*,…`, `M_Strcmp(char const*, char const*)`, `M_SPrint(char*, char const*, ...)`, `M_Memcpy(void*, void const*, unsigned l…` | `MCQueryNode::ChangeTable(MCTable*, char…` |
| `8057a1e4` | `MCQueryNode::ChangeTable(MCTable*, char*, long, ptrList*)` | 308 | Testi: `%s.%s` | `MCQueryNode::splitColName(char*, char*,…`, `M_SPrint(char*, char const*, ...)`, `M_Memcpy(void*, void const*, unsigned l…`, `MCQueryNode::changeTableID(MIValue*, MC…` | `MCDBMgr::doUpdate(MCParseData*)` |
| `8057a318` | `MCQueryNode::FindChangeAttr(ptrList*, MCTable*, bool)` | 464 |  | `MCQueryNode::splitColName(char*, char*,…`, `M_Strcmp(char const*, char const*)`, `operator new(unsigned long)` | `MCDBMgr::doUpdate(MCParseData*)` |
| `8057a4e8` | `MCQueryNode::InitForReExecute()` | 192 |  | `operator delete(void*)` | `MCDBMgr::doUpdate(MCParseData*)` |
| `8057a5a8` | `MCDatabase::__reviseStr16(unsigned short*)` | 80 |  | — | `MCDatabase::__mCompareStr16(long, long,…` |
| `8057a5f8` | `MCDatabase::__mCompareStr16(long, long, void*, void*)` | 228 |  | `PCMem::Copy(void*, void const*, unsigne…`, `MCDatabase::__reviseStr16(unsigned shor…` | via puntatore: `MCDatabase::Open(char const*, char cons…`, `MCDatabase::Create(char const*, char co…` |
| `8057a6dc` | `MCDatabase::MCDatabase()` | 40 | Dati: `_ZTV10MCDatabase` | — | — |
| `8057a704` | `MCDatabase::MCDatabase()` | 40 | Dati: `_ZTV10MCDatabase` | — | `DCMSync::openDB()` |
| `8057a72c` | `MCDatabase::Open(char const*, char const*, long)` | 144 | Chiama tramite puntatore | `OpenDB(char const*, char const*, long (…` | in tabella: `_ZTV10MCDatabase` |
| `8057a7bc` | `MCDatabase::Create(char const*, char const*, long)` | 144 | Chiama tramite puntatore | `CreateDB(char const*, char const*, long…` | in tabella: `_ZTV10MCDatabase` |
| `8057a84c` | `MCDatabase::Clean(char const*, char const*)` | 16 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDatabase` |
| `8057a85c` | `MCDatabase::Close(bool)` | 268 | Chiama tramite puntatore | `CloseDB(MIDB**, bool)`, `operator delete[](void*)` | `MCDatabase::~MCDatabase()`, `MCDatabase::~MCDatabase()`, `MCDatabase::~MCDatabase()` |
| `8057a968` | `MCDatabase::~MCDatabase()` | 56 | Dati: `_ZTV10MCDatabase` | `MCDatabase::Close(bool)`, `operator delete(void*)` | in tabella: `_ZTV10MCDatabase` |
| `8057a9a0` | `MCDatabase::~MCDatabase()` | 40 | Breve; unica chiamata a `MCDatabase::Close(bool)`. Dati: `_ZTV10MCDatabase` | `MCDatabase::Close(bool)` | in tabella: `_ZTV10MCDatabase` |
| `8057a9c8` | `MCDatabase::~MCDatabase()` | 40 | Breve; unica chiamata a `MCDatabase::Close(bool)`. Dati: `_ZTV10MCDatabase` | `MCDatabase::Close(bool)` | — |
| `8057a9f0` | `MCDatabase::Release()` | 32 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDatabase` |
| `8057aa10` | `MCDatabase::InTrans()` | 68 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDatabase` |
| `8057aa54` | `MCDatabase::BeginTrans()` | 28 | Dati: `gnTransConst` | — | in tabella: `_ZTV10MCDatabase` |
| `8057aa70` | `MCDatabase::Rollback()` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCDatabase` |
| `8057aa84` | `MCDatabase::CommitTrans()` | 120 | Dati: `gnTransConst` | — | in tabella: `_ZTV10MCDatabase` |
| `8057aafc` | `MCDetect::clearExtensions()` | 228 | Dati: `_ZN8MCDetect21m_ppszVideoExtensionsE`, `_ZN8MCDetect21m_ppszMusicExtensionsE`, `_ZN8MCDetect21m_ppszPhotoExtensionsE` | `operator delete[](void*)` | `MCDetect::Finalize()` |
| `8057abe0` | `MCDetect::Finalize()` | 12 | Breve; unica chiamata a `MCDetect::clearExtensions()`. Dati: `_ZN8MCDetect12m_uMediaTypeE` | `MCDetect::clearExtensions()` | `MCSyncTrace::Finalize()` |
| `8057abec` | `MCDetect::SetExtensions(unsigned short, char const*)` | 860 | Dati: `_ZN8MCDetect21m_ppszVideoExtensionsE`, `_ZN8MCDetect21m_ppszPhotoExtensionsE`, `_ZN8MCDetect21m_ppszMusicExtensionsE` | `operator delete[](void*)`, `PCString::Length(char const*)`, `operator new[](unsigned long)`, `PCString::Copy(char*, char const*)` | `MCDetect::Initialize()`, `MCSyncTrace::SetExtensions(unsigned sho…` |
| `8057af48` | `MCDetect::Initialize()` | 104 | Testi: `mp3`, `jpg`, `mpg`. Dati: `_ZN8MCDetect13m_szDelimiterE`, `_ZN8MCDetect12m_uMediaTypeE` | `PCString::Copy(char*, char const*, unsi…`, `MCDetect::SetExtensions(unsigned short,…` | `MCSyncTrace::Initialize(MCDatabase*, ch…` |
| `8057afb0` | `MCDetect::cmpExtension(unsigned short, char const*)` | 276 | Dati: `_ZN8MCDetect21m_ppszVideoExtensionsE`, `_ZN8MCDetect21m_ppszPhotoExtensionsE`, `_ZN8MCDetect21m_ppszMusicExtensionsE` | `PCString::Copy(char*, char const*)`, `PCString::Length(char const*)`, `PCString::Diff(char const*, char const*)` | `MCDetect::CmpExtension(char*)` |
| `8057b0c4` | `MCDetect::SetMediaType(unsigned short)` | 56 | Dati: `_ZN8MCDetect12m_uMediaTypeE` | — | `MCSyncTrace::SetMediaType(unsigned shor…` |
| `8057b0fc` | `MCDetect::MCDetect()` | 16 | Dati: `_ZTV8MCDetect` | — | — |
| `8057b10c` | `MCDetect::MCDetect()` | 16 | Dati: `_ZTV8MCDetect` | — | — |
| `8057b11c` | `MCDetect::~MCDetect()` | 16 | Dati: `_ZTV8MCDetect` | — | — |
| `8057b12c` | `MCDetect::~MCDetect()` | 16 | Dati: `_ZTV8MCDetect` | — | in tabella: `_ZTV8MCDetect` |
| `8057b13c` | `MCDetect::~MCDetect()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV8MCDetect` | `operator delete(void*)` | in tabella: `_ZTV8MCDetect` |
| `8057b14c` | `MCDetect::CmpExtension(char*)` | 224 | Dati: `_ZN8MCDetect12m_uMediaTypeE` | `PCString::Length(char const*)`, `MCDetect::cmpExtension(unsigned short, …` | — |
| `8057b22c` | `MCDistinctIter::MCDistinctIter(MCDBMgr*, MIIterator*, long, MSTPhyField**)` | 740 | Dati: `_ZTV14MCDistinctIter` | `MIIterator::MIIterator(MCDBMgr*)`, `MCCatalogMgr::GetCollateFunc(long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | — |
| `8057b510` | `MCDistinctIter::MCDistinctIter(MCDBMgr*, MIIterator*, long, MSTPhyField**)` | 740 | Dati: `_ZTV14MCDistinctIter` | `MIIterator::MIIterator(MCDBMgr*)`, `MCCatalogMgr::GetCollateFunc(long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | `MCQPDistinct::BuildPlan(MIIterator**)` |
| `8057b7f4` | `MCDistinctIter::~MCDistinctIter()` | 208 | Dati: `_ZTV14MCDistinctIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | — |
| `8057b8c4` | `MCDistinctIter::~MCDistinctIter()` | 208 | Dati: `_ZTV14MCDistinctIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | in tabella: `_ZTV14MCDistinctIter` |
| `8057b994` | `MCDistinctIter::~MCDistinctIter()` | 216 | Dati: `_ZTV14MCDistinctIter`, `_ZTV10MIIterator` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV14MCDistinctIter` |
| `8057ba6c` | `MCDistinctIter::Open()` | 116 | Chiama tramite puntatore | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057bae0` | `MCDistinctIter::Close()` | 60 | Chiama tramite puntatore | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057bb1c` | `MCDistinctIter::setChildPosition(long, long)` | 168 |  | — | `MCDistinctIter::GetData(long, MSTFOffse…`, `MCDistinctIter::procBeforePosition()`, `MCDistinctIter::procAfterPosition()` |
| `8057bbc4` | `MCDistinctIter::WhoAmI()` | 8 | Restituisce sempre 5 | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057bbcc` | `MCDistinctIter::compareDistinct(MSTValue**, MSTValue**)` | 176 | Chiama tramite puntatore | — | `MCDistinctIter::changeDirection(long)`, `MCDistinctIter::moveDirection(long)`, `MCDistinctIter::GetMoveCnt()`, `MCDistinctIter::procBeforePosition()` |
| `8057bc7c` | `MCDistinctIter::changeDirection(long)` | 336 | Chiama tramite puntatore | `MCDistinctIter::compareDistinct(MSTValu…` | `MCDistinctIter::GetData(long, MSTFOffse…` |
| `8057bdcc` | `MCDistinctIter::moveDirection(long)` | 588 | Chiama tramite puntatore | `MCDistinctIter::compareDistinct(MSTValu…`, `M_Memcpy(void*, void const*, unsigned l…` | `MCDistinctIter::GetData(long, MSTFOffse…`, `MCDistinctIter::procAfterPosition()` |
| `8057c018` | `MCDistinctIter::GetData(long, MSTFOffset*, MSTValue***, short*, bool, long*, short, MSTFOffset**)` | 524 |  | `MCDistinctIter::changeDirection(long)`, `MCDistinctIter::setChildPosition(long, …`, `MCDistinctIter::moveDirection(long)`, `M_Memset(void*, int, unsigned long)` | in tabella: `_ZTV14MCDistinctIter` |
| `8057c224` | `MCDistinctIter::GetCnt()` | 76 | Chiama tramite puntatore | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057c270` | `MCDistinctIter::GetMoveCnt()` | 1024 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCDistinctIter::compareDistinct(MSTValu…`, `operator delete[](void*)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | in tabella: `_ZTV14MCDistinctIter` |
| `8057c670` | `MCDistinctIter::GetBaseFieldMemoryAddr(MIValue*)` | 64 | Chiama tramite puntatore | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057c6b0` | `MCDistinctIter::getPrjFieldMemoryAddr(MIValue*)` | 396 | Chiama tramite puntatore | `M_Strcmp(char const*, char const*)`, `operator delete[](void*)`, `operator delete(void*)` | in tabella: `_ZTV14MCDistinctIter` |
| `8057c83c` | `MCDistinctIter::HasCorrAttr()` | 8 |  | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057c844` | `MCDistinctIter::GetPrjFieldInfo(MSTPhyField***, MSTValue***)` | 40 |  | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057c86c` | `MCDistinctIter::InitIteratorStatus(bool)` | 144 | Chiama tramite puntatore | — | in tabella: `_ZTV14MCDistinctIter` |
| `8057c8fc` | `MCDistinctIter::procBeforePosition()` | 568 | Chiama tramite puntatore | `MCDistinctIter::compareDistinct(MSTValu…`, `MCDistinctIter::setChildPosition(long, …` | `MCDistinctIter::GetPosition(void*, long…`, `MCDistinctIter::SetPosition(void*, long…` |
| `8057cb34` | `MCDistinctIter::procAfterPosition()` | 124 |  | `MCDistinctIter::moveDirection(long)`, `MCDistinctIter::setChildPosition(long, …` | `MCDistinctIter::GetPosition(void*, long…`, `MCDistinctIter::SetPosition(void*, long…` |
| `8057cbb0` | `MCDistinctIter::GetPosition(void*, long*)` | 388 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCDistinctIter::procBeforePosition()`, `MCDistinctIter::procAfterPosition()` | in tabella: `_ZTV14MCDistinctIter` |
| `8057cd34` | `MCDistinctIter::SetPosition(void*, long, bool*)` | 1068 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCDistinctIter::procBeforePosition()`, `MCDistinctIter::procAfterPosition()` | in tabella: `_ZTV14MCDistinctIter` |
| `8057d160` | `MCFITMgr::MCFITMgr()` | 8 | Vuota: non fa nulla | — | — |
| `8057d168` | `MCFITMgr::MCFITMgr()` | 8 | Vuota: non fa nulla | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()` |
| `8057d170` | `MCFITMgr::~MCFITMgr()` | 8 | Vuota: non fa nulla | — | — |
| `8057d178` | `MCFITMgr::~MCFITMgr()` | 8 | Vuota: non fa nulla | — | `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()` |
| `8057d180` | `MCFITMgr::InitFiTxnLockList(long)` | 168 |  | `M_Memset(void*, int, unsigned long)` | `MCFITMgr::Initialize(MCDBMgr*)`, `MCTxnMgr::AbortTxn(long)`, `MCTxnMgr::CommitTxn(long)` |
| `8057d228` | `MCFITMgr::Initialize(MCDBMgr*)` | 96 |  | `MCFITMgr::InitFiTxnLockList(long)` | `MCDBMgr::initDB(long (**)(long, long, v…` |
| `8057d288` | `MCFITMgr::InitializeFiTxnDelFileList(long)` | 196 |  | `operator delete(void*)` | `MCFITMgr::Finalize()`, `MCTxnMgr::AbortTxn(long)`, `MCTxnMgr::CommitTxn(long)`, `MCTxnMgr::doRedoAction()` |
| `8057d34c` | `MCFITMgr::Finalize()` | 36 | Breve; unica chiamata a `MCFITMgr::InitializeFiTxnDelFileList(long)` | `MCFITMgr::InitializeFiTxnDelFileList(lo…` | `MCDBMgr::CloseDB(bool)`, `MCDBMgr::initDB(long (**)(long, long, v…` |
| `8057d370` | `MCFITMgr::putLog(long, MSTFiTxnLogInfo&, void*, long)` | 236 |  | `M_MemAlloc(int)`, `M_Memcpy(void*, void const*, unsigned l…`, `MCLogMgr::PutLog(MSTLSN*, MSTLogRec*, l…`, `M_MemFree(void*)` | `MCFITMgr::PutMoveFileLogW(long, unsigne…`, `MCFITMgr::PutCopyFileLogW(long, unsigne…`, `MCFITMgr::RenameFileW(long, unsigned sh…`, `MCFITMgr::DeleteFileW(long, unsigned sh…`, `MCFITMgr::MoveFileW(long, unsigned shor…` +9 |
| `8057d45c` | `MCFITMgr::SetCMFunc(long (*)(long, long))` | 20 |  | — | `MCDBMgr::SetFiTxnCallbackRoutine(long (…` |
| `8057d470` | `MCFITMgr::insertFiTxnDelItem(MSTFiTxnDelFileList**, long, long, void*, long, bool)` | 184 |  | `operator new(unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | `MCFITMgr::AddFiTxnDelFileListA(long, ch…`, `MCFITMgr::AddFiTxnDelFileListW(long, un…` |
| `8057d528` | `MCFITMgr::AddFiTxnDelFileListA(long, char const*, long)` | 112 |  | `M_Strlen(char const*)`, `MCFITMgr::insertFiTxnDelItem(MSTFiTxnDe…` | `MCFITMgr::redoDelFiTxn(MSTFiTxnLogInfo*…`, `MCFITMgr::DeleteFileA(long, char const*…` |
| `8057d598` | `MCFITMgr::AddFiTxnDelFileListW(long, unsigned short const*, long)` | 120 |  | `M_WStrlen`, `MCFITMgr::insertFiTxnDelItem(MSTFiTxnDe…` | `MCFITMgr::redoDelFiTxn(MSTFiTxnLogInfo*…`, `MCFITMgr::DeleteFileW(long, unsigned sh…` |
| `8057d610` | `MCFITMgr::DeleteFiTxnDelFileList(long)` | 488 |  | `memset`, `M_Memset(void*, int, unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…`, `M_DeleteFileW`, `operator delete(void*)` +1 | `MCTxnMgr::CommitTxn(long)`, `MCTxnMgr::doRedoAction()` |
| `8057d7f8` | `MCFITMgr::redoCreateFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 428 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_CreateFileW`, `M_AccessFileA` +1 | `MCFITMgr::RedoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057d9a4` | `MCFITMgr::redoCopyFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 988 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_CopyFileW`, `M_AccessFileA` +1 | `MCFITMgr::RedoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057dd80` | `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 936 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_AccessFileA`, `M_RenameFileA` +5 | `MCFITMgr::RedoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057e128` | `MCFITMgr::redoDelFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 464 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `MCFITMgr::AddFiTxnDelFileListW(long, un…`, `M_AccessFileA` +1 | `MCFITMgr::RedoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057e2f8` | `MCFITMgr::undoCreateFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 428 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_DeleteFileW`, `M_AccessFileA` +1 | `MCFITMgr::UndoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057e4a4` | `MCFITMgr::undoCopyFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 876 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_Memset(void*, int, unsigned long)`, `M_DeleteFileW` +2 | `MCFITMgr::UndoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057e810` | `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 900 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_AccessFileA`, `M_RenameFileA` +5 | `MCFITMgr::UndoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057eb94` | `MCFITMgr::undoDelFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 256 |  | `memset`, `M_Memcpy(void*, void const*, unsigned l…`, `M_AccessFileW`, `M_AccessFileA` | `MCFITMgr::UndoFiTxn(MSTFiTxnLogInfo*, M…` |
| `8057ec94` | `MCFITMgr::RedoFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 196 |  | `MCFITMgr::redoDelFiTxn(MSTFiTxnLogInfo*…`, `MCFITMgr::redoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::redoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::redoMoveFiTxn(MSTFiTxnLogInfo…` | `MCTxnMgr::doRedoAction()` |
| `8057ed58` | `MCFITMgr::UndoFiTxn(MSTFiTxnLogInfo*, MSTLogRec*)` | 196 |  | `MCFITMgr::undoDelFiTxn(MSTFiTxnLogInfo*…`, `MCFITMgr::undoCopyFiTxn(MSTFiTxnLogInfo…`, `MCFITMgr::undoCreateFiTxn(MSTFiTxnLogIn…`, `MCFITMgr::undoMoveFiTxn(MSTFiTxnLogInfo…` | `MCTxnMgr::AbortTxn(long)`, `MCTxnMgr::doAbort(MSTLSN const&, MSTLog…`, `MCTxnMgr::doUndoAction()` |
| `8057ee1c` | `MCFITMgr::setFiTxnLockListW(long, unsigned short const*, long)` | 448 |  | `M_WStrlen`, `M_Memcpy(void*, void const*, unsigned l…`, `M_Memcmp(void const*, void const*, unsi…` | `MCFITMgr::PutMoveFileLogW(long, unsigne…`, `MCFITMgr::PutCopyFileLogW(long, unsigne…`, `MCFITMgr::RenameFileW(long, unsigned sh…`, `MCFITMgr::DeleteFileW(long, unsigned sh…`, `MCFITMgr::MoveFileW(long, unsigned shor…` +2 |
| `8057efdc` | `MCFITMgr::PutMoveFileLogW(long, unsigned short const*, unsigned short const*, long)` | 564 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen` +2 | `MCDBMgr::PutMoveFileLogW(unsigned short…` |
| `8057f210` | `MCFITMgr::PutCopyFileLogW(long, unsigned short const*, unsigned short const*, long)` | 564 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen` +2 | `MCDBMgr::PutCopyFileLogW(unsigned short…` |
| `8057f444` | `MCFITMgr::RenameFileW(long, unsigned short const*, unsigned short const*, long)` | 596 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen` +3 | `MCDBMgr::RenameFileW(unsigned short con…` |
| `8057f698` | `MCFITMgr::DeleteFileW(long, unsigned short const*, long)` | 448 |  | `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen`, `MCFITMgr::putLog(long, MSTFiTxnLogInfo&…` +1 | `MCDBMgr::DeleteFileW(unsigned short con…` |
| `8057f858` | `MCFITMgr::MoveFileW(long, unsigned short const*, unsigned short const*, long)` | 608 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen` +3 | `MCDBMgr::MoveFileW(unsigned short const…` |
| `8057fab8` | `MCFITMgr::CopyFileW(long, unsigned short const*, unsigned short const*, long)` | 608 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen` +3 | `MCDBMgr::CopyFileW(unsigned short const…` |
| `8057fd18` | `MCFITMgr::CreateFileW(long, unsigned short const*, long)` | 452 |  | `MCTxnMgr::FindTxnID(long)`, `M_AccessFileW`, `MCFITMgr::setFiTxnLockListW(long, unsig…`, `M_WStrlen`, `MCFITMgr::putLog(long, MSTFiTxnLogInfo&…` +1 | `MCDBMgr::CreateFileW(unsigned short con…` |
| `8057fedc` | `MCFITMgr::setFiTxnLockListA(long, char const*, long)` | 444 |  | `M_Strlen(char const*)`, `M_Memcpy(void*, void const*, unsigned l…`, `M_Memcmp(void const*, void const*, unsi…` | `MCFITMgr::PutMoveFileLogA(long, char co…`, `MCFITMgr::PutCopyFileLogA(long, char co…`, `MCFITMgr::RenameFileA(long, char const*…`, `MCFITMgr::DeleteFileA(long, char const*…`, `MCFITMgr::MoveFileA(long, char const*, …` +2 |
| `80580098` | `MCFITMgr::PutMoveFileLogA(long, char const*, char const*, long)` | 564 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)` +2 | `MCDBMgr::PutMoveFileLogA(char const*, c…` |
| `805802cc` | `MCFITMgr::PutCopyFileLogA(long, char const*, char const*, long)` | 564 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)` +2 | `MCDBMgr::PutCopyFileLogA(char const*, c…` |
| `80580500` | `MCFITMgr::RenameFileA(long, char const*, char const*, long)` | 584 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)` +3 | `MCDBMgr::RenameFileA(char const*, char …` |
| `80580748` | `MCFITMgr::DeleteFileA(long, char const*, long)` | 460 |  | `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)`, `MCFITMgr::putLog(long, MSTFiTxnLogInfo&…` +1 | `MCDBMgr::DeleteFileA(char const*, long)` |
| `80580914` | `MCFITMgr::MoveFileA(long, char const*, char const*, long)` | 596 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)` +3 | `MCDBMgr::MoveFileA(char const*, char co…` |
| `80580b68` | `MCFITMgr::CopyFileA(long, char const*, char const*, long)` | 596 |  | `memset`, `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)` +3 | `MCDBMgr::CopyFileA(char const*, char co…` |
| `80580dbc` | `MCFITMgr::CreateFileA(long, char const*, long)` | 448 |  | `MCTxnMgr::FindTxnID(long)`, `M_AccessFileA`, `MCFITMgr::setFiTxnLockListA(long, char …`, `M_Strlen(char const*)`, `MCFITMgr::putLog(long, MSTFiTxnLogInfo&…` +1 | `MCDBMgr::CreateFileA(char const*, long)` |
| `80580f7c` | `MCFieldIO::MCFieldIO(char*)` | 148 | Dati: `_ZTV9MCFieldIO` | `PCString::Length(char const*)`, `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)`, `PCString::Copy(char*, char const*)` | — |
| `80581010` | `MCFieldIO::MCFieldIO(char*)` | 148 | Dati: `_ZTV9MCFieldIO` | `PCString::Length(char const*)`, `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)`, `PCString::Copy(char*, char const*)` | `MCMetadata::initInstance(char*)` |
| `805810a4` | `MCFieldIO::delFieldObj()` | 532 |  | `operator delete[](void*)` | `MCFieldIO::~MCFieldIO()`, `MCFieldIO::~MCFieldIO()`, `MCFieldIO::~MCFieldIO()` |
| `805812b8` | `MCFieldIO::~MCFieldIO()` | 280 | Dati: `_ZTV9MCFieldIO` | `MCFieldIO::delFieldObj()`, `operator delete[](void*)` | — |
| `805813d0` | `MCFieldIO::~MCFieldIO()` | 280 | Dati: `_ZTV9MCFieldIO` | `MCFieldIO::delFieldObj()`, `operator delete[](void*)` | in tabella: `_ZTV9MCFieldIO` |
| `805814e8` | `MCFieldIO::~MCFieldIO()` | 284 | Dati: `_ZTV9MCFieldIO` | `MCFieldIO::delFieldObj()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV9MCFieldIO` |
| `80581604` | `MCFieldIO::FxStart(int)` | 124 |  | `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)` | in tabella: `_ZTV9MCFieldIO` |
| `80581680` | `MCFieldIO::FxEnd()` | 8 | Vuota: non fa nulla | — | in tabella: `_ZTV9MCFieldIO` |
| `80581688` | `verifyFieldStyle(unsigned int)` | 172 |  | — | `MCFieldIO::setField(unsigned long, char…` |
| `80581734` | `MCFieldIO::setField(unsigned long, char const*, void*, int, unsigned int, char const*, char const*)` | 728 |  | `verifyFieldStyle(unsigned int)`, `PCString::Length(char const*)`, `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)`, `PCMem::Copy(void*, void const*, unsigne…` | `MCFieldIO::FxString(char const*, char*,…`, `MCFieldIO::FxString16(char const*, unsi…`, `MCFieldIO::FxUserStrType(char const*, u…`, `MCFieldIO::FxInt8(char const*, signed c…`, `MCFieldIO::FxInt16(char const*, short*,…` +3 |
| `80581a0c` | `MCFieldIO::FxString(char const*, char*, int, unsigned int, char const*, char const*)` | 68 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581a50` | `MCFieldIO::FxString16(char const*, unsigned short*, int, unsigned int, char const*, char const*)` | 68 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581a94` | `MCFieldIO::FxUserStrType(char const*, unsigned short*, int, unsigned int, char const*, char const*)` | 68 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581ad8` | `MCFieldIO::FxInt8(char const*, signed char*, unsigned int, char const*, char const*)` | 80 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581b28` | `MCFieldIO::FxInt16(char const*, short*, unsigned int, char const*, char const*)` | 80 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581b78` | `MCFieldIO::FxInt32(char const*, long*, unsigned int, char const*, char const*)` | 84 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581bcc` | `MCFieldIO::FxInt64(char const*, long long*, unsigned int, char const*, char const*)` | 80 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581c1c` | `MCFieldIO::FxFloat(char const*, double*, unsigned int, char const*, char const*)` | 68 |  | `MCFieldIO::setField(unsigned long, char…` | in tabella: `_ZTV9MCFieldIO` |
| `80581c60` | `MCFieldIO::FxMultiColumnIndex(char const*, char const (*) [40], unsigned long*, long)` | 372 |  | `PCString::Length(char const*)`, `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)`, `PCString::Copy(char*, char const*)`, `PCMem::Copy(void*, void const*, unsigne…` | in tabella: `_ZTV9MCFieldIO` |
| `80581dd4` | `MCGroupByIter::MCGroupByIter(MCDBMgr*, MIIterator*, long, MSTPhyField**, bool*, long, MSTPhyField**, long, MCC` | 940 | Dati: `_ZTV13MCGroupByIter` | `MIIterator::MIIterator(MCDBMgr*)`, `MCCatalogMgr::GetCollateFunc(long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | — |
| `80582180` | `MCGroupByIter::MCGroupByIter(MCDBMgr*, MIIterator*, long, MSTPhyField**, bool*, long, MSTPhyField**, long, MCC` | 940 | Dati: `_ZTV13MCGroupByIter` | `MIIterator::MIIterator(MCDBMgr*)`, `MCCatalogMgr::GetCollateFunc(long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | `MCQPGroupBy::BuildPlan(MIIterator**)` |
| `8058252c` | `MCGroupByIter::~MCGroupByIter()` | 208 | Dati: `_ZTV13MCGroupByIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | — |
| `805825fc` | `MCGroupByIter::~MCGroupByIter()` | 208 | Dati: `_ZTV13MCGroupByIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | in tabella: `_ZTV13MCGroupByIter` |
| `805826cc` | `MCGroupByIter::~MCGroupByIter()` | 216 | Dati: `_ZTV13MCGroupByIter`, `_ZTV10MIIterator` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV13MCGroupByIter` |
| `805827a4` | `MCGroupByIter::initFirstGroup(long)` | 508 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…` | `MCGroupByIter::Open()`, `MCGroupByIter::GetData(long, MSTFOffset…` |
| `805829a0` | `MCGroupByIter::Open()` | 112 | Chiama tramite puntatore | `MCGroupByIter::initFirstGroup(long)` | in tabella: `_ZTV13MCGroupByIter` |
| `80582a10` | `MCGroupByIter::Close()` | 60 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCGroupByIter` |
| `80582a4c` | `MCGroupByIter::WhoAmI()` | 8 | Restituisce sempre 6 | — | in tabella: `_ZTV13MCGroupByIter` |
| `80582a54` | `MCGroupByIter::compareGroup(MSTValue**, MSTValue*)` | 196 | Chiama tramite puntatore | — | `MCGroupByIter::processGroup(long)`, `MCGroupByIter::procBeforePosition()` |
| `80582b18` | `MCGroupByIter::processGroup(long)` | 520 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCGroupByIter::compareGroup(MSTValue**,…` | `MCGroupByIter::changeDirection(long)`, `MCGroupByIter::GetData(long, MSTFOffset…`, `MCGroupByIter::procAfterPosition()` |
| `80582d20` | `MCGroupByIter::changeDirection(long)` | 440 | Chiama tramite puntatore | `MCGroupByIter::processGroup(long)`, `M_Memcpy(void*, void const*, unsigned l…` | `MCGroupByIter::GetData(long, MSTFOffset…` |
| `80582ed8` | `MCGroupByIter::GetCnt()` | 76 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCGroupByIter` |
| `80582f24` | `MCGroupByIter::compareValues(MSTValue*, MSTValue*)` | 172 | Chiama tramite puntatore | — | `MCGroupByIter::GetMoveCnt()` |
| `80582fd0` | `MCGroupByIter::GetMoveCnt()` | 880 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCGroupByIter::compareValues(MSTValue*,…`, `operator delete[](void*)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | in tabella: `_ZTV13MCGroupByIter` |
| `80583340` | `MCGroupByIter::InitCorrAttrCount()` | 8 |  | — | in tabella: `_ZTV13MCGroupByIter` |
| `80583348` | `MCGroupByIter::connectGrpFldsMemory(MIValue*)` | 568 | Chiama tramite puntatore | `M_Strcmp(char const*, char const*)`, `operator delete[](void*)`, `operator delete(void*)` | `MCGroupByIter::GetBaseFieldMemoryAddr(M…`, `MCGroupByIter::GetData(long, MSTFOffset…` |
| `80583580` | `MCGroupByIter::GetBaseFieldMemoryAddr(MIValue*)` | 76 |  | `MCGroupByIter::connectGrpFldsMemory(MIV…` | in tabella: `_ZTV13MCGroupByIter` |
| `805835cc` | `MCGroupByIter::GetData(long, MSTFOffset*, MSTValue***, short*, bool, long*, short, MSTFOffset**)` | 864 | Chiama tramite puntatore | `MCGroupByIter::changeDirection(long)`, `MCGroupByIter::processGroup(long)`, `MCGroupByIter::connectGrpFldsMemory(MIV…`, `MIIterator::evalCond(long, MCCond**, MS…`, `MCGroupByIter::initFirstGroup(long)` +1 | in tabella: `_ZTV13MCGroupByIter` |
| `8058392c` | `MCGroupByIter::HasCorrAttr()` | 8 |  | — | in tabella: `_ZTV13MCGroupByIter` |
| `80583934` | `MCGroupByIter::GetPrjFieldInfo(MSTPhyField***, MSTValue***)` | 256 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCGroupByIter` |
| `80583a34` | `MCGroupByIter::InitIteratorStatus(bool)` | 144 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCGroupByIter` |
| `80583ac4` | `MCGroupByIter::procBeforePosition()` | 452 | Chiama tramite puntatore | `MCGroupByIter::compareGroup(MSTValue**,…` | `MCGroupByIter::GetPosition(void*, long*)`, `MCGroupByIter::SetPosition(void*, long,…` |
| `80583c88` | `MCGroupByIter::procAfterPosition()` | 68 |  | `MCGroupByIter::processGroup(long)` | `MCGroupByIter::GetPosition(void*, long*)`, `MCGroupByIter::SetPosition(void*, long,…` |
| `80583ccc` | `MCGroupByIter::GetPosition(void*, long*)` | 388 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCGroupByIter::procBeforePosition()`, `MCGroupByIter::procAfterPosition()` | in tabella: `_ZTV13MCGroupByIter` |
| `80583e50` | `MCGroupByIter::SetPosition(void*, long, bool*)` | 1144 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCGroupByIter::procBeforePosition()`, `MCGroupByIter::procAfterPosition()` | in tabella: `_ZTV13MCGroupByIter` |
| `805842c8` | `MCHeapFile::MCHeapFile()` | 88 |  | — | — |
| `80584320` | `MCHeapFile::MCHeapFile()` | 88 |  | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()` |
| `80584378` | `MCHeapFile::~MCHeapFile()` | 8 | Vuota: non fa nulla | — | — |
| `80584380` | `MCHeapFile::~MCHeapFile()` | 8 | Vuota: non fa nulla | — | `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()` |
| `80584388` | `MCHeapFile::Initialize(MCDBMgr*)` | 68 |  | — | `MCDBMgr::initDB(long (**)(long, long, v…` |
| `805843cc` | `MCHeapFile::FlushCache()` | 104 |  | `MCBufferMgr::ReturnPage(long, long)` | `MCBufferMgr::PrepareAbort(long)`, `MCHeapFile::Finalize()` |
| `80584434` | `MCHeapFile::Finalize()` | 44 |  | `MCHeapFile::FlushCache()` | `MCDBMgr::CloseDB(bool)`, `MCDBMgr::initDB(long (**)(long, long, v…` |
| `80584460` | `MCHeapFile::returnPage(MSTHFPInfo*)` | 148 |  | `MCBufferMgr::ReturnPage(long, long)` | `MCHeapFile::SetIter(MSTHeapFileIterInfo…`, `MCHeapFile::FindRec(MSTTableInfo*, MSTF…`, `MCHeapFile::GetRec(MSTHeapFileIterInfo*…`, `MCHeapFile::writeRecBody(long, MSTValue…`, `MCHeapFile::setPageFree(long, MSTTableI…` +4 |
| `805844f4` | `MCHeapFile::setHFRecCnt(long, MSTTableInfo*, MSTHFPInfo*, long)` | 24 |  | — | `MCHeapFile::DeleteRec(long, MSTTableInf…`, `MCHeapFile::Truncate(long, MSTTableInfo…`, `MCHeapFile::InsertRec(long, MSTTableInf…` |
| `8058450c` | `MCHeapFile::getEntNum(MSTHFPage*, long)` | 188 |  | `M_Memcpy(void*, void const*, unsigned l…` | `MCHeapFile::SetIter(MSTHeapFileIterInfo…`, `MCHeapFile::DeleteRec(long, MSTTableInf…` |
| `805845c8` | `MCHeapFile::getRecLen(MSTValue*, long)` | 36 |  | — | `MCHeapFile::writeRecHeader(long, MSTVal…`, `MCHeapFile::writeRecBody(long, MSTValue…`, `MCHeapFile::UpdateRec(long, MSTTableInf…` |
| `805845ec` | `MCHeapFile::GetTotalRecCnt(MSTTableInfo*)` | 8 |  | — | — |
| `805845f4` | `MCHeapFile::getPage(MSTHFPInfo*)` | 392 |  | `MCBufferMgr::GetPage(long, long, long, …`, `MCBufferMgr::ReturnPage(long, long)` | `MCHeapFile::SetIter(MSTHeapFileIterInfo…`, `MCHeapFile::FindRec(MSTTableInfo*, MSTF…`, `MCHeapFile::GetRec(MSTHeapFileIterInfo*…`, `MCHeapFile::setPageFree(long, MSTTableI…`, `MCHeapFile::overwriteRecBody(long, MSTF…` +4 |
