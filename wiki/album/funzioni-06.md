# Database degli album: funzioni, parte 6 di 8

[Inizio](../README.md) · [Database degli album](README.md) · [precedente](funzioni-05.md) · [successiva](funzioni-07.md)

## Database album (MintDB / Acebed) (continua)

337 funzioni, da `805c0ad4` a `805d02c8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `805c0ad4` | `MCTBLMgr::FindRec(long, char const*, MSTFOffset, long, char (*) [40], MSTValue*)` | 268 |  | `MCTxnMgr::FindTxnID(long)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCHeapFile::FindRec(MSTTableInfo*, MSTF…` | `MCDBMgr::FindRec(char const*, MSTFOffse…`, `MCLobMgr::DeleteLobFieldsInRec(long, ch…` |
| `805c0be0` | `MCTBLMgr::ReturnAllTables()` | 44 |  | — | `MCDBMgr::CommitTxn()`, `MCDBMgr::AbortTxn()` |
| `805c0c0c` | `MCTBLMgr::ResetBulk(char const*)` | 528 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCBulk::ResetBulk()`, `MCTBLMgr::ReturnTable(long, long, bool,…`, `MCBulk::~MCBulk()`, `operator delete(void*)` | `MCDBMgr::AbortTxn()`, `MCDBMgr::BeginBulk(long, char const*, l…`, `MCTBLMgr::EndBulk(char const*)`, `MCTBLMgr::BeginBulk(long, long, char co…`, `MCTBLMgr::DeleteRecWithCond(long, MCQue…` |
| `805c0e1c` | `MCTBLMgr::EndBulk(char const*)` | 532 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTBLMgr::IsTableInBulkMode(long)`, `MCBulk::EndBulk()`, `MCTBLMgr::ResetBulk(char const*)`, `MCCatalogMgr::GetExtTables(long, short*…` +1 | `MCDBMgr::EndBulk(char const*)`, `MCTBLMgr::DeleteRecWithCond(long, MCQue…`, `MCTBLMgr::DoCompaction(char*)` |
| `805c1030` | `MCTBLMgr::BeginBulk(long, long, char const*, long)` | 452 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTxnMgr::FindTxnID(long)`, `MCTBLMgr::IsTableInBulkMode(long)`, `MCTBLMgr::GetTable(long, long, bool, bo…`, `operator new(unsigned long)` +5 | `MCDBMgr::BeginBulk(long, char const*, l…`, `MCTBLMgr::DeleteRecWithCond(long, MCQue…`, `MCTBLMgr::DoCompaction(char*)` |
| `805c11f4` | `MCTBLMgr::DeleteRecWithCond(long, MCQueryTree*)` | 1508 |  | `MCCursor::MCCursor()`, `MCTxnMgr::FindTxnID(long)`, `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCCursor::Open()`, `MCCursor::GetData(long, MSTFOffset*, MS…` +11 | `MCDBMgr::deleteRecWithCond(long, MCQuer…` |
| `805c17d8` | `MCTBLMgr::IsBulkMode()` | 12 |  | — | `MCDBMgr::CommitTxn()`, `MCDBMgr::AbortTxn()` |
| `805c17e4` | `MCTBLMgr::DoCompaction(char*)` | 1436 |  | `MCBufferMgr::GetFreePageCnt()`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCTxnMgr::BeginTxn(long*)`, `operator new[](unsigned long)` +11 | `MCDBMgr::DoCompaction(char*)`, `MCTBLMgr::DoCompactionAll()` |
| `805c1d80` | `MCTBLMgr::DoCompactionAll()` | 136 |  | `MCTBLMgr::DoCompaction(char*)`, `MCCatalogMgr::GetTableInfo(long, MSTTab…` | `MCDBMgr::DoCompactionAll()` |
| `805c1e08` | `MCTBLMgr::ShrinkDB(long)` | 436 |  | `MCTxnMgr::BeginTxn(long*)`, `MCTBLMgr::GetTable(long, long, bool, bo…`, `MCTBLMgr::ReturnTable(long, long, bool,…`, `MCTxnMgr::AbortTxn(long)`, `MCBufferMgr::ShrinkDB(long, long, long*)` +2 | `MCDBMgr::ShrinkDB(long)` |
| `805c1fbc` | `MCTBLMgr::ReserveStorage(long)` | 280 |  | `MCTxnMgr::BeginTxn(long*)`, `MCTxnMgr::AbortTxn(long)`, `MCBufferMgr::ReserveStorage(long)`, `MCCatalogMgr::UpdateReserveInfo()`, `MCTxnMgr::CommitTxn(long)` | `MCDBMgr::ReserveStorage(long)` |
| `805c20d4` | `MCTableIter::~MCTableIter()` | 200 | Dati: `_ZTV11MCTableIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | `MCAliasIter::~MCAliasIter()`, `MCAliasIter::~MCAliasIter()`, `MCAliasIter::~MCAliasIter()`, `MCBTreeIter::~MCBTreeIter()`, `MCBTreeIter::~MCBTreeIter()` +8 |
| `805c219c` | `MCTableIter::~MCTableIter()` | 200 | Dati: `_ZTV11MCTableIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | in tabella: `_ZTV11MCTableIter` |
| `805c2264` | `MCTableIter::~MCTableIter()` | 208 | Dati: `_ZTV11MCTableIter`, `_ZTV10MIIterator` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV11MCTableIter` |
| `805c2334` | `MCTableIter::MCTableIter(MCDBMgr*, MSTTableInfo*, MSTPhyField**, long, MSTPhyField**, long)` | 664 | Dati: `_ZTV11MCTableIter` | `MIIterator::MIIterator(MCDBMgr*)`, `operator new[](unsigned long)` | `MCAliasIter::MCAliasIter(MCDBMgr*, MSTT…`, `MCAliasIter::MCAliasIter(MCDBMgr*, MSTT…`, `MCBTreeIter::MCBTreeIter(MCDBMgr*, MSTI…`, `MCBTreeIter::MCBTreeIter(MCDBMgr*, MSTI…`, `MCHeapFileIter::MCHeapFileIter(MCDBMgr*…` +5 |
| `805c25cc` | `MCTableIter::MCTableIter(MCDBMgr*, MSTTableInfo*, MSTPhyField**, long, MSTPhyField**, long)` | 664 | Dati: `_ZTV11MCTableIter` | `MIIterator::MIIterator(MCDBMgr*)`, `operator new[](unsigned long)` | — |
| `805c2864` | `MCTableIter::GetRecCnt()` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c286c` | `MCTableIter::Open()` | 340 | Chiama tramite puntatore | — | `MCBTreeIter::Open()`, `MCVTableIter::Open()` |
| `805c29c0` | `MCTableIter::Close()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV11MCBTreeIter`, `_ZTV11MCTableIter` |
| `805c29c8` | `MCTableIter::GetMoveCnt()` | 628 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c2c3c` | `MCTableIter::GetBaseFieldMemoryAddr(MIValue*)` | 324 | Chiama tramite puntatore | `operator delete[](void*)`, `operator delete(void*)` | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c2d80` | `MCTableIter::getPrjFieldMemoryAddr(MIValue*)` | 396 | Chiama tramite puntatore | `M_Strcmp(char const*, char const*)`, `operator delete[](void*)`, `operator delete(void*)` | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c2f0c` | `MCTableIter::GetPrjFieldInfo(MSTPhyField***, MSTValue***)` | 40 |  | — | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c2f34` | `MCTableIter::HasCorrAttr()` | 8 |  | — | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c2f3c` | `MCTableIter::GetTableInfo(void**)` | 16 |  | — | in tabella: `_ZTV11MCAliasIter`, `_ZTV11MCBTreeIter` |
| `805c2f4c` | `MCTableLife::MCTableLife()` | 72 | Dati: `_ZTV11MCTableLife` | `MCMetadata::MCMetadata()`, `PCMem::Set(void*, int, unsigned long)` | — |
| `805c2f94` | `MCTableLife::MCTableLife()` | 72 | Dati: `_ZTV11MCTableLife` | `MCMetadata::MCMetadata()`, `PCMem::Set(void*, int, unsigned long)` | `MCTableLifePlnr::SetExpirationDate(MCDa…`, `MCTableLifePlnr::SetDateExtension(MCDat…`, `MCTableLifePlnr::OutdatedTbl(MCDatabase…`, `MCTableLifePlnr::RegisteredTbl(MCDataba…`, `MCTableLifePlnr::CheckExpirationDate(MC…` +1 |
| `805c2fdc` | `MCTableLife::~MCTableLife()` | 40 | Breve; unica chiamata a `MCMetadata::~MCMetadata()`. Dati: `_ZTV11MCTableLife` | `MCMetadata::~MCMetadata()` | — |
| `805c3004` | `MCTableLife::~MCTableLife()` | 40 | Breve; unica chiamata a `MCMetadata::~MCMetadata()`. Dati: `_ZTV11MCTableLife` | `MCMetadata::~MCMetadata()` | in tabella: `_ZTV11MCTableLife` |
| `805c302c` | `MCTableLife::~MCTableLife()` | 52 | Dati: `_ZTV11MCTableLife` | `MCMetadata::~MCMetadata()`, `operator delete(void*)` | in tabella: `_ZTV11MCTableLife` |
| `805c3060` | `MCTableLife::DoFieldIO(MCFieldIO*)` | 272 | Testi: `szTableName`, `uValidPeriod`, `uLastExtDate` +1 | — | in tabella: `_ZTV11MCTableLife` |
| `805c3170` | `MCTableLife::DropTable(char const*)` | 172 | Chiama tramite puntatore | `PCString::Length(char const*)`, `memset` | in tabella: `_ZTV11MCTableLife` |
| `805c321c` | `app_DbgWPrint_LP(unsigned short const*)` | 100 |  | `memset`, `PCWString::Length(unsigned short const*)`, `MCMWUtil::Convert(char*, unsigned short…` | — |
| `805c3280` | `MCTableLifePlnr::SetExpirationDate(MCDatabase*, char const*, unsigned long)` | 476 | Testi: `TableLife`, `szTableName` | `PCString::Length(char const*)`, `operator new(unsigned long)`, `MCTableLife::MCTableLife()`, `PCString::Copy(char*, char const*)`, `PCTime::EpochTime()` | — |
| `805c345c` | `MCTableLifePlnr::SetDateExtension(MCDatabase*, char const*)` | 432 | Testi: `TableLife`, `szTableName` | `PCString::Length(char const*)`, `operator new(unsigned long)`, `MCTableLife::MCTableLife()`, `PCTime::EpochTime()` | — |
| `805c360c` | `MCTableLifePlnr::OutdatedTbl(MCDatabase*, char**)` | 500 | Testi: `TableLife`, `uLastExtDate` | `operator new(unsigned long)`, `MCTableLife::MCTableLife()`, `PCTime::EpochTime()`, `PCString::Copy(char*, char const*)` | — |
| `805c3800` | `MCTableLifePlnr::RegisteredTbl(MCDatabase*, char**)` | 456 | Testi: `TableLife`, `uLastExtDate` | `operator new(unsigned long)`, `MCTableLife::MCTableLife()`, `PCString::Copy(char*, char const*)` | — |
| `805c39c8` | `MCTableLifePlnr::CheckExpirationDate(MCDatabase*, char const*)` | 584 | Testi: `TableLife`, `szTableName` | `operator new(unsigned long)`, `MCTableLife::MCTableLife()`, `PCString::Length(char const*)`, `PCTime::EpochTime()` | — |
| `805c3c10` | `MCTableLifePlnr::DropTable(MCDatabase*, char*)` | 544 | Testi: `TableLife`, `szTableName` | `memset`, `PCString::Length(char const*)`, `operator new(unsigned long)`, `MCTableLife::MCTableLife()` | `MCTransSpr::Commit(long, long, MCMetada…` |
| `805c3e30` | `copyStringToStatic(char*, char*, int)` | 168 |  | `PCString::Length(char const*)`, `PCString::Copy(char*, char const*, unsi…`, `PCString::Copy(char*, char const*)` | `MCTransSpr::NotifyChange(long, long, MC…` |
| `805c3ed8` | `copyStringToDynamic(char**, char*, int)` | 196 |  | `PCString::Length(char const*)`, `operator new[](unsigned long)`, `PCString::Copy(char*, char const*, unsi…`, `PCString::Copy(char*, char const*)` | `MCTransSpr::ConfirmChange(long, long, M…`, `MCTransSpr::procNotified()`, `MCTransSpr::SubmitMetadata(long, long, …` |
| `805c3f9c` | `MCThread::Create(void*)` | 44 | Breve; unica chiamata a `CCThread::Create(void (*)(void*), void*, unsigned long)` | `CCThread::Create(void (*)(void*), void*…` | `MCTransSpr::Open(MCDatabase*, long, lon…`, `MCTransSpr::ProgressExtraction(long, lo…` |
| `805c3fc8` | `MCTransSpr::MCTransSpr()` | 108 | Dati: `_ZTV10MCTransSpr` | — | `CMintTransSpr::CMintTransSpr()`, `CMintTransSpr::CMintTransSpr()` |
| `805c4034` | `MCTransSpr::MCTransSpr()` | 108 | Dati: `_ZTV10MCTransSpr` | — | — |
| `805c40a0` | `MCTransSpr::SetDB(MCDatabase*)` | 24 |  | — | — |
| `805c40b8` | `MCTransSpr::setLock()` | 64 |  | `PCSemaphore::Take()`, `PCSemaphore::Give()` | `MCTransSpr::Open(MCDatabase*, long, lon…`, `MCTransSpr::progressExtractionForMMMMas…` |
| `805c40f8` | `MCTransSpr::Open(MCDatabase*, long, long)` | 696 | Testi: `LogSC`. Dati: `_ZTV11CCSemaphore`, `_ZTV11PCSemaphore`, `_ZTV6CCList` +1 | `operator new(unsigned long)`, `PCSemaphore::Create(int)`, `PCList::Create()`, `MCTransSpr::setLock()`, `MCThread::Create(void*)` +1 | `CMintTransSpr::Open(MCDatabase*, CCHand…` |
| `805c43b0` | `MCTransSpr::setUnLock()` | 76 |  | `PCSemaphore::Take()`, `PCSemaphore::Give()` | `MCTransSpr::Close()`, `MCTransSpr::progressExtractionForMMMMas…`, `MCTransSpr::ProgressExtraction(long, lo…` |
| `805c43fc` | `MCTransSpr::InitCommittedFileInfo()` | 160 |  | `operator delete[](void*)` | `MCTransSpr::~MCTransSpr()`, `MCTransSpr::~MCTransSpr()`, `DCMSync::SyncFolder()` |
| `805c449c` | `MCTransSpr::~MCTransSpr()` | 16 | Breve; unica chiamata a `MCTransSpr::InitCommittedFileInfo()`. Dati: `_ZTV10MCTransSpr` | `MCTransSpr::InitCommittedFileInfo()` | — |
| `805c44ac` | `MCTransSpr::~MCTransSpr()` | 16 | Breve; unica chiamata a `MCTransSpr::InitCommittedFileInfo()`. Dati: `_ZTV10MCTransSpr` | `MCTransSpr::InitCommittedFileInfo()` | `CMintTransSpr::~CMintTransSpr()`, `CMintTransSpr::~CMintTransSpr()`, `CMintTransSpr::~CMintTransSpr()` |
| `805c44bc` | `MCTransSpr::Close()` | 1548 | Chiama tramite puntatore | `PCSemaphore::Take()`, `operator delete[](void*)`, `PCList::Delete()`, `PCList::Seek(int, int)`, `PCList::Data()` +3 | `CMintTransSpr::Close()` |
| `805c4ac8` | `MCTransSpr::deleteLog(long, long, MCFile*, char const*)` | 428 | Testi: `fnMediaType`, `fnDstTable`, `fnSrcBasePath` +1 | `PCString::Length(char const*)` | `MCTransSpr::reviceSync(long, long, MCFi…`, `MCTransSpr::progressExtractionForUUUUni…`, `MCTransSpr::Commit(long, long, MCMetada…` |
| `805c4c74` | `MCTransSpr::setFullFilePath(char*, MCFile*)` | 188 | Testi: `%s/%s`, `file` | `PCString::Length(char const*)`, `PCString::Print(char*, char const*, ...)`, `PCString::Copy(char*, char const*)` | `MCTransSpr::reviceSync(long, long, MCFi…` |
| `805c4d30` | `MCTransSpr::NotifyChange(long, long, MCFile*, char const*, long, long, char const*)` | 460 | Chiama tramite puntatore | `PCSemaphore::Take()`, `copyStringToStatic(char*, char*, int)`, `PCSemaphore::Give()` | `CMintTransSpr::NotifyChange(long, long,…` |
| `805c4efc` | `MCTransSpr::ConfirmChange(long, long, MCFile*, char const*, long, long, char const*)` | 512 |  | `PCSemaphore::Take()`, `operator new[](unsigned long)`, `PCMem::Copy(void*, void const*, unsigne…`, `copyStringToDynamic(char**, char*, int)`, `PCSemaphore::Give()` +2 | `MCTransSpr::reviceSync(long, long, MCFi…`, `CMintTransSpr::ConfirmChange(long, long…` |
| `805c50fc` | `MCTransSpr::reviceSync(long, long, MCFile*, char const*, long, long, char const*)` | 608 | Dati: `_ZZN10MCTransSpr10reviceSyncEllP6MCFilePKcllS3_E12__FUNCTION__`, `_ZTV6CCFile`, `_ZTV8CCDevice` +1 | `MCTransSpr::ConfirmChange(long, long, M…`, `memset`, `MCTransSpr::setFullFilePath(char*, MCFi…`, `CCFile::Create(char const*, int)`, `MCTransSpr::deleteLog(long, long, MCFil…` | `MCTransSpr::procNotified()` |
| `805c535c` | `MCTransSpr::procNotified()` | 616 | Chiama tramite puntatore | `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)`, `MCTransSpr::reviceSync(long, long, MCFi…`, `operator delete[](void*)`, `copyStringToDynamic(char**, char*, int)` +1 | `MCTransSpr::ConfirmNotified()` |
| `805c55c4` | `MCTransSpr::ConfirmNotified()` | 8 | Breve; unica chiamata a `MCTransSpr::procNotified()` | `MCTransSpr::procNotified()` | — |
| `805c55cc` | `MCTransSpr::MediaCount(long)` | 216 |  | `PCSemaphore::Take()`, `PCSemaphore::Give()` | `MCTransSpr::progressExtractionForMMMMas…`, `DCMSync::SyncFolder()` |
| `805c56a4` | `MCTransSpr::SubmitMetadata(long, long, MCFile*, char const*, MCMetadata*, long, long, char const*)` | 476 |  | `PCSemaphore::Take()`, `operator new(unsigned long)`, `operator new[](unsigned long)`, `PCMem::Copy(void*, void const*, unsigne…`, `copyStringToDynamic(char**, char*, int)` +3 | `CMintTransSpr::ProcExtraction(long, lon…` |
| `805c5880` | `MCTransSpr::GetPendingCount(long)` | 128 |  | — | `MCTransSpr::progressExtractionForMMMMas…`, `DCMSync::SyncFolder()` |
| `805c5900` | `MCTransSpr::progressExtractionForUUUUnit(long)` | 520 | Chiama tramite puntatore | `PCSemaphore::Take()`, `PCList::Seek(int, int)`, `PCList::Data()`, `PCSemaphore::Give()`, `operator delete[](void*)` +2 | `MCTransSpr::progressExtractionForMMMMas…`, `MCTransSpr::ProgressExtraction(long, lo…` |
| `805c5b08` | `MCTransSpr::progressExtractionForMMMMass(long, long, long)` | 600 | Chiama tramite puntatore | `PCSemaphore::Take()`, `PCSemaphore::Give()`, `MCTransSpr::setLock()`, `MCTransSpr::MediaCount(long)`, `MCTransSpr::progressExtractionForUUUUni…` +3 | `MCThread::t_Main()`, `MCTransSpr::ProgressExtraction(long, lo…` |
| `805c5d60` | `MCThread::t_Main()` | 20 | Breve; unica chiamata a `MCTransSpr::progressExtractionForMMMMass(long, long, long)` | `MCTransSpr::progressExtractionForMMMMas…` | in tabella: `_ZTV8MCThread` |
| `805c5d74` | `MCTransSpr::ProgressExtraction(long, long, long)` | 692 | Dati: `_ZTV11PCSemaphore`, `_ZTV8MCThread` | `PCSemaphore::Take()`, `PCSemaphore::Give()`, `MCTransSpr::progressExtractionForUUUUni…`, `PCTime::Tick()`, `MCTransSpr::progressExtractionForMMMMas…` +4 | `CMintTransSpr::ProgressExtraction(long,…` |
| `805c6028` | `MCTransSpr::addFileInfo(MCFile*)` | 272 |  | `operator new[](unsigned long)`, `operator delete[](void*)`, `PCMem::Copy(void*, void const*, unsigne…` | `MCTransSpr::Commit(long, long, MCMetada…` |
| `805c6138` | `MCTransSpr::Commit(long, long, MCMetadata*)` | 1672 | Dati: `_ZZN10MCTransSpr18ProgressExtractionElllE12__FUNCTION__` | `PCSemaphore::Take()`, `PCList::Seek(int, int)`, `PCList::Data()`, `operator delete(void*)`, `PCList::Delete()` +6 | `CMintTransSpr::Commit(long, long, MCMet…` |
| `805c67c0` | `MCTransSpr::ProcCommitBefore(long, long, MCFile*, char const*, MCMetadata*, long, long, char const*)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCTransSpr` |
| `805c67c8` | `MCTransSpr::ProcCommitAfter(long, long, MCFile*, char const*, MCMetadata*, long, long, char const*)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCTransSpr` |
| `805c67d0` | `MCTransSpr::ProcSendEvent(long)` | 8 | Vuota: non fa nulla | — | in tabella: `_ZTV10MCTransSpr` |
| `805c67d8` | `MCTxnMgr::MCTxnMgr()` | 212 |  | — | — |
| `805c68ac` | `MCTxnMgr::MCTxnMgr()` | 212 |  | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()` |
| `805c6980` | `MCTxnMgr::~MCTxnMgr()` | 8 | Vuota: non fa nulla | — | — |
| `805c6988` | `MCTxnMgr::~MCTxnMgr()` | 8 | Vuota: non fa nulla | — | `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()` |
| `805c6990` | `MCTxnMgr::Initialize(MCDBMgr*)` | 80 |  | — | `MCDBMgr::initDB(long (**)(long, long, v…` |
| `805c69e0` | `MCTxnMgr::Finalize()` | 8 | Restituisce sempre 0 | — | `MCDBMgr::CloseDB(bool)`, `MCDBMgr::initDB(long (**)(long, long, v…` |
| `805c69e8` | `MCTxnMgr::GetTxnCnt()` | 8 |  | — | `MCDBMgr::CloseDB(bool)` |
| `805c69f0` | `MCTxnMgr::BeginTxn(long*)` | 196 |  | `MCBufferMgr::BeginShadowPaging(long)` | `MCDBMgr::BeginTxn()`, `MCTBLMgr::CreateIndex(char const*, char…`, `MCTBLMgr::CreateMultiColumnIndex(char c…`, `MCTBLMgr::DropIndex(char const*, char c…`, `MCTBLMgr::TruncateTable(char const*)` +5 |
| `805c6ab4` | `MCTxnMgr::Checkpoint()` | 244 |  | `MCBufferMgr::GetDirtyPageTbl(long*, MST…`, `MCLogMgr::PutCheckpointLog(long, MSTTxn…`, `MCBufferMgr::UpdateMasterRec(MSTLSN)` | `MCDBMgr::CloseDB(bool)`, `MCDBMgr::Checkpoint()`, `MCDBMgr::initDB(long (**)(long, long, v…`, `MCLogMgr::PutLog(MSTLSN*, MSTLogRec*, l…`, `MCTxnMgr::AbortTxn(long)` +1 |
| `805c6ba8` | `MCTxnMgr::FindTxnID(long)` | 108 |  | `_M_DbgPrint` | `MCDBMgr::CreateCursor(MCQueryTree*, lon…`, `MCFITMgr::PutMoveFileLogW(long, unsigne…`, `MCFITMgr::PutCopyFileLogW(long, unsigne…`, `MCFITMgr::RenameFileW(long, unsigned sh…`, `MCFITMgr::DeleteFileW(long, unsigned sh…` +25 |
| `805c6c14` | `MCTxnMgr::AbortTxn(long)` | 1548 |  | `MCTxnMgr::FindTxnID(long)`, `MCLobStorage::InitializeLobTxnList()`, `MCFITMgr::InitializeFiTxnDelFileList(lo…`, `MCFITMgr::InitFiTxnLockList(long)`, `MCBufferMgr::InitializeShadowPagingList…` +15 | `MCDBMgr::AbortTxn()`, `MCTBLMgr::CreateIndex(char const*, char…`, `MCTBLMgr::CreateMultiColumnIndex(char c…`, `MCTBLMgr::DropIndex(char const*, char c…`, `MCTBLMgr::TruncateTable(char const*)` +5 |
| `805c7220` | `MCTxnMgr::CommitTxn(long)` | 804 |  | `MCTxnMgr::FindTxnID(long)`, `MCLogMgr::UpdateLogTail(MSTLSN)`, `MCFITMgr::InitializeFiTxnDelFileList(lo…`, `MCFITMgr::InitFiTxnLockList(long)`, `MCBufferMgr::PrepareCommit(long)` +5 | `MCDBMgr::CommitTxn()`, `MCTBLMgr::CreateIndex(char const*, char…`, `MCTBLMgr::CreateMultiColumnIndex(char c…`, `MCTBLMgr::DropIndex(char const*, char c…`, `MCTBLMgr::TruncateTable(char const*)` +5 |
| `805c7544` | `MCTxnMgr::UpdateTxnRec(long, MSTLSN const&, long)` | 212 |  | `MCTxnMgr::FindTxnID(long)` | `MCLogMgr::PutLog(MSTLSN*, MSTLogRec*, l…` |
| `805c7618` | `MCTxnMgr::GetLastLSN(long, MSTLSN*)` | 100 |  | `MCTxnMgr::FindTxnID(long)` | `MCLogMgr::PutLog(MSTLSN*, MSTLogRec*, l…` |
| `805c767c` | `MCTxnMgr::doAnalysis(MSTLSN const&)` | 912 | Testi: `End of Log Occurred!` | `MCLogMgr::ScanInitialize(MSTLSN const&)`, `MCLogMgr::GetLog(MSTLSN const&, MSTLogR…`, `MCTxnMgr::FindTxnID(long)`, `MCLogMgr::ScanFinalize()`, `MCLogMgr::SetStartLoc(MSTLSN const&)` +1 | `MCTxnMgr::Recover(MSTLSN const&)` |
| `805c7a0c` | `MCTxnMgr::doAbort(MSTLSN const&, MSTLogRec*)` | 700 |  | `MCTxnMgr::FindTxnID(long)`, `MCLogMgr::GetLog(MSTLSN const&, MSTLogR…`, `M_Memcpy(void*, void const*, unsigned l…`, `MCFITMgr::UndoFiTxn(MSTFiTxnLogInfo*, M…`, `MCLobStorage::DeleteLobItem(char*)` +4 | `MCTxnMgr::doRedoAction()` |
| `805c7cc8` | `MCTxnMgr::doRedoAction()` | 1016 | Testi: `End of Log Occurred!` | `MCLogMgr::ScanInitialize(MSTLSN const&)`, `MCLobStorage::InitializeLobTxnList()`, `MCFITMgr::InitializeFiTxnDelFileList(lo…`, `MCLogMgr::GetLog(MSTLSN const&, MSTLogR…`, `MCTxnMgr::FindTxnID(long)` +12 | `MCTxnMgr::Recover(MSTLSN const&)` |
| `805c80c0` | `MCTxnMgr::findNextUndoLSNIdx(MSTLSN*)` | 256 |  | — | `MCTxnMgr::doUndoAction()` |
| `805c81c0` | `MCTxnMgr::doUndoAction()` | 1508 | Testi: `End of Log Occurred!`, `Log Type Not Valid!!` | `MCLogMgr::PutLog(MSTLSN*, MSTLogRec*, l…`, `MCLogMgr::UpdateLogTail(MSTLSN)`, `MCLogMgr::ScanInitialize(MSTLSN const&)`, `MCLobStorage::InitializeLobTxnList()`, `MCTxnMgr::findNextUndoLSNIdx(MSTLSN*)` +9 | `MCTxnMgr::Recover(MSTLSN const&)` |
| `805c87a4` | `MCTxnMgr::Recover(MSTLSN const&)` | 476 |  | `MCLogMgr::ScanInitialize(MSTLSN const&)`, `MCLogMgr::GetCheckpointLog(MSTLSN const…`, `MCLogMgr::ScanFinalize()`, `MCBufferMgr::PutDirtyPageTbl(long, MSTD…`, `MCTxnMgr::doAnalysis(MSTLSN const&)` +6 | `MCDBMgr::initDB(long (**)(long, long, v…` |
| `805c8980` | `MCVTableIter::MCVTableIter(MCDBMgr*, signed char, unsigned short, MSTTableInfo**, MSTPhyField**, long, MSTPhyF` | 244 | Dati: `_ZTV12MCVTableIter` | `MCTableIter::MCTableIter(MCDBMgr*, MSTT…`, `operator new[](unsigned long)` | `MCVTableIterOrdered::MCVTableIterOrdere…`, `MCVTableIterOrdered::MCVTableIterOrdere…`, `MCVTableIterOrderless::MCVTableIterOrde…`, `MCVTableIterOrderless::MCVTableIterOrde…` |
| `805c8a74` | `MCVTableIter::MCVTableIter(MCDBMgr*, signed char, unsigned short, MSTTableInfo**, MSTPhyField**, long, MSTPhyF` | 244 | Dati: `_ZTV12MCVTableIter` | `MCTableIter::MCTableIter(MCDBMgr*, MSTT…`, `operator new[](unsigned long)` | — |
| `805c8b68` | `MCVTableIter::~MCVTableIter()` | 96 | Dati: `_ZTV12MCVTableIter` | `MCTableIter::~MCTableIter()`, `operator delete[](void*)` | `MCVTableIterOrdered::~MCVTableIterOrder…`, `MCVTableIterOrdered::~MCVTableIterOrder…`, `MCVTableIterOrdered::~MCVTableIterOrder…`, `MCVTableIterOrderless::~MCVTableIterOrd…`, `MCVTableIterOrderless::~MCVTableIterOrd…` +1 |
| `805c8bc8` | `MCVTableIter::~MCVTableIter()` | 96 | Dati: `_ZTV12MCVTableIter` | `MCTableIter::~MCTableIter()`, `operator delete[](void*)` | in tabella: `_ZTV12MCVTableIter` |
| `805c8c28` | `MCVTableIter::~MCVTableIter()` | 104 | Dati: `_ZTV12MCVTableIter` | `MCTableIter::~MCTableIter()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV12MCVTableIter` |
| `805c8c90` | `MCVTableIter::Open()` | 76 |  | `MCTableIter::Open()` | `MCVTableIterOrdered::Open()`, `MCVTableIterOrderless::Open()` |
| `805c8cdc` | `MCVTableIter::WhoAmI()` | 8 | Restituisce sempre 10 | — | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c8ce4` | `MCVTableIter::isDirChanged(long)` | 96 |  | — | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c8d44` | `MCVTableIter::GetCnt()` | 48 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c8d74` | `MCVTableIter::SetPrevDirection(long)` | 8 |  | — | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c8d7c` | `MCVTableIter::InitCorrAttrCount()` | 8 |  | — | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c8d84` | `MCVTableIter::GetBaseFieldMemoryAddr(MIValue*)` | 388 | Chiama tramite puntatore | `operator delete[](void*)`, `operator delete(void*)` | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c8f08` | `MCVTableIter::getPrjFieldMemoryAddr(MIValue*)` | 384 | Chiama tramite puntatore | `M_Strcmp(char const*, char const*)`, `operator delete[](void*)`, `operator delete(void*)` | in tabella: `_ZTV12MCVTableIter`, `_ZTV13MCBTreeIterVT` |
| `805c9088` | `MCVTableIterOrdered::MCVTableIterOrdered(MCDBMgr*, signed char, unsigned short, MSTTableInfo**, MSTIndexInfo**` | 572 | Dati: `_ZTV19MCVTableIterOrdered` | `MCVTableIter::MCVTableIter(MCDBMgr*, si…`, `MCCatalogMgr::GetCollateFunc(long)`, `M_CheckFlag(long, long)`, `operator new[](unsigned long)` | `MCBTreeIterVT::MCBTreeIterVT(MCDBMgr*, …`, `MCBTreeIterVT::MCBTreeIterVT(MCDBMgr*, …` |
| `805c92c4` | `MCVTableIterOrdered::MCVTableIterOrdered(MCDBMgr*, signed char, unsigned short, MSTTableInfo**, MSTIndexInfo**` | 572 | Dati: `_ZTV19MCVTableIterOrdered` | `MCVTableIter::MCVTableIter(MCDBMgr*, si…`, `MCCatalogMgr::GetCollateFunc(long)`, `M_CheckFlag(long, long)`, `operator new[](unsigned long)` | — |
| `805c9500` | `MCVTableIterOrdered::~MCVTableIterOrdered()` | 192 | Dati: `_ZTV19MCVTableIterOrdered` | `MCVTableIter::~MCVTableIter()`, `operator delete[](void*)` | `MCBTreeIterVT::~MCBTreeIterVT()`, `MCBTreeIterVT::~MCBTreeIterVT()`, `MCBTreeIterVT::~MCBTreeIterVT()` |
| `805c95c0` | `MCVTableIterOrdered::~MCVTableIterOrdered()` | 192 | Dati: `_ZTV19MCVTableIterOrdered` | `MCVTableIter::~MCVTableIter()`, `operator delete[](void*)` | in tabella: `_ZTV19MCVTableIterOrdered` |
| `805c9680` | `MCVTableIterOrdered::~MCVTableIterOrdered()` | 200 | Dati: `_ZTV19MCVTableIterOrdered` | `MCVTableIter::~MCVTableIter()`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV19MCVTableIterOrdered` |
| `805c9748` | `MCVTableIterOrdered::Open()` | 124 |  | `MCVTableIter::Open()` | `MCBTreeIterVT::Open()` |
| `805c97c4` | `MCVTableIterOrdered::GetDistinctMode(bool*)` | 28 |  | — | in tabella: `_ZTV13MCBTreeIterVT`, `_ZTV19MCVTableIterOrdered` |
| `805c97e0` | `MCVTableIterOrdered::GetTableInfo(void**)` | 64 |  | — | in tabella: `_ZTV13MCBTreeIterVT`, `_ZTV19MCVTableIterOrdered` |
| `805c9820` | `MCVTableIterOrdered::copyPrjFields(MSTPhyField**, MSTPhyField*)` | 176 | Chiama tramite puntatore | `operator new(unsigned long)` | `MCBTreeIterVT::MCBTreeIterVT(MCDBMgr*, …`, `MCBTreeIterVT::MCBTreeIterVT(MCDBMgr*, …` |
| `805c98d0` | `MCVTableIterOrdered::compareKey(MSTValue**, MSTValue**)` | 184 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCBTreeIterVT`, `_ZTV19MCVTableIterOrdered` |
| `805c9988` | `MCVTableIterOrdered::setOrderData(short, MSTValue**, MSTFOffset*, MSTValue***, short*)` | 132 |  | — | in tabella: `_ZTV13MCBTreeIterVT`, `_ZTV19MCVTableIterOrdered` |
| `805c9a0c` | `MCVTableIterOrdered::processRestTables(long, bool, short*)` | 496 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCBTreeIterVT`, `_ZTV19MCVTableIterOrdered` |
| `805c9bfc` | `MCVTableIterOrdered::findWinnerIter(short*, long)` | 904 | Chiama tramite puntatore | — | in tabella: `_ZTV13MCBTreeIterVT`, `_ZTV19MCVTableIterOrdered` |
| `805c9f84` | `MCVTableIterOrderless::MCVTableIterOrderless(MCDBMgr*, signed char, unsigned short, MSTTableInfo**, MSTPhyFiel` | 108 | Dati: `_ZTV21MCVTableIterOrderless` | `MCVTableIter::MCVTableIter(MCDBMgr*, si…` | `MCHeapFileIterVT::MCHeapFileIterVT(MCDB…`, `MCHeapFileIterVT::MCHeapFileIterVT(MCDB…` |
| `805c9ff0` | `MCVTableIterOrderless::MCVTableIterOrderless(MCDBMgr*, signed char, unsigned short, MSTTableInfo**, MSTPhyFiel` | 108 | Dati: `_ZTV21MCVTableIterOrderless` | `MCVTableIter::MCVTableIter(MCDBMgr*, si…` | — |
| `805ca05c` | `MCVTableIterOrderless::~MCVTableIterOrderless()` | 40 | Breve; unica chiamata a `MCVTableIter::~MCVTableIter()`. Dati: `_ZTV21MCVTableIterOrderless` | `MCVTableIter::~MCVTableIter()` | `MCHeapFileIterVT::~MCHeapFileIterVT()`, `MCHeapFileIterVT::~MCHeapFileIterVT()`, `MCHeapFileIterVT::~MCHeapFileIterVT()` |
| `805ca084` | `MCVTableIterOrderless::~MCVTableIterOrderless()` | 40 | Breve; unica chiamata a `MCVTableIter::~MCVTableIter()`. Dati: `_ZTV21MCVTableIterOrderless` | `MCVTableIter::~MCVTableIter()` | in tabella: `_ZTV21MCVTableIterOrderless` |
| `805ca0ac` | `MCVTableIterOrderless::~MCVTableIterOrderless()` | 52 | Dati: `_ZTV21MCVTableIterOrderless` | `MCVTableIter::~MCVTableIter()`, `operator delete(void*)` | in tabella: `_ZTV21MCVTableIterOrderless` |
| `805ca0e0` | `MCVTableIterOrderless::Open()` | 8 | Breve; unica chiamata a `MCVTableIter::Open()` | `MCVTableIter::Open()` | `MCHeapFileIterVT::Open()` |
| `805ca0e8` | `CreateDB(char const*, char const*, long (**)(long, long, void*, void*), MIDB**)` | 184 |  | `MCDBMgr::GetInstance(char const*, char …`, `MCDBMgr::CreateDB(char const*, char con…`, `MCDBMgr::RemoveInstance(MIDB*)` | `MCDatabase::Create(char const*, char co…` |
| `805ca1a0` | `DropDB(char const*, char const*)` | 216 |  | `MCDBMgr::GetInstance(char const*, char …`, `MCDBMgr::DropDB(char const*, char const…`, `MCDBMgr::RemoveInstance(MIDB*)`, `M_Strncpy(char*, char const*, unsigned …`, `M_Strncat(char*, char const*, unsigned …` +1 | — |
| `805ca278` | `OpenDB(char const*, char const*, long (**)(long, long, void*, void*), MIDB**)` | 196 |  | `MCDBMgr::GetInstance(char const*, char …`, `MCDBMgr::OpenDB(char const*, char const…`, `MCBufferMgr::CloseDBFiles()`, `MCDBMgr::RemoveInstance(MIDB*)` | `MCDatabase::Open(char const*, char cons…` |
| `805ca33c` | `CloseDB(MIDB**, bool)` | 148 |  | `MCDBMgr::CloseDB(bool)`, `MCDBMgr::RemoveInstance(MIDB*)` | `MCDatabase::Close(bool)` |
| `805ca3d0` | `CheckLibrary(char*)` | 392 | Testi: `AceDB Library Ver. [%s]`, `Version 2.0`, `Max Table Name Length : %dbytes` +10 | `M_SPrint(char*, char const*, ...)`, `M_Strcat(char*, char const*)` | — |
| `805ca558` | `GetLogHead(char const*, char const*)` | 224 |  | `MCDBMgr::GetInstance(char const*, char …`, `MCDBMgr::OpenDB(char const*, char const…`, `MCBufferMgr::GetLogHead(MSTLSN*)`, `MCDBMgr::CloseDB(bool)`, `MCBufferMgr::CloseDBFiles()` +1 | — |
| `805ca638` | `CheckDBCorruption(char const*, char const*)` | 504 |  | `memset`, `M_Strncpy(char*, char const*, unsigned …`, `M_Strncat(char*, char const*, unsigned …`, `M_Open`, `M_Tell` +5 | — |
| `805ca830` | `MIIterator::MIIterator(MCDBMgr*)` | 24 | Dati: `_ZTV10MIIterator` | — | `MCDistinctIter::MCDistinctIter(MCDBMgr*…`, `MCDistinctIter::MCDistinctIter(MCDBMgr*…`, `MCGroupByIter::MCGroupByIter(MCDBMgr*, …`, `MCGroupByIter::MCGroupByIter(MCDBMgr*, …`, `MCJoinIter::MCJoinIter(MCDBMgr*, MIIter…` +5 |
| `805ca848` | `MIIterator::MIIterator(MCDBMgr*)` | 24 | Dati: `_ZTV10MIIterator` | — | — |
| `805ca860` | `MIIterator::evalCond(long, MCCond**, MSTValue*)` | 144 | Chiama tramite puntatore | — | `MCAliasIter::getMatchedRec(MSTFOffset*)`, `MCBTreeIter::getMatchedRec(long, MSTBTr…`, `MCGroupByIter::GetData(long, MSTFOffset…`, `MCHeapFileIter::getMatchedRec(MSTFOffse…`, `MCIdxJoinIter::findExactRec(long, bool,…` +1 |
| `805ca8f0` | `MIIterator::evalCond(long, MCCond**, MSTValue**, MSTValue**)` | 160 | Chiama tramite puntatore | — | `MCIdxJoinIter::findExactRec(long, bool,…`, `MCIdxJoinIter::GetData(long, MSTFOffset…`, `MCNLJoinIter::GetData(long, MSTFOffset*…`, `MCNLJoinIter::findExactRec(long, bool, …` |
| `805ca990` | `MIIterator::SetDistinctMode(bool)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca998` | `MIIterator::GetDistinctMode(bool*)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9a0` | `MIIterator::FindKey(MSTValue**, short*, long*, signed char*, long*)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9a8` | `MIIterator::GetEntCnt(short*)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9b0` | `MIIterator::GetCurrentKey(MSTValue**, MSTFOffset**, long*, long*, signed char*, long*)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9b8` | `MIIterator::FindExactEnt(MSTValue**, MSTFOffset**, short*, long*, long*, signed char*, long*)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9c0` | `MIIterator::GetIndexInfoInUse(MSTIndexInfo**, long*)` | 8 | Restituisce sempre -13021 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9c8` | `MIIterator::GetJoinTableCnt(short*)` | 12 |  | — | in tabella: `_ZTV10MCSortIter`, `_ZTV10MIIterator` |
| `805ca9d4` | `MIIterator::SetPrevDirection(long)` | 8 | Vuota: non fa nulla | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9dc` | `MIIterator::GetTableInfo(void**)` | 12 |  | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `805ca9e8` | `MSTFPMCell::isFreeBit(long)` | 24 |  | — | `MCBufferMgr::isFreePhysicalPage(long)` |
| `805caa00` | `MSTFPMCell::FindFreeBit(long)` | 68 |  | — | `MCBufferMgr::findFPFromMap(long*, int, …` |
| `805caa44` | `MSTFPMCell::SetBitOccupied(long)` | 48 |  | — | `MCBufferMgr::initializeFPMapPages()`, `MCBufferMgr::allocFPFromMap(long, long*…` |
| `805caa74` | `MSTFPMCell::SetBitFree(long)` | 44 |  | — | `MCBufferMgr::deallocOPFromMap(long, lon…` |
| `805caaa0` | `MSTFPMCell::IsAllOccupied()` | 12 |  | — | `MCBufferMgr::allocFPFromMap(long, long*…` |
| `805caaac` | `MSTFPMCell::IsAnyFree()` | 12 |  | — | — |
| `805caab8` | `MSTFPMCell::IsAllFree()` | 16 |  | — | — |
| `805caac8` | `_PRINT(char const*, ...)` | 164 |  | `memset`, `vsnprintf`, `snprintf`, `Printf_B` | — |
| `805cab6c` | `__static_initialization_and_destruction_0(int, int)` | 312 | Dati: `g_errorManager`, `_ZTV11PCSemaphore`, `_ZTV14CCErrorManager` +5 | — | `_GLOBAL__I_g_errorManager`, `_GLOBAL__D_g_errorManager` |
| `805caca4` | `_GLOBAL__I_g_errorManager` | 12 | Breve; unica chiamata a `__static_initialization_and_destruction_0(int, int)` | `__static_initialization_and_destruction…` | in tabella: `__CTOR_LIST__` |
| `805cacb0` | `_GLOBAL__D_g_errorManager` | 12 | Breve; unica chiamata a `__static_initialization_and_destruction_0(int, int)` | `__static_initialization_and_destruction…` | in tabella: `__CTOR_END__` |
| `805cacbc` | `CMintTransSpr::GetMintTransSpr()` | 12 | Restituisce `m_oGlobalTransSpr` | — | `DCMSync::SyncFolder()` |
| `805cacc8` | `CMintTransSpr::LockMintTransSpr()` | 132 | Dati: `_ZN13CMintTransSpr14m_oCommitMutexE` | `_tx_thread_identify`, `PCSemaphore::Take()` | — |
| `805cad4c` | `CMintTransSpr::UnlockMintTransSpr()` | 120 | Dati: `_ZN13CMintTransSpr14m_oCommitMutexE` | `_tx_thread_identify`, `PCSemaphore::Give()` | — |
| `805cadc4` | `CMintTransSpr::CMintTransSpr()` | 92 | Dati: `_ZTV13CMintTransSpr`, `_ZTV11PCSemaphore`, `_ZTV7CCMutex` | `MCTransSpr::MCTransSpr()` | `CMintTransSpr::Initialize(MCDatabase*, …` |
| `805cae20` | `CMintTransSpr::CMintTransSpr()` | 92 | Dati: `_ZTV13CMintTransSpr`, `_ZTV11PCSemaphore`, `_ZTV7CCMutex` | `MCTransSpr::MCTransSpr()` | — |
| `805cae7c` | `CMintTransSpr::~CMintTransSpr()` | 64 | Dati: `_ZTV11PCSemaphore`, `_ZTV13CMintTransSpr`, `_ZTV7PCMutex` | `MCTransSpr::~MCTransSpr()` | — |
| `805caebc` | `CMintTransSpr::~CMintTransSpr()` | 64 | Dati: `_ZTV11PCSemaphore`, `_ZTV13CMintTransSpr`, `_ZTV7PCMutex` | `MCTransSpr::~MCTransSpr()` | in tabella: `_ZTV13CMintTransSpr` |
| `805caefc` | `CMintTransSpr::~CMintTransSpr()` | 76 | Dati: `_ZTV13CMintTransSpr`, `_ZTV7PCMutex`, `_ZTV11PCSemaphore` | `MCTransSpr::~MCTransSpr()`, `operator delete(void*)` | in tabella: `_ZTV13CMintTransSpr` |
| `805caf48` | `CMintTransSpr::Open(MCDatabase*, CCHandler*, int, long, long)` | 132 |  | `PCSemaphore::Create(int)`, `MCTransSpr::Open(MCDatabase*, long, lon…` | `CMintTransSpr::Initialize(MCDatabase*, …` |
| `805cafcc` | `CMintTransSpr::Initialize(MCDatabase*, CCHandler*, int, long, long)` | 180 | Dati: `_ZN13CMintTransSpr14m_oCommitMutexE`, `m_oGlobalTransSpr` | `operator new(unsigned long)`, `CMintTransSpr::CMintTransSpr()`, `PCSemaphore::Create(int)`, `CMintTransSpr::Open(MCDatabase*, CCHand…` | `DCMSync::SyncFolder()` |
| `805cb080` | `CMintTransSpr::Close()` | 104 |  | `MCTransSpr::Close()`, `PCSemaphore::Destroy()` | `CMintTransSpr::Finalize()` |
| `805cb0e8` | `CMintTransSpr::Finalize()` | 148 | Dati: `_ZN13CMintTransSpr14m_oCommitMutexE`, `m_oGlobalTransSpr` | `CMintTransSpr::Close()`, `PCSemaphore::Destroy()` | `DCMSync::SyncFolder()` |
| `805cb17c` | `CMintTransSpr::NotifyChange(long, long, MCFile*, char const*, long, long, char const*)` | 320 |  | `_tx_thread_identify`, `PCSemaphore::Take()`, `MCTransSpr::NotifyChange(long, long, MC…`, `PCSemaphore::Give()` | — |
| `805cb2bc` | `CMintTransSpr::ConfirmChange(long, long, MCFile*, char const*, long, long, char const*)` | 320 |  | `_tx_thread_identify`, `PCSemaphore::Take()`, `MCTransSpr::ConfirmChange(long, long, M…`, `PCSemaphore::Give()` | `DCMSync::SyncFolder()` |
| `805cb3fc` | `CMintTransSpr::ProcSendEvent(long)` | 84 |  | `CCTask::SendEvent(CTEvent*, bool, bool)` | in tabella: `_ZTV13CMintTransSpr` |
| `805cb450` | `CMintTransSpr::ProgressExtraction(long, long, long)` | 256 |  | `_tx_thread_identify`, `PCSemaphore::Take()`, `MCTransSpr::ProgressExtraction(long, lo…`, `PCSemaphore::Give()` | `DCMSync::SyncFolder()` |
| `805cb550` | `CMintTransSpr::ProcExtraction(long, long, MCFile*, char const*, long, long, char const*)` | 436 | Testi: `MRID`. Dati: `image_index` | `MCTransSpr::SubmitMetadata(long, long, …`, `operator new(unsigned long)`, `MCPhoto::MCPhoto()`, `PCString::Integer(char const*)`, `DCMSync::getPhotoMetadata(MCPhoto*, uns…` | in tabella: `_ZTV13CMintTransSpr` |
| `805cb704` | `CMintTransSpr::Commit(long, long, MCMetadata*)` | 264 |  | `_tx_thread_identify`, `PCSemaphore::Take()`, `MCTransSpr::Commit(long, long, MCMetada…`, `PCSemaphore::Give()` | `DCMSync::SyncFolder()` |
| `805cb80c` | `CMintTransSpr::procCommitBeforePhotoMetadata(long, long, MCFile*, char const*, MCMetadata*, long, long, char c` | 316 | Testi: `uPathNum`, `uFileNum` | `strcpy` | `CMintTransSpr::ProcCommitBefore(long, l…` |
| `805cb948` | `CMintTransSpr::ProcCommitBefore(long, long, MCFile*, char const*, MCMetadata*, long, long, char const*)` | 100 |  | `CMintTransSpr::procCommitBeforePhotoMet…` | in tabella: `_ZTV13CMintTransSpr` |
| `805cb9ac` | `CMintTransSpr::procCommitAfterPhotoMetadata(long, long, MCFile*, char const*, MCMetadata*, long, long, char co` | 8 | Restituisce sempre 0 | — | `CMintTransSpr::ProcCommitAfter(long, lo…` |
| `805cb9b4` | `CMintTransSpr::ProcCommitAfter(long, long, MCFile*, char const*, MCMetadata*, long, long, char const*)` | 168 | Chiama tramite puntatore | `CMintTransSpr::procCommitAfterPhotoMeta…` | in tabella: `_ZTV13CMintTransSpr` |
| `805cba5c` | `__static_initialization_and_destruction_0(int, int)` | 104 | Dati: `_ZN13CMintTransSpr14m_oCommitMutexE`, `_ZTV7CCMutex`, `_ZTV11PCSemaphore` +1 | — | `_GLOBAL__I__ZN13CMintTransSpr14m_oCommi…`, `_GLOBAL__D__ZN13CMintTransSpr14m_oCommi…` |
| `805cbac4` | `_GLOBAL__I__ZN13CMintTransSpr14m_oCommitMutexE` | 12 | Breve; unica chiamata a `__static_initialization_and_destruction_0(int, int)` | `__static_initialization_and_destruction…` | in tabella: `__CTOR_LIST__` |
| `805cbad0` | `_GLOBAL__D__ZN13CMintTransSpr14m_oCommitMutexE` | 12 | Breve; unica chiamata a `__static_initialization_and_destruction_0(int, int)` | `__static_initialization_and_destruction…` | in tabella: `__CTOR_END__` |
| `805cbadc` | `MintUmsDBSubset::MintUmsDBSubset()` | 36 | Dati: `_ZTV15MintUmsDBSubset` | — | — |
| `805cbb00` | `MintUmsDBSubset::MintUmsDBSubset()` | 36 | Dati: `_ZTV15MintUmsDBSubset` | — | `DCMSync::DCMSync()`, `DCMSync::DCMSync()` |
| `805cbb24` | `MintUmsDBSubset::~MintUmsDBSubset()` | 16 | Dati: `_ZTV15MintUmsDBSubset` | — | — |
| `805cbb34` | `MintUmsDBSubset::~MintUmsDBSubset()` | 16 | Dati: `_ZTV15MintUmsDBSubset` | — | `DCMSync::~DCMSync()`, `DCMSync::~DCMSync()` |
| `805cbb44` | `MintUmsDBSubset::Create(MCDatabase*, char const*, char const*, char*, char*, char*)` | 372 | Testi: `select %s from %s hint index %s` | `PCString::Print(char*, char const*, ...)`, `operator new[](unsigned long)`, `operator new(unsigned long)` | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbcb8` | `MintUmsDBSubset::Destroy()` | 244 | Chiama tramite puntatore | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbdac` | `MintUmsDBSubset::SaveState()` | 76 | Chiama tramite puntatore | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbdf8` | `MintUmsDBSubset::LoadState(long, char*, char*, char*)` | 196 | Chiama tramite puntatore | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbebc` | `MintUmsDBSubset::IsEOF()` | 68 | Chiama tramite puntatore | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbf00` | `MintUmsDBSubset::MoveNext()` | 236 | Chiama tramite puntatore | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbfec` | `MintUmsDBSubset::GetUsrConst(unsigned long*)` | 12 |  | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cbff8` | `MintUmsDBSubset::GetPath(long, char*)` | 56 |  | `PCString::Print(char*, char const*, ...)` | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cc030` | `MintUmsDBSubset::GetName(char*)` | 56 |  | `PCString::Print(char*, char const*, ...)` | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cc068` | `MintUmsDBSubset::GetDate(unsigned long*)` | 24 | Chiama tramite puntatore | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cc080` | `MintUmsDBSubset::GetSize(unsigned long*)` | 64 | Chiama tramite puntatore | — | in tabella: `_ZTV15MintUmsDBSubset` |
| `805cc0c0` | `MintUmsScanner::MintUmsScanner()` | 24 | Dati: `_ZTV14MintUmsScanner` | — | — |
| `805cc0d8` | `MintUmsScanner::MintUmsScanner()` | 24 | Dati: `_ZTV14MintUmsScanner` | — | `MintUmsSyncTrace::t_CreateDir(char cons…` |
| `805cc0f0` | `MintUmsScanner::~MintUmsScanner()` | 16 | Dati: `_ZTV14MintUmsScanner` | — | — |
| `805cc100` | `MintUmsScanner::~MintUmsScanner()` | 16 | Dati: `_ZTV14MintUmsScanner` | — | in tabella: `_ZTV14MintUmsScanner` |
| `805cc110` | `MintUmsScanner::~MintUmsScanner()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV14MintUmsScanner` | `operator delete(void*)` | in tabella: `_ZTV14MintUmsScanner` |
| `805cc120` | `MintUmsScanner::setData()` | 180 |  | `get_dcf_info(int, unsigned short*, unsi…`, `PCString::Print(char*, char const*, ...)` | `MintUmsScanner::Create(char const*, cha…`, `MintUmsScanner::MoveNext()` |
| `805cc1d4` | `MintUmsScanner::Create(char const*, char const*)` | 92 |  | `AppMediaGetStatus`, `MintUmsScanner::setData()` | `MintUmsSyncTrace::t_CreateDir(char cons…` |
| `805cc230` | `MintUmsScanner::IsEOF()` | 8 |  | — | `MintUmsSyncTrace::t_IsEOF(void*)` |
| `805cc238` | `MintUmsScanner::MoveNext()` | 88 |  | `MintUmsScanner::setData()` | `MintUmsSyncTrace::t_MoveNextItem(void*)` |
| `805cc290` | `MintUmsScanner::Destroy()` | 12 |  | — | `MintUmsSyncTrace::t_DestroyDir(void**)` |
| `805cc29c` | `MintUmsScanner::GetSize()` | 8 | Restituisce sempre 0 | — | — |
| `805cc2a4` | `MintUmsScanner::IsCreated()` | 8 |  | — | — |
| `805cc2ac` | `MintUmsScanner::GetFileName()` | 32 |  | — | `MintUmsScanner::ReadCurrentFile(MCFile*)`, `MintUmsSyncTrace::t_GetItemName(void*)` |
| `805cc2cc` | `MintUmsScanner::GetFileSize()` | 32 |  | — | `MintUmsScanner::ReadCurrentFile(MCFile*)`, `MintUmsSyncTrace::t_GetItemSize(void*)` |
| `805cc2ec` | `MintUmsScanner::GetFileModifiedTime()` | 32 |  | — | `MintUmsScanner::ReadCurrentFile(MCFile*)` |
| `805cc30c` | `MintUmsScanner::GetFileType()` | 32 |  | — | `MintUmsScanner::ReadCurrentFile(MCFile*)` |
| `805cc32c` | `MintUmsScanner::ReadCurrentFile(MCFile*)` | 224 | Dati: `image_index` | `PCString::Copy(char*, char const*)`, `MintUmsScanner::GetFileName()`, `MintUmsScanner::GetFileSize()`, `MintUmsScanner::GetFileType()`, `MintUmsScanner::GetFileModifiedTime()` | `MintUmsSyncTrace::t_ReadCurrentItem(voi…` |
| `805cc40c` | `MintUmsSyncTrace::Create(MCDatabase*, MCMetadata*, char const*, char const*, unsigned short, MIDBDrv*, char co` | 80 |  | `MCSyncTrace::Create(char const*, char c…` | `DCMSync::SyncFolder()` |
| `805cc45c` | `MintUmsSyncTrace::t_CreateDir(char const*, char const*, void**)` | 100 |  | `operator new(unsigned long)`, `MintUmsScanner::MintUmsScanner()`, `MintUmsScanner::Create(char const*, cha…` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc4c0` | `MintUmsSyncTrace::t_DestroyDir(void**)` | 88 | Chiama tramite puntatore | `MintUmsScanner::Destroy()` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc518` | `MintUmsSyncTrace::t_Compare(MCFile*, MCFile*)` | 356 | Chiama tramite puntatore | `PCString::Integer(char const*)` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc67c` | `MintUmsSyncTrace::t_PostProcess(void*)` | 8 | Breve; unica chiamata a `MCSyncTrace::t_PostProcess(void*)` | `MCSyncTrace::t_PostProcess(void*)` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc684` | `MintUmsSyncTrace::t_ReadCurrentItem(void*, MCFile*)` | 12 | Breve; unica chiamata a `MintUmsScanner::ReadCurrentFile(MCFile*)` | `MintUmsScanner::ReadCurrentFile(MCFile*)` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc690` | `MintUmsSyncTrace::t_MoveNextItem(void*)` | 8 | Breve; unica chiamata a `MintUmsScanner::MoveNext()` | `MintUmsScanner::MoveNext()` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc698` | `MintUmsSyncTrace::t_GetItemName(void*)` | 8 | Breve; unica chiamata a `MintUmsScanner::GetFileName()` | `MintUmsScanner::GetFileName()` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc6a0` | `MintUmsSyncTrace::t_GetItemSize(void*)` | 8 | Breve; unica chiamata a `MintUmsScanner::GetFileSize()` | `MintUmsScanner::GetFileSize()` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc6a8` | `MintUmsSyncTrace::t_IsEOF(void*)` | 28 | Breve; unica chiamata a `MintUmsScanner::IsEOF()` | `MintUmsScanner::IsEOF()` | in tabella: `_ZTV16MintUmsSyncTrace` |
| `805cc6c4` | `PCError::Set(int)` | 12 | Imposta `errno` | — | `CCError::Set(int)`, `PCFile::Make(char const*)`, `PCFile::Remove(char const*)`, `PCFile::Rename(char const*, char const*)`, `PCFile::Create(char const*, int)` +12 |
| `805cc6d0` | `PCError::Num()` | 12 | Restituisce `errno` | — | `CCError::Num()` |
| `805cc6dc` | `PCFile::Make(char const*)` | 328 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError14ERROR_NO_SPACEE` +3 | `AppMediaGetCurrentHandle`, `_fx_file_create`, `PCError::Set(int)`, `_fx_media_flush` | `CCDirectory::MakeContent(char const*)` |
| `805cc824` | `PCFile::Remove(char const*)` | 296 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError12ERROR_ACCESSE` +2 | `AppMediaGetCurrentHandle`, `_fx_file_delete`, `PCError::Set(int)`, `_fx_media_flush` | `CCDirectory::RemoveContent(char const*)` |
| `805cc94c` | `PCFile::Rename(char const*, char const*)` | 312 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError14ERROR_NO_ENTRYE` +2 | `AppMediaGetCurrentHandle`, `_fx_file_rename`, `PCError::Set(int)` | `CCDirectory::RenameContent(char const*,…` |
| `805cca84` | `PCFile::Create(char const*, int)` | 660 | Dati: `_ZN7PCError12ERROR_ACCESSE`, `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError14ERROR_NO_ENTRYE` +2 | `PCSemaphore::Create(int)`, `PCError::Set(int)`, `PCString::Length(char const*)`, `PCString::Copy(char*, char const*, unsi…`, `operator delete(void*)` +4 | `smPCFile::Create(char const*, int)` |
| `805ccd18` | `PCFile::Destroy()` | 268 |  | `AppMediaGetCurrentHandle`, `_fx_media_flush`, `operator delete(void*)`, `PCSemaphore::Destroy()`, `_fx_file_close` | `smPCFile::Destroy()` |
| `805cce24` | `PCFile::Seek(long*, int)` | 472 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError19ERROR_UNINITIALIZEDE`, `_ZN7PCError13ERROR_INVALIDE` | `_fx_file_relative_seek`, `PCError::Set(int)`, `operator new[](unsigned long)`, `_fx_file_write`, `_fx_file_close` +4 | `CCFile::Seek(int, long*, long*)` |
| `805ccffc` | `PCFile::Read(void*, unsigned long*)` | 448 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError19ERROR_UNINITIALIZEDE` | `_fx_file_read`, `PCError::Set(int)`, `_fx_file_close`, `AppMediaGetCurrentHandle`, `_fx_media_flush` +2 | `CCFile::Read(void*, unsigned long*)` |
| `805cd1bc` | `PCFile::Write(void const*, unsigned long*)` | 420 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError14ERROR_NO_SPACEE` +2 | `_fx_file_write`, `PCError::Set(int)`, `_fx_file_relative_seek` | `CCFile::Write(void const*, unsigned lon…` |
| `805cd360` | `PCFile::Flush()` | 184 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError12ERROR_ACCESSE` | `AppMediaGetCurrentHandle`, `_fx_media_flush`, `PCError::Set(int)` | `CCFile::Flush()` |
| `805cd418` | `PCFile::Truncate(unsigned long)` | 240 | Dati: `_ZN7PCError12ERROR_ACCESSE`, `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE` | `_fx_file_truncate_release`, `PCError::Set(int)` | `CCFile::Resize(unsigned long, unsigned …` |
| `805cd508` | `PCDir::Make(char const*)` | 316 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError11ERROR_EXISTE` +3 | `AppMediaGetCurrentHandle`, `_fx_directory_create`, `PCError::Set(int)`, `_fx_media_flush` | `CCDirectory::MakeContent(char const*)` |
| `805cd644` | `PCDir::Remove(char const*)` | 312 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError17ERROR_UNSUPPORTEDE` +3 | `AppMediaGetCurrentHandle`, `_fx_directory_delete`, `PCError::Set(int)`, `_fx_media_flush` | `CCDirectory::RemoveContent(char const*)` |
| `805cd77c` | `PCDir::Rename(char const*, char const*)` | 312 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError17ERROR_INVALID_ARGE` +2 | `AppMediaGetCurrentHandle`, `_fx_directory_rename`, `PCError::Set(int)`, `_fx_media_flush` | `CCDirectory::RenameContent(char const*,…` |
| `805cd8b4` | `PCDir::Create(char const*)` | 204 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError14ERROR_NO_ENTRYE`, `_ZN7PCError13ERROR_INVALIDE` | `AppMediaGetCurrentHandle`, `_fx_directory_default_get`, `_fx_directory_default_set`, `PCError::Set(int)`, `PCString::Copy(char*, char const*, unsi…` | `smPCDir::Create(char const*)`, `smPCDir::Count()`, `smPCDir::SetFirstContent()` |
| `805cd980` | `PCDir::Destroy()` | 60 |  | `AppMediaGetCurrentHandle`, `_fx_directory_default_set` | `smPCDir::Destroy()`, `smPCDir::Count()`, `smPCDir::SetFirstContent()` |
| `805cd9bc` | `PCDir::Read(PCDir::PTFile*)` | 456 | Dati: `_ZN7PCError13ERROR_UNKNOWNE`, `_ZN7PCError13ERROR_INVALIDE`, `_ZN7PCError14ERROR_NO_ENTRYE` | `AppMediaGetCurrentHandle`, `_fx_directory_first_full_entry_find`, `_fx_directory_next_full_entry_find`, `PCError::Set(int)`, `PCString::Copy(char*, char const*, unsi…` | `smPCDir::Count()`, `smPCDir::SetFirstContent()`, `smPCDir::SetNextContent()` |
| `805cdb84` | `PCList::Delete()` | 184 |  | `operator delete(void*)` | `CCErrorManager::DeleteItem()`, `CCTask::Destroy()`, `MCMetadata::BulkInsert()`, `MCMetadata::insert(char*)`, `MCSyncTrace::Destroy()` +4 |
| `805cdc3c` | `PCList::Data()` | 24 |  | — | `CCErrorManager::DeleteItem()`, `CCErrorManager::AddItem()`, `CCErrorManager::Set(int)`, `CCErrorManager::Num()`, `MCMetadata::BulkInsert()` +6 |
| `805cdc54` | `PCList::Find(void const*)` | 44 |  | — | `CCTask::Destroy()` |
| `805cdc80` | `PCList::Seek(int, int)` | 328 |  | — | `CCErrorManager::DeleteItem()`, `CCErrorManager::AddItem()`, `CCErrorManager::Set(int)`, `CCErrorManager::Num()`, `CCTask::Create(char const*, unsigned lo…` +11 |
| `805cddc8` | `PCList::Create()` | 96 |  | `PCSemaphore::Create(int)` | `CCErrorManager::Create()`, `MCMetadata::BulkInsert()`, `MCMetadata::insert(char*)`, `MCSyncTrace::Create(char const*, char c…`, `MCTransSpr::Open(MCDatabase*, long, lon…` |
| `805cde28` | `PCList::Destroy()` | 152 |  | `_tx_thread_identify`, `PCSemaphore::Take()`, `operator delete(void*)`, `PCSemaphore::Destroy()` | `CCErrorManager::Destroy()`, `CCErrorManager::Create()`, `MCMetadata::BulkInsert()`, `MCMetadata::insert(char*)`, `MCSyncTrace::Destroy()` |
| `805cdec0` | `PCList::Add(void const*, int)` | 332 |  | `operator new(unsigned long)` | `CCErrorManager::AddItem()`, `CCTask::Create(char const*, unsigned lo…`, `MCMetadata::BulkInsert()`, `MCMetadata::insert(char*)`, `MCSyncTrace::Create(char const*, char c…` +4 |
| `805ce00c` | `PCMath::Random(unsigned long)` | 44 |  | `rand`, `srand` | `CCTask::Create(char const*, unsigned lo…` |
| `805ce038` | `PCMath::Sin(double)` | 8 | Breve; unica chiamata a `sin` | `sin` | — |
| `805ce040` | `PCMath::Cos(double)` | 8 | Breve; unica chiamata a `cos` | `cos` | — |
| `805ce048` | `PCMath::Tan(double)` | 8 | Breve; unica chiamata a `tan` | `tan` | — |
| `805ce050` | `PCMath::Asin(double)` | 8 | Breve; unica chiamata a `asin` | `asin` | — |
| `805ce058` | `PCMath::Acos(double)` | 8 | Breve; unica chiamata a `acos` | `acos` | — |
| `805ce060` | `PCMath::Atan(double)` | 8 | Breve; unica chiamata a `atan` | `atan` | — |
| `805ce068` | `PCMath::Atan2(double, double)` | 8 | Breve; unica chiamata a `atan2` | `atan2` | — |
| `805ce070` | `PCMath::Fmod(double, double)` | 8 | Breve; unica chiamata a `fmod` | `fmod` | — |
| `805ce078` | `PCMath::Log(double)` | 8 | Breve; unica chiamata a `log` | `log` | — |
| `805ce080` | `PCMath::Log10(double)` | 8 | Breve; unica chiamata a `log10` | `log10` | — |
| `805ce088` | `PCMath::Pow(double, double)` | 8 | Breve; unica chiamata a `pow` | `pow` | — |
| `805ce090` | `PCMath::Exp(double)` | 8 | Breve; unica chiamata a `exp` | `exp` | — |
| `805ce098` | `PCMath::Sqrt(double)` | 8 | Breve; unica chiamata a `sqrt` | `sqrt` | — |
| `805ce0a0` | `PCMem::Set(void*, int, unsigned long)` | 8 | Breve; unica chiamata a `memset` | `memset` | `MCAceDBHandler::Create()`, `MCAceDBHandler::diffResultForString(lon…`, `MCAceDBHandler::diffResultForString16(l…`, `MCAceDBHandler::diffResultForUint(long,…`, `MCAceDBHandler::diffResultForInt(long, …` +52 |
| `805ce0a8` | `PCMem::Diff(void const*, void const*, unsigned long)` | 8 | Breve; unica chiamata a `memcmp` | `memcmp` | `M_Memcmp(void const*, void const*, unsi…` |
| `805ce0b0` | `PCMem::Copy(void*, void const*, unsigned long)` | 8 | Breve; unica chiamata a `memcpy` | `memcpy` | `CCThread::SubscribeEvent(int, CTEvent c…`, `MCAceDBHandler::diffResultForString(lon…`, `MCAceDBHandler::diffResultForString16(l…`, `MCAceDBHandler::diffResultForUint(long,…`, `MCAceDBHandler::diffResultForInt(long, …` +20 |
| `805ce0b8` | `PCMem::Move(void*, void const*, unsigned long)` | 8 | Breve; unica chiamata a `memmove` | `memmove` | — |
| `805ce0c0` | `PCString::Concate(char*, char const*)` | 8 | Breve; unica chiamata a `strcat` | `strcat` | `MCCursorNavigator::RebuildRID(void*)`, `M_Strcat(char*, char const*)` |
| `805ce0c8` | `PCString::Concate(char*, char const*, unsigned long)` | 8 | Breve; unica chiamata a `strncat` | `strncat` | `M_Strncat(char*, char const*, unsigned …` |
| `805ce0d0` | `PCString::Diff(char const*, char const*)` | 8 | Breve; unica chiamata a `strcmp` | `strcmp` | `_CCLocalDeviceMonitor::GetDeviceConfig(…`, `_CCLocalDeviceMonitor::URI2PathLength(c…`, `_CCLocalDeviceMonitor::URI2Path(char co…`, `CCDirectory::MakeContent(char const*)`, `CCDirectory::RemoveContent(char const*)` +24 |
| `805ce0d8` | `PCString::Diff(char const*, char const*, unsigned long)` | 8 | Breve; unica chiamata a `strncmp` | `strncmp` | `M_Strncmp(char const*, char const*, uns…`, `M_RemoveDir` |
| `805ce0e0` | `PCString::Copy(char*, char const*)` | 8 | Breve; unica chiamata a `strcpy` | `strcpy` | `smPCDir::Create(char const*)`, `smPCDir::GetContentURI(char*, long*)`, `smPCFile::Create(char const*, int)`, `MCAceDBHandler::LoadLastRID(int, char*,…`, `MCAceDBQueryManager::MakeCondPhase(char…` +51 |
| `805ce0e8` | `PCString::Copy(char*, char const*, unsigned long)` | 8 | Breve; unica chiamata a `strncpy` | `strncpy` | `_CCLocalDeviceMonitor::GetDeviceURI(cha…`, `_CCLocalDeviceMonitor::URI2Path(char co…`, `smPCDir::GetContentURI(char*, long*)`, `CCTask::Create(char const*, unsigned lo…`, `CCURIString::GetScheme(char*, long*)` +11 |
| `805ce0f0` | `PCString::Length(char const*)` | 8 | Breve; unica chiamata a `strlen` | `strlen` | `_CCLocalDeviceMonitor::GetDeviceURILeng…`, `_CCLocalDeviceMonitor::URI2PathLength(c…`, `_CCLocalDeviceMonitor::URI2Path(char co…`, `smPCDir::ContentURILength()`, `smPCDir::GetContentURI(char*, long*)` +74 |
| `805ce0f8` | `PCString::Char(char const*, char)` | 8 | Breve; unica chiamata a `strchr` | `strchr` | — |
| `805ce100` | `PCString::Print(char*, char const*, ...)` | 36 | Breve; unica chiamata a `vsprintf` | `vsprintf` | `_CCLocalDeviceMonitor::GetDeviceURILeng…`, `_CCLocalDeviceMonitor::GetDeviceURI(cha…`, `_CCLocalDeviceMonitor::URI2Path(char co…`, `smPCDir::GetContentURI(char*, long*)`, `MCAceDBHandler::SetCollateFunc(int, MST…` +46 |
| `805ce124` | `PCString::Integer(char const*)` | 12 | Breve; unica chiamata a `strtol` | `strtol` | `ParseURI(char const*, CTURIString*)`, `PrivateInteger(unsigned short*)`, `CMintTransSpr::ProcExtraction(long, lon…`, `MintUmsSyncTrace::t_Compare(MCFile*, MC…` |
| `805ce130` | `PCWString::Concate(unsigned short*, unsigned short const*)` | 44 |  | — | — |
| `805ce15c` | `PCWString::Concate(unsigned short*, unsigned short const*, unsigned int)` | 72 |  | — | — |
| `805ce1a4` | `PCWString::Diff(unsigned short const*, unsigned short const*)` | 60 |  | — | `MCAceDBHandler::diffResultForString16(l…`, `MCAceDBHandler::diffResultForString16By…`, `MCAceDBHandler::GetCursorNavIdForString…`, `MCClusterManager::setClusterUniqueDataF…` |
| `805ce1e0` | `PCWString::Diff(unsigned short const*, unsigned short const*, unsigned int)` | 84 |  | — | — |
| `805ce234` | `PCWString::Copy(unsigned short*, unsigned short const*)` | 28 |  | — | `MCClusterManager::setClusterUniqueDataF…`, `MCClusterManager::GetCluster(int, unsig…`, `MCMetadata::setUpdateInfo(char*, void*)` |
| `805ce250` | `PCWString::Copy(unsigned short*, unsigned short const*, unsigned int)` | 88 |  | — | `MCClusterManager::getStringField16(MIDB…`, `MCCursorNavigator::SetData(MCFieldIO*, …` |
| `805ce2a8` | `PCWString::Length(unsigned short const*)` | 32 |  | — | `PrivateInteger(unsigned short*)`, `MCClusterManager::setClusterUniqueDataF…`, `MCCursorNavigator::GetDataFromDB(int, u…`, `MCCursorNavigator::bindText(unsigned sh…`, `app_DbgWPrint_MD(unsigned short const*)` +3 |
| `805ce2c8` | `PCWString::Char(unsigned short const*, unsigned short)` | 56 |  | — | — |
| `805ce300` | `PCWString::Convert(char*, unsigned short const*, int, int, int*)` | 528 | Testi: `zoom`, `f_zoom`. Dati: `_ZN7PCError17ERROR_INVALID_ARGE`, `KSC5601_TABLE`, `KSC5601MAX` | `PCError::Set(int)` | — |
| `805ce510` | `PCWString::Convert(unsigned short*, char const*, int, int, int*)` | 904 | Testi: `oom`. Dati: `_ZN7PCError17ERROR_INVALID_ARGE`, `KSC5601MAX`, `KSC5601_TABLE` | `PCError::Set(int)` | — |
| `805ce898` | `PCSemaphore::Create(int)` | 96 | Testi: `No Name` | `operator new(unsigned long)`, `_tx_semaphore_create` | `CCErrorManager::Create()`, `CCQueue::Create()`, `CCQueue::Put(CTEvent*, bool, bool)`, `CCTask::Create(char const*, unsigned lo…`, `MCTransSpr::Open(MCDatabase*, long, lon…` +5 |
| `805ce8f8` | `PCSemaphore::Destroy()` | 52 |  | `_tx_semaphore_delete`, `operator delete(void*)` | `CCErrorManager::Destroy()`, `CCErrorManager::Create()`, `CCQueue::Create()`, `CCQueue::Destroy()`, `CCQueue::Put(CTEvent*, bool, bool)` +8 |
| `805ce92c` | `PCSemaphore::Take()` | 12 | Breve; unica chiamata a `_tx_semaphore_get` | `_tx_semaphore_get` | `CCErrorManager::DeleteItem()`, `CCErrorManager::AddItem()`, `CCErrorManager::Set(int)`, `CCErrorManager::Num()`, `CCQueue::Destroy()` +31 |
| `805ce938` | `PCSemaphore::Try(unsigned long)` | 64 |  | `_tx_semaphore_get`, `PCSemaphore::Take()` | `CCQueue::Get(CTEvent*, unsigned long)`, `CCQueue::Peek(CTEvent*, unsigned long)`, `CCQueue::Delete(CCHandler const*, unsig…`, `CCQueue::Delete(CCHandler const*, unsig…` |
| `805ce978` | `PCSemaphore::Give()` | 8 | Breve; unica chiamata a `_tx_semaphore_put` | `_tx_semaphore_put` | `CCErrorManager::DeleteItem()`, `CCErrorManager::AddItem()`, `CCErrorManager::Set(int)`, `CCErrorManager::Num()`, `CCQueue::Put(CTEvent*, bool, bool)` +28 |
| `805ce980` | `PCThreadSelf::SetPriority(int)` | 116 |  | `_tx_thread_identify`, `_tx_thread_priority_change` | `CCThread::SetSelfPriority(int)` |
| `805ce9f4` | `_Process(unsigned long)` | 60 | Chiama tramite puntatore | `PCSemaphore::Take()`, `PCSemaphore::Give()` | via puntatore: `PCThread::Create(unsigned long)` |
| `805cea30` | `PCThread::Create(unsigned long)` | 288 | Testi: `no name` | `PCSemaphore::Create(int)`, `OsThreadCreateDynamic`, `PCSemaphore::Give()` | `CCThread::Create(void (*)(void*), void*…` |
| `805ceb50` | `PCThread::Destroy()` | 104 | Chiama tramite puntatore | `_tx_thread_identify`, `PCSemaphore::Take()`, `_tx_thread_delete` | `CCTask::Destroy()` |
| `805cebb8` | `PCThread::SetPriority(int)` | 84 |  | `_tx_thread_priority_change` | — |
| `805cec0c` | `PCTime::Sleep(unsigned long)` | 8 | Breve; unica chiamata a `_tx_thread_sleep` | `_tx_thread_sleep` | `MCTransSpr::Close()`, `MCTransSpr::ProgressExtraction(long, lo…`, `DCMSync::SyncFolder()`, `DCMSync::syncDB()`, `M_Sleep(long)` |
| `805cec14` | `PCTime::Tick()` | 8 | Breve; unica chiamata a `_tx_time_get` | `_tx_time_get` | `CCQueue::Get(CTEvent*, unsigned long)`, `MCTransSpr::progressExtractionForMMMMas…`, `MCTransSpr::ProgressExtraction(long, lo…` |
| `805cec1c` | `DS1371_DateToBinary(tm_struct*)` | 160 | Dati: `DaysToMonth` | — | `PCTime::ConvertLocalToEpochTime(unsigne…` |
| `805cecbc` | `DS1371_BinaryToDate(unsigned long, tm_struct*)` | 384 | Dati: `DaysToMonth`, `sync` | — | `PCTime::ConvertEpochToLocalTime(PCTime:…` |
| `805cee3c` | `PCTime::ConvertEpochToLocalTime(PCTime::PTTime*, unsigned long, int, bool)` | 128 |  | `DS1371_BinaryToDate(unsigned long, tm_s…` | `MCMetadata::getClusterUniqueFieldForDat…`, `dcm_current_record_date`, `DCMSync::getPhotoMetadata(MCPhoto*, uns…` |
| `805ceebc` | `PCTime::ConvertLocalToEpochTime(unsigned long*, PCTime::PTTime const*, int, bool)` | 164 |  | `DS1371_DateToBinary(tm_struct*)` | `MCScanner::Create(char const*, char con…`, `DCMSync::getPhotoMetadata(MCPhoto*, uns…`, `get_dcf_info(int, unsigned short*, unsi…` |
| `805cef60` | `PCTime::EpochTime()` | 8 | Breve; unica chiamata a `RtcGetUserTime` | `RtcGetUserTime` | `MCTableLifePlnr::SetExpirationDate(MCDa…`, `MCTableLifePlnr::SetDateExtension(MCDat…`, `MCTableLifePlnr::OutdatedTbl(MCDatabase…`, `MCTableLifePlnr::CheckExpirationDate(MC…` |
| `805cef68` | `PCTime::SetEpochTime(unsigned long)` | 8 | Breve; unica chiamata a `RtcSetUserTime` | `RtcSetUserTime` | — |
| `805cef70` | `dcm_set_sync_state` | 12 | Imposta `sync_state` | — | `dcm_check_thread` |
| `805cef7c` | `dcm_get_sync_state` | 12 | Restituisce `sync_state` | — | — |
| `805cef88` | `dcm_set_current_index(unsigned int)` | 12 | Imposta `current_zoran_index` | — | `dcm_move_to_index` |
| `805cef94` | `dcm_current_index` | 36 | Breve; unica chiamata a `DCMSync::getZoranIndex(unsigned short, unsigned short)` | `DCMSync::getZoranIndex(unsigned short, …` | `DCM_GetIndex`, `Get_DCMImage`, `get_next_index`, `get_prev_index`, `ViewImage_DrawScreen` |
| `805cefb8` | `dcm_move_to_index` | 32 | Dati: `sync` | `DCMSync::setZoranIndex(unsigned int)`, `dcm_set_current_index(unsigned int)` | `Category_Process`, `DCM_Create`, `DCM_Init` |
| `805cefd8` | `dcm_delete_record` | 24 | Breve; unica chiamata a `DCMSync::deleteImage(unsigned short, unsigned short)`. Dati: `sync` | `DCMSync::deleteImage(unsigned short, un…` | `DCM_Update_Record`, `Save_Dcf_Destroy` |
| `805ceff0` | `dcm_insert_record` | 32 | Breve; unica chiamata a `DCMSync::insertImage(unsigned short, unsigned short, unsign…`. Dati: `sync` | `DCMSync::insertImage(unsigned short, un…` | `DCM_Update_Record` |
| `805cf010` | `dcm_update_record` | 72 | Dati: `sync` | `DCMSync::updateImage(unsigned short, un…` | `DCM_Update_Record` |
| `805cf058` | `dcm_on` | 392 | Testi: `file://1/DATABASE/ace.log`, `file://1/DATABASE/ace.dat`, `directory://1/DATABASE`. Dati: `sync` | `DCMSync::closeDB()`, `CCDeviceMonitor::Initialize()`, `CCDirectory::RemoveContent(char const*)`, `CCDeviceMonitor::Finalize()`, `operator new(unsigned long)` +6 | `DCM_Create`, `DCM_Init` |
| `805cf1e0` | `dcm_off` | 120 | Dati: `sync`, `dcm_sync_ready` | `DCMSync::closeDB()`, `DCMSync::~DCMSync()`, `operator delete(void*)` | `DCM_Destroy`, `dcm_end_db_update` |
| `805cf258` | `dcm_select_list` | 16 | Breve; unica chiamata a `DCMSync::selectCluster(DCM_LIST)`. Dati: `sync` | `DCMSync::selectCluster(DCM_LIST)` | `Category_GetTotalListInfo`, `Category_Process`, `osd_show_DCM` |
| `805cf268` | `dcm_record_count` | 48 | Dati: `oPhoto` | — | `dcm_move_to_record`, `OSD_Get_Data_DCM_Record_Count` |
| `805cf298` | `dcm_move_to_record` | 200 | Dati: `oPhoto` | `dcm_record_count` | `ViewImage_MoveIndex`, `ViewImage_DrawScreen`, `move_image`, `ViewImage_ShiftImage` |
| `805cf360` | `dcm_current_record` | 52 | Dati: `oPhoto` | — | `Category_GetListInfo`, `DCM_GetNthMoveStep`, `osd_dcm_processkey_thread`, `ViewImage_Get_CurImage`, `dcm_jump_record_next` +3 |
| `805cf394` | `dcm_set_next_record` | 84 | Dati: `oPhoto` | — | `get_next_index` |
| `805cf3e8` | `dcm_set_prev_record` | 84 | Dati: `oPhoto` | — | `get_prev_index` |
| `805cf43c` | `dcm_jump_record_next` | 92 | Dati: `oPhoto` | `dcm_current_record` | `DCM_GetNthMoveStep`, `osd_dcm_processkey_thread` |
| `805cf498` | `dcm_jump_record_prev` | 92 | Dati: `oPhoto` | `dcm_current_record` | `osd_dcm_processkey_thread` |
| `805cf4f4` | `dcm_cluster_count` | 100 | Dati: `oPhoto` | — | `Category_GetListInfo`, `osd_dcm_processkey_thread`, `dcm_cluster_index`, `OSD_Get_Data_DCM_Cluster_Count`, `Exception_PB_Sound` |
| `805cf558` | `dcm_cluster_index` | 156 | Dati: `cur_cluster`, `oPhoto` | `dcm_cluster_count` | `Category_GetListInfo`, `DCM_GetNthMoveStep`, `osd_dcm_processkey_thread`, `dcm_cluster_current_info`, `OSD_Get_Data_DCM_Cluster_Index` |
| `805cf5f4` | `dcm_cluster_current_info` | 184 | Dati: `cur_cluster`, `oPhoto` | `dcm_current_record`, `dcm_cluster_index` | `DCM_GetIndex` |
| `805cf6ac` | `dcm_start_db_update` | 132 | Dati: `sync`, `isDBOn`, `dcm_sync_ready` | `DCMSync::beginDBUpdate()`, `operator new(unsigned long)`, `DCMSync::DCMSync()`, `DCMSync::openDB()` | `DCM_Update_Ready` |
| `805cf730` | `dcm_end_db_update` | 32 | Dati: `isDBOn`, `sync` | `DCMSync::commitDBUpdate()`, `dcm_off` | `DCM_Update_Ready` |
| `805cf750` | `dcm_cluster_get` | 100 | Dati: `cur_cluster`, `oPhoto` | — | `Category_GetListInfo`, `osd_dcm_processkey_thread`, `UI_Draw_DCM_Bar` |
| `805cf7b4` | `dcm_current_record_date` | 132 | Dati: `oPhoto` | `PCTime::ConvertEpochToLocalTime(PCTime:…` | `OSD_Get_Data_DCM_Record_Date` |
| `805cf838` | `dcm_get_index` | 12 | Breve; unica chiamata a `DCMSync::getZoranIndex(unsigned short, unsigned short)` | `DCMSync::getZoranIndex(unsigned short, …` | `FR_DCM_GetFileID` |
| `805cf844` | `dcm_get_db_handle` | 12 | Breve; unica chiamata a `DCMSync::getDBHandle()`. Dati: `sync` | `DCMSync::getDBHandle()` | — |
| `805cf850` | `DCMSync::DCMSync()` | 68 | Dati: `_ZTV16MintUmsSyncTrace` | `MintUmsDBSubset::MintUmsDBSubset()`, `MCSyncTrace::MCSyncTrace()` | — |
| `805cf894` | `DCMSync::DCMSync()` | 68 | Dati: `_ZTV16MintUmsSyncTrace` | `MintUmsDBSubset::MintUmsDBSubset()`, `MCSyncTrace::MCSyncTrace()` | `dcm_on`, `dcm_start_db_update` |
| `805cf8d8` | `DCMSync::~DCMSync()` | 140 | Dati: `current_zoran_index`, `_ZTV16MintUmsSyncTrace` | `MCSyncTrace::~MCSyncTrace()`, `MintUmsDBSubset::~MintUmsDBSubset()` | — |
| `805cf964` | `DCMSync::~DCMSync()` | 140 | Dati: `current_zoran_index`, `_ZTV16MintUmsSyncTrace` | `MCSyncTrace::~MCSyncTrace()`, `MintUmsDBSubset::~MintUmsDBSubset()` | `dcm_on`, `dcm_off` |
| `805cf9f0` | `DCMSync::SyncFolder()` | 1412 | Testi: `uPathNum`, `uPathNum, uFileNum, uFileType, uCreationDate`, `ptMultiIdxPath` +2. Dati: `oPhoto`, `sync_on`, `sync_state` | `I43_GetDcfDatabaseInfo`, `memset`, `MCSyncTrace::Initialize(MCDatabase*, ch…`, `CMintTransSpr::Initialize(MCDatabase*, …`, `CMintTransSpr::GetMintTransSpr()` +18 | `DCMSync::syncDB()` |
| `805cff74` | `DCMSync::getMakerNoteMetadata(MCPhoto*, unsigned short)` | 852 | Testi: `UnKnown`, `STMN` | `I43_SetCurrentImage`, `PCString::Copy(char*, char const*)`, `I43_SetMemLocationPtr`, `I43_GetImageEXIF`, `memcmp` +1 | `DCMSync::getColorMetadata()`, `DCMSync::insertRecord()` |
| `805d02c8` | `DCMSync::getColorMetadata()` | 1160 | Testi: `uFileNum`, `uPathNum`. Dati: `oPhoto` | `operator new[](unsigned long)`, `DCMSync::getMakerNoteMetadata(MCPhoto*,…`, `PCString::Copy(char*, char const*)`, `operator delete[](void*)` | `DCMSync::selectCluster(DCM_LIST)` |

## dcm\_interface/dcm\_sync.cpp

21 funzioni, da `805d0750` a `805d1fe0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `805d0750` | `DCMSync::getPhotoMetadata(MCPhoto*, unsigned short)` | 772 | Testi: `UnKnown`, `NotYet`, `file attributes get fail!` | `PCString::Copy(char*, char const*)`, `I43_SetCurrentImage`, `AppMediaGetCurrentIdFunc`, `ApsDcfGetFileAttributes`, `PCTime::ConvertLocalToEpochTime(unsigne…` +4 | `CMintTransSpr::ProcExtraction(long, lon…`, `DCMSync::syncDB()`, `DCMSync::insertRecord()` |
| `805d0a54` | `DCMSync::getCurrentRID()` | 48 | Dati: `oPhoto` | — | `DCMSync::syncDB()`, `DCMSync::selectCluster(DCM_LIST)` |
| `805d0a84` | `DCMSync::syncDB()` | 840 | Testi: `Photo1`, `uPathNum`, `uFileNum` +1. Dati: `current_zoran_index`, `sync_on`, `oPhoto` +1 | `AppMediaGetStatus`, `I43_GetDCFInfo`, `DCMSync::getPhotoMetadata(MCPhoto*, uns…`, `PCTime::Sleep(unsigned long)`, `DCMSync::SyncFolder()` +4 | `dcm_on` |
| `805d0dcc` | `DCMSync::closeDB()` | 252 | Dati: `oPhoto`, `cur_cluster`, `mpa_huffbits_13` | `CCDeviceMonitor::Finalize()`, `operator delete[](void*)` | `dcm_on`, `dcm_off` |
| `805d0ec8` | `DCMSync::getCluster()` | 432 | Dati: `cur_cluster`, `oPhoto` | `memset`, `operator new[](unsigned long)`, `PCMem::Set(void*, int, unsigned long)`, `PCString::Copy(char*, char const*)`, `operator delete[](void*)` | `DCMSync::selectCluster(DCM_LIST)` |
| `805d1078` | `get_dcf_index(unsigned short, unsigned short)` | 376 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetNumberOfFiles` +4 | `DCMSync::getZoranIndex(unsigned short, …` |
| `805d11f0` | `get_dcf_info(int, unsigned short*, unsigned short*, unsigned short*, unsigned long*)` | 612 | Dati: `_ZGVZ12get_dcf_infoiPtS_S_PmE8sDcfPath`, `_ZZ12get_dcf_infoiPtS_S_PmE8sDcfPath` | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `ApsDcfSeek`, `ApsDcfGetCurrPath`, `DcfGetInfo` +5 | `MintUmsScanner::setData()` |
| `805d1454` | `DCMSync::getZoranIndex(unsigned short, unsigned short)` | 120 | Testi: `dcf number error!`. Dati: `oPhoto` | `get_dcf_index(unsigned short, unsigned …`, `Printf_B` | `dcm_current_index`, `dcm_get_index` |
| `805d14cc` | `DCMSync::setZoranIndex(unsigned int)` | 280 | Testi: `select MRID from %s where uPathNum = %d and uFil…`, `Photo1`. Dati: `oPhoto` | `I43_GetDCFInfo`, `PCString::Print(char*, char const*, ...)` | `dcm_move_to_index` |
| `805d15e4` | `DCMSync::createDB()` | 436 | Testi: `B:/ACE.LOG`, `B:/ace.dat`, `I:/DATABASE` +5 | `DirectFsFileOpen`, `operator new[](unsigned long)`, `DirectFsFileRead`, `DirectFsFileClose`, `DirectFsDirectoryCreate` +3 | `DCMSync::openDB()` |
| `805d1798` | `DCMSync::openDB()` | 264 | Testi: `file://1`, `DATABASE`, `Photo1`. Dati: `oPhoto`, `sync_on` | `CCDeviceMonitor::Initialize()`, `operator new(unsigned long)`, `MCDatabase::MCDatabase()`, `MCPhoto::MCPhoto()`, `DCMSync::createDB()` | `dcm_on`, `dcm_start_db_update` |
| `805d18a0` | `DCMSync::moveToRID(unsigned long)` | 24 | Dati: `oPhoto` | — | `DCMSync::selectCluster(DCM_LIST)` |
| `805d18b8` | `DCMSync::selectCluster(DCM_LIST)` | 784 | Testi: `uPathNum`, `uFileNum`, `uLocation` +6. Dati: `current_zoran_index`, `oPhoto` | `memset`, `I43_GetStorageMediaStatusEx`, `I43_GetDCFInfo`, `DCMSync::getCurrentRID()`, `DCMSync::getColorMetadata()` +4 | `dcm_select_list`, `DCMSync::commitDBUpdate()` |
| `805d1bc8` | `DCMSync::deleteRecord()` | 164 | Testi: `uPathNum`, `uFileNum`. Dati: `oPhoto` | — | `DCMSync::deleteImage(unsigned short, un…` |
| `805d1c6c` | `DCMSync::deleteImage(unsigned short, unsigned short)` | 20 | Breve; unica chiamata a `DCMSync::deleteRecord()`. Dati: `oPhoto` | `DCMSync::deleteRecord()` | `dcm_delete_record` |
| `805d1c80` | `DCMSync::insertRecord()` | 112 | Dati: `oPhoto` | `I43_GetCurrentImage`, `DCMSync::getPhotoMetadata(MCPhoto*, uns…`, `DCMSync::getMakerNoteMetadata(MCPhoto*,…` | `DCMSync::insertImage(unsigned short, un…` |
| `805d1cf0` | `DCMSync::insertImage(unsigned short, unsigned short, unsigned short)` | 204 | Testi: `uPathNum`, `uFileNum`. Dati: `oPhoto` | `DCMSync::insertRecord()` | `dcm_insert_record`, `DCMSync::updateImage(unsigned short, un…` |
| `805d1dbc` | `DCMSync::updateImage(unsigned short, unsigned short, unsigned short, DCM_LIST, void*)` | 508 | Testi: `uPathNum`, `uFileNum`, `uFileType` +1. Dati: `oPhoto` | `DCMSync::insertImage(unsigned short, un…`, `PCString::Copy(char*, char const*)` | `dcm_update_record` |
| `805d1fb8` | `DCMSync::beginDBUpdate()` | 32 | Dati: `current_zoran_index` | — | `dcm_start_db_update` |
| `805d1fd8` | `DCMSync::commitDBUpdate()` | 8 | Breve; unica chiamata a `DCMSync::selectCluster(DCM_LIST)` | `DCMSync::selectCluster(DCM_LIST)` | `dcm_end_db_update` |
| `805d1fe0` | `DCMSync::ExtractPhoto(unsigned char*, unsigned short*)` | 140 |  | `DirectImageOpen2`, `dcm_extract_color`, `DirectPoolFreeEx` | — |
