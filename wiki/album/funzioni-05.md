# Database degli album: funzioni, parte 5 di 8

[Inizio](../README.md) · [Database degli album](README.md) · [precedente](funzioni-04.md) · [successiva](funzioni-06.md)

## Database album (MintDB / Acebed) (continua)

400 funzioni, da `8059fcd4` a `805c0570`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8059fcd4` | `MCQPTable::scanCondition(signed char*, long*)` | 1008 | Chiama tramite puntatore | `MCCatalogMgr::GetCollateFunc(long)` | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a00c4` | `MCQPTable::checkOrdered(long*)` | 428 |  | `M_CheckFlag(long, long)` | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a0270` | `MCQPTable::ConvertKeyFields()` | 120 |  | — | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a02e8` | `MCQPTable::composeResidueConds(long, signed char*)` | 168 |  | — | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a0390` | `MCQPTable::CompensateBaseField()` | 148 |  | — | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a0424` | `MCQPTable::computeMatchingCondCnt(long, signed char*, long, signed char*)` | 216 |  | — | `MCQPTable::chooseIndex(long, signed cha…` |
| `805a04fc` | `MCQPTable::chooseIndex(long, signed char*)` | 424 | Dati: `_ZTV7MCField` | `MCQueryTree::GetIndexInfoSet(long, sign…`, `MCQPTable::computeMatchingCondCnt(long,…` | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a06a4` | `MCQPTable::SetHintIndex(long, bool)` | 96 |  | `MCQueryTree::GetIndexInfo(long, long, M…` | `MCQPJoin::isIdxJoinPossible(long, MCQPT…`, `MCQPTable::setHintIdxOnSort()`, `MCQPTable::SetDistinctIndex()`, `MCQueryProc2::convertHint()`, `MCQueryProc2::setHintIndex(CPlan*, long)` |
| `805a0704` | `MCQPTable::setHintIdxOnSort()` | 632 |  | `MCCatalogMgr::ConvertNameToID2(long, ch…`, `MCQueryTree::GetIndexIDbyFields(long, l…`, `operator delete[](void*)`, `MCQueryTree::GetIndexProperty(long, lon…`, `M_CheckFlag(long, long)` +2 | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a097c` | `MCQPTable::composeBTreeKeyConds(long, signed char*, bool)` | 864 | Dati: `_ZTV7MCField` | `MCQueryTree::GetIndexInfo(long, long, M…`, `MCQueryTree::GetFieldProperty(long, lon…`, `MCQueryTree::GetTableInfo(long, MSTTabl…`, `MCQueryTree::GetIndexID(char const*, ch…`, `MCQPTable::composeFieldCond(signed char…` | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a0cdc` | `MCQPTable::SetCond(bool)` | 8 |  | — | in tabella: `_ZTV9MCQPTable` |
| `805a0ce4` | `MCQPTable::setIndexInfos()` | 228 |  | `MCQueryTree::GetIndexInfo(long, long, M…` | `MCQPTable::GetIndexInfos(MSTIndexInfo**…` |
| `805a0dc8` | `MCQPTable::GetIndexInfos(MSTIndexInfo***)` | 108 |  | `MCQPTable::setIndexInfos()` | — |
| `805a0e34` | `MCQPTable::SetDistinctIndex()` | 312 | Chiama tramite puntatore | `operator new[](unsigned long)`, `MCQueryTree::GetIndexIDbyFields(long, l…`, `operator delete[](void*)`, `MCQPTable::SetHintIndex(long, bool)` | `MCQPDistinct::BuildPlan(MIIterator**)` |
| `805a0f6c` | `MCQPTable::AddPrjField(MIValue*, long*)` | 444 | Chiama tramite puntatore | `MCQPItem::CompareFunction(MIValue*, MIV…`, `operator new(unsigned long)` | in tabella: `_ZTV9MCQPTable` |
| `805a1128` | `MCQPTable::AddFieldToBaseField(MIValue*, MSTPhyField**)` | 332 | Chiama tramite puntatore | — | in tabella: `_ZTV9MCQPTable` |
| `805a1274` | `MCQPTable::isInKeyFields(MSTPhyField*)` | 100 |  | — | `MCQPTable::checkIndexOnly()` |
| `805a12d8` | `MCQPTable::isInKeyFields(MIValue*)` | 284 | Chiama tramite puntatore | — | `MCQPTable::checkIndexOnly()` |
| `805a13f4` | `MCQPTable::checkIndexOnly()` | 432 | Chiama tramite puntatore | `MCQPTable::isInKeyFields(MSTPhyField*)`, `MCQPTable::isInKeyFields(MIValue*)` | `MCQPTable::BuildPlan(MIIterator**)` |
| `805a15a4` | `MCQPTable::BuildPlan(MIIterator**)` | 1912 | Chiama tramite puntatore | `MCQPTable::scanCondition(signed char*, …`, `MCQPTable::ConvertKeyFields()`, `MCQPTable::composeResidueConds(long, si…`, `MCQPTable::CompensateBaseField()`, `operator new(unsigned long)` +14 | in tabella: `_ZTV9MCQPTable` |
| `805a1d1c` | `MCQueryProc2::MCQueryProc2()` | 52 |  | — | — |
| `805a1d50` | `MCQueryProc2::MCQueryProc2()` | 52 |  | — | `MCCursor::MCCursor()`, `MCCursor::MCCursor()`, `MCQueryNode::QueryProcInit(MCQueryTree*)` |
| `805a1d84` | `MCQueryProc2::Finalize()` | 404 | Chiama tramite puntatore | `operator delete(void*)`, `operator delete[](void*)` | `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCQueryNode::~MCQueryNode()`, `MCQueryNode::~MCQueryNode()`, `MCQueryNode::Finalize()`, `MCQueryProc2::~MCQueryProc2()` +2 |
| `805a1f18` | `MCQueryProc2::~MCQueryProc2()` | 124 |  | `MCQueryProc2::Finalize()`, `operator delete(void*)` | — |
| `805a1f94` | `MCQueryProc2::~MCQueryProc2()` | 124 |  | `MCQueryProc2::Finalize()`, `operator delete(void*)` | `MCCursor::~MCCursor()`, `MCCursor::~MCCursor()`, `MCCursor::~MCCursor()`, `MCQueryNode::~MCQueryNode()`, `MCQueryNode::~MCQueryNode()` +1 |
| `805a2010` | `MCQueryProc2::getTablePtrByID(long)` | 64 |  | — | `MCQueryProc2::convertCond(MIFunction*, …`, `MCQueryProc2::convertSort()`, `MCQueryProc2::convertHint()` |
| `805a2050` | `MCQueryProc2::Initialize(MCQueryTree*, MCQueryNode*)` | 92 |  | `MCQueryProc2::Finalize()` | `MCQueryNode::QueryProcInit(MCQueryTree*)` |
| `805a20ac` | `MCQueryProc2::getQPSubTree(int)` | 184 |  | `operator new(unsigned long)`, `MCQPTable::MCQPTable(MCQueryProc2*, MCQ…`, `MCQPJoin::MCQPJoin(MCQueryProc2*, MCQue…` | `MCQueryProc2::convertTables()` |
| `805a2164` | `MCQueryProc2::hasAggregateFuncOnly(MIValue**, long)` | 616 | Chiama tramite puntatore | `operator new(unsigned long)`, `operator delete(void*)` | `MCQueryProc2::convertTables()` |
| `805a23cc` | `MCQueryProc2::convertTables()` | 860 |  | `MCQueryTree::GetTableInfo(long, MSTTabl…`, `MCQueryTree::GetTablePhysicalID(long)`, `MCCatalogMgr::GetVTableInfo(long, MSTVT…`, `operator new[](unsigned long)`, `MCQueryProc2::getQPSubTree(int)` +5 | `MCQueryProc2::optimizeJoinOrder(bool)`, `MCQueryProc2::MakePlanTree()` |
| `805a2728` | `MCQueryProc2::splitColName(char*, char*, char*)` | 204 |  | `M_Strlen(char const*)`, `M_Strncpy(char*, char const*, unsigned …` | `MCQueryProc2::getFieldInfo(char*, long*…`, `MCQueryProc2::convertHint()` |
| `805a27f4` | `MCQueryProc2::getFieldInfo(char*, long*, long*, MSTFieldProperty**)` | 428 |  | `MCQueryProc2::splitColName(char*, char*…`, `MCCatalogMgr::ConvertNameToID2(long, ch…`, `MCCatalogMgr::GetFieldProperty(long, lo…`, `MCCatalogMgr::ConvertNameToID(char cons…` | — |
| `805a29a0` | `MCQueryProc2::convertProjection()` | 208 | Chiama tramite puntatore | — | `MCQueryProc2::MakeLogicalPlan()` |
| `805a2a70` | `MCQueryProc2::convertLikeCond(long, bool*, long*, MSTValue*)` | 892 |  | `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)`, `operator delete[](void*)`, `M_Memcmp(void const*, void const*, unsi…`, `M_Memcpy(void*, void const*, unsigned l…` | `MCQueryProc2::convertCond(MIFunction*, …` |
| `805a2dec` | `MCQueryProc2::convertCond(MIFunction*, MCCond*, bool*, bool)` | 3008 | Chiama tramite puntatore | `MCCatalogMgr::GetCollateFunc(long)`, `MCQueryProc2::convertLikeCond(long, boo…`, `MCQueryProc2::getTablePtrByID(long)`, `MCQueryTree::GetCollateFunc(long)`, `MCQPGroupBy::isInGrpField(MSTPhyField*)` | `MCQueryProc2::convertCondSubTree(MIValu…` |
| `805a39ac` | `MCQueryProc2::convertCondSubTree(MIValue*, MCCond**, bool*, bool)` | 2344 | Dati: `_ZTV13MCLogicalCond`, `_ZTV18MCFunctionCompCond`, `_ZTV14MCListCompCond` +2 | `operator new(unsigned long)`, `operator delete(void*)`, `MCQueryProc2::convertCond(MIFunction*, …` | `MCQueryProc2::convertConds(MIValue*, bo…` |
| `805a42d4` | `MCQueryProc2::convertConds(MIValue*, bool)` | 1476 | Chiama tramite puntatore | `operator new(unsigned long)`, `operator delete(void*)`, `MCQueryProc2::convertCondSubTree(MIValu…` | `MCQueryProc2::MakeLogicalPlan()` |
| `805a4898` | `MCQueryProc2::convertSort()` | 388 | Chiama tramite puntatore | `MCQueryProc2::getTablePtrByID(long)` | `MCQueryProc2::MakeLogicalPlan()` |
| `805a4a1c` | `MCQueryProc2::convertHint()` | 528 |  | `MCQueryProc2::splitColName(char*, char*…`, `M_Strcmp(char const*, char const*)`, `MCQueryTree::GetIndexInfo(long, long, M…`, `MCCatalogMgr::GetExtTableID(long, long*)`, `MCCatalogMgr::GetTableInfo(long, MSTTab…` +2 | `MCQueryProc2::MakeLogicalPlan()` |
| `805a4c2c` | `MCQueryProc2::BuildPlan(MIIterator**)` | 216 | Chiama tramite puntatore | `MCRIDIter::SetCondition(long, MSTFOffse…` | `MCQueryNode::PhysicalPlan()` |
| `805a4d04` | `MCQueryProc2::GetTableIDs(long*, long*)` | 64 |  | — | `MCQueryNode::GetTableIDs(long*, long*)` |
| `805a4d44` | `MCQueryProc2::GetExtTables(long, short*, long*)` | 8 | Breve; unica chiamata a `MCCatalogMgr::GetExtTables(long, short*, long*)` | `MCCatalogMgr::GetExtTables(long, short*…` | — |
| `805a4d4c` | `MCQueryProc2::checkKeyContainsResidue(MSTPhyField**, MCCond*)` | 376 |  | — | `MCQueryProc2::checkFastCount()` |
| `805a4ec4` | `MCQueryProc2::checkFastCount()` | 180 |  | `MCQueryProc2::checkKeyContainsResidue(M…` | — |
| `805a4f78` | `MCQueryProc2::convertGroupBy()` | 128 | Chiama tramite puntatore | — | `MCQueryProc2::MakeLogicalPlan()` |
| `805a4ff8` | `MCQueryProc2::SetCursorMode(long)` | 428 | Chiama tramite puntatore | `operator new(unsigned long)`, `MCQPTable::MCQPTable(MCQueryProc2*, MCQ…` | `MCQueryNode::SetCursorMode(long)` |
| `805a51a4` | `MCQueryProc2::IsOptimizerApplied()` | 32 |  | — | `MCQPJoin::MCQPJoin(MCQueryProc2*, MCQue…`, `MCQPJoin::MCQPJoin(MCQueryProc2*, MCQue…` |
| `805a51c4` | `MCQueryProc2::getPlanID(long*, long)` | 56 |  | — | `MCQueryProc2::joinPlan(long*, long, lon…` |
| `805a51fc` | `CSubset::CSubset(long)` | 48 | Breve; unica chiamata a `operator new[](unsigned long)` | `operator new[](unsigned long)` | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805a522c` | `CPlan::SetLeafPlan(long, long)` | 28 |  | — | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805a5248` | `CSubset::Init(long)` | 80 |  | — | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805a5298` | `MCQueryProc2::changeJoinOrder(CPlan*)` | 1620 |  | `operator new[](unsigned long)`, `M_Strcpy(char*, char const*)`, `operator new(unsigned long)`, `operator delete(void*)`, `operator delete[](void*)` | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805a58ec` | `MCQueryProc2::setHintIndex(CPlan*, long)` | 140 |  | `MCQPTable::SetHintIndex(long, bool)` | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805a5978` | `CPlan::SetJoinPlan(CPlan*, CPlan*, long, long, int, double)` | 80 |  | — | `MCQueryProc2::joinPlan(long*, long, lon…` |
| `805a59c8` | `MCQueryProc2::setFieldInfo(MSTPhyField*, long, long, MSTFieldProperty*)` | 24 |  | — | `MCQueryProc2::collectJoinConds(ptrList&)` |
| `805a59e0` | `MCQueryProc2::getTablePos(long)` | 48 |  | — | `MCQueryProc2::collectJoinConds(ptrList&)`, `MCQueryProc2::estimateResults(MIValue*,…`, `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a5a10` | `MCQueryProc2::collectJoinConds(ptrList&)` | 3296 | Chiama tramite puntatore | `operator new(unsigned long)`, `operator delete(void*)`, `MCQueryProc2::getTablePos(long)`, `MCQueryProc2::setFieldInfo(MSTPhyField*…`, `operator new[](unsigned long)` +3 | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805a66f0` | `MCQueryProc2::getJoinCondCnt()` | 8 |  | — | — |
| `805a66f8` | `MCQueryProc2::existCond(MSTCond*, CPlan*, CPlan*)` | 172 |  | — | `MCQueryProc2::collectFieldsFromJoinCond…` |
| `805a67a4` | `MCQueryProc2::existCond(long, long, CPlan*, CPlan*)` | 180 |  | — | `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a6858` | `MCQueryProc2::isInPlan(long, CPlan*, CPlan*)` | 52 |  | — | `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a688c` | `MCQueryProc2::getDistinctCnt(MSTField*)` | 324 |  | `MCCatalogMgr::GetStat_DistinctCnt(long,…`, `__floatsidf`, `MCCatalogMgr::GetVTableInfo(long, MSTVT…`, `M_Max(double, double)`, `__fixdfsi` | `MCQueryProc2::estimateResults(MIValue*,…`, `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a69d0` | `MCQueryProc2::getValue(void*, long)` | 396 | Chiama tramite puntatore | `__floatdidf`, `__floatsidf`, `__adddf3`, `__extendsfdf2` | `MCQueryProc2::getMax(MSTField*)`, `MCQueryProc2::getMin(MSTField*)`, `MCQueryProc2::estimateResults(MIValue*,…`, `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a6b5c` | `MCQueryProc2::getMax(MSTField*)` | 472 |  | `MCCatalogMgr::GetFieldProperty(long, lo…`, `operator new[](unsigned long)`, `MCCatalogMgr::GetStat_Max(long, long, M…`, `MCQueryProc2::getValue(void*, long)`, `MCCatalogMgr::GetVTableInfo(long, MSTVT…` +2 | `MCQueryProc2::estimateResults(MIValue*,…`, `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a6d34` | `MCQueryProc2::getMin(MSTField*)` | 472 | Testi: `Y>)F` | `MCCatalogMgr::GetFieldProperty(long, lo…`, `operator new[](unsigned long)`, `MCCatalogMgr::GetStat_Min(long, long, M…`, `MCQueryProc2::getValue(void*, long)`, `MCCatalogMgr::GetVTableInfo(long, MSTVT…` +2 | `MCQueryProc2::estimateResults(MIValue*,…`, `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a6f0c` | `MCQueryProc2::hasIndex(MSTField*)` | 124 |  | `MCCatalogMgr::HasIndex(long, long)`, `MCCatalogMgr::GetVTableInfo(long, MSTVT…` | `MCQueryProc2::estimateResults(MIValue*,…`, `MCQueryProc2::estimateResults(MIValue*,…` |
| `805a6f88` | `MCQueryProc2::estimateResults(MIValue*, CPlan*, double&, bool)` | 2760 | Chiama tramite puntatore | `__eqdf2`, `MCQueryProc2::getTablePos(long)`, `__divdf3`, `__muldf3`, `__adddf3` +7 | — |
| `805a7a50` | `MCQueryProc2::estimateResults(MIValue*, CPlan*, CPlan*, double&, double&, double&, bool)` | 5924 | Chiama tramite puntatore | `__eqdf2`, `MCQueryProc2::getTablePos(long)`, `MCQueryProc2::isInPlan(long, CPlan*, CP…`, `__muldf3`, `__adddf3` +12 | `MCQueryProc2::estimateResultSizes(CPlan…` |
| `805a9174` | `MCQueryProc2::estimateResultSizes(CPlan*, CPlan*, long&, double&, double&, bool)` | 552 |  | `__floatsidf`, `__muldf3`, `MCQueryProc2::estimateResults(MIValue*,…` | `MCQueryProc2::joinPlan(long*, long, lon…` |
| `805a939c` | `MCQueryProc2::addFieldToArray(long, signed char*, long*)` | 100 |  | — | `MCQueryProc2::collectFieldsFromConds(lo…`, `MCQueryProc2::collectFieldsFromJoinCond…` |
| `805a9400` | `MCQueryProc2::collectFieldsFromConds(long, signed char*, long*, MIValue*)` | 740 | Chiama tramite puntatore | `MCQueryProc2::addFieldToArray(long, sig…` | `MCQueryProc2::isIdxPossible(long, long&…` |
| `805a96e4` | `MCQueryProc2::isIdxPossible(long, long&, long&)` | 224 |  | `MCQueryProc2::collectFieldsFromConds(lo…`, `MCCatalogMgr::GetIndexIDbyFields(long, …`, `MCCatalogMgr::GetIndexProperty(long, lo…` | `MCQueryProc2::joinPlan(long*, long, lon…` |
| `805a97c4` | `MCQueryProc2::collectFieldsFromJoinConds(CPlan*, CPlan*, signed char*, long*, ptrList&)` | 300 |  | `MCQueryProc2::existCond(MSTCond*, CPlan…`, `MCQueryProc2::addFieldToArray(long, sig…` | `MCQueryProc2::isIdxJoinPossible(CPlan*,…` |
| `805a98f0` | `MCQueryProc2::isIdxJoinPossible(CPlan*, CPlan*, long&, long&, ptrList&)` | 244 |  | `MCQueryProc2::collectFieldsFromJoinCond…`, `MCCatalogMgr::GetIndexIDbyFields(long, …`, `MCCatalogMgr::GetIndexProperty(long, lo…` | `MCQueryProc2::joinPlan(long*, long, lon…` |
| `805a99e4` | `MCQueryProc2::joinPlan(long*, long, long, CPlan**, ptrList&, bool, CPlan**)` | 1744 |  | `MCQueryProc2::getPlanID(long*, long)`, `__floatsidf`, `MCQueryProc2::estimateResultSizes(CPlan…`, `__muldf3`, `__divdf3` +11 | `MCQueryProc2::optimizeJoinOrder(bool)` |
| `805aa0b4` | `MCQueryProc2::optimizeJoinOrder(bool)` | 2548 |  | `CSubset::CSubset(long)`, `operator new[](unsigned long)`, `operator new(unsigned long)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…` +13 | `MCQueryProc2::MakePlanTree()` |
| `805aaaa8` | `CSubset::CSubset(long)` | 48 | Breve; unica chiamata a `operator new[](unsigned long)` | `operator new[](unsigned long)` | — |
| `805aaad8` | `MCQueryProc2::MakePlanTree()` | 124 |  | `MCQueryNode::CheckTableOrder()`, `MCQueryProc2::convertTables()`, `MCQueryProc2::optimizeJoinOrder(bool)` | `MCQueryNode::QueryProcInit(MCQueryTree*)` |
| `805aab54` | `MCQueryProc2::MakeLogicalPlan()` | 192 |  | `MCQueryProc2::convertGroupBy()`, `MCQueryProc2::convertProjection()`, `MCQueryProc2::convertSort()`, `MCQueryProc2::convertConds(MIValue*, bo…`, `MCQueryProc2::convertHint()` | `MCQueryNode::LogicalPlan()` |
| `805aac14` | `MCQueryProc2::AddAttribute(MIValue*)` | 284 | Chiama tramite puntatore | `M_Strcmp(char const*, char const*)` | `MCQueryNode::AddToBaseField()` |
| `805aad30` | `MCQueryProc2::SetAttributeInfo(MIValue*)` | 20 | Chiama tramite puntatore | — | `MCQueryNode::SetCorrAttr()` |
| `805aad44` | `MCRIDIter::MCRIDIter(MCDBMgr*, MSTTableInfo*, MSTPhyField**, long, MSTPhyField**, long)` | 140 | Dati: `_ZTV9MCRIDIter` | `MCTableIter::MCTableIter(MCDBMgr*, MSTT…` | — |
| `805aadd0` | `MCRIDIter::MCRIDIter(MCDBMgr*, MSTTableInfo*, MSTPhyField**, long, MSTPhyField**, long)` | 140 | Dati: `_ZTV9MCRIDIter` | `MCTableIter::MCTableIter(MCDBMgr*, MSTT…` | `MCBulk::createIterator(MSTIndexInfo*, M…`, `MCQPTable::BuildPlan(MIIterator**)` |
| `805aae5c` | `MCRIDIter::SetCondition(long, MSTFOffset*, long)` | 60 |  | — | `MCBulk::deletePlanIncrMerge(MSTIndexInf…`, `MCBulk::deletePlanIncrBasic(MSTIndexInf…`, `MCBulk::insertPlanIncrMerge(MSTIndexInf…`, `MCBulk::insertPlanIncrBasic(MSTIndexInf…`, `MCBulk::insertPlanRebuild(MSTIndexInfo*)` +1 |
| `805aae98` | `MCRIDIter::WhoAmI()` | 8 | Restituisce sempre 4 | — | in tabella: `_ZTV9MCRIDIter` |
| `805aaea0` | `MCRIDIter::Preload(long)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV9MCRIDIter` |
| `805aaea8` | `MCRIDIter::Reload(MSTFOffset*, long, MSTValue*, long*)` | 208 |  | `MCCatalogMgr::GetTableInfo(long, MSTTab…` | in tabella: `_ZTV9MCRIDIter` |
| `805aaf78` | `MCRIDIter::loadDataFullScan(MSTFOffset*, MSTHeapFileIterInfo*)` | 328 |  | `MCHeapFile::GetRec(MSTHeapFileIterInfo*…` | `MCRIDIter::loadData(MSTFOffset*, MSTHea…` |
| `805ab0c0` | `MCRIDIter::getMatchedRec()` | 36 | Breve; unica chiamata a `_M_DbgPrint` | `_M_DbgPrint` | `MCRIDIter::loadDataUpdate(MSTFOffset*, …`, `MCRIDIter::loadDataSelect(MSTFOffset*, …`, `MCRIDIter::loadDataPartialScan(MSTFOffs…` |
| `805ab0e4` | `MCRIDIter::loadDataUpdate(MSTFOffset*, MSTHeapFileIterInfo*)` | 320 |  | `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCHeapFile::FindRec(MSTTableInfo*, MSTF…`, `MCRIDIter::getMatchedRec()` | `MCRIDIter::loadData(MSTFOffset*, MSTHea…` |
| `805ab224` | `MCRIDIter::loadDataSelect(MSTFOffset*, MSTHeapFileIterInfo*)` | 296 |  | `MCHeapFile::FindRec(MSTTableInfo*, MSTF…`, `MCRIDIter::getMatchedRec()` | `MCRIDIter::loadData(MSTFOffset*, MSTHea…` |
| `805ab34c` | `MCRIDIter::loadDataPartialScan(MSTFOffset*, MSTHeapFileIterInfo*)` | 488 |  | `MCHeapFile::GetRec(MSTHeapFileIterInfo*…`, `MCHeapFile::SetIter(MSTHeapFileIterInfo…`, `MCRIDIter::getMatchedRec()`, `MCHeapFile::FindRec(MSTTableInfo*, MSTF…` | `MCRIDIter::loadData(MSTFOffset*, MSTHea…` |
| `805ab534` | `MCRIDIter::loadData(MSTFOffset*, MSTHeapFileIterInfo*)` | 152 |  | `MCRIDIter::loadDataFullScan(MSTFOffset*…`, `MCRIDIter::loadDataUpdate(MSTFOffset*, …`, `MCRIDIter::loadDataPartialScan(MSTFOffs…`, `MCRIDIter::loadDataSelect(MSTFOffset*, …` | `MCRIDIter::GetData(long, MSTFOffset*, M…` |
| `805ab5cc` | `MCRIDIter::GetData(long, MSTFOffset*, MSTValue***, short*, bool, long*, short, MSTFOffset**)` | 476 | Chiama tramite puntatore | `MCHeapFile::FindRec(MSTTableInfo*, MSTF…`, `MCRIDIter::loadData(MSTFOffset*, MSTHea…` | in tabella: `_ZTV9MCRIDIter` |
| `805ab7a8` | `MCRIDIter::Open()` | 876 | Chiama tramite puntatore | `operator new[](unsigned long)`, `operator delete[](void*)` | in tabella: `_ZTV9MCRIDIter` |
| `805abb14` | `MCRIDIter::Close()` | 180 | Chiama tramite puntatore | `operator delete[](void*)` | in tabella: `_ZTV9MCRIDIter` |
| `805abbc8` | `MCRIDIter::GetCnt()` | 8 |  | — | in tabella: `_ZTV9MCRIDIter` |
| `805abbd0` | `MCRIDIter::GetPosition(void*, long*)` | 28 |  | — | in tabella: `_ZTV9MCRIDIter` |
| `805abbec` | `MCRIDIter::SetPosition(void*, long, bool*)` | 16 |  | — | in tabella: `_ZTV9MCRIDIter` |
| `805abbfc` | `MCRange::getPriority(long, long)` | 128 | Chiama tramite puntatore | — | `MCRange::compareMaxMax(MCCond*, MCCond*)`, `MCRange::compareMinMin(MCCond*, MCCond*)`, `MCRange::compareMinMax(MCCond*, MCCond*)` |
| `805abc7c` | `MCRange::compareMaxMax(MCCond*, MCCond*)` | 384 | Chiama tramite puntatore | `MCRange::getPriority(long, long)` | `MCRange::doUnion()`, `MCRange::doIntersect()` |
| `805abdfc` | `MCRange::compareMinMin(MCCond*, MCCond*)` | 180 | Chiama tramite puntatore | `MCRange::getPriority(long, long)` | `MCRange::doUnion()`, `MCRange::doIntersect()` |
| `805abeb0` | `MCRange::MCRange()` | 104 |  | `operator new(unsigned long)` | — |
| `805abf18` | `MCRange::MCRange()` | 104 |  | `operator new(unsigned long)` | `MCBTreeIter::buildKeyRanges()`, `MCRange::Build(MCCond*)` |
| `805abf80` | `MCRange::~MCRange()` | 208 |  | `operator delete(void*)` | — |
| `805ac050` | `MCRange::~MCRange()` | 208 |  | `operator delete(void*)` | `MCBTreeIter::~MCBTreeIter()`, `MCBTreeIter::~MCBTreeIter()`, `MCBTreeIter::~MCBTreeIter()`, `MCBTreeIter::buildKeyRanges()`, `MCRange::Build(MCCond*)` |
| `805ac120` | `MCRange::addToList(MCCond*)` | 324 | Chiama tramite puntatore | `operator new(unsigned long)`, `operator delete(void*)` | `MCRange::Build(MCCond*)` |
| `805ac264` | `MCRange::Reverse()` | 400 |  | `operator new(unsigned long)`, `operator delete(void*)` | `MCBTreeIter::buildKeyRanges()` |
| `805ac3f4` | `MCRange::addToList(MCCond*, MCCond*)` | 236 |  | `operator new(unsigned long)` | `MCRange::doUnion()`, `MCRange::doIntersect()` |
| `805ac4e0` | `MCRange::compareMinMax(MCCond*, MCCond*)` | 152 | Chiama tramite puntatore | `MCRange::getPriority(long, long)` | `MCRange::doUnion()`, `MCRange::doIntersect()` |
| `805ac578` | `MCRange::doUnion()` | 876 |  | `MCRange::compareMinMin(MCCond*, MCCond*)`, `MCRange::compareMaxMax(MCCond*, MCCond*)`, `MCRange::compareMinMax(MCCond*, MCCond*)`, `MCRange::addToList(MCCond*, MCCond*)` | `MCRange::Build(MCCond*)` |
| `805ac8e4` | `MCRange::doIntersect()` | 516 |  | `MCRange::compareMinMin(MCCond*, MCCond*)`, `MCRange::compareMaxMax(MCCond*, MCCond*)`, `MCRange::compareMinMax(MCCond*, MCCond*)`, `MCRange::addToList(MCCond*, MCCond*)` | `MCBTreeIter::buildKeyRanges()`, `MCRange::Build(MCCond*)` |
| `805acae8` | `MCRange::Build(MCCond*)` | 328 |  | `operator new(unsigned long)`, `MCRange::MCRange()`, `MCRange::doUnion()`, `MCRange::addToList(MCCond*)`, `MCRange::~MCRange()` +2 | `MCBTreeIter::buildKeyRanges()` |
| `805acc30` | `MCRecordSet::checkMoveResult(long, long)` | 184 |  | — | `MCRecordSet::MoveCurrent(bool)`, `MCRecordSet::MoveNext(bool)`, `MCRecordSet::MovePrev(bool)`, `MCRecordSet::MoveFirst(bool)`, `MCRecordSet::MoveLast(bool)` +5 |
| `805acce8` | `MCRecordSet::MoveCurrent(bool)` | 376 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805ace60` | `MCRecordSet::MoveNext(bool)` | 464 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805ad030` | `MCRecordSet::MovePrev(bool)` | 464 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805ad200` | `MCRecordSet::MoveFirst(bool)` | 356 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805ad364` | `MCRecordSet::MoveLast(bool)` | 356 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805ad4c8` | `MCRecordSet::GetLob(int, void*, int*, int)` | 232 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805ad5b0` | `MCRecordSet::del_pstValues()` | 128 |  | `operator delete[](void*)` | `MCRecordSet::init()` |
| `805ad630` | `MCRecordSet::init()` | 292 |  | `MCRecordSet::del_pstValues()`, `operator delete[](void*)` | `MCRecordSet::~MCRecordSet()`, `MCRecordSet::~MCRecordSet()`, `MCRecordSet::~MCRecordSet()`, `MCRecordSet::MCRecordSet(MIDB*, MICurso…`, `MCRecordSet::MCRecordSet(MIDB*, MICurso…` |
| `805ad754` | `MCRecordSet::~MCRecordSet()` | 244 | Dati: `_ZTV11MCRecordSet`, `_ZTV11MIRecordSet` | `MCRecordSet::init()`, `operator delete(void*)`, `MCParseData::~MCParseData()` | in tabella: `_ZTV11MCRecordSet` |
| `805ad848` | `MCRecordSet::~MCRecordSet()` | 236 | Dati: `_ZTV11MCRecordSet`, `_ZTV11MIRecordSet` | `MCRecordSet::init()`, `MCParseData::~MCParseData()`, `operator delete(void*)` | in tabella: `_ZTV11MCRecordSet` |
| `805ad934` | `MCRecordSet::~MCRecordSet()` | 236 | Dati: `_ZTV11MCRecordSet`, `_ZTV11MIRecordSet` | `MCRecordSet::init()`, `MCParseData::~MCParseData()`, `operator delete(void*)` | — |
| `805ada20` | `MCRecordSet::MCRecordSet(MIDB*, MICursor*, MCParseData*)` | 120 | Dati: `_ZTV11MCRecordSet` | `MCRecordSet::init()` | `MCDBMgr::doSelect(MCParseData*, MIRecor…` |
| `805ada98` | `MCRecordSet::MCRecordSet(MIDB*, MICursor*, MCParseData*)` | 120 | Dati: `_ZTV11MCRecordSet` | `MCRecordSet::init()` | — |
| `805adb10` | `MCRecordSet::MoveToKey(MSTValue**, short*)` | 76 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805adb5c` | `MCRecordSet::MoveToEnt(MSTValue**, MSTFOffset*, short*)` | 432 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)` | in tabella: `_ZTV11MCRecordSet` |
| `805add0c` | `MCRecordSet::GetCnt()` | 40 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805add34` | `MCRecordSet::GetEntryCntOnKey()` | 88 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805add8c` | `MCRecordSet::SetDistinctMode(bool)` | 72 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805addd4` | `MCRecordSet::initSetFieldValue()` | 300 |  | `MCQueryTree::ConvertNameToID(char const…`, `MCQueryTree::GetTableInfo(long, MSTTabl…`, `MCQueryTree::GetFieldProperty(long, lon…`, `operator delete[](void*)` | `MCRecordSet::Init()`, `MCRecordSet::UpdateCurrentRec()`, `MCRecordSet::InsertRec()` |
| `805adf00` | `MCRecordSet::Init()` | 936 | Chiama tramite puntatore | `M_Memset(void*, int, unsigned long)`, `operator new[](unsigned long)`, `MCRecordSet::checkMoveResult(long, long)`, `M_Memcpy(void*, void const*, unsigned l…`, `MCQueryTree::GetTableInfo(long, MSTTabl…` +2 | `MCDBMgr::doSelect(MCParseData*, MIRecor…` |
| `805ae2a8` | `MCRecordSet::SetField(char const*, void*, long)` | 840 | Chiama tramite puntatore | `M_Memset(void*, int, unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…`, `operator new[](unsigned long)`, `M_ConvertStr2Time(long*, void*, long)` | in tabella: `_ZTV11MCRecordSet` |
| `805ae5f0` | `MCRecordSet::DeleteCurrentRec()` | 192 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)` | in tabella: `_ZTV11MCRecordSet` |
| `805ae6b0` | `MCRecordSet::UpdateCurrentRec()` | 752 | Chiama tramite puntatore | `MCRecordSet::initSetFieldValue()`, `MCQueryTree::ConvertNameToID(char const…`, `MCQueryTree::GetTableInfo(long, MSTTabl…`, `MCQueryTree::GetFieldProperty(long, lon…`, `operator delete[](void*)` +2 | in tabella: `_ZTV11MCRecordSet` |
| `805ae9a0` | `MCRecordSet::SetInsertTarget(char const*)` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805ae9b4` | `MCRecordSet::InsertRec()` | 304 | Chiama tramite puntatore | `MCRecordSet::initSetFieldValue()` | in tabella: `_ZTV11MCRecordSet` |
| `805aeae4` | `MCRecordSet::BindField(long, void*, long*)` | 96 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `805aeb44` | `MCRecordSet::GetCurrentKey(MSTValue**, MSTFOffset*)` | 164 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805aebe8` | `MCRecordSet::GetPosition(void*, long*)` | 184 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCRecordSet` |
| `805aeca0` | `MCRecordSet::SetPosition(void*, long)` | 144 | Chiama tramite puntatore | `MCRecordSet::checkMoveResult(long, long)` | in tabella: `_ZTV11MCRecordSet` |
| `805aed30` | `MCRecordSet::GetInt8(long, signed char*)` | 212 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805aee04` | `MCRecordSet::GetInt16(long, short*)` | 212 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805aeed8` | `MCRecordSet::GetInt32(long, long*)` | 212 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805aefac` | `MCRecordSet::GetInt64(long, long long*)` | 232 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af094` | `MCRecordSet::GetUint8(long, unsigned char*)` | 212 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af168` | `MCRecordSet::GetUint16(long, unsigned short*)` | 212 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af23c` | `MCRecordSet::GetUint32(long, unsigned long*)` | 212 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af310` | `MCRecordSet::GetUint64(long, unsigned long long*)` | 232 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af3f8` | `MCRecordSet::GetFloat(long, float*)` | 216 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af4d0` | `MCRecordSet::GetDouble(long, double*)` | 224 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af5b0` | `MCRecordSet::GetDateTime(long, long long*)` | 232 |  | `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af698` | `MCRecordSet::GetStr(long, void*, long*)` | 208 |  | `M_Memset(void*, int, unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | in tabella: `_ZTV11MCRecordSet` |
| `805af768` | `MCRecordSet::GetExp()` | 24 |  | — | — |
| `805af780` | `MCDBMgr::initVar()` | 36 |  | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()` |
| `805af7a4` | `MCDBMgr::deallocParseData()` | 96 |  | `MCParseData::~MCParseData()`, `operator delete(void*)` | `MCDBMgr::initParseData()`, `MCDBMgr::execSQL(char const*, MIStateme…` |
| `805af804` | `MCDBMgr::initParseData()` | 8 | Breve; unica chiamata a `MCDBMgr::deallocParseData()` | `MCDBMgr::deallocParseData()` | — |
| `805af80c` | `MCDBMgr::init()` | 56 | Chiama tramite puntatore | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()`, `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()` +1 |
| `805af844` | `MCDBMgr::execSQL(char const*, MIStatement**)` | 336 | Dati: `g_pQueryInternal` | `MCDBMgr::init()`, `operator new(unsigned long)`, `MCParseData::MCParseData()`, `parseSQL`, `MCStatement::MCStatement(MCDBMgr*, MCPa…` +2 | `MCDBMgr::Prepare(char const*, MIStateme…`, `MCDBMgr::Exec(char const*, MIRecordSet*…` |
| `805af994` | `MCDBMgr::Prepare(char const*, MIStatement**)` | 8 | Breve; unica chiamata a `MCDBMgr::execSQL(char const*, MIStatement**)` | `MCDBMgr::execSQL(char const*, MIStateme…` | in tabella: `_ZTV7MCDBMgr` |
| `805af99c` | `MCDBMgr::SetCursorType(long)` | 24 |  | — | in tabella: `_ZTV7MCDBMgr` |
| `805af9b4` | `MCDBMgr::Exec(char const*, MIRecordSet**, bool)` | 116 | Chiama tramite puntatore | `MCDBMgr::execSQL(char const*, MIStateme…` | in tabella: `_ZTV7MCDBMgr` |
| `805afa28` | `MCDBMgr::clause_ORDERBY_cols()` | 608 |  | `operator new[](unsigned long)`, `operator delete(void*)` | `MCDBMgr::BuildExp()` |
| `805afc88` | `MCDBMgr::clause_GroupBy_cols()` | 376 |  | `operator new[](unsigned long)`, `operator delete(void*)` | `MCDBMgr::BuildExp()` |
| `805afe00` | `MCDBMgr::clause_SELECT_cols()` | 1484 | Dati: `_ZTV7MCField` | `operator new[](unsigned long)`, `operator delete(void*)`, `MCQueryTree::GetTableInfo(long, MSTTabl…`, `operator new(unsigned long)`, `MCQueryTree::GetFieldProperty(long, lon…` | `MCDBMgr::BuildExp()` |
| `805b03cc` | `MCDBMgr::clause_FROM_tables()` | 868 | Chiama tramite puntatore | `operator new[](unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…`, `M_Memset(void*, int, unsigned long)`, `MCCatalogMgr::GetExtTableID(long, long*)`, `M_Strncpy(char*, char const*, unsigned …` +1 | `MCDBMgr::BuildExp()` |
| `805b0730` | `MCDBMgr::BuildExp()` | 248 |  | `MCDBMgr::clause_FROM_tables()`, `MCDBMgr::clause_SELECT_cols()`, `MCDBMgr::clause_ORDERBY_cols()`, `MCDBMgr::clause_GroupBy_cols()`, `MCQueryNode::SetParseTreeInfo(bool)` | `MCDBMgr::UpdateRecord()`, `MCDBMgr::DeleteRecord()`, `MCDBMgr::Select()` |
| `805b0828` | `MCDBMgr::AddOrder(char*, long)` | 428 |  | `operator new(unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Strncpy(char*, char const*, unsigned …` | `addOrder` |
| `805b09d4` | `MCDBMgr::splitColName(char*, char*, char*)` | 204 |  | `M_Strlen(char const*)`, `M_Strncpy(char*, char const*, unsigned …` | `MCDBMgr::getFieldInfo2(char*, long*, lo…`, `MCDBMgr::getFieldInfo3(char*, long*, lo…`, `MCDBMgr::getFieldInfo(char*, MSTFieldPr…`, `MCDBMgr::findAliasField(char*, MIValue*…` |
| `805b0aa0` | `MCDBMgr::getFieldInfo2(char*, long*, long*, MSTFieldProperty**)` | 856 | Chiama tramite puntatore | `MCDBMgr::splitColName(char*, char*, cha…`, `M_Strcmp(char const*, char const*)`, `MCCatalogMgr::ConvertNameToID2(long, ch…` | — |
| `805b0df8` | `MCDBMgr::getFieldInfo3(char*, long*, long*, MSTFieldProperty**)` | 776 | Chiama tramite puntatore | `MCDBMgr::splitColName(char*, char*, cha…`, `M_Strcmp(char const*, char const*)`, `MCQueryTree::ConvertNameToID(long, char…`, `MCQueryTree::GetFieldProperty(long, lon…` | `MCDBMgr::check_Func_ID(MIValue**)` |
| `805b1100` | `MCDBMgr::getFieldInfo(char*, MSTFieldProperty**)` | 472 | Chiama tramite puntatore | `MCDBMgr::splitColName(char*, char*, cha…` | — |
| `805b12d8` | `MCDBMgr::addAllColumnsInTable(char*)` | 284 | Testi: `%s.%s` | `M_SPrint(char*, char const*, ...)`, `MCCatalogMgr::GetExtTableID(long, long*)` | `MCDBMgr::AddTable(char*)` |
| `805b13f4` | `MCDBMgr::addTable(char const*)` | 264 | Chiama tramite puntatore | `operator new(unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Strncpy(char*, char const*, unsigned …` | `MCDBMgr::AddTable(char*)`, `MCDBMgr::CreateTable(char const*, bool)`, `MCDBMgr::InsertRecord(char const*)`, `MCDBMgr::CreateIndex(char const*, char …`, `MCDBMgr::CreateVTable(char const*)` |
| `805b14fc` | `MCDBMgr::AddTable(char*)` | 244 |  | `MCDBMgr::addTable(char const*)`, `M_Strcmp(char const*, char const*)`, `MCDBMgr::addAllColumnsInTable(char*)` | `addTable` |
| `805b15f0` | `MCDBMgr::AddHintIndex(char*)` | 28 | Breve; unica chiamata a `M_Strncpy(char*, char const*, unsigned long)` | `M_Strncpy(char*, char const*, unsigned …` | `addHintIndex` |
| `805b160c` | `MCDBMgr::EnableDistinct()` | 28 |  | — | `enableDistinct` |
| `805b1628` | `MCDBMgr::DisableOptimizer()` | 24 |  | — | `disableOptimizer` |
| `805b1640` | `MCDBMgr::CreateTable(char const*, bool)` | 204 |  | `operator delete(void*)`, `MCDBMgr::addTable(char const*)` | `createTable` |
| `805b170c` | `MCDBMgr::getTableName(MCParseData*)` | 52 |  | — | `MCDBMgr::doCreateVTable(MCParseData*)`, `MCDBMgr::doCreateIndex(MCParseData*)`, `MCDBMgr::doInsert(MCParseData*)`, `MCDBMgr::doCreateTable(MCParseData*)` |
| `805b1740` | `MCDBMgr::doCreateIndex(MCParseData*)` | 408 | Chiama tramite puntatore | `MCDBMgr::getTableName(MCParseData*)`, `memset`, `M_Memcpy(void*, void const*, unsigned l…` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b18d8` | `MCDBMgr::doInsert(MCParseData*)` | 636 | Chiama tramite puntatore | `MCDBMgr::getTableName(MCParseData*)` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b1b54` | `MCDBMgr::doCreateTable(MCParseData*)` | 292 | Chiama tramite puntatore | `MCDBMgr::getTableName(MCParseData*)`, `M_Strncpy(char*, char const*, unsigned …` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b1c78` | `MCDBMgr::AddColumnSchema(char const*, long, long, long)` | 468 | Chiama tramite puntatore | `operator new(unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Strncpy(char*, char const*, unsigned …` | `addFieldSchema` |
| `805b1e4c` | `MCDBMgr::check_ValueType(MIValue*, MSTFieldProperty*)` | 492 | Chiama tramite puntatore | — | `MCDBMgr::UpdateRecord()` |
| `805b2038` | `MCDBMgr::checkLobField()` | 1524 | Chiama tramite puntatore | `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…`, `operator delete[](void*)` | `MCDBMgr::UpdateRecord()`, `MCDBMgr::InsertRecord(char const*)` |
| `805b262c` | `MCDBMgr::UpdateRecord()` | 300 |  | `MCDBMgr::BuildExp()`, `MCQueryNode::SetFieldInfo(MIValue**, bo…`, `MCDBMgr::check_ValueType(MIValue*, MSTF…`, `MCDBMgr::checkLobField()` | `updateRecord` |
| `805b2758` | `MCDBMgr::DeleteRecord()` | 92 |  | `MCDBMgr::BuildExp()` | `deleteRecord` |
| `805b27b4` | `MCDBMgr::InsertRecord(char const*)` | 668 | Chiama tramite puntatore | `MCDBMgr::addTable(char const*)`, `MCDBMgr::checkLobField()` | `insertRecord` |
| `805b2a50` | `MCDBMgr::doUpdate(MCParseData*)` | 1968 | Dati: `_ZTV7MCTable` | `operator delete(void*)`, `operator delete[](void*)`, `operator new[](unsigned long)`, `MCDBMgr::CreateCursor(MCQueryTree*, lon…`, `MCTBLMgr::UpdateRecWithCond(long, long,…` +6 | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b3200` | `MCDBMgr::doDelete(MCParseData*)` | 96 |  | `MCDBMgr::DeleteRecWithCond(MCQueryTree*)` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b3260` | `MCDBMgr::BindField(long, void*, long)` | 28 | Chiama tramite puntatore | — | in tabella: `_ZTV7MCDBMgr` |
| `805b327c` | `MCDBMgr::Select()` | 92 |  | `MCDBMgr::BuildExp()` | `buildSelect` |
| `805b32d8` | `MCDBMgr::PutError(char*)` | 8 | Breve; unica chiamata a `M_Print(char const*, ...)` | `M_Print(char const*, ...)` | — |
| `805b32e0` | `MCDBMgr::doSelect(MCParseData*, MIRecordSet**, long, bool)` | 388 | Chiama tramite puntatore | `MCDBMgr::CreateCursor(MCQueryTree*, lon…`, `operator new(unsigned long)`, `MCRecordSet::MCRecordSet(MIDB*, MICurso…`, `MCParseData::~MCParseData()`, `operator delete(void*)` +1 | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b3464` | `MCDBMgr::CreateIndex(char const*, char const*, bool, long)` | 260 |  | `operator delete(void*)`, `MCDBMgr::addTable(char const*)`, `M_Memset(void*, int, unsigned long)`, `M_Strcpy(char*, char const*)` | `createIndex` |
| `805b3568` | `MCDBMgr::PrepareDropIndex(char const*, char const*)` | 88 |  | `M_Strcpy(char*, char const*)` | `dropIndex` |
| `805b35c0` | `MCDBMgr::PrepareDropTable(char const*)` | 60 |  | `M_Strcpy(char*, char const*)` | `dropTable` |
| `805b35fc` | `MCDBMgr::PrepareTruncateTable(char const*)` | 60 |  | `M_Strcpy(char*, char const*)` | `truncateTable` |
| `805b3638` | `MCDBMgr::PrepareBeginTxn()` | 24 |  | — | `beginTxn` |
| `805b3650` | `MCDBMgr::PrepareCommitTxn()` | 24 |  | — | `commitTxn` |
| `805b3668` | `MCDBMgr::PrepareAbortTxn()` | 24 |  | — | `abortTxn` |
| `805b3680` | `MCDBMgr::PrepareBeginBulk(long, char const*, long)` | 88 |  | `M_Strcpy(char*, char const*)` | `beginBulk` |
| `805b36d8` | `MCDBMgr::PrepareEndBulk(char const*)` | 88 |  | `M_Strcpy(char*, char const*)`, `M_Memset(void*, int, unsigned long)` | `endBulk` |
| `805b3730` | `MCDBMgr::PrepareSetCollateFunc(char const*, char const*, short)` | 112 |  | `M_Strcpy(char*, char const*)` | `setCollateFunc` |
| `805b37a0` | `MCDBMgr::CreateVTable(char const*)` | 184 |  | `operator delete(void*)`, `MCDBMgr::addTable(char const*)` | `createVTable` |
| `805b3858` | `MCDBMgr::PrepareDropVTable(char const*)` | 60 |  | `M_Strcpy(char*, char const*)` | `dropVTable` |
| `805b3894` | `MCDBMgr::DropVTable(char const*)` | 16 | Breve; unica chiamata a `MCCatalogMgr::DelVTable(char const*)` | `MCCatalogMgr::DelVTable(char const*)` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805b38a4` | `MCDBMgr::DoExec(MIStatement*, MIRecordSet**, bool)` | 1384 | Chiama tramite puntatore | `MCStatement::CheckBind()`, `MCDBMgr::doSelect(MCParseData*, MIRecor…`, `MCDBMgr::doInsert(MCParseData*)`, `MCDBMgr::doUpdate(MCParseData*)`, `MCDBMgr::doDelete(MCParseData*)` +5 | `MCDBMgr::Exec(MIRecordSet**, bool)`, `MCStatement::Exec(MIRecordSet**, bool)` |
| `805b3e0c` | `MCDBMgr::Exec(MIRecordSet**, bool)` | 28 | Breve; unica chiamata a `MCDBMgr::DoExec(MIStatement*, MIRecordSet**, bool)` | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` | in tabella: `_ZTV7MCDBMgr` |
| `805b3e28` | `MCDBMgr::PrepareLinkTable(char const*, char const*, long)` | 108 |  | `M_Strcpy(char*, char const*)` | `linkTable` |
| `805b3e94` | `MCDBMgr::PrepareUnlinkTable(char const*, char const*)` | 88 |  | `M_Strcpy(char*, char const*)` | `unlinkTable` |
| `805b3eec` | `MCDBMgr::Finalize(MIRecordSet**)` | 88 | Chiama tramite puntatore | — | in tabella: `_ZTV7MCDBMgr` |
| `805b3f44` | `MCDBMgr::Finalize(MIStatement**)` | 88 | Chiama tramite puntatore | — | in tabella: `_ZTV7MCDBMgr` |
| `805b3f9c` | `MCDBMgr::Convert_Value_NULL()` | 112 | Dati: `_ZTV7MCValue` | `operator new(unsigned long)` | `convert_Value_NULL` |
| `805b400c` | `MCDBMgr::Convert_Value_Int(long long)` | 164 | Dati: `_ZTV7MCValue` | `operator new(unsigned long)`, `operator new[](unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | `convert_Value_Int` |
| `805b40b0` | `MCDBMgr::Convert_Value_Double(double)` | 164 | Dati: `_ZTV7MCValue` | `operator new(unsigned long)`, `operator new[](unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | `convert_Value_Double` |
| `805b4154` | `MCDBMgr::Convert_Value_Str(char*, long)` | 248 | Dati: `_ZTV7MCValue` | `operator new(unsigned long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | `convert_Value_Str`, `convert_Value_UTF8`, `convert_Value_UTF16` |
| `805b424c` | `MCDBMgr::Convert_Value_Param(char*)` | 268 | Dati: `_ZTV7MCValue` | `operator new(unsigned long)` | `convert_Value_Param` |
| `805b4358` | `MCDBMgr::Convert_Field(char*, void**)` | 248 | Dati: `_ZTV7MCField` | `operator new(unsigned long)`, `M_Strcpy(char*, char const*)`, `M_Strcmp(char const*, char const*)` | `convert_Field` |
| `805b4450` | `MCDBMgr::Convert_Virtual_Field(char*, long, void**)` | 292 | Dati: `_ZTV7MCField` | `operator new(unsigned long)`, `M_Strncpy(char*, char const*, unsigned …` | `convert_Virtual_Field` |
| `805b4574` | `MCDBMgr::convert_UMINUS(void*, MIValue**)` | 452 | Dati: `_ZTV13MCFunc_UMINUS` | `operator new(unsigned long)`, `operator new[](unsigned long)` | `MCDBMgr::Convert_UMINUS(void*, void**)`, `MCDBMgr::Convert_UMINUS_Prj(void*, void…` |
| `805b4738` | `MCDBMgr::Convert_UMINUS(void*, void**)` | 176 | Chiama tramite puntatore | `MCDBMgr::convert_UMINUS(void*, MIValue*…` | `convert_UMINUS` |
| `805b47e8` | `MCDBMgr::convert_Func(void*, long, void*, MIFunction**)` | 636 | Dati: `_ZTV10MCFunc_DIV`, `_ZTV14MCFunc_Compare`, `_ZTV14MCFunc_Logical` +4 | `operator new(unsigned long)`, `operator new[](unsigned long)` | `MCDBMgr::Convert_Func(void*, long, void…`, `MCDBMgr::Convert_Func_Prj(void*, long, …` |
| `805b4a64` | `MCDBMgr::Convert_Func(void*, long, void*, void**)` | 212 | Chiama tramite puntatore | `MCDBMgr::convert_Func(void*, long, void…` | `convert_Func` |
| `805b4b38` | `MCDBMgr::Convert_Now(void**)` | 120 | Dati: `_ZTV10MCFunc_Now` | `operator new(unsigned long)` | `convert_Now` |
| `805b4bb0` | `MCDBMgr::convert_DateCalc(long, long, void*, void*, MIFunction_Datetime**)` | 544 | Dati: `_ZTV7MCValue`, `_ZTV14MCFunc_DateSub`, `_ZTV14MCFunc_DateAdd` | `operator new(unsigned long)`, `operator new[](unsigned long)`, `M_Memcpy(void*, void const*, unsigned l…` | `MCDBMgr::Convert_DateCalc(long, long, v…`, `MCDBMgr::Convert_DateCalc_Prj(long, lon…` |
| `805b4dd0` | `MCDBMgr::Convert_DateCalc(long, long, void*, void*, void**)` | 56 |  | `MCDBMgr::convert_DateCalc(long, long, v…` | `convert_DateCalc` |
| `805b4e08` | `MCDBMgr::convert_DateDiff(void*, void*, void*, MIFunction_Datetime**)` | 332 | Dati: `_ZTV15MCFunc_DateDiff` | `operator new(unsigned long)`, `operator new[](unsigned long)` | `MCDBMgr::Convert_DateDiff(void*, void*,…`, `MCDBMgr::Convert_DateDiff_Prj(void*, vo…` |
| `805b4f54` | `MCDBMgr::Convert_DateDiff(void*, void*, void*, void**)` | 48 | Breve; unica chiamata a `MCDBMgr::convert_DateDiff(void*, void*, void*, MIFunction_D…` | `MCDBMgr::convert_DateDiff(void*, void*,…` | `convert_DateDiff` |
| `805b4f84` | `MCDBMgr::convert_DatePart(void*, void*, MIFunction_Datetime**)` | 288 | Dati: `_ZTV15MCFunc_DatePart` | `operator new(unsigned long)`, `operator new[](unsigned long)` | `MCDBMgr::Convert_DatePart(void*, void*,…`, `MCDBMgr::Convert_DatePart_Prj(void*, vo…` |
| `805b50a4` | `MCDBMgr::Convert_DatePart(void*, void*, void**)` | 52 |  | `MCDBMgr::convert_DatePart(void*, void*,…` | `convert_DatePart` |
| `805b50d8` | `MCDBMgr::convert_DateFormat(void*, void*, MIFunction_Datetime**)` | 292 | Dati: `_ZTV17MCFunc_DateFormat` | `operator new(unsigned long)`, `operator new[](unsigned long)` | `MCDBMgr::Convert_DateFormat(void*, void…`, `MCDBMgr::Convert_DateFormat_Prj(void*, …` |
| `805b51fc` | `MCDBMgr::Convert_DateFormat(void*, void*, void**)` | 52 |  | `MCDBMgr::convert_DateFormat(void*, void…` | `convert_DateFormat` |
| `805b5230` | `MCDBMgr::Convert_UMINUS_Prj(void*, void**)` | 52 |  | `MCDBMgr::convert_UMINUS(void*, MIValue*…` | `convert_UMINUS_Prj` |
| `805b5264` | `MCDBMgr::Convert_Func_Prj(void*, long, void*, void**)` | 48 | Breve; unica chiamata a `MCDBMgr::convert_Func(void*, long, void*, MIFunction**)` | `MCDBMgr::convert_Func(void*, long, void…` | `convert_Func_Prj` |
| `805b5294` | `MCDBMgr::Convert_Now_Prj(void**)` | 96 | Dati: `_ZTV10MCFunc_Now` | `operator new(unsigned long)` | `convert_Now_Prj` |
| `805b52f4` | `MCDBMgr::Convert_DateCalc_Prj(long, long, void*, void*, void**)` | 56 |  | `MCDBMgr::convert_DateCalc(long, long, v…` | `convert_DateCalc_Prj` |
| `805b532c` | `MCDBMgr::Convert_DateDiff_Prj(void*, void*, void*, void**)` | 48 | Breve; unica chiamata a `MCDBMgr::convert_DateDiff(void*, void*, void*, MIFunction_D…` | `MCDBMgr::convert_DateDiff(void*, void*,…` | `convert_DateDiff_Prj` |
| `805b535c` | `MCDBMgr::Convert_DatePart_Prj(void*, void*, void**)` | 52 |  | `MCDBMgr::convert_DatePart(void*, void*,…` | `convert_DatePart_Prj` |
| `805b5390` | `MCDBMgr::Convert_DateFormat_Prj(void*, void*, void**)` | 52 |  | `MCDBMgr::convert_DateFormat(void*, void…` | `convert_DateFormat_Prj` |
| `805b53c4` | `MCDBMgr::convert_Aggregate(long, void*, long, MIFunction_Aggregate**)` | 832 | Dati: `_ZTV20MIFunction_Aggregate`, `_ZTV12MCFunc_COUNT`, `_ZTV10MCFunc_MIN` +3 | `operator new(unsigned long)`, `operator new[](unsigned long)`, `MIFunction_Aggregate::HasField()` | `MCDBMgr::Convert_Aggregate_Prj(long, vo…`, `MCDBMgr::Convert_Aggregate(long, void*,…` |
| `805b5704` | `MCDBMgr::Convert_Aggregate_Prj(long, void*, long, void**)` | 48 | Breve; unica chiamata a `MCDBMgr::convert_Aggregate(long, void*, long, MIFunction_Ag…` | `MCDBMgr::convert_Aggregate(long, void*,…` | `convert_Aggregate_Prj` |
| `805b5734` | `MCDBMgr::Convert_Aggregate(long, void*, long, void**)` | 172 | Chiama tramite puntatore | `MCDBMgr::convert_Aggregate(long, void*,…` | `convert_Aggregate` |
| `805b57e0` | `MCDBMgr::AddWhereConds(void*)` | 24 |  | — | `addWhereConds` |
| `805b57f8` | `MCDBMgr::Convert_PrjField(void*, char*)` | 224 | Chiama tramite puntatore | `operator new(unsigned long)` | `convert_PrjField` |
| `805b58d8` | `MCDBMgr::check_Func_ID(MIValue**)` | 688 | Dati: `_ZTV10MCCorrAttr`, `_ZN8MCQPJoin10GetFieldIDEl`, `_ZTV7MCField` +2 | `MCDBMgr::getFieldInfo3(char*, long*, lo…`, `operator new(unsigned long)`, `M_Strcpy(char*, char const*)` | — |
| `805b5b88` | `MCDBMgr::Convert_Order(void*, long)` | 248 |  | `operator new(unsigned long)`, `M_Memset(void*, int, unsigned long)` | `convert_Order` |
| `805b5c80` | `MCDBMgr::Convert_Group(void*)` | 176 |  | `operator new(unsigned long)` | `convert_Group` |
| `805b5d30` | `MCDBMgr::AddHavingConds(void*)` | 24 |  | — | `addHavingConds` |
| `805b5d48` | `MCDBMgr::AddOnConds(void*)` | 24 |  | — | `addOnConds` |
| `805b5d60` | `MCDBMgr::Convert_SetValue(void*, void*)` | 300 | Chiama tramite puntatore | `operator new(unsigned long)` | `convert_SetValue` |
| `805b5e8c` | `MCDBMgr::Convert_InsertValue(void*)` | 172 |  | `operator new(unsigned long)` | `convert_InsertValue` |
| `805b5f38` | `MCDBMgr::CreateSubQueryObject()` | 304 |  | `operator new(unsigned long)`, `MCQueryNode::MCQueryNode()`, `MCQueryNode::AddChildNode(MCQueryNode*)`, `MCQueryNode::SetParentNode(MCQueryNode*)`, `MCQueryTree::MCQueryTree()` +1 | `MCDBMgr::Convert_Table(char*, void*, ch…`, `createSubQueryObject` |
| `805b6068` | `MCDBMgr::AddSubQuery(void**)` | 252 | Dati: `_ZTV10MCSubQuery`, `_ZTV6MCList` | `operator new(unsigned long)`, `operator new[](unsigned long)`, `MCSubQuery::SetPrjField()` | `addSubQuery` |
| `805b6164` | `MCDBMgr::Convert_List(void*, void*, void**)` | 64 |  | `MCList::AddList(MIValue*)` | `convert_List` |
| `805b61a4` | `MCDBMgr::Create_List(void**)` | 108 | Dati: `_ZTV6MCList` | `operator new(unsigned long)`, `operator new[](unsigned long)` | `create_List` |
| `805b6210` | `MCDBMgr::Convert_Table(char*, void*, char*)` | 640 | Dati: `_ZTV7MCTable` | `operator new(unsigned long)`, `M_Strcpy(char*, char const*)`, `MCQueryTree::SetAliasTable(long, char*,…`, `MCQueryTree::GetTableInfo(long, MSTTabl…`, `MCDBMgr::CreateSubQueryObject()` +1 | `convert_Table` |
| `805b6490` | `MCDBMgr::Convert_AliasName(void*, char*, void**)` | 364 | Chiama tramite puntatore | `MCQueryNode::CheckAliasName(char*)`, `operator new(unsigned long)` | `convert_AliasName` |
| `805b65fc` | `MCDBMgr::findAliasField(char*, MIValue**)` | 288 | Chiama tramite puntatore | `MCDBMgr::splitColName(char*, char*, cha…`, `M_Strcmp(char const*, char const*)` | — |
| `805b671c` | `MCScanner::MCScanner()` | 20 | Dati: `_ZTV9MCScanner` | — | — |
| `805b6730` | `MCScanner::MCScanner()` | 20 | Dati: `_ZTV9MCScanner` | — | `MCSyncTrace::t_CreateDir(char const*, c…` |
| `805b6744` | `MCScanner::~MCScanner()` | 16 | Dati: `_ZTV9MCScanner` | — | — |
| `805b6754` | `MCScanner::~MCScanner()` | 16 | Dati: `_ZTV9MCScanner` | — | in tabella: `_ZTV9MCScanner` |
| `805b6764` | `MCScanner::~MCScanner()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV9MCScanner` | `operator delete(void*)` | in tabella: `_ZTV9MCScanner` |
| `805b6774` | `MCScanner::Destroy()` | 96 |  | `operator delete[](void*)` | `MCSyncTrace::t_DestroyDir(void**)` |
| `805b67d4` | `MCScanner::compare(void const*, void const*)` | 52 |  | `PCString::Diff(char const*, char const*)` | via puntatore: `MCScanner::Create(char const*, char con…` |
| `805b6808` | `MCScanner::downHeap(void*, int, int, int (*)(void const*, void const*), int)` | 320 | Chiama tramite puntatore | `PCMem::Copy(void*, void const*, unsigne…` | `MCScanner::heapSort(void*, int, int, in…` |
| `805b6948` | `MCScanner::heapSort(void*, int, int, int (*)(void const*, void const*))` | 240 |  | `MCScanner::downHeap(void*, int, int, in…`, `PCMem::Copy(void*, void const*, unsigne…` | `MCScanner::Create(char const*, char con…` |
| `805b6a38` | `MCScanner::Create(char const*, char const*)` | 1340 | Dati: `_ZTV11CCDirectory`, `_ZTV8CCDevice`, `_ZTV12CCDispatcher` +1 | `PCString::Copy(char*, char const*, unsi…`, `PCString::Length(char const*)`, `PCString::Copy(char*, char const*)`, `operator new[](unsigned long)`, `CCDirectory::Create(char const*)` +15 | `MCSyncTrace::t_CreateDir(char const*, c…` |
| `805b6f74` | `MCScanner::GetSize()` | 8 |  | — | — |
| `805b6f7c` | `MCScanner::IsEOF()` | 8 |  | — | `MCSyncTrace::t_IsEOF(void*)` |
| `805b6f84` | `MCScanner::IsCreated()` | 8 |  | — | — |
| `805b6f8c` | `MCScanner::GetFileName()` | 56 |  | — | `MCScanner::ReadCurrentFile(MCFile*)`, `MCSyncTrace::t_GetItemName(void*)` |
| `805b6fc4` | `MCScanner::GetFileSize()` | 64 |  | — | `MCSyncTrace::t_GetItemSize(void*)` |
| `805b7004` | `MCScanner::GetFileModifiedTime()` | 28 |  | — | `MCScanner::ReadCurrentFile(MCFile*)` |
| `805b7020` | `MCScanner::GetFileType()` | 28 |  | — | `MCScanner::ReadCurrentFile(MCFile*)` |
| `805b703c` | `MCScanner::MoveNext()` | 88 |  | — | `MCSyncTrace::t_MoveNextItem(void*)` |
| `805b7094` | `MCScanner::ReadCurrentFile(MCFile*)` | 184 |  | `PCString::Copy(char*, char const*)`, `MCScanner::GetFileName()`, `MCScanner::GetFileType()`, `MCScanner::GetFileModifiedTime()` | `MCSyncTrace::t_ReadCurrentItem(void*, M…` |
| `805b714c` | `MCSortIter::MCSortIter(MCDBMgr*, MIIterator*, long, MSTPhyField**, long*, long, MSTPhyField**, long)` | 1228 | Dati: `_ZTV10MCSortIter` | `MIIterator::MIIterator(MCDBMgr*)`, `MCCatalogMgr::GetCollateFunc(long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | — |
| `805b7618` | `MCSortIter::MCSortIter(MCDBMgr*, MIIterator*, long, MSTPhyField**, long*, long, MSTPhyField**, long)` | 1228 | Dati: `_ZTV10MCSortIter` | `MIIterator::MIIterator(MCDBMgr*)`, `MCCatalogMgr::GetCollateFunc(long)`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | `MCBulk::createIterator(MSTIndexInfo*, M…`, `MCQPDistinct::BuildPlan(MIIterator**)`, `MCQPGroupBy::BuildPlan(MIIterator**)`, `MCQPSort::BuildPlan(MIIterator**)` |
| `805b7ae4` | `MCSortIter::~MCSortIter()` | 236 | Dati: `_ZTV10MCSortIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | — |
| `805b7bd0` | `MCSortIter::~MCSortIter()` | 236 | Dati: `_ZTV10MCSortIter`, `_ZTV10MIIterator` | `operator delete[](void*)` | in tabella: `_ZTV10MCSortIter` |
| `805b7cbc` | `MCSortIter::~MCSortIter()` | 244 | Dati: `_ZTV10MCSortIter`, `_ZTV10MIIterator` | `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCSortIter` |
| `805b7db0` | `MCSortIter::initMember()` | 100 |  | — | `MCSortIter::Open()` |
| `805b7e14` | `MCSortIter::Close()` | 492 | Chiama tramite puntatore | `MCBufferMgr::DropTempFile(long)`, `operator delete(void*)`, `operator delete[](void*)` | in tabella: `_ZTV10MCSortIter` |
| `805b8000` | `MCSortIter::getMemData(MSTFOffset*, MSTValue***, long*, long*)` | 332 |  | `M_Memcpy(void*, void const*, unsigned l…` | `MCSortIter::GetData(long, MSTFOffset*, …`, `MCSortIter::PreloadData(MSTFOffset*)` |
| `805b814c` | `MCSortIter::WhoAmI()` | 8 |  | — | in tabella: `_ZTV10MCSortIter` |
| `805b8154` | `MCSortIter::GetRecCnt()` | 36 |  | — | in tabella: `_ZTV10MCSortIter` |
| `805b8178` | `MCSortIter::SetRIDSortFlag()` | 12 |  | — | — |
| `805b8184` | `MCSortIter::SetBulkModeFlag()` | 16 |  | — | `MCBulk::createIterator(MSTIndexInfo*, M…` |
| `805b8194` | `MCSortIter::createRun(MSTRun***, long)` | 360 |  | `operator new(unsigned long)`, `operator new[](unsigned long)`, `operator delete[](void*)` | `MCSortIter::createInitialRuns()` |
| `805b82fc` | `MCSortIter::createMemPage(long)` | 264 |  | `operator new[](unsigned long)`, `operator delete[](void*)` | `MCSortIter::createInitialRuns()` |
| `805b8404` | `MCSortIter::readNextRec(MSTRun*)` | 432 |  | `M_Memcpy(void*, void const*, unsigned l…`, `MCBufferMgr::ReturnPage(long, long)`, `MCBufferMgr::GetPage(long, long, long, …` | `MCSortIter::prepareFinalMerge()`, `MCSortIter::getInstantData(MSTFOffset*,…`, `MCSortIter::merge()` |
| `805b85b4` | `MCSortIter::prepareFinalMerge()` | 136 |  | `MCSortIter::readNextRec(MSTRun*)` | `MCSortIter::externalSort()` |
| `805b863c` | `MCSortIter::compareRun(MSTRun*, MSTRun*)` | 616 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…` | `MCSortIter::findSRRun(MSTRun**, long, l…` |
| `805b88a4` | `MCSortIter::findSRRun(MSTRun**, long, long, MSTRun**)` | 312 |  | `MCSortIter::compareRun(MSTRun*, MSTRun*)` | `MCSortIter::getInstantData(MSTFOffset*,…`, `MCSortIter::merge()` |
| `805b89dc` | `MCSortIter::getInstantData(MSTFOffset*, MSTValue***, long*, long*)` | 524 |  | `MCSortIter::findSRRun(MSTRun**, long, l…`, `M_Memcpy(void*, void const*, unsigned l…`, `MCSortIter::readNextRec(MSTRun*)` | `MCSortIter::GetData(long, MSTFOffset*, …`, `MCSortIter::PreloadData(MSTFOffset*)` |
| `805b8be8` | `MCSortIter::GetData(long, MSTFOffset*, MSTValue***, short*, bool, long*, short, MSTFOffset**)` | 1500 |  | `MCSortIter::getMemData(MSTFOffset*, MST…`, `M_Memcpy(void*, void const*, unsigned l…`, `MCSortIter::getInstantData(MSTFOffset*,…`, `MCBufferMgr::ReturnPage(long, long)`, `MCBufferMgr::GetPage(long, long, long, …` | in tabella: `_ZTV10MCSortIter` |
| `805b91c4` | `MCSortIter::PreloadData(MSTFOffset*)` | 800 |  | `M_Memcpy(void*, void const*, unsigned l…`, `MCSortIter::getMemData(MSTFOffset*, MST…`, `MCSortIter::getInstantData(MSTFOffset*,…`, `MCBufferMgr::ReturnPage(long, long)`, `MCBufferMgr::GetPage(long, long, long, …` | `MCSortIter::Preload(long)` |
| `805b94e4` | `MCSortIter::Preload(long)` | 192 |  | `MCSortIter::PreloadData(MSTFOffset*)` | in tabella: `_ZTV10MCSortIter` |
| `805b95a4` | `MCSortIter::merge()` | 1276 |  | `MCSortIter::readNextRec(MSTRun*)`, `MCSortIter::findSRRun(MSTRun**, long, l…`, `M_Memcpy(void*, void const*, unsigned l…`, `MCBufferMgr::GetPage(long, long, long, …`, `MCBufferMgr::SetPageDirty(long, long, l…` +2 | `MCSortIter::externalSort()` |
| `805b9aa0` | `MCSortIter::hCompare(void const*, void const*)` | 524 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…` | `MCSortIter::downHeap(void*, long, long,…`, `MCSortIter::getMatchRecInPage(char*, lo…`, `MCSortIter::getDataCnt(long*)`, `MCSortIter::SetPosition(void*, long, bo…` |
| `805b9cac` | `MCSortIter::downHeap(void*, long, long, long)` | 336 |  | `M_Memcpy(void*, void const*, unsigned l…`, `MCSortIter::hCompare(void const*, void …` | `MCSortIter::heapSort(void*, long, long)` |
| `805b9dfc` | `MCSortIter::heapSort(void*, long, long)` | 268 |  | `MCSortIter::downHeap(void*, long, long,…`, `M_Memcpy(void*, void const*, unsigned l…` | `MCSortIter::createInitialRuns()` |
| `805b9f08` | `MCSortIter::addNewTableID(long)` | 32 |  | — | `MCSortIter::getTableIDIdx(long, signed …` |
| `805b9f28` | `MCSortIter::getTableIDIdx(long, signed char*)` | 172 |  | `MCSortIter::addNewTableID(long)` | `MCSortIter::createInitialRuns()`, `MCSortIter::Reload(MSTFOffset*, long, M…` |
| `805b9fd4` | `MCSortIter::createInitialRuns()` | 2160 | Chiama tramite puntatore | `MCSortIter::createRun(MSTRun***, long)`, `MCSortIter::createMemPage(long)`, `MCSortIter::getTableIDIdx(long, signed …`, `M_Memcpy(void*, void const*, unsigned l…`, `M_Memset(void*, int, unsigned long)` +7 | `MCSortIter::externalSort()` |
| `805ba844` | `MCSortIter::externalSort()` | 140 |  | `MCSortIter::createInitialRuns()`, `MCSortIter::merge()`, `MCSortIter::prepareFinalMerge()` | `MCSortIter::Open()` |
| `805ba8d0` | `MCSortIter::Open()` | 548 | Chiama tramite puntatore | `MCSortIter::initMember()`, `MCBufferMgr::CreateTempFile(long*)`, `MCSortIter::externalSort()`, `operator new[](unsigned long)`, `M_Memset(void*, int, unsigned long)` | in tabella: `_ZTV10MCSortIter` |
| `805baaf4` | `MCSortIter::Reload(MSTFOffset*, long, MSTValue*, long*)` | 908 | Chiama tramite puntatore | `MCSortIter::getTableIDIdx(long, signed …` | in tabella: `_ZTV10MCSortIter` |
| `805bae80` | `MCSortIter::GetCnt()` | 36 |  | — | in tabella: `_ZTV10MCSortIter` |
| `805baea4` | `MCSortIter::GetBaseFieldMemoryAddr(MIValue*)` | 60 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCSortIter` |
| `805baee0` | `MCSortIter::InitCorrAttrCount()` | 20 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCSortIter` |
| `805baef4` | `MCSortIter::HasCorrAttr()` | 8 |  | — | in tabella: `_ZTV10MCSortIter` |
| `805baefc` | `MCSortIter::GetPrjFieldInfo(MSTPhyField***, MSTValue***)` | 40 |  | — | in tabella: `_ZTV10MCSortIter` |
| `805baf24` | `MCSortIter::InitIteratorStatus(bool)` | 144 | Chiama tramite puntatore | — | in tabella: `_ZTV10MCSortIter` |
| `805bafb4` | `MCSortIter::getRecOffset(char*, long, char**)` | 136 |  | `M_Memcpy(void*, void const*, unsigned l…` | `MCSortIter::getMatchRecInPage(char*, lo…`, `MCSortIter::getDataCnt(long*)` |
| `805bb03c` | `MCSortIter::getMatchRecInPage(char*, long, long, long*)` | 424 |  | `MCSortIter::getRecOffset(char*, long, c…`, `MCSortIter::hCompare(void const*, void …` | `MCSortIter::getDataCnt(long*)` |
| `805bb1e4` | `MCSortIter::getDataCnt(long*)` | 1452 |  | `MCSortIter::getRecOffset(char*, long, c…`, `MCSortIter::hCompare(void const*, void …`, `M_Memcpy(void*, void const*, unsigned l…`, `MCBufferMgr::ReturnPage(long, long)`, `MCBufferMgr::GetPage(long, long, long, …` +1 | `MCSortIter::GetPosition(void*, long*)` |
| `805bb790` | `MCSortIter::GetPosition(void*, long*)` | 372 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCSortIter::getDataCnt(long*)` | in tabella: `_ZTV10MCSortIter` |
| `805bb904` | `MCSortIter::SetPosition(void*, long, bool*)` | 1148 | Chiama tramite puntatore | `M_Memcpy(void*, void const*, unsigned l…`, `MCSortIter::hCompare(void const*, void …` | in tabella: `_ZTV10MCSortIter` |
| `805bbd80` | `MCStatement::MCStatement(MCDBMgr*, MCParseData*)` | 44 | Dati: `_ZTV11MCStatement` | — | — |
| `805bbdac` | `MCStatement::MCStatement(MCDBMgr*, MCParseData*)` | 44 | Dati: `_ZTV11MCStatement` | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()`, `MCDBMgr::execSQL(char const*, MIStateme…` |
| `805bbdd8` | `MCStatement::~MCStatement()` | 128 | Dati: `_ZTV11MIStatement`, `_ZTV11MCStatement` | `MCParseData::~MCParseData()`, `operator delete(void*)` | — |
| `805bbe58` | `MCStatement::~MCStatement()` | 128 | Dati: `_ZTV11MIStatement`, `_ZTV11MCStatement` | `MCParseData::~MCParseData()`, `operator delete(void*)` | in tabella: `_ZTV11MCStatement` |
| `805bbed8` | `MCStatement::~MCStatement()` | 136 | Dati: `_ZTV11MIStatement`, `_ZTV11MCStatement` | `operator delete(void*)`, `MCParseData::~MCParseData()` | in tabella: `_ZTV11MCStatement` |
| `805bbf60` | `MCStatement::init()` | 20 |  | — | `MCStatement::SetParseData(MCParseData*)` |
| `805bbf74` | `MCStatement::SetFlagParseDelete()` | 12 |  | — | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805bbf80` | `MCStatement::SetParseData(MCParseData*)` | 128 |  | `MCStatement::init()`, `MCParseData::~MCParseData()`, `operator delete(void*)` | `MCDBMgr::execSQL(char const*, MIStateme…` |
| `805bc000` | `MCStatement::SetCursorType(long)` | 12 |  | — | in tabella: `_ZTV11MCStatement` |
| `805bc00c` | `MCStatement::CheckBind()` | 52 |  | — | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` |
| `805bc040` | `MCStatement::bind()` | 124 |  | — | `MCStatement::BindParam(long, void*, lon…` |
| `805bc0bc` | `MCStatement::BindParam(long, void*, long)` | 656 | Dati: `_ZZN9MCScanner6CreateEPKcS1_E12__FUNCTION__` | `MCStatement::bind()`, `M_Memcpy(void*, void const*, unsigned l…`, `operator new[](unsigned long)` | in tabella: `_ZTV11MCStatement` |
| `805bc34c` | `MCStatement::Exec(MIRecordSet**, bool)` | 56 |  | `MCDBMgr::DoExec(MIStatement*, MIRecordS…` | in tabella: `_ZTV11MCStatement` |
| `805bc384` | `MCStatement::Finalize(MIRecordSet**)` | 88 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCStatement` |
| `805bc3dc` | `MCSyncTrace::MCSyncTrace()` | 116 | Dati: `_ZTV11MCSyncTrace`, `_ZTV11PCSemaphore`, `_ZTV6CCList` +1 | — | `DCMSync::DCMSync()`, `DCMSync::DCMSync()` |
| `805bc450` | `MCSyncTrace::MCSyncTrace()` | 116 | Dati: `_ZTV11MCSyncTrace`, `_ZTV11PCSemaphore`, `_ZTV6CCList` +1 | — | — |
| `805bc4c4` | `MCSyncTrace::~MCSyncTrace()` | 40 | Dati: `_ZTV11PCSemaphore`, `_ZTV11MCSyncTrace`, `_ZTV7PCMutex` | — | `DCMSync::~DCMSync()`, `DCMSync::~DCMSync()`, `MintUmsSyncTrace::~MintUmsSyncTrace()`, `MintUmsSyncTrace::~MintUmsSyncTrace()` |
| `805bc4ec` | `MCSyncTrace::~MCSyncTrace()` | 40 | Dati: `_ZTV11PCSemaphore`, `_ZTV11MCSyncTrace`, `_ZTV7PCMutex` | — | in tabella: `_ZTV11MCSyncTrace` |
| `805bc514` | `MCSyncTrace::~MCSyncTrace()` | 40 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11PCSemaphore`, `_ZTV11MCSyncTrace`, `_ZTV7PCMutex` | `operator delete(void*)` | in tabella: `_ZTV11MCSyncTrace` |
| `805bc53c` | `MCSyncTrace::Initialize(MCDatabase*, char*, char const*, char const*)` | 224 | Dati: `_ZN11MCSyncTrace13m_pCurTblNameE`, `_ZN11MCSyncTrace5m_pDBE`, `_ZN11MCSyncTrace14m_nNonBlockCntE` +2 | `PCString::Copy(char*, char const*)`, `MCDetect::Initialize()` | `DCMSync::SyncFolder()` |
| `805bc61c` | `MCSyncTrace::Finalize()` | 44 | Breve; unica chiamata a `MCDetect::Finalize()`. Dati: `_ZN11MCSyncTrace5m_pDBE`, `_ZN11MCSyncTrace13m_pCurTblNameE`, `_ZN11MCSyncTrace12m_pFieldNameE` +2 | `MCDetect::Finalize()` | `DCMSync::SyncFolder()` |
| `805bc648` | `MCSyncTrace::isValidOption(unsigned short)` | 152 |  | — | `MCSyncTrace::Create(char const*, char c…` |
| `805bc6e0` | `MCSyncTrace::t_CreateDir(char const*, char const*, void**)` | 100 |  | `operator new(unsigned long)`, `MCScanner::MCScanner()`, `MCScanner::Create(char const*, char con…` | in tabella: `_ZTV11MCSyncTrace` |
| `805bc744` | `MCSyncTrace::t_DestroyDir(void**)` | 88 | Chiama tramite puntatore | `MCScanner::Destroy()` | in tabella: `_ZTV11MCSyncTrace` |
| `805bc79c` | `MCSyncTrace::t_Compare(MCFile*, MCFile*)` | 444 | Chiama tramite puntatore | `PCString::Diff(char const*, char const*)` | in tabella: `_ZTV11MCSyncTrace` |
| `805bc958` | `MCSyncTrace::t_InitProcess()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV11MCSyncTrace`, `_ZTV16MintUmsSyncTrace` |
| `805bc960` | `MCSyncTrace::t_PostProcess(void*)` | 292 | Chiama tramite puntatore | — | `MintUmsSyncTrace::t_PostProcess(void*)` |
| `805bca84` | `MCSyncTrace::t_ReadCurrentItem(void*, MCFile*)` | 12 | Breve; unica chiamata a `MCScanner::ReadCurrentFile(MCFile*)` | `MCScanner::ReadCurrentFile(MCFile*)` | in tabella: `_ZTV11MCSyncTrace` |
| `805bca90` | `MCSyncTrace::t_MoveNextItem(void*)` | 8 | Breve; unica chiamata a `MCScanner::MoveNext()` | `MCScanner::MoveNext()` | in tabella: `_ZTV11MCSyncTrace` |
| `805bca98` | `MCSyncTrace::t_GetItemName(void*)` | 8 | Breve; unica chiamata a `MCScanner::GetFileName()` | `MCScanner::GetFileName()` | in tabella: `_ZTV11MCSyncTrace` |
| `805bcaa0` | `MCSyncTrace::t_GetItemSize(void*)` | 8 | Breve; unica chiamata a `MCScanner::GetFileSize()` | `MCScanner::GetFileSize()` | in tabella: `_ZTV11MCSyncTrace` |
| `805bcaa8` | `MCSyncTrace::t_IsEOF(void*)` | 28 | Breve; unica chiamata a `MCScanner::IsEOF()` | `MCScanner::IsEOF()` | in tabella: `_ZTV11MCSyncTrace` |
| `805bcac4` | `MCSyncTrace::Create(char const*, char const*, unsigned short, MIDBDrv*, char const*)` | 640 | Dati: `_ZN11MCSyncTrace5m_pDBE`, `_ZN11MCSyncTrace14m_nNonBlockCntE`, `_ZN11MCSyncTrace13m_pCurTblNameE` +4 | `MCSyncTrace::isValidOption(unsigned sho…`, `PCString::Copy(char*, char const*)`, `PCString::Length(char const*)`, `PCList::Create()`, `PCList::Add(void const*, int)` +3 | `MintUmsSyncTrace::Create(MCDatabase*, M…` |
| `805bcd44` | `MCSyncTrace::SaveState()` | 28 | Chiama tramite puntatore | — | `DCMSync::SyncFolder()` |
| `805bcd60` | `MCSyncTrace::LoadState(long)` | 188 | Dati: `_ZN11MCSyncTrace12m_pFieldNameE`, `_ZN11MCSyncTrace13m_pCurTblNameE`, `_ZN11MCSyncTrace10m_pIdxNameE` | — | `DCMSync::SyncFolder()` |
| `805bce1c` | `MCSyncTrace::Destroy()` | 248 | Dati: `_ZN11MCSyncTrace14m_nNonBlockCntE` | `PCList::Seek(int, int)`, `PCList::Data()`, `PCList::Delete()`, `PCList::Destroy()`, `operator delete(void*)` | `DCMSync::SyncFolder()` |
| `805bcf14` | `MCSyncTrace::SetExtensions(unsigned short, char const*)` | 8 | Breve; unica chiamata a `MCDetect::SetExtensions(unsigned short, char const*)` | `MCDetect::SetExtensions(unsigned short,…` | `DCMSync::SyncFolder()` |
| `805bcf1c` | `MCSyncTrace::SetMediaType(unsigned short)` | 8 | Breve; unica chiamata a `MCDetect::SetMediaType(unsigned short)` | `MCDetect::SetMediaType(unsigned short)` | `DCMSync::SyncFolder()` |
| `805bcf24` | `MCSyncTrace::SetNonBlockCnt(unsigned short)` | 12 | Imposta `_ZN11MCSyncTrace14m_nNonBlockCntE` | — | — |
| `805bcf30` | `copyFileName(char*, char*)` | 124 |  | `PCString::Length(char const*)`, `PCString::Copy(char*, char const*)` | — |
| `805bcfac` | `MCSyncTrace::compareDirInfoForFileSync(MCFile*, MCFile*)` | 392 | Testi: `%s%s%s`. Dati: `M_PREFIX_LEN` | `PCString::Copy(char*, char const*)`, `PCString::Print(char*, char const*, ...)`, `PCString::Length(char const*)` | `MCSyncTrace::Read(MCFile*)` |
| `805bd134` | `MCSyncTrace::isThisDirChangedInfo(long long, MCFile*)` | 252 | Chiama tramite puntatore | — | `MCSyncTrace::Read(MCFile*)` |
| `805bd230` | `MCSyncTrace::operateOpenOrCloseDir(MCFile*)` | 252 | Testi: `%s%s` | `PCString::Print(char*, char const*, ...)`, `PCList::Seek(int, int)`, `PCList::Add(void const*, int)` | `MCSyncTrace::Read(MCFile*)` |
| `805bd32c` | `MCSyncTrace::compareFileInfo(MCFile*, MCFile*)` | 496 | Testi: `%s%s`. Dati: `M_PREFIX_LEN` | `PCString::Print(char*, char const*, ...)`, `PCString::Copy(char*, char const*)`, `PCString::Length(char const*)` | `MCSyncTrace::Read(MCFile*)` |
| `805bd51c` | `MCSyncTrace::isThisFileChangedInfo(long long, MCFile*)` | 384 | Chiama tramite puntatore | — | `MCSyncTrace::Read(MCFile*)` |
| `805bd69c` | `MCSyncTrace::Read(MCFile*)` | 756 | Dati: `_ZN11MCSyncTrace14m_nNonBlockCntE` | `PCList::Data()`, `PCList::Seek(int, int)`, `PCList::Delete()`, `PCMem::Copy(void*, void const*, unsigne…`, `MCSyncTrace::compareDirInfoForFileSync(…` +4 | `DCMSync::SyncFolder()` |
| `805bd990` | `MCSyncTrace::IsEOF()` | 8 |  | — | — |
| `805bd998` | `_GLOBAL__I__ZN11MCSyncTrace5m_pDBE` | 40 | Breve; unica chiamata a `PCString::Length(char const*)`. Dati: `M_PREFIX_DIR`, `M_PREFIX_LEN` | `PCString::Length(char const*)` | in tabella: `__CTOR_LIST__` |
| `805bd9c0` | `MCTBLMgr::MCTBLMgr()` | 8 | Vuota: non fa nulla | — | — |
| `805bd9c8` | `MCTBLMgr::MCTBLMgr()` | 8 | Vuota: non fa nulla | — | `MCDBMgr::MCDBMgr()`, `MCDBMgr::MCDBMgr()` |
| `805bd9d0` | `MCTBLMgr::~MCTBLMgr()` | 8 | Vuota: non fa nulla | — | — |
| `805bd9d8` | `MCTBLMgr::~MCTBLMgr()` | 8 | Vuota: non fa nulla | — | `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()`, `MCDBMgr::~MCDBMgr()` |
| `805bd9e0` | `MCTBLMgr::Initialize(MCDBMgr*)` | 260 |  | `operator new(unsigned long)`, `MCBulk::MCBulk()`, `MCBulk::Initialize(MCDBMgr*)` | `MCDBMgr::initDB(long (**)(long, long, v…` |
| `805bdae4` | `MCTBLMgr::Finalize()` | 144 |  | `MCBulk::~MCBulk()`, `operator delete(void*)` | `MCDBMgr::CloseDB(bool)`, `MCDBMgr::initDB(long (**)(long, long, v…` |
| `805bdb74` | `MCTBLMgr::GetTable(long, long, bool, bool)` | 204 |  | — | `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCLobMgr::UpdateLobField(long, char con…`, `MCLobMgr::UpdateLobField(long, char con…`, `MCTBLMgr::RemoveTable(long, char const*…`, `MCTBLMgr::CreateIndex(char const*, char…` +8 |
| `805bdc40` | `MCTBLMgr::ReturnTable(long, long, bool, bool)` | 200 |  | — | `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCCursor::Finalize()`, `MCLobMgr::UpdateLobField(long, char con…`, `MCLobMgr::UpdateLobField(long, char con…`, `MCTBLMgr::RemoveTable(long, char const*…` +10 |
| `805bdd08` | `MCTBLMgr::RemoveTable(long, char const*, long)` | 468 |  | `MCTBLMgr::GetTable(long, long, bool, bo…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCCatalogMgr::GetIndexID(char const*, c…`, `MCBTree::Truncate(MSTIndexInfo const*, …`, `MCTBLMgr::ReturnTable(long, long, bool,…` +2 | `MCLobMgr::DropLobInfo(long, char const*)`, `MCLobMgr::TruncateLobInfo(long, char co…`, `MCTBLMgr::TruncateTable(char const*)`, `MCTBLMgr::DropTable(char const*)` |
| `805bdedc` | `MCTBLMgr::CreateIndex(char const*, char const*, char const*, long, bool, long)` | 652 |  | `MCTxnMgr::BeginTxn(long*)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTxnMgr::AbortTxn(long)`, `MCCatalogMgr::IsExtTable(long)`, `MCTBLMgr::GetTable(long, long, bool, bo…` +8 | `MCDBMgr::CreateIndex(char const*, char …` |
| `805be168` | `MCTBLMgr::CreateMultiColumnIndex(char const*, char const*, char (*) [40], long, long*, bool)` | 652 |  | `MCTxnMgr::BeginTxn(long*)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTxnMgr::AbortTxn(long)`, `MCCatalogMgr::IsExtTable(long)`, `MCTBLMgr::GetTable(long, long, bool, bo…` +8 | `MCDBMgr::CreateMultiColumnIndex(char co…` |
| `805be3f4` | `MCTBLMgr::DropIndex(char const*, char const*)` | 744 |  | `MCTxnMgr::BeginTxn(long*)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTxnMgr::AbortTxn(long)`, `MCCatalogMgr::IsExtTable(long)`, `MCTBLMgr::GetTable(long, long, bool, bo…` +8 | `MCDBMgr::DropIndex(char const*, char co…` |
| `805be6dc` | `MCTBLMgr::adjustFields(MSTValue*, MSTTableInfo*, long, long*)` | 492 |  | — | `MCTBLMgr::UpdateRecWithCond(long, long,…`, `MCTBLMgr::InsertRec(long, char const*, …`, `MCTBLMgr::UpdateRec(long, char const*, …` |
| `805be8c8` | `MCTBLMgr::manipKeyOnIndex(long, MSTTableInfo*, MSTValue*, MSTFOffset, long)` | 360 | Chiama tramite puntatore | `MCCatalogMgr::GetIndexID(char const*, c…` | `MCTBLMgr::DeleteRec(long, char const*, …`, `MCTBLMgr::InsertRec(long, char const*, …` |
| `805bea30` | `MCTBLMgr::IsTableInBulkMode(long)` | 52 |  | — | `MCLobMgr::UpdateLobField(long, char con…`, `MCLobMgr::UpdateLobField(long, char con…`, `MCTBLMgr::UpdateRecWithCond(long, long,…`, `MCTBLMgr::DeleteRec(long, char const*, …`, `MCTBLMgr::InsertRec(long, char const*, …` +4 |
| `805bea64` | `MCTBLMgr::SetRecordOffset(MSTTableInfo*, MSTValue*, char*)` | 92 |  | — | `MCLobMgr::UpdateLobField(long, char con…`, `MCLobMgr::UpdateLobField(long, char con…`, `MCTBLMgr::UpdateRecWithCond(long, long,…`, `MCTBLMgr::DeleteRec(long, char const*, …`, `MCTBLMgr::UpdateRec(long, char const*, …` |
| `805beac0` | `MCTBLMgr::getRIDArray(long, MCQueryTree*, MSTFOffset**, long*)` | 728 |  | `MCCursor::MCCursor()`, `MCCursor::Initialize(MCDBMgr*, long, MC…`, `MCCursor::Open()`, `operator new[](unsigned long)`, `MCCursor::GetData(long, MSTFOffset*, MS…` +4 | `MCTBLMgr::UpdateRecWithCond(long, long,…` |
| `805bed98` | `MCTBLMgr::getUpdateIndexPlan(MSTTableInfo*, long*, long, long*, long*, long*, long*)` | 416 |  | `MCCatalogMgr::GetIndexInfo(long, long, …` | `MCTBLMgr::UpdateRecWithCond(long, long,…` |
| `805bef38` | `MCTBLMgr::setUpdateFieldInfo(long, MIValue*)` | 276 | Chiama tramite puntatore | `MCCatalogMgr::ConvertNameToID2(long, ch…` | `MCTBLMgr::UpdateRecWithCond(long, long,…` |
| `805bf04c` | `MCTBLMgr::isContainedFieldLoc(long, long*, long)` | 52 |  | — | `MCTBLMgr::UpdateRecWithCond(long, long,…`, `MCTBLMgr::UpdateRec(long, char const*, …` |
| `805bf080` | `MCTBLMgr::UpdateRecWithCond(long, long, MIValue**, MIValue**, MCQueryTree*)` | 2192 | Chiama tramite puntatore | `MCTBLMgr::IsTableInBulkMode(long)`, `MCTBLMgr::getRIDArray(long, MCQueryTree…`, `MCTBLMgr::GetTable(long, long, bool, bo…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCCatalogMgr::ConvertNameToID2(long, ch…` +14 | `MCDBMgr::doUpdate(MCParseData*)` |
| `805bf910` | `MCTBLMgr::isLobFieldContained(char const*)` | 224 |  | `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCCatalogMgr::GetFieldProperty(long, lo…` | `MCTBLMgr::DeleteRec(long, char const*, …`, `MCTBLMgr::InsertRec(long, char const*, …`, `MCTBLMgr::TruncateTable(char const*)`, `MCTBLMgr::DropTable(char const*)`, `MCTBLMgr::CreateTable(char const*, MSTF…` |
| `805bf9f0` | `MCTBLMgr::DeleteRec(long, char const*, MSTFOffset, bool)` | 1092 |  | `MCTxnMgr::FindTxnID(long)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTBLMgr::IsTableInBulkMode(long)`, `MCTBLMgr::isLobFieldContained(char cons…`, `MCCatalogMgr::GetTableInfo(long, MSTTab…` +13 | `MCCursor::DeleteCurrentRec()`, `MCDBMgr::DeleteRec(char const*, MSTFOff…`, `MCTBLMgr::DoCompaction(char*)` |
| `805bfe34` | `MCTBLMgr::InsertRec(long, char const*, MSTValue*, MSTFOffset*, bool)` | 712 |  | `MCTxnMgr::FindTxnID(long)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTBLMgr::isLobFieldContained(char cons…`, `MCTBLMgr::IsTableInBulkMode(long)`, `MCCatalogMgr::GetTableInfo(long, MSTTab…` +8 | `MCCursor::InsertRec(MSTValue*, MSTFOffs…`, `MCDBMgr::InsertRec(char const*, MSTValu…`, `MCTBLMgr::DoCompaction(char*)` |
| `805c00fc` | `MCTBLMgr::TruncateTable(char const*)` | 332 |  | `MCTxnMgr::BeginTxn(long*)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTBLMgr::isLobFieldContained(char cons…`, `MCTBLMgr::RemoveTable(long, char const*…`, `MCTxnMgr::CommitTxn(long)` +3 | `MCDBMgr::TruncateTable(char const*)` |
| `805c0248` | `MCTBLMgr::DropTable(char const*)` | 464 |  | `MCTxnMgr::BeginTxn(long*)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCCatalogMgr::IsExtTable(long)`, `MCTBLMgr::isLobFieldContained(char cons…`, `MCTBLMgr::RemoveTable(long, char const*…` +6 | `MCDBMgr::DropTable(char const*)` |
| `805c0418` | `MCTBLMgr::CreateTable(char const*, MSTFieldSchema*, long, bool)` | 344 | Testi: `Failed to AbortTxn : rc[%d]` | `MCTxnMgr::BeginTxn(long*)`, `MCCatalogMgr::AddTable(long, char const…`, `MCTBLMgr::isLobFieldContained(char cons…`, `MCLobMgr::CreateLobInfo(long, char cons…`, `MCTxnMgr::CommitTxn(long)` +4 | `MCDBMgr::CreateTable(char const*, long,…` |
| `805c0570` | `MCTBLMgr::UpdateRec(long, char const*, MSTFOffset*, long, char (*) [40], MSTValue*, bool)` | 1380 | Chiama tramite puntatore | `MCTxnMgr::FindTxnID(long)`, `MCCatalogMgr::ConvertNameToID(char cons…`, `MCTBLMgr::IsTableInBulkMode(long)`, `MCCatalogMgr::GetTableInfo(long, MSTTab…`, `MCTBLMgr::SetRecordOffset(MSTTableInfo*…` +9 | `MCCursor::UpdateCurrentRec(long, char (…`, `MCDBMgr::UpdateRec(char const*, MSTFOff…` |
