# Database degli album

[Inizio](../README.md)

Un database SQL completo in C++ (classi `MC…`, `MI…`, `CC…`) usato per ordinare le foto per data, colore, tema e persona. È grande ma non influisce sulla resa delle foto.

**2.902 funzioni**, 703 KB di codice.

## Funzioni più richiamate

`M_Memcpy(void*, void const*, unsigned long)` (251), `operator delete(void*)` (247), `operator delete[](void*)` (223), `operator new[](unsigned long)` (169), `operator new(unsigned long)` (161), `PCString::Length(char const*)` (79), `MCCatalogMgr::GetTableInfo(long, MSTTableInfo**)` (75), `M_Memset(void*, int, unsigned long)` (73), `PCMem::Set(void*, int, unsigned long)` (57), `PCString::Copy(char*, char const*)` (56), `MCCatalogMgr::ConvertNameToID(char const*, char c…` (52), `MCBufferMgr::ReturnPage(long, long)` (51)

## Funzioni più grandi

`MCFunc_MUL::calculate(MSTValue**, long*)` (7.484 byte), `MCFunc_DIV::calculate(MSTValue**, long*)` (7.292 byte), `MCFunc_SUB::calculate(MSTValue**, long*)` (7.128 byte), `MCFunc_ADD::calculate(MSTValue**, long*)` (7.124 byte), `acedbparse` (6.260 byte), `MCQueryProc2::estimateResults(MIValue*, CPlan*, C…` (5.924 byte), `acedblex` (4.344 byte), `MCQueryProc2::collectJoinConds(ptrList&)` (3.296 byte), `MCQueryNode::~MCQueryNode()` (3.076 byte), `MCQueryNode::~MCQueryNode()` (3.076 byte), `MIFunction_Arithmetic::CheckType()` (3.068 byte), `MCQueryProc2::convertCond(MIFunction*, MCCond*, b…` (3.008 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Database album (MintDB / Acebed) | dedotto | 400 | `8052d840`–`80544bf4` | [funzioni-01](funzioni-01.md) |
| Database album (MintDB / Acebed) (continua) | dedotto | 400 | `80544f0c`–`80563b14` | [funzioni-02](funzioni-02.md) |
| Database album (MintDB / Acebed) (continua) | dedotto | 400 | `80563bdc`–`805845f4` | [funzioni-03](funzioni-03.md) |
| Database album (MintDB / Acebed) (continua) | dedotto | 400 | `8058477c`–`8059fc14` | [funzioni-04](funzioni-04.md) |
| Database album (MintDB / Acebed) (continua) | dedotto | 400 | `8059fcd4`–`805c0570` | [funzioni-05](funzioni-05.md) |
| Database album (MintDB / Acebed) (continua) | dedotto | 337 | `805c0ad4`–`805d02c8` | [funzioni-06](funzioni-06.md) |
| dcm\_interface/dcm\_sync.cpp | file certo | 21 | `805d0750`–`805d1fe0` | [funzioni-06](funzioni-06.md) |
| Database: interfaccia SQL e sistema | dedotto | 400 | `805d206c`–`8061f260` | [funzioni-07](funzioni-07.md) |
| Database: interfaccia SQL e sistema (continua) | dedotto | 105 | `8061f2a8`–`80620eec` | [funzioni-08](funzioni-08.md) |
| Estrazione colori | dedotto | 36 | `808adf38`–`808afcec` | [funzioni-08](funzioni-08.md) |
| dcm\_color\_extractor/new\_delete.cpp | file certo | 3 | `808ae288`–`808ae41c` | [funzioni-08](funzioni-08.md) |
