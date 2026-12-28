# Database degli album: funzioni, parte 8 di 8

[Inizio](../README.md) · [Database degli album](README.md) · [precedente](funzioni-07.md)

## Database: interfaccia SQL e sistema (continua)

105 funzioni, da `8061f2a8` a `80620eec`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8061f2a8` | `MSTCond::~MSTCond()` | 132 |  | `operator delete(void*)` | `MCParseData::initConds(ptrList*)`, `MCQueryProc2::collectJoinConds(ptrList&)`, `MCQueryProc2::optimizeJoinOrder(bool)` |
| `8061f390` | `MCCond::~MCCond()` | 16 | Dati: `_ZTV6MCCond` | — | in tabella: `_ZTV6MCCond` |
| `8061f3a0` | `MCCond::~MCCond()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV6MCCond` |
| `8061f3b0` | `MCCond::SetLeft(void*, void*)` | 8 |  | — | in tabella: `_ZTV13MCLogicalCond`, `_ZTV6MCCond` |
| `8061f3b8` | `MCCond::SetRight(void*)` | 8 |  | — | in tabella: `_ZTV13MCLogicalCond`, `_ZTV6MCCond` |
| `8061f3c0` | `MCCond::SetOperator(long)` | 8 |  | — | in tabella: `_ZTV13MCLogicalCond`, `_ZTV6MCCond` |
| `8061f3c8` | `MCComparisonCond::~MCComparisonCond()` | 24 | Dati: `_ZTV6MCCond` | — | in tabella: `_ZTV16MCComparisonCond` |
| `8061f3e0` | `MCComparisonCond::~MCComparisonCond()` | 24 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV16MCComparisonCond` |
| `8061f3f8` | `MCComparisonCond::SetLeft(void*, void*)` | 160 |  | `MCCatalogMgr::GetCollateFunc(long)` | in tabella: `_ZTV15MCFieldCompCond`, `_ZTV15MCValueCompCond` |
| `8061f498` | `MCComparisonCond::SetRight(void*)` | 8 |  | — | in tabella: `_ZTV15MCValueCompCond`, `_ZTV16MCComparisonCond` |
| `8061f4a0` | `MCComparisonCond::SetOperator(long)` | 8 |  | — | in tabella: `_ZTV14MCListCompCond`, `_ZTV15MCFieldCompCond` |
| `8061f528` | `MIIterator::InitIteratorStatus(bool)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MIIterator` |
| `8061f530` | `MIIterator::InitCorrAttrCount()` | 8 | Vuota: non fa nulla | — | in tabella: `_ZTV10MIIterator`, `_ZTV11MCAliasIter` |
| `8061f538` | `MCRIDIter::~MCRIDIter()` | 40 | Breve; unica chiamata a `MCTableIter::~MCTableIter()`. Dati: `_ZTV9MCRIDIter` | `MCTableIter::~MCTableIter()` | in tabella: `_ZTV9MCRIDIter` |
| `8061f560` | `MCRIDIter::~MCRIDIter()` | 52 | Dati: `_ZTV9MCRIDIter` | `MCTableIter::~MCTableIter()`, `operator delete(void*)` | in tabella: `_ZTV9MCRIDIter` |
| `8061f6f8` | `MIRecordSet::~MIRecordSet()` | 16 | Dati: `_ZTV11MIRecordSet` | — | in tabella: `_ZTV11MIRecordSet` |
| `8061f708` | `MIRecordSet::~MIRecordSet()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV11MIRecordSet` | `operator delete(void*)` | in tabella: `_ZTV11MIRecordSet` |
| `8061f718` | `MCRecordSet::IsBOF()` | 8 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f720` | `MCRecordSet::IsEOF()` | 8 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f728` | `MCRecordSet::GetFieldCnt()` | 16 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f738` | `MCRecordSet::GetFieldType(long)` | 36 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f75c` | `MCRecordSet::GetFieldMaxLength(long)` | 36 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f780` | `MCRecordSet::HasResult()` | 8 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f788` | `MCRecordSet::IsNull()` | 8 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f790` | `MCRecordSet::GetPhysicalRID()` | 8 |  | — | in tabella: `_ZTV11MCRecordSet` |
| `8061f818` | `MIIterator::GetMoveCnt()` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV10MCSortIter`, `_ZTV10MIIterator` |
| `8061f820` | `MIIterator::getPrjFieldMemoryAddr(MIValue*)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV10MCJoinIter`, `_ZTV10MCSortIter` |
| `8061f8a8` | `MCTableIter::GetCnt()` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV11MCTableIter` |
| `8061fa38` | `MIIterator::~MIIterator()` | 16 | Dati: `_ZTV10MIIterator` | — | in tabella: `_ZTV10MIIterator` |
| `8061fa48` | `MIIterator::~MIIterator()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV10MIIterator` | `operator delete(void*)` | in tabella: `_ZTV10MIIterator` |
| `8061fa58` | `MIIterator::GetCnt()` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV10MIIterator` |
| `8061fa60` | `MIIterator::SetPosition(void*, long, bool*)` | 16 |  | — | in tabella: `_ZTV10MIIterator` |
| `8061fa70` | `MIIterator::GetBaseFieldMemoryAddr(MIValue*)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV10MIIterator` |
| `8061fa78` | `MIIterator::GetPrjFieldInfo(MSTPhyField***, MSTValue***)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV10MIIterator` |
| `8061fa80` | `MIIterator::HasCorrAttr()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV10MIIterator` |
| `8061fb78` | `MCLogicalCond::~MCLogicalCond()` | 168 | Dati: `_ZTV13MCLogicalCond`, `_ZTV6MCCond` | — | in tabella: `_ZTV13MCLogicalCond` |
| `8061fc20` | `MCLogicalCond::~MCLogicalCond()` | 176 | Dati: `_ZTV13MCLogicalCond`, `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV13MCLogicalCond` |
| `8061fcd0` | `MCValueCompCond::~MCValueCompCond()` | 24 | Dati: `_ZTV6MCCond` | — | in tabella: `_ZTV15MCValueCompCond` |
| `8061fce8` | `MCValueCompCond::~MCValueCompCond()` | 24 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV15MCValueCompCond` |
| `8061fd00` | `MCFieldCompCond::~MCFieldCompCond()` | 24 | Dati: `_ZTV6MCCond` | — | in tabella: `_ZTV15MCFieldCompCond` |
| `8061fd18` | `MCFieldCompCond::~MCFieldCompCond()` | 24 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV15MCFieldCompCond` |
| `8061fd30` | `MCFieldCompCond::GetKeyCandidate(MSTPhyField**)` | 12 |  | — | in tabella: `_ZTV15MCFieldCompCond` |
| `8061fd3c` | `MCFieldCompCond::SetRight(void*)` | 24 |  | — | in tabella: `_ZTV15MCFieldCompCond` |
| `8061fd54` | `MCFunctionCompCond::~MCFunctionCompCond()` | 24 | Dati: `_ZTV6MCCond` | — | in tabella: `_ZTV18MCFunctionCompCond` |
| `8061fd6c` | `MCFunctionCompCond::~MCFunctionCompCond()` | 24 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV18MCFunctionCompCond` |
| `8061fd84` | `MCFunctionCompCond::SetLeft(void*, void*)` | 44 |  | — | in tabella: `_ZTV18MCFunctionCompCond` |
| `8061fdb0` | `MCFunctionCompCond::SetRight(void*)` | 44 |  | — | in tabella: `_ZTV18MCFunctionCompCond` |
| `8061fddc` | `MCFunctionCompCond::GetKeyCandidate(MSTPhyField**)` | 12 |  | — | in tabella: `_ZTV18MCFunctionCompCond` |
| `8061fde8` | `MCListCompCond::~MCListCompCond()` | 24 | Dati: `_ZTV6MCCond` | — | in tabella: `_ZTV14MCListCompCond` |
| `8061fe00` | `MCListCompCond::~MCListCompCond()` | 24 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV6MCCond` | `operator delete(void*)` | in tabella: `_ZTV14MCListCompCond` |
| `8061fe18` | `MCListCompCond::SetRight(void*)` | 8 |  | — | in tabella: `_ZTV14MCListCompCond` |
| `8061fe20` | `MCListCompCond::GetKeyCandidate(MSTPhyField**)` | 12 |  | — | in tabella: `_ZTV14MCListCompCond` |
| `8061fe88` | `MCQPItem::IsOrdered()` | 8 |  | — | in tabella: `_ZTV11MCQPGroupBy`, `_ZTV12MCQPDistinct` |
| `8061fe90` | `MCQPItem::GetTableCnt()` | 8 | Restituisce sempre 1 | — | in tabella: `_ZTV11MCQPGroupBy`, `_ZTV12MCQPDistinct` |
| `8061fe98` | `MCQPDistinct::GetFieldID(long)` | 36 | Chiama tramite puntatore | — | in tabella: `_ZTV12MCQPDistinct` |
| `8061febc` | `MCQPDistinct::IsLeaf()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV12MCQPDistinct` |
| `8061fec4` | `MCQPDistinct::AddFuncFieldToBaseField(MIValue*)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV12MCQPDistinct` |
| `8061fecc` | `MCQPDistinct::WhoAmI()` | 8 | Restituisce sempre 4 | — | in tabella: `_ZTV12MCQPDistinct` |
| `8061ff30` | `MCQPItem::AddDistinctField(MIValue*, long*)` | 8 | Restituisce sempre -17010 | — | in tabella: `_ZTV11MCQPGroupBy`, `_ZTV8MCQPItem` |
| `8061ff38` | `MCQPGroupBy::GetFieldID(long)` | 36 | Chiama tramite puntatore | — | in tabella: `_ZTV11MCQPGroupBy` |
| `8061ff5c` | `MCQPGroupBy::IsLeaf()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV11MCQPGroupBy` |
| `8061ff64` | `MCQPGroupBy::WhoAmI()` | 8 | Restituisce sempre 3 | — | in tabella: `_ZTV11MCQPGroupBy` |
| `8061ffc8` | `MCQPItem::~MCQPItem()` | 16 | Dati: `_ZTV8MCQPItem` | — | in tabella: `_ZTV8MCQPItem` |
| `8061ffd8` | `MCQPItem::~MCQPItem()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTV8MCQPItem` | `operator delete(void*)` | in tabella: `_ZTV8MCQPItem` |
| `80620040` | `MCQPJoin::GetFieldID(long)` | 68 | Chiama tramite puntatore | — | in tabella: `_ZTV8MCQPJoin` |
| `80620084` | `MCQPJoin::GetFieldIDFromTableID(long, long)` | 152 | Chiama tramite puntatore | — | `MCQPJoin::AddJoinCond(MCCond*)`, `MCQPJoin::AddCond(MCCond*)` |
| `8062011c` | `MCQPJoin::IsLeaf()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV8MCQPJoin` |
| `80620124` | `MCQPJoin::AddGrpField(MIValue*, long*)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV8MCQPJoin` |
| `8062012c` | `MCQPJoin::WhoAmI()` | 8 | Restituisce sempre 2 | — | in tabella: `_ZTV8MCQPJoin` |
| `80620190` | `MCQPSort::GetFieldID(long)` | 36 | Chiama tramite puntatore | — | in tabella: `_ZTV8MCQPSort` |
| `806201b4` | `MCQPSort::IsLeaf()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV8MCQPSort` |
| `806201bc` | `MCQPSort::AddFuncFieldToBaseField(MIValue*)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV8MCQPSort` |
| `806201c4` | `MCQPSort::WhoAmI()` | 8 | Restituisce sempre 5 | — | in tabella: `_ZTV8MCQPSort` |
| `80620228` | `MCQPTable::GetFieldID(long)` | 16 |  | — | in tabella: `_ZTV9MCQPTable` |
| `80620238` | `MCQPTable::IsLeaf()` | 8 | Restituisce sempre 1 | — | in tabella: `_ZTV9MCQPTable` |
| `80620240` | `MCQPTable::AddGrpField(MIValue*, long*)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV9MCQPTable` |
| `80620248` | `MCQPTable::AddDistinctField(MIValue*, long*)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV9MCQPTable` |
| `80620250` | `MCQPTable::WhoAmI()` | 8 | Restituisce sempre 1 | — | in tabella: `_ZTV9MCQPTable` |
| `806202d8` | `MCAliasIter::Reload(MSTFOffset*, long, MSTValue*, long*)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV11MCAliasIter` |
| `806202e0` | `MCAliasIter::Preload(long)` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV11MCAliasIter` |
| `80620480` | `MCDistinctIter::Preload(long)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV14MCDistinctIter` |
| `80620488` | `MCDistinctIter::Reload(MSTFOffset*, long, MSTValue*, long*)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV14MCDistinctIter` |
| `80620490` | `MCDistinctIter::GetRecCnt()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV14MCDistinctIter` |
| `80620518` | `MCGroupByIter::Preload(long)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV13MCGroupByIter` |
| `80620520` | `MCGroupByIter::Reload(MSTFOffset*, long, MSTValue*, long*)` | 8 | Restituisce sempre -1 | — | in tabella: `_ZTV13MCGroupByIter` |
| `80620528` | `MCGroupByIter::GetRecCnt()` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTV13MCGroupByIter` |
| `806205b0` | `MCHeapFileIter::~MCHeapFileIter()` | 40 | Breve; unica chiamata a `MCTableIter::~MCTableIter()`. Dati: `_ZTV14MCHeapFileIter` | `MCTableIter::~MCTableIter()` | in tabella: `_ZTV14MCHeapFileIter` |
| `806205d8` | `MCHeapFileIter::~MCHeapFileIter()` | 52 | Dati: `_ZTV14MCHeapFileIter` | `MCTableIter::~MCTableIter()`, `operator delete(void*)` | in tabella: `_ZTV14MCHeapFileIter` |
| `80620b10` | `std::bad_exception::bad_exception()` | 48 | Dati: `_ZTVSt13bad_exception` | — | `__cxa_call_unexpected` |
| `80620ba8` | `std::type_info::name() const` | 8 |  | — | `__gnu_cxx::__verbose_terminate_handler()`, `std::exception::what() const` |
| `80620d7c` | `std::type_info::operator==(std::type_info const&) const` | 20 |  | — | `std::type_info::__do_catch(std::type_in…`, `__cxxabiv1::__class_type_info::__do_cat…`, `__cxxabiv1::__si_class_type_info::__do_…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__class_type_info::__do_dyn…` +4 |
| `80620d90` | `__cxxabiv1::__base_class_type_info::__is_virtual_p() const` | 12 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620d9c` | `__cxxabiv1::__base_class_type_info::__is_public_p() const` | 12 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620da8` | `__cxxabiv1::__base_class_type_info::__offset() const` | 12 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620dbc` | `void const* (anonymous namespace)::adjust_pointer<void>(void const*, long)` | 8 |  | — | `__cxxabiv1::__si_class_type_info::__do_…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__dynamic_cast`, `(anonymous namespace)::convert_to_base(…`, `__cxxabiv1::__class_type_info::__find_p…` |
| `80620dc4` | `(anonymous namespace)::convert_to_base(void const*, bool, long)` | 88 |  | `void const* (anonymous namespace)::adju…` | `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620e1c` | `(anonymous namespace)::contained_p(__cxxabiv1::__class_type_info::__sub_kind)` | 12 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620e28` | `(anonymous namespace)::public_p(__cxxabiv1::__class_type_info::__sub_kind)` | 8 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620e30` | `(anonymous namespace)::virtual_p(__cxxabiv1::__class_type_info::__sub_kind)` | 8 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620e38` | `(anonymous namespace)::contained_public_p(__cxxabiv1::__class_type_info::__sub_kind)` | 16 |  | — | `__cxxabiv1::__class_type_info::__do_upc…`, `__dynamic_cast` |
| `80620e48` | `(anonymous namespace)::contained_nonvirtual_p(__cxxabiv1::__class_type_info::__sub_kind)` | 16 |  | — | `__dynamic_cast` |
| `80620e58` | `__cxxabiv1::__class_type_info::__upcast_result::__upcast_result(int)` | 20 |  | — | `__cxxabiv1::__class_type_info::__do_upc…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `80620e6c` | `__cxxabiv1::__class_type_info::__dyncast_result::__dyncast_result(int)` | 24 |  | — | `__cxxabiv1::__vmi_class_type_info::__do…`, `__dynamic_cast` |
| `80620e84` | `__cxxabiv1::__class_type_info::__find_public_src(long, void const*, __cxxabiv1::__class_type_info const*, void` | 104 | Chiama tramite puntatore | `void const* (anonymous namespace)::adju…` | `__cxxabiv1::__vmi_class_type_info::__do…`, `__dynamic_cast` |
| `80620eec` | `(anonymous namespace)::vtable_prefix const* (anonymous namespace)::adjust_pointer<(anonymous namespace)::vtabl` | 8 |  | — | `__dynamic_cast` |

## Estrazione colori

36 funzioni, da `808adf38` a `808afcec`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808adf38` | `dcm_extract_color` | 704 |  | `MCColorExtractor::MCColorExtractor()`, `operator new(unsigned long)`, `MCImage::MCImage(unsigned long, unsigne…`, `operator new[](unsigned long)`, `DirectImageProcessing` +5 | `DCM_Color_Extract`, `DCMSync::ExtractPhoto(unsigned char*, u…`, `HceScreennailManipulation` |
| `808ae1f8` | `dcm_set_dcf_init` | 20 | Dati: `init_dir_num`, `init_file_num` | — | — |
| `808ae20c` | `reset_pool()` | 124 | Dati: `gmf_block_count`, `gmfPool`, `leak_count` | `PoolDestroy` | `dcm_on`, `memory_free` |
| `808ae478` | `operator new(unsigned long)` | 8 | Breve; unica chiamata a `memory_alloc` | `memory_alloc` | `CCDeviceMonitor::Initialize()`, `CCDirectory::Create(char const*)`, `CCErrorManager::AddItem()`, `CCFile::Create(char const*, int)`, `CCHandler::t_Create(CCTask const*)` +156 |
| `808ae480` | `operator delete(void*)` | 8 | Breve; unica chiamata a `memory_free` | `memory_free` | `std::exception::~exception()`, `std::bad_exception::~bad_exception()`, `std::type_info::~type_info()`, `std::bad_cast::~bad_cast()`, `std::bad_typeid::~bad_typeid()` +242 |
| `808ae488` | `operator delete[](void*)` | 8 | Breve; unica chiamata a `operator delete(void*)` | `operator delete(void*)` | `M_ConvertStr2Time(long*, void*, long)`, `CCDeviceMonitor::Initialize()`, `CCDeviceMonitor::Finalize()`, `_CCLocalDeviceMonitor::GetDeviceURI(cha…`, `_CCLocalDeviceMonitor::GetDeviceConfig(…` +218 |
| `808ae490` | `operator new[](unsigned long)` | 8 | Breve; unica chiamata a `operator new(unsigned long)` | `operator new(unsigned long)` | `M_ConvertStr2Time(long*, void*, long)`, `CCDeviceMonitor::Initialize()`, `_CCLocalDeviceMonitor::GetDeviceURI(cha…`, `_CCLocalDeviceMonitor::GetDeviceConfig(…`, `_CCLocalDeviceMonitor::URI2PathLength(c…` +164 |
| `808ae498` | `MCColorExtractor::MCColorExtractor()` | 24 | Dati: `g_curveRange`, `g_curveLowest` | — | — |
| `808ae4b0` | `MCColorExtractor::MCColorExtractor()` | 24 | Dati: `g_curveRange`, `g_curveLowest` | — | `dcm_extract_color` |
| `808ae4c8` | `MCColorExtractor::MCColorExtractor(int, int)` | 24 | Dati: `g_curveRange`, `g_curveLowest` | — | — |
| `808ae4e0` | `MCColorExtractor::MCColorExtractor(int, int)` | 24 | Dati: `g_curveRange`, `g_curveLowest` | — | — |
| `808ae4f8` | `MCColorExtractor::~MCColorExtractor()` | 8 | Vuota: non fa nulla | — | — |
| `808ae500` | `MCColorExtractor::~MCColorExtractor()` | 8 | Vuota: non fa nulla | — | `dcm_extract_color` |
| `808ae508` | `MCColorExtractor::getSaturationEntropy(int*, int)` | 1364 |  | `__divdi3`, `__floatdisf`, `__mulsf3` | `MCColorExtractor::classifyCascade1(void…` |
| `808aea5c` | `MCColorExtractor::getScore(int*, int)` | 388 |  | `__floatsisf`, `__divsf3`, `__subsf3`, `__mulsf3`, `__nesf2` +2 | `MCColorExtractor::postProcessingWithGiv…`, `MCColorExtractor::determineIdByHistogra…` |
| `808aebe0` | `MCColorExtractor::postProcessingWithGivenId(unsigned char, int*, unsigned char, float, unsigned char&, unsigne` | 216 |  | `MCColorExtractor::getScore(int*, int)`, `__gesf2` | `MCColorExtractor::Extract(MCImage const…` |
| `808aecb8` | `MCColorExtractor::getSmoothedHistogram(int*, int*)` | 324 |  | — | `MCColorExtractor::determineIdByHistogra…` |
| `808aedfc` | `MCColorExtractor::getId(int*, int const*, unsigned char&)` | 104 |  | — | `MCColorExtractor::determineIdByHistogra…` |
| `808aee64` | `MCColorExtractor::getIndexOverThreshold(int*, int)` | 64 |  | — | `MCColorExtractor::isReallyBlack(unsigne…` |
| `808aeea4` | `MCColorExtractor::getColorGrayPower(int*, int&, int&)` | 88 |  | — | `MCColorExtractor::determineIdBySaturati…` |
| `808aeefc` | `MCColorExtractor::determineIdBySaturation(int*, float, unsigned char, unsigned char&)` | 208 |  | `MCColorExtractor::getColorGrayPower(int…`, `__lesf2` | `MCColorExtractor::classifyCascade1(void…` |
| `808aefcc` | `MCColorExtractor::isReallyBlack(unsigned char, unsigned long, int*, int*)` | 120 |  | `MCColorExtractor::getIndexOverThreshold…` | `MCColorExtractor::determineIdByHistogra…` |
| `808af044` | `MCColorExtractor::determineIdByHistogram(int*, int*, int*, float, int, unsigned char, unsigned char&, unsigned` | 340 | Dati: `weighted_hist`, `bin_weight` | `MCColorExtractor::getSmoothedHistogram(…`, `MCColorExtractor::getId(int*, int const…`, `MCColorExtractor::getScore(int*, int)`, `MCColorExtractor::isReallyBlack(unsigne…` | `MCColorExtractor::classifyCascade1(void…` |
| `808af198` | `MCColorExtractor::classifyCascade1(void*, int, int, unsigned long, int*, unsigned char&, unsigned short&, unsi` | 2216 | Dati: `g_intensityModTable`, `g_curveRange`, `_ZGVZ12get_dcf_infoiPtS_S_PmE8sDcfPath` +4 | `operator new[](unsigned long)`, `MCColorExtractor::getSaturationEntropy(…`, `MCColorExtractor::determineIdBySaturati…`, `MCColorExtractor::determineIdByHistogra…`, `operator delete[](void*)` | `MCColorExtractor::Extract(MCImage const…` |
| `808afa40` | `MCColorExtractor::Extract(MCImage const*, MCColor**, unsigned char, void*)` | 396 |  | `MCImage::GetFormat() const`, `operator new(unsigned long)`, `MCColorExtractor::classifyCascade1(void…`, `MCColorExtractor::postProcessingWithGiv…` | `dcm_extract_color` |
| `808afbcc` | `MCColorExtractor::isReallyWhite(unsigned char&, unsigned long, unsigned char, int*, int*, int*)` | 8 | Restituisce sempre 1 | — | — |
| `808afbd4` | `MCImage::MCImage()` | 24 |  | — | — |
| `808afbec` | `MCImage::MCImage()` | 24 |  | — | — |
| `808afc04` | `MCImage::MCImage(unsigned long)` | 20 |  | — | — |
| `808afc18` | `MCImage::MCImage(unsigned long)` | 20 |  | — | — |
| `808afc2c` | `MCImage::MCImage(unsigned long, unsigned long, unsigned long)` | 20 |  | — | — |
| `808afc40` | `MCImage::MCImage(unsigned long, unsigned long, unsigned long)` | 20 |  | — | `dcm_extract_color` |
| `808afc54` | `MCImage::~MCImage()` | 72 |  | `operator delete[](void*)` | — |
| `808afc9c` | `MCImage::~MCImage()` | 72 |  | `operator delete[](void*)` | `dcm_extract_color` |
| `808afce4` | `MCImage::GetFormat() const` | 8 |  | — | `MCColorExtractor::Extract(MCImage const…` |
| `808afcec` | `MCImage::SetFormat(unsigned long)` | 8 |  | — | — |

## dcm\_color\_extractor/new\_delete.cpp

3 funzioni, da `808ae288` a `808ae41c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808ae288` | `memory_alloc` | 316 | Dati: `dcm_sync_ready`, `gmfPool`, `gmf_block_count` +2 | `PoolIsAllocFromSmallPool`, `DirectPoolAllocEx`, `DirectPoolCreateEx` | `operator new(unsigned long)` |
| `808ae3c4` | `memory_free` | 88 | Dati: `leak_count`, `gmf_block_count` | `DirectPoolFreeEx`, `reset_pool()` | `operator delete(void*)` |
| `808ae41c` | `memory_realloc` | 92 | Dati: `gmf_block_count`, `gmfPool` | `PoolReallocEx` | — |
