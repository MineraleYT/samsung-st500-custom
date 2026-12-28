# Librerie generiche: funzioni, parte 2 di 6

[Inizio](../README.md) · [Librerie generiche](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Runtime C++

65 funzioni, da `802c9e4c` a `802cc2c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802c9e4c` | `__cxxabiv1::__get_exception_header_from_ue(_Unwind_Exception*)` | 8 |  | — | `__gxx_personality_v0`, `__cxa_call_unexpected` |
| `802c9e54` | `size_of_encoded_value(unsigned char)` | 140 | Testi: `Independent/Cpp/libsupc++/unwind-pe.h`, `Abort` | `OsSysHaltEx` | `get_ttype_entry(lsda_header_info*, unsi…` |
| `802c9ee0` | `base_of_encoded_value(unsigned char, _Unwind_Context*)` | 204 | Testi: `Abort`, `Independent/Cpp/libsupc++/unwind-pe.h` | `OsSysHaltEx`, `_Unwind_GetRegionStart`, `_Unwind_GetTextRelBase`, `_Unwind_GetDataRelBase` | `read_encoded_value(_Unwind_Context*, un…`, `__gxx_personality_v0` |
| `802c9fac` | `read_uleb128(unsigned char const*, unsigned int*)` | 52 |  | — | `read_encoded_value_with_base(unsigned c…`, `parse_lsda_header(_Unwind_Context*, uns…`, `check_exception_spec(lsda_header_info*,…`, `empty_exception_spec(lsda_header_info*,…`, `__gxx_personality_v0` |
| `802c9fe0` | `read_sleb128(unsigned char const*, int*)` | 84 |  | — | `read_encoded_value_with_base(unsigned c…`, `__gxx_personality_v0` |
| `802ca034` | `read_encoded_value_with_base(unsigned char, unsigned int, unsigned char const*, unsigned int*)` | 420 | Testi: `Abort`, `Independent/Cpp/libsupc++/unwind-pe.h` | `OsSysHaltEx`, `read_sleb128(unsigned char const*, int*)`, `read_uleb128(unsigned char const*, unsi…` | `read_encoded_value(_Unwind_Context*, un…`, `get_ttype_entry(lsda_header_info*, unsi…` |
| `802ca1d8` | `read_encoded_value(_Unwind_Context*, unsigned char, unsigned char const*, unsigned int*)` | 84 |  | `base_of_encoded_value(unsigned char, _U…`, `read_encoded_value_with_base(unsigned c…` | `parse_lsda_header(_Unwind_Context*, uns…`, `__gxx_personality_v0` |
| `802ca22c` | `parse_lsda_header(_Unwind_Context*, unsigned char const*, lsda_header_info*)` | 300 |  | `_Unwind_GetRegionStart`, `read_encoded_value(_Unwind_Context*, un…`, `read_uleb128(unsigned char const*, unsi…` | `__gxx_personality_v0`, `__cxa_call_unexpected` |
| `802ca358` | `get_ttype_entry(lsda_header_info*, unsigned int)` | 84 |  | `size_of_encoded_value(unsigned char)`, `read_encoded_value_with_base(unsigned c…` | `check_exception_spec(lsda_header_info*,…`, `__gxx_personality_v0` |
| `802ca3ac` | `get_adjusted_ptr(std::type_info const*, std::type_info const*, void**)` | 152 | Chiama tramite puntatore | — | `check_exception_spec(lsda_header_info*,…`, `__gxx_personality_v0` |
| `802ca444` | `check_exception_spec(lsda_header_info*, std::type_info const*, void*, int)` | 136 |  | `read_uleb128(unsigned char const*, unsi…`, `get_ttype_entry(lsda_header_info*, unsi…`, `get_adjusted_ptr(std::type_info const*,…` | `__gxx_personality_v0`, `__cxa_call_unexpected` |
| `802ca4cc` | `empty_exception_spec(lsda_header_info*, int)` | 48 | Breve; unica chiamata a `read_uleb128(unsigned char const*, unsigned int*)` | `read_uleb128(unsigned char const*, unsi…` | `__gxx_personality_v0` |
| `802ca4fc` | `__gxx_personality_v0` | 1232 |  | `__cxxabiv1::__get_exception_header_from…`, `_Unwind_GetLanguageSpecificData`, `parse_lsda_header(_Unwind_Context*, uns…`, `base_of_encoded_value(unsigned char, _U…`, `_Unwind_GetIP` +15 | — |
| `802ca9cc` | `__cxa_call_unexpected::end_catch_protect::end_catch_protect()` | 8 | Vuota: non fa nulla | — | — |
| `802ca9d4` | `__cxa_call_unexpected::end_catch_protect::~end_catch_protect()` | 8 | Breve; unica chiamata a `__cxa_end_catch` | `__cxa_end_catch` | `__cxa_call_unexpected` |
| `802ca9dc` | `__cxa_call_unexpected` | 256 | Dati: `_ZTISt13bad_exception` | `__cxa_begin_catch`, `__cxxabiv1::__get_exception_header_from…`, `__cxxabiv1::__unexpected(void (*)())`, `__cxa_get_globals_fast`, `parse_lsda_header(_Unwind_Context*, uns…` +9 | `__cxa_begin_catch`, `__cxa_get_globals_fast`, `__cxa_get_globals`, `__cxa_allocate_exception`, `__cxa_free_exception` |
| `802caadc` | `__cxa_pure_virtual` | 40 | Testi: `pure virtual method called`. Dati: `_libc_data` | `fprintf`, `std::terminate()` | in tabella: `_ZTV10CCIODevice`, `_ZTV10MCJoinIter` |
| `802cab04` | `std::exception::~exception()` | 16 | Dati: `_ZTVSt9exception` | — | `std::bad_exception::~bad_exception()`, `std::bad_exception::~bad_exception()`, `std::bad_exception::~bad_exception()`, `std::bad_cast::~bad_cast()`, `std::bad_cast::~bad_cast()` +4 |
| `802cab14` | `std::exception::~exception()` | 16 | Dati: `_ZTVSt9exception` | — | in tabella: `_ZTVSt9exception` |
| `802cab24` | `std::exception::~exception()` | 40 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTVSt9exception` | `operator delete(void*)` | in tabella: `_ZTVSt9exception` |
| `802cab4c` | `std::bad_exception::~bad_exception()` | 40 | Breve; unica chiamata a `std::exception::~exception()`. Dati: `_ZTVSt13bad_exception` | `std::exception::~exception()` | — |
| `802cab74` | `std::bad_exception::~bad_exception()` | 40 | Breve; unica chiamata a `std::exception::~exception()`. Dati: `_ZTVSt13bad_exception` | `std::exception::~exception()` | via puntatore: `__cxa_call_unexpected` |
| `802cab9c` | `std::bad_exception::~bad_exception()` | 56 | Dati: `_ZTVSt13bad_exception` | `std::exception::~exception()`, `operator delete(void*)` | in tabella: `_ZTVSt13bad_exception` |
| `802cabd4` | `std::exception::what() const` | 12 | Breve; unica chiamata a `std::type_info::name() const` | `std::type_info::name() const` | in tabella: `_ZTVSt10bad_typeid`, `_ZTVSt13bad_exception` |
| `802cabe0` | `std::type_info::~type_info()` | 16 | Dati: `_ZTVSt9type_info` | — | `__cxxabiv1::__class_type_info::~__class…`, `__cxxabiv1::__class_type_info::~__class…`, `__cxxabiv1::__class_type_info::~__class…` |
| `802cabf0` | `__cxxabiv1::__class_type_info::~__class_type_info()` | 40 | Breve; unica chiamata a `std::type_info::~type_info()`. Dati: `_ZTVN10__cxxabiv117__class_type_infoE` | `std::type_info::~type_info()` | `__cxxabiv1::__si_class_type_info::~__si…`, `__cxxabiv1::__si_class_type_info::~__si…`, `__cxxabiv1::__si_class_type_info::~__si…`, `__cxxabiv1::__vmi_class_type_info::~__v…`, `__cxxabiv1::__vmi_class_type_info::~__v…` +1 |
| `802cac18` | `std::type_info::~type_info()` | 16 | Dati: `_ZTVSt9type_info` | — | in tabella: `_ZTVSt9type_info` |
| `802cac28` | `std::type_info::~type_info()` | 16 | Breve; unica chiamata a `operator delete(void*)`. Dati: `_ZTVSt9type_info` | `operator delete(void*)` | in tabella: `_ZTVSt9type_info` |
| `802cac38` | `std::bad_cast::~bad_cast()` | 40 | Breve; unica chiamata a `std::exception::~exception()`. Dati: `_ZTVSt8bad_cast` | `std::exception::~exception()` | — |
| `802cac60` | `std::bad_cast::~bad_cast()` | 40 | Breve; unica chiamata a `std::exception::~exception()`. Dati: `_ZTVSt8bad_cast` | `std::exception::~exception()` | in tabella: `_ZTVSt8bad_cast` |
| `802cac88` | `std::bad_cast::~bad_cast()` | 56 | Dati: `_ZTVSt8bad_cast` | `std::exception::~exception()`, `operator delete(void*)` | in tabella: `_ZTVSt8bad_cast` |
| `802cacc0` | `std::bad_typeid::~bad_typeid()` | 40 | Breve; unica chiamata a `std::exception::~exception()`. Dati: `_ZTVSt10bad_typeid` | `std::exception::~exception()` | — |
| `802cace8` | `std::bad_typeid::~bad_typeid()` | 40 | Breve; unica chiamata a `std::exception::~exception()`. Dati: `_ZTVSt10bad_typeid` | `std::exception::~exception()` | in tabella: `_ZTVSt10bad_typeid` |
| `802cad10` | `std::bad_typeid::~bad_typeid()` | 56 | Dati: `_ZTVSt10bad_typeid` | `std::exception::~exception()`, `operator delete(void*)` | in tabella: `_ZTVSt10bad_typeid` |
| `802cad48` | `std::type_info::__is_pointer_p() const` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE`, `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cad50` | `std::type_info::__is_function_p() const` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE`, `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cad58` | `std::type_info::__do_catch(std::type_info const*, void**, unsigned int) const` | 28 | Breve; unica chiamata a `std::type_info::operator==(std::type_info const&) const` | `std::type_info::operator==(std::type_in…` | in tabella: `_ZTVSt9type_info` |
| `802cad74` | `std::type_info::__do_upcast(__cxxabiv1::__class_type_info const*, void**) const` | 8 | Restituisce sempre 0 | — | in tabella: `_ZTVSt9type_info` |
| `802cad7c` | `__cxxabiv1::__class_type_info::~__class_type_info()` | 40 | Breve; unica chiamata a `std::type_info::~type_info()`. Dati: `_ZTVN10__cxxabiv117__class_type_infoE` | `std::type_info::~type_info()` | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE` |
| `802cada4` | `__cxxabiv1::__class_type_info::~__class_type_info()` | 52 | Dati: `_ZTVN10__cxxabiv117__class_type_infoE` | `std::type_info::~type_info()`, `operator delete(void*)` | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE` |
| `802cadd8` | `__cxxabiv1::__si_class_type_info::~__si_class_type_info()` | 40 | Breve; unica chiamata a `__cxxabiv1::__class_type_info::~__class_type_info()`. Dati: `_ZTVN10__cxxabiv120__si_class_type_infoE` | `__cxxabiv1::__class_type_info::~__class…` | — |
| `802cae00` | `__cxxabiv1::__si_class_type_info::~__si_class_type_info()` | 40 | Breve; unica chiamata a `__cxxabiv1::__class_type_info::~__class_type_info()`. Dati: `_ZTVN10__cxxabiv120__si_class_type_infoE` | `__cxxabiv1::__class_type_info::~__class…` | in tabella: `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cae28` | `__cxxabiv1::__si_class_type_info::~__si_class_type_info()` | 52 | Dati: `_ZTVN10__cxxabiv120__si_class_type_infoE` | `__cxxabiv1::__class_type_info::~__class…`, `operator delete(void*)` | in tabella: `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cae5c` | `__cxxabiv1::__vmi_class_type_info::~__vmi_class_type_info()` | 40 | Breve; unica chiamata a `__cxxabiv1::__class_type_info::~__class_type_info()`. Dati: `_ZTVN10__cxxabiv121__vmi_class_type_infoE` | `__cxxabiv1::__class_type_info::~__class…` | — |
| `802cae84` | `__cxxabiv1::__vmi_class_type_info::~__vmi_class_type_info()` | 40 | Breve; unica chiamata a `__cxxabiv1::__class_type_info::~__class_type_info()`. Dati: `_ZTVN10__cxxabiv121__vmi_class_type_infoE` | `__cxxabiv1::__class_type_info::~__class…` | in tabella: `_ZTVN10__cxxabiv121__vmi_class_type_info` |
| `802caeac` | `__cxxabiv1::__vmi_class_type_info::~__vmi_class_type_info()` | 52 | Dati: `_ZTVN10__cxxabiv121__vmi_class_type_infoE` | `__cxxabiv1::__class_type_info::~__class…`, `operator delete(void*)` | in tabella: `_ZTVN10__cxxabiv121__vmi_class_type_info` |
| `802caee0` | `__cxxabiv1::__class_type_info::__do_catch(std::type_info const*, void**, unsigned int) const` | 160 | Chiama tramite puntatore | `std::type_info::operator==(std::type_in…` | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE`, `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802caf80` | `__cxxabiv1::__class_type_info::__do_upcast(__cxxabiv1::__class_type_info const*, void**) const` | 128 | Chiama tramite puntatore | `__cxxabiv1::__class_type_info::__upcast…`, `(anonymous namespace)::contained_public…` | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE`, `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cb000` | `__cxxabiv1::__class_type_info::__do_find_public_src(long, void const*, __cxxabiv1::__class_type_info const*, v` | 24 |  | — | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE` |
| `802cb018` | `__cxxabiv1::__si_class_type_info::__do_find_public_src(long, void const*, __cxxabiv1::__class_type_info const*` | 172 | Chiama tramite puntatore | `std::type_info::operator==(std::type_in…` | in tabella: `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cb0c4` | `__cxxabiv1::__vmi_class_type_info::__do_find_public_src(long, void const*, __cxxabiv1::__class_type_info const` | 328 | Chiama tramite puntatore | `__cxxabiv1::__base_class_type_info::__i…`, `__cxxabiv1::__base_class_type_info::__o…`, `__cxxabiv1::__base_class_type_info::__i…`, `(anonymous namespace)::convert_to_base(…`, `(anonymous namespace)::contained_p(__cx…` +1 | in tabella: `_ZTVN10__cxxabiv121__vmi_class_type_info` |
| `802cb20c` | `__cxxabiv1::__class_type_info::__do_dyncast(long, __cxxabiv1::__class_type_info::__sub_kind, __cxxabiv1::__cla` | 156 |  | `std::type_info::operator==(std::type_in…` | in tabella: `_ZTVN10__cxxabiv117__class_type_infoE` |
| `802cb2a8` | `__cxxabiv1::__si_class_type_info::__do_dyncast(long, __cxxabiv1::__class_type_info::__sub_kind, __cxxabiv1::__` | 328 | Chiama tramite puntatore | `std::type_info::operator==(std::type_in…`, `void const* (anonymous namespace)::adju…` | in tabella: `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cb3f0` | `__cxxabiv1::__vmi_class_type_info::__do_dyncast(long, __cxxabiv1::__class_type_info::__sub_kind, __cxxabiv1::_` | 1272 | Chiama tramite puntatore | `std::type_info::operator==(std::type_in…`, `__cxxabiv1::__class_type_info::__dyncas…`, `__cxxabiv1::__base_class_type_info::__o…`, `__cxxabiv1::__base_class_type_info::__i…`, `(anonymous namespace)::convert_to_base(…` +6 | in tabella: `_ZTVN10__cxxabiv121__vmi_class_type_info` |
| `802cb8e8` | `__cxxabiv1::__class_type_info::__do_upcast(__cxxabiv1::__class_type_info const*, void const*, __cxxabiv1::__cl` | 84 |  | `std::type_info::operator==(std::type_in…` | `__cxxabiv1::__si_class_type_info::__do_…`, `__cxxabiv1::__vmi_class_type_info::__do…` |
| `802cb93c` | `__cxxabiv1::__si_class_type_info::__do_upcast(__cxxabiv1::__class_type_info const*, void const*, __cxxabiv1::_` | 152 | Chiama tramite puntatore | `__cxxabiv1::__class_type_info::__do_upc…` | in tabella: `_ZTVN10__cxxabiv120__si_class_type_infoE` |
| `802cb9d4` | `__cxxabiv1::__vmi_class_type_info::__do_upcast(__cxxabiv1::__class_type_info const*, void const*, __cxxabiv1::` | 656 | Chiama tramite puntatore | `__cxxabiv1::__class_type_info::__do_upc…`, `__cxxabiv1::__class_type_info::__upcast…`, `__cxxabiv1::__base_class_type_info::__o…`, `__cxxabiv1::__base_class_type_info::__i…`, `__cxxabiv1::__base_class_type_info::__i…` +4 | in tabella: `_ZTVN10__cxxabiv121__vmi_class_type_info` |
| `802cbc64` | `__dynamic_cast` | 336 | Chiama tramite puntatore | `(anonymous namespace)::vtable_prefix co…`, `void const* (anonymous namespace)::adju…`, `__cxxabiv1::__class_type_info::__dyncas…`, `(anonymous namespace)::contained_public…`, `(anonymous namespace)::contained_nonvir…` +1 | — |
| `802cbfe4` | `emergency_mutex_init()` | 12 | Breve; unica chiamata a `__gthr_ztx_mutex_init_function`. Dati: `emergency_mutex` | `__gthr_ztx_mutex_init_function` | via puntatore: `__cxa_allocate_exception` |
| `802cc1c8` | `__cxa_current_exception_type` | 48 |  | `__cxa_get_globals` | `__gnu_cxx::__verbose_terminate_handler()` |
| `802cc26c` | `std::terminate()` | 24 | Breve; unica chiamata a `__cxxabiv1::__terminate(void (*)())`. Dati: `_ZN10__cxxabiv119__terminate_handlerE` | `__cxxabiv1::__terminate(void (*)())` | `__cxa_throw`, `__cxa_rethrow`, `__cxa_begin_catch`, `__cxa_end_catch`, `__gxx_personality_v0` +4 |
| `802cc284` | `__cxxabiv1::__unexpected(void (*)())` | 24 | Chiama tramite puntatore | `std::terminate()` | `__cxa_call_unexpected`, `std::unexpected()` |
| `802cc29c` | `std::unexpected()` | 24 | Breve; unica chiamata a `__cxxabiv1::__unexpected(void (*)())`. Dati: `_ZN10__cxxabiv120__unexpected_handlerE` | `__cxxabiv1::__unexpected(void (*)())` | `__gxx_personality_v0` |
| `802cc2b4` | `std::set_terminate(void (*)())` | 16 | Dati: `_ZN10__cxxabiv119__terminate_handlerE` | — | — |
| `802cc2c4` | `std::set_unexpected(void (*)())` | 16 | Dati: `_ZN10__cxxabiv120__unexpected_handlerE` | — | — |

## Independent/Cpp/libsupc++/eh\_globals.cc

5 funzioni, da `802cbdb4` a `802cbf04`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802cbdb4` | `get_globals_dtor(void*)` | 116 | Testi: `Independent/Cpp/libsupc++/eh_globals.cc` | `_Unwind_DeleteException`, `PoolFreeEx` | via puntatore: `get_globals_init()` |
| `802cbe28` | `get_globals_init()` | 52 | Dati: `globals_key`, `use_thread_key` | `__gthr_ztx_key_create` | via puntatore: `get_globals_init_once()` |
| `802cbe5c` | `get_globals_init_once()` | 72 | Dati: `_ZZ21get_globals_init_oncevE4once`, `use_thread_key` | `__gthr_ztx_once` | `__cxa_get_globals` |
| `802cbea4` | `__cxa_get_globals_fast` | 96 | Dati: `use_thread_key`, `globals_static`, `globals_key` | `__gthr_ztx_getspecific`, `_Unwind_Resume`, `__cxa_call_unexpected` | `__cxa_end_catch`, `__cxa_call_unexpected` |
| `802cbf04` | `__cxa_get_globals` | 224 | Testi: `Independent/Cpp/libsupc++/eh_globals.cc`. Dati: `use_thread_key`, `globals_static`, `globals_key` | `__gthr_ztx_getspecific`, `get_globals_init_once()`, `_Unwind_Resume`, `__cxa_call_unexpected`, `PoolAllocEx` +2 | `__cxa_throw`, `__cxa_rethrow`, `__cxa_begin_catch`, `std::uncaught_exception()`, `__cxa_current_exception_type` |

## Independent/Cpp/libsupc++/eh\_alloc.cc

2 funzioni, da `802cbff0` a `802cc10c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802cbff0` | `__cxa_allocate_exception` | 284 | Testi: `Independent/Cpp/libsupc++/eh_alloc.cc`. Dati: `_ZZ24__cxa_allocate_exceptionE4once`, `emergency_mutex`, `emergency_used` +1 | `PoolAllocEx`, `memset`, `_Unwind_Resume`, `__gthr_ztx_once`, `__gthr_ztx_mutex_lock` +3 | `__cxa_call_unexpected` |
| `802cc10c` | `__cxa_free_exception` | 188 | Testi: `Independent/Cpp/libsupc++/eh_alloc.cc`. Dati: `emergency_buffer`, `_ZZ24__cxa_allocate_exceptionE4once`, `emergency_mutex` +1 | `PoolFreeEx`, `__gthr_ztx_mutex_lock`, `__gthr_ztx_mutex_unlock`, `_Unwind_Resume`, `__cxa_call_unexpected` | `__gxx_exception_cleanup(_Unwind_Reason_…` |

## Independent/Cpp/libsupc++/eh\_terminate.cc

1 funzioni, da `802cc1f8` a `802cc1f8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802cc1f8` | `__cxxabiv1::__terminate(void (*)())` | 116 | Testi: `Abort`, `Independent/Cpp/libsupc++/eh_terminate.cc` | `OsSysHaltEx`, `__cxa_begin_catch`, `__cxa_end_catch`, `_Unwind_Resume` | `__gxx_exception_cleanup(_Unwind_Reason_…`, `__gxx_personality_v0`, `__cxa_call_unexpected`, `std::terminate()` |

## libpng e zlib

262 funzioni, da `802cc2f4` a `802e2160`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802cc2f4` | `png_create_struct_2` | 152 | Chiama tramite puntatore | `memset`, `malloc` | `png_create_struct`, `png_create_info_struct`, `png_create_read_struct_2` |
| `802cc38c` | `png_create_struct` | 12 | Breve; unica chiamata a `png_create_struct_2` | `png_create_struct_2` | `png_info_init_3`, `png_read_init_3` |
| `802cc398` | `png_destroy_struct_2` | 68 | Chiama tramite puntatore | `free` | `png_destroy_struct`, `png_destroy_info_struct`, `png_create_read_struct_2`, `png_destroy_read_struct` |
| `802cc3dc` | `png_destroy_struct` | 12 | Breve; unica chiamata a `png_destroy_struct_2` | `png_destroy_struct_2` | `png_info_init_3`, `png_read_init_3` |
| `802cc3e8` | `png_malloc_default` | 40 |  | `malloc` | `png_malloc` |
| `802cc410` | `png_malloc` | 156 | Testi: `Out of Memory!` | `png_malloc_default`, `png_error` | `png_malloc_warn`, `png_handle_iCCP`, `png_handle_sPLT`, `png_handle_unknown`, `png_read_start_row` +11 |
| `802cc4ac` | `png_free_default` | 40 |  | `free` | `png_free` |
| `802cc4d4` | `png_free` | 56 | Chiama tramite puntatore | `png_free_default` | `png_decompress_chunk`, `png_handle_iCCP`, `png_handle_sPLT`, `png_handle_pCAL`, `png_handle_sCAL` +15 |
| `802cc50c` | `png_malloc_warn` | 72 |  | `png_malloc` | `png_decompress_chunk`, `png_handle_sPLT`, `png_handle_pCAL`, `png_handle_sCAL`, `png_handle_tEXt` +8 |
| `802cc554` | `png_memcpy_check` | 16 | Breve; unica chiamata a `memcpy` | `memcpy` | `png_read_row` |
| `802cc564` | `png_memset_check` | 16 | Breve; unica chiamata a `memset` | `memset` | `png_read_finish_row`, `png_read_start_row` |
| `802cc574` | `png_set_mem_fn` | 28 |  | — | `png_create_read_struct_2` |
| `802cc590` | `png_get_mem_ptr` | 20 |  | — | — |
| `802cc5a4` | `png_get_uint_32` | 44 |  | — | `png_get_uint_31`, `png_crc_error`, `png_handle_gAMA`, `png_handle_cHRM`, `png_handle_pHYs` |
| `802cc5d0` | `png_get_uint_31` | 104 | Testi: `PNG unsigned integer out of range.` | `png_get_uint_32`, `png_error` | `png_handle_IHDR`, `png_read_finish_row`, `png_read_info`, `png_read_row`, `png_read_end` |
| `802cc638` | `png_get_int_32` | 44 |  | — | `png_handle_oFFs`, `png_handle_pCAL` |
| `802cc664` | `png_get_uint_16` | 24 |  | — | `png_handle_sPLT`, `png_handle_tRNS`, `png_handle_bKGD`, `png_handle_hIST`, `png_handle_tIME` |
| `802cc67c` | `png_crc_read` | 104 |  | `png_read_data`, `png_calculate_crc` | `png_crc_finish`, `png_handle_IHDR`, `png_handle_PLTE`, `png_handle_gAMA`, `png_handle_sBIT` +19 |
| `802cc6e4` | `png_crc_error` | 144 |  | `png_read_data`, `png_get_uint_32` | `png_crc_finish` |
| `802cc774` | `png_crc_finish` | 232 | Testi: `CRC error` | `png_crc_read`, `png_crc_error`, `png_chunk_error`, `png_chunk_warning` | `png_handle_IHDR`, `png_handle_PLTE`, `png_handle_IEND`, `png_handle_gAMA`, `png_handle_sBIT` +18 |
| `802cc85c` | `png_decompress_chunk` | 1084 | Testi: `Buffer error in compressed datastream in %s chun…`, `Data error in compressed datastream in %s chunk`, `Incomplete compressed datastream in %s chunk` +5. Dati: `msg.0` | `inflate`, `png_malloc_warn`, `memcpy`, `png_free`, `snprintf` +3 | `png_handle_iCCP`, `png_handle_zTXt` |
| `802ccc98` | `png_handle_IHDR` | 404 | Testi: `Invalid IHDR chunk`, `Out of place IHDR`. Dati: `msg.0` | `png_error`, `png_crc_read`, `png_crc_finish`, `png_get_uint_31`, `png_set_IHDR` | `png_read_info`, `png_read_end` |
| `802cce2c` | `png_handle_PLTE` | 524 | Testi: `Missing IHDR before PLTE`, `Invalid PLTE after IDAT`, `Ignoring PLTE chunk in grayscale PNG` +3 | `png_crc_read`, `png_crc_finish`, `png_set_PLTE`, `png_warning`, `png_error` | `png_read_info`, `png_read_end` |
| `802cd038` | `png_handle_IEND` | 148 | Testi: `No image in file`, `Incorrect IEND chunk length` | `png_error`, `png_crc_finish`, `png_warning` | `png_read_info`, `png_read_end` |
| `802cd0cc` | `png_handle_gAMA` | 456 | Testi: `Invalid gAMA after IDAT`, `Duplicate gAMA chunk`, `Incorrect gAMA chunk length` +4. Dati: `_libc_data` | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_uint_32` +6 | `png_read_info`, `png_read_end` |
| `802cd294` | `png_handle_sBIT` | 420 | Testi: `Invalid sBIT after IDAT`, `Duplicate sBIT chunk`, `Incorrect sBIT chunk length` +2 | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_set_sBIT` | `png_read_info`, `png_read_end` |
| `802cd438` | `png_handle_cHRM` | 1540 | Testi: `Invalid cHRM after IDAT`, `Incorrect cHRM chunk length`, `Invalid cHRM white point` +9. Dati: `_libc_data` | `png_warning`, `png_crc_finish`, `png_crc_read`, `png_get_uint_32`, `png_error` +6 | `png_read_info`, `png_read_end` |
| `802cda3c` | `png_handle_sRGB` | 600 | Testi: `Invalid sRGB after IDAT`, `Duplicate sRGB chunk`, `Incorrect sRGB chunk length` +3. Dati: `_libc_data` | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_set_sRGB_gAMA_and_cHRM` +1 | `png_read_info`, `png_read_end` |
| `802cdc94` | `png_handle_iCCP` | 676 | Testi: `Invalid iCCP after IDAT`, `Ignoring truncated iCCP profile.`, `Duplicate iCCP chunk` +4 | `png_malloc`, `png_crc_read`, `png_crc_finish`, `png_decompress_chunk`, `png_free` +3 | `png_read_info`, `png_read_end` |
| `802cdf38` | `png_handle_sPLT` | 756 | Testi: `Missing IHDR before sPLT`, `sPLT chunk too long`, `malformed sPLT chunk` +2 | `png_malloc`, `png_crc_read`, `png_crc_finish`, `png_malloc_warn`, `png_get_uint_16` +4 | `png_read_info`, `png_read_end` |
| `802ce22c` | `png_handle_tRNS` | 572 | Testi: `Invalid tRNS after IDAT`, `Duplicate tRNS chunk`, `Incorrect tRNS chunk length` +3 | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_uint_16` +1 | `png_read_info`, `png_read_end` |
| `802ce468` | `png_handle_bKGD` | 520 | Testi: `Invalid bKGD after IDAT`, `Duplicate bKGD chunk`, `Incorrect bKGD chunk length` +3 | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_uint_16` +1 | `png_read_info`, `png_read_end` |
| `802ce670` | `png_handle_hIST` | 344 | Testi: `Invalid hIST after IDAT`, `Missing PLTE before hIST`, `Duplicate hIST chunk` +1 | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_uint_16` +1 | `png_read_info`, `png_read_end` |
| `802ce7c8` | `png_handle_pHYs` | 268 | Testi: `Invalid pHYs after IDAT`, `Duplicate pHYs chunk`, `Incorrect pHYs chunk length` +1 | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_uint_32` +1 | `png_read_info`, `png_read_end` |
| `802ce8d4` | `png_handle_oFFs` | 268 | Testi: `Invalid oFFs after IDAT`, `Duplicate oFFs chunk`, `Incorrect oFFs chunk length` +1 | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_int_32` +1 | `png_read_info`, `png_read_end` |
| `802ce9e0` | `png_handle_pCAL` | 844 | Testi: `Invalid pCAL after IDAT`, `Duplicate pCAL chunk`, `Missing IHDR before pCAL` +5 | `png_warning`, `png_crc_finish`, `png_error`, `png_malloc_warn`, `png_crc_read` +3 | `png_read_info`, `png_read_end` |
| `802ced2c` | `png_handle_sCAL` | 648 | Testi: `Invalid sCAL after IDAT`, `Truncated sCAL chunk`, `Duplicate sCAL chunk` +5 | `png_malloc_warn`, `png_crc_read`, `png_crc_finish`, `strtod`, `__ledf2` +4 | `png_read_info`, `png_read_end` |
| `802cefb4` | `png_handle_tIME` | 288 | Testi: `Duplicate tIME chunk`, `Incorrect tIME chunk length`, `Out of place tIME chunk` | `png_warning`, `png_crc_finish`, `png_error`, `png_crc_read`, `png_get_uint_16` +1 | `png_read_info`, `png_read_end` |
| `802cf0d4` | `png_handle_tEXt` | 460 | Testi: `Not enough memory to process text chunk.`, `No memory to process text chunk.`, `Missing IHDR before tEXt` +1 | `png_malloc_warn`, `png_crc_read`, `png_crc_finish`, `strlen`, `png_set_text_2` +3 | `png_read_info`, `png_read_end` |
| `802cf2a0` | `png_handle_zTXt` | 572 | Testi: `Truncated zTXt chunk`, `Missing IHDR before zTXt`, `Out of memory processing zTXt chunk.` +2 | `png_malloc_warn`, `png_crc_read`, `png_crc_finish`, `png_decompress_chunk`, `png_set_text_2` +3 | `png_read_info`, `png_read_end` |
| `802cf4dc` | `png_check_chunk_name` | 164 | Testi: `invalid chunk type` | `png_chunk_error` | `png_handle_unknown` |
| `802cf580` | `png_handle_unknown` | 540 | Testi: `unknown critical chunk`, `error in user chunk`. Dati: `png_IDAT` | `memcmp`, `png_check_chunk_name`, `png_malloc`, `png_crc_read`, `png_free` +4 | `png_read_info`, `png_read_end` |
| `802cf79c` | `png_combine_row` | 976 |  | `memcpy` | `png_read_row` |
| `802cfb6c` | `png_do_read_interlace` | 1224 | Dati: `png_pass_inc` | `memcpy` | `png_read_row` |
| `802d0034` | `png_read_filter_row` | 604 | Testi: `Ignoring bad adaptive filter type`, `d adaptive filter type`, `ring bad adaptive filter type`. Dati: `msg.0` | `png_warning` | `png_read_row` |
| `802d0290` | `png_read_finish_row` | 940 | Testi: `Not enough image data`, `Decompression Error`, `Extra compressed data.` +2. Dati: `png_IDAT`, `png_pass_inc`, `png_pass_ystart` +2 | `png_crc_finish`, `png_read_data`, `png_get_uint_31`, `png_reset_crc`, `png_crc_read` +6 | `png_read_row` |
| `802d063c` | `png_read_start_row` | 1012 | Testi: `Row has too many bytes to allocate in memory.`. Dati: `png_pass_inc`, `png_pass_start`, `png_pass_ystart` | `png_init_read_transformations`, `png_malloc`, `png_memset_check`, `png_error` | `png_read_update_info`, `png_start_read_image`, `png_read_row` |
| `802d0a30` | `inflate_fast` | 1720 | Testi: `inflate:         literal '%c'`, `inflate:         literal 0x%02x`, `invalid literal/length code` +5. Dati: `z_verbose` | `fprintf`, `fwrite` | `inflate` |
| `802d10e8` | `zlibVersion` | 12 | Testi: `1.2.3` | — | — |
| `802d10f4` | `zlibCompileFlags` | 8 | Restituisce sempre 341 | — | — |
| `802d10fc` | `z_error` | 44 | Dati: `_libc_data` | `fprintf`, `exit` | — |
| `802d1128` | `zError` | 32 | Dati: `z_errmsg` | — | — |
| `802d1148` | `zcalloc` | 8 | Breve; unica chiamata a `malloc` | `malloc` | `inflateInit2_` |
| `802d1150` | `zcfree` | 8 | Breve; unica chiamata a `free` | `free` | via puntatore: `inflateInit2_` |
| `802d1158` | `png_set_crc_action` | 308 | Testi: `Can't discard critical data on CRC error.` | `png_warning` | — |
| `802d128c` | `png_set_background` | 208 | Testi: `Application must supply a known background gamma` | `__truncdfsf2`, `png_warning` | — |
| `802d135c` | `png_set_strip_16` | 28 |  | — | `GdiLoadPngEx`, `png_read_png` |
| `802d1378` | `png_set_strip_alpha` | 28 |  | — | `png_read_png` |
| `802d1394` | `png_set_dither` | 2448 |  | `png_malloc`, `png_free`, `memset`, `png_malloc_warn` | — |
| `802d1d24` | `png_set_gamma` | 260 |  | `__muldf3`, `__subdf3`, `__gtdf2`, `__truncdfsf2` | — |
| `802d1e28` | `png_set_expand` | 52 |  | — | `GdiLoadPngEx`, `png_read_png` |
| `802d1e5c` | `png_set_palette_to_rgb` | 52 |  | — | — |
| `802d1e90` | `png_set_expand_gray_1_2_4_to_8` | 44 |  | — | — |
| `802d1ebc` | `png_set_gray_1_2_4_to_8` | 32 |  | — | — |
| `802d1edc` | `png_set_tRNS_to_alpha` | 40 |  | — | — |
| `802d1f04` | `png_set_gray_to_rgb` | 32 |  | — | `GdiLoadPngEx` |
| `802d1f24` | `png_set_rgb_to_gray_fixed` | 316 | Testi: `ignoring out of range rgb_to_gray coefficients` | `png_warning` | `png_set_rgb_to_gray` |
| `802d2060` | `png_set_rgb_to_gray` | 316 |  | `__truncdfsf2`, `__extendsfdf2`, `__muldf3`, `__adddf3`, `__fixdfsi` +1 | — |
| `802d219c` | `png_set_read_user_transform_fn` | 32 |  | — | — |
| `802d21bc` | `png_build_gamma_table` | 3256 | Dati: `png_gamma_shift` | `__extendsfdf2`, `__gtdf2`, `__mulsf3`, `__divdf3`, `png_malloc` +5 | `png_init_read_transformations` |
| `802d2e74` | `png_init_read_transformations` | 4908 | Dati: `png_gamma_shift` | `__nesf2`, `__mulsf3`, `__extendsfdf2`, `__subdf3`, `__ltdf2` +7 | `png_read_start_row` |
| `802d41a0` | `png_read_transform_info` | 844 |  | — | `png_read_update_info` |
| `802d44ec` | `png_do_expand_palette` | 784 |  | — | `png_do_read_transformations` |
| `802d47fc` | `png_do_expand` | 1296 |  | — | `png_do_read_transformations` |
| `802d4d0c` | `png_do_rgb_to_gray` | 1940 |  | — | `png_do_read_transformations` |
| `802d54a0` | `png_do_gray_to_rgb` | 580 |  | — | `png_do_read_transformations` |
| `802d56e4` | `png_do_background` | 4568 | Dati: `png_gamma_shift` | — | `png_do_read_transformations` |
| `802d68bc` | `png_do_gamma` | 1400 |  | — | `png_do_read_transformations` |
| `802d6e34` | `png_do_chop` | 104 |  | — | `png_do_read_transformations` |
| `802d6e9c` | `png_do_dither` | 412 |  | — | `png_do_read_transformations` |
| `802d7038` | `png_do_unshift` | 576 |  | — | `png_do_read_transformations` |
| `802d7278` | `png_do_unpack` | 388 |  | — | `png_do_read_transformations` |
| `802d73fc` | `png_do_read_filler` | 900 |  | — | `png_do_read_transformations` |
| `802d7780` | `png_do_read_invert_alpha` | 300 |  | — | `png_do_read_transformations` |
| `802d78ac` | `png_do_read_swap_alpha` | 392 |  | — | `png_do_read_transformations` |
| `802d7a34` | `png_do_read_transformations` | 1392 | Testi: `NULL row buffer for row %ld, pass %d`, `png_do_rgb_to_gray found nongray pixel`, `png_do_dither returned rowbytes=0` | `png_do_expand`, `png_do_gamma`, `png_do_background`, `png_do_packswap`, `png_do_bgr` +16 | `png_read_row` |
| `802d7fa4` | `png_build_grayscale_palette` | 136 |  | — | — |
| `802d802c` | `png_do_read_intrapixel` | 268 |  | — | `png_read_row` |
| `802d8138` | `png_format_buffer` | 280 | Dati: `png_digit` | — | `png_chunk_warning`, `png_chunk_error` |
| `802d8250` | `png_warning` | 316 | Testi: `libpng warning no. %s: %s`, `libpng warning: %s`. Dati: `_libc_data` | `fprintf` | `png_decompress_chunk`, `png_handle_PLTE`, `png_handle_IEND`, `png_handle_gAMA`, `png_handle_sBIT` +41 |
| `802d838c` | `png_chunk_warning` | 64 |  | `png_format_buffer`, `png_warning` | `png_crc_finish` |
| `802d83cc` | `png_error` | 476 | Testi: `libpng error no. %s: %s`, `libpng error: %s`, `libpng error: %s, offset=%d`. Dati: `_libc_data` | `fprintf`, `longjmp` | `png_read_data`, `png_malloc`, `png_get_uint_31`, `png_decompress_chunk`, `png_handle_IHDR` +36 |
| `802d85a8` | `png_chunk_error` | 64 |  | `png_format_buffer`, `png_error` | `png_crc_finish`, `png_check_chunk_name`, `png_handle_unknown` |
| `802d85e8` | `png_set_error_fn` | 28 |  | — | `png_create_read_struct_2` |
| `802d8604` | `png_get_error_ptr` | 20 |  | — | — |
| `802d8618` | `png_set_strip_error_numbers` | 40 |  | — | — |
| `802d8640` | `png_read_data` | 28 | Testi: `Call to NULL read function` | `png_error` | `png_crc_read`, `png_crc_error`, `png_read_finish_row`, `png_read_info`, `png_read_row` +1 |
| `802d865c` | `png_default_read_data` | 100 | Testi: `Read Error` | `fread`, `png_error` | via puntatore: `png_set_read_fn` |
| `802d86c0` | `png_set_read_fn` | 120 | Testi: `It's an error to set both read_data_fn and write…`, `same structure.  Resetting write_data_fn to NULL…` | `png_warning` | `GdiLoadPngEx`, `png_create_read_struct_2`, `png_read_init_3` |
| `802d8738` | `adler32` | 880 | Dati: `byCtLut1.5` | — | `inflate`, `inflateSetDictionary` |
| `802d8aa8` | `adler32_combine` | 192 |  | — | — |
| `802d8b68` | `get_crc_table` | 12 | Dati: `crc_table` | — | — |
| `802d8b74` | `crc32` | 988 | Dati: `crc_table` | — | `inflate`, `png_reset_crc`, `png_calculate_crc` |
| `802d8f50` | `gf2_matrix_times` | 44 |  | — | `gf2_matrix_square`, `crc32_combine` |
| `802d8f7c` | `gf2_matrix_square` | 100 |  | `gf2_matrix_times` | `crc32_combine` |
| `802d8fe0` | `crc32_combine` | 284 |  | `gf2_matrix_square`, `gf2_matrix_times` | — |
| `802d90fc` | `png_get_valid` | 36 |  | — | `GdiLoadPngEx`, `png_read_png` |
| `802d9120` | `png_get_rowbytes` | 32 |  | — | `GdiLoadPngEx`, `png_read_png` |
| `802d9140` | `png_get_rows` | 32 |  | — | — |
| `802d9160` | `png_get_image_width` | 32 |  | — | — |
| `802d9180` | `png_get_image_height` | 32 |  | — | — |
| `802d91a0` | `png_get_bit_depth` | 32 |  | — | — |
| `802d91c0` | `png_get_color_type` | 32 |  | — | — |
| `802d91e0` | `png_get_filter_type` | 32 |  | — | — |
| `802d9200` | `png_get_interlace_type` | 32 |  | — | — |
| `802d9220` | `png_get_compression_type` | 32 |  | — | — |
| `802d9240` | `png_get_x_pixels_per_meter` | 72 |  | — | — |
| `802d9288` | `png_get_y_pixels_per_meter` | 72 |  | — | — |
| `802d92d0` | `png_get_pixels_per_meter` | 80 |  | — | — |
| `802d9320` | `png_get_pixel_aspect_ratio` | 232 |  | `__floatsisf`, `__divsf3`, `__addsf3` | — |
| `802d9408` | `png_get_x_offset_microns` | 72 |  | — | — |
| `802d9450` | `png_get_y_offset_microns` | 72 |  | — | — |
| `802d9498` | `png_get_x_offset_pixels` | 64 |  | — | — |
| `802d94d8` | `png_get_y_offset_pixels` | 64 |  | — | — |
| `802d9518` | `png_get_channels` | 32 |  | — | `GdiLoadPngEx` |
| `802d9538` | `png_get_signature` | 28 |  | — | — |
| `802d9554` | `png_get_bKGD` | 68 |  | — | — |
| `802d9598` | `png_get_cHRM` | 364 |  | `__extendsfdf2` | — |
| `802d9704` | `png_get_cHRM_fixed` | 200 |  | — | — |
| `802d97cc` | `png_get_gAMA` | 120 |  | `__extendsfdf2` | — |
| `802d9844` | `png_get_gAMA_fixed` | 72 |  | — | — |
| `802d988c` | `png_get_sRGB` | 68 |  | — | — |
| `802d98d0` | `png_get_iCCP` | 116 |  | — | — |
| `802d9944` | `png_get_sPLT` | 56 |  | — | — |
| `802d997c` | `png_get_hIST` | 68 |  | — | — |
| `802d99c0` | `png_get_IHDR` | 488 | Testi: `Width too large for libpng to process image data…`, `Invalid bit depth` | `png_warning`, `png_error` | `GdiLoadPngEx` |
| `802d9ba8` | `png_get_oFFs` | 104 |  | — | — |
| `802d9c10` | `png_get_pCAL` | 188 |  | — | — |
| `802d9ccc` | `png_get_sCAL` | 100 |  | — | — |
| `802d9d30` | `png_get_pHYs` | 108 |  | — | — |
| `802d9d9c` | `png_get_PLTE` | 76 |  | — | — |
| `802d9de8` | `png_get_sBIT` | 68 |  | — | `png_read_png` |
| `802d9e2c` | `png_get_text` | 88 |  | — | — |
| `802d9e84` | `png_get_tIME` | 68 |  | — | — |
| `802d9ec8` | `png_get_tRNS` | 148 |  | — | — |
| `802d9f5c` | `png_get_unknown_chunks` | 56 |  | — | — |
| `802d9f94` | `png_get_rgb_to_gray_status` | 20 |  | — | — |
| `802d9fa8` | `png_get_user_chunk_ptr` | 20 |  | — | — |
| `802d9fbc` | `png_get_compression_buffer_size` | 20 |  | — | — |
| `802d9fd0` | `png_get_asm_flags` | 8 | Restituisce sempre 0 | — | — |
| `802d9fd8` | `png_get_asm_flagmask` | 8 | Restituisce sempre 0 | — | — |
| `802d9fe0` | `png_get_mmx_flagmask` | 16 |  | — | — |
| `802d9ff0` | `png_get_mmx_bitdepth_threshold` | 8 | Restituisce sempre 0 | — | — |
| `802d9ff8` | `png_get_mmx_rowbytes_threshold` | 8 | Restituisce sempre 0 | — | — |
| `802da000` | `png_get_user_width_max` | 20 |  | — | — |
| `802da014` | `png_get_user_height_max` | 20 |  | — | — |
| `802da028` | `png_set_bKGD` | 80 |  | — | `png_handle_bKGD` |
| `802da078` | `png_set_cHRM` | 1604 | Testi: `Ignoring attempt to set chromaticity value excee…`, `Ignoring attempt to set all-zero chromaticity va…`, `Ignoring attempt to set negative chromaticity va…` | `__eqdf2`, `__ltdf2`, `__gtdf2`, `__truncdfsf2`, `__muldf3` +3 | `png_handle_cHRM`, `png_set_sRGB_gAMA_and_cHRM` |
| `802da6bc` | `png_set_cHRM_fixed` | 776 | Testi: `Ignoring attempt to set negative chromaticity va…`, `Ignoring attempt to set all-zero chromaticity va…` | `png_warning`, `__floatsidf`, `__divdf3`, `__truncdfsf2` | `png_handle_cHRM`, `png_set_sRGB_gAMA_and_cHRM` |
| `802da9c4` | `png_set_gAMA` | 324 | Testi: `Limiting gamma to 21474.83`, `Setting gamma=0` | `__gtdf2`, `png_warning`, `__truncdfsf2`, `__muldf3`, `__adddf3` +2 | `png_handle_gAMA`, `png_set_sRGB_gAMA_and_cHRM` |
| `802dab08` | `png_set_gAMA_fixed` | 204 | Testi: `Setting negative gamma to zero`, `Setting gamma=0` | `__floatsidf`, `__divdf3`, `__truncdfsf2`, `png_warning` | `png_handle_gAMA`, `png_set_sRGB_gAMA_and_cHRM` |
| `802dabd4` | `png_set_hIST` | 256 | Testi: `Invalid palette size, hIST allocation skipped.`, `Insufficient memory for hIST chunk data.` | `png_warning`, `png_free_data`, `png_malloc_warn` | `png_handle_hIST` |
| `802dacd4` | `png_set_IHDR` | 1084 | Testi: `image size exceeds user limits in IHDR`, `Unknown filter method in IHDR`, `Invalid color type in IHDR` +6 | `png_error`, `png_warning` | `png_handle_IHDR` |
| `802db110` | `png_set_oFFs` | 56 |  | — | `png_handle_oFFs` |
| `802db148` | `png_set_pCAL` | 540 | Testi: `Insufficient memory for pCAL purpose.`, `Insufficient memory for pCAL units.`, `Insufficient memory for pCAL parameter.` +1 | `strlen`, `png_malloc_warn`, `png_warning`, `memcpy` | `png_handle_pCAL` |
| `802db364` | `png_set_sCAL` | 76 |  | — | `png_handle_sCAL` |
| `802db3b0` | `png_set_pHYs` | 56 |  | — | `png_handle_pHYs` |
| `802db3e8` | `png_set_PLTE` | 268 | Testi: `Invalid palette length` | `png_warning`, `png_error`, `png_free_data`, `png_malloc`, `memset` +1 | `png_handle_PLTE` |
| `802db4f4` | `png_set_sBIT` | 60 |  | — | `png_handle_sBIT` |
| `802db530` | `png_set_sRGB` | 44 |  | — | `png_set_sRGB_gAMA_and_cHRM` |
| `802db55c` | `png_set_sRGB_gAMA_and_cHRM` | 408 |  | `png_set_sRGB`, `__extendsfdf2`, `png_set_gAMA`, `png_set_gAMA_fixed`, `png_set_cHRM_fixed` +1 | `png_handle_sRGB` |
| `802db6f4` | `png_set_iCCP` | 388 | Testi: `Insufficient memory to process iCCP chunk.`, `Insufficient memory to process iCCP profile.` | `strlen`, `png_malloc_warn`, `memcpy`, `png_free_data`, `png_warning` +1 | `png_handle_iCCP` |
| `802db878` | `png_set_text_2` | 568 | Testi: `iTXt chunk not supported.` | `strlen`, `png_warning`, `png_malloc_warn`, `png_free`, `memcpy` | `png_handle_tEXt`, `png_handle_zTXt`, `png_set_text` |
| `802dbab0` | `png_set_text` | 68 | Testi: `Insufficient memory to store text` | `png_set_text_2`, `png_error` | — |
| `802dbaf4` | `png_set_tIME` | 80 |  | — | `png_handle_tIME` |
| `802dbb44` | `png_set_tRNS` | 240 |  | `png_free_data`, `png_malloc`, `memcpy` | `png_handle_tRNS` |
| `802dbc34` | `png_set_sPLT` | 676 | Testi: `Out of memory while processing sPLT chunk`, `No memory for sPLT palettes.` | `png_malloc_warn`, `memcpy`, `png_free`, `strlen`, `png_warning` | `png_handle_sPLT` |
| `802dbed8` | `png_set_unknown_chunks` | 464 | Testi: `Out of memory while processing unknown chunk.` | `png_malloc_warn`, `memcpy`, `png_free`, `png_warning` | `png_handle_unknown` |
| `802dc0a8` | `png_set_unknown_chunk_location` | 68 |  | — | — |
| `802dc0ec` | `png_permit_empty_plte` | 40 |  | — | — |
| `802dc114` | `png_permit_mng_features` | 28 |  | — | — |
| `802dc130` | `png_set_keep_unknown_chunks` | 384 |  | `png_malloc`, `memcpy`, `png_free` | — |
| `802dc2b0` | `png_set_read_user_chunk_fn` | 24 |  | — | — |
| `802dc2c8` | `png_set_rows` | 116 |  | `png_free_data` | — |
| `802dc33c` | `png_set_compression_buffer_size` | 108 |  | `png_malloc`, `png_free` | — |
| `802dc3a8` | `png_set_invalid` | 40 |  | — | — |
| `802dc3d0` | `png_set_asm_flags` | 16 |  | — | — |
| `802dc3e0` | `png_set_mmx_thresholds` | 8 | Vuota: non fa nulla | — | — |
| `802dc3e8` | `png_set_user_limits` | 24 |  | — | — |
| `802dc400` | `inflateReset` | 172 | Testi: `inflate: reset`. Dati: `z_verbose`, `_libc_data` | `fwrite` | `png_decompress_chunk`, `png_read_finish_row`, `inflateInit2_`, `inflateSync`, `png_reset_zstream` |
| `802dc4ac` | `inflatePrime` | 92 |  | — | — |
| `802dc508` | `inflateInit2_` | 344 | Testi: `inflate: allocated`. Dati: `z_verbose`, `_libc_data` | `zcalloc`, `fwrite`, `inflateReset` | `inflateInit_` |
| `802dc660` | `inflateInit_` | 16 | Breve; unica chiamata a `inflateInit2_` | `inflateInit2_` | `png_create_read_struct_2`, `png_read_init_3` |
| `802dc670` | `updatewindow` | 380 | Chiama tramite puntatore | `memcpy` | `inflate`, `inflateSetDictionary` |
| `802dc7ec` | `inflate` | 6972 | Testi: `inflate:         length %u`, `invalid distance code`, `inflate:         distance %u` +30. Dati: `distfix.2`, `z_verbose`, `_libc_data` +4 | `adler32`, `updatewindow`, `crc32`, `fprintf`, `fwrite` +3 | `png_decompress_chunk`, `png_read_finish_row`, `png_read_row` |
| `802de328` | `inflateEnd` | 160 | Testi: `inflate: end`. Dati: `z_verbose`, `_libc_data` | `fwrite` | `png_read_destroy` |
| `802de3c8` | `inflateSetDictionary` | 376 | Testi: `inflate:   dictionary set`. Dati: `z_verbose`, `_libc_data` | `updatewindow`, `memcpy`, `fwrite`, `adler32` | — |
| `802de540` | `inflateGetHeader` | 56 |  | — | — |
| `802de578` | `syncsearch` | 120 |  | — | `inflateSync` |
| `802de5f0` | `inflateSync` | 372 |  | `syncsearch`, `inflateReset` | — |
| `802de764` | `inflateSyncPoint` | 68 |  | — | — |
| `802de7a8` | `inflateCopy` | 472 | Chiama tramite puntatore | `memcpy` | — |
| `802de980` | `png_set_sig_bytes` | 96 | Testi: `Too many bytes for PNG signature.` | `png_error` | `GdiLoadPngEx` |
| `802de9e0` | `png_sig_cmp` | 152 | Dati: `png_libpng_ver` | `memcmp` | `png_check_sig`, `png_read_info` |
| `802dea78` | `png_check_sig` | 36 | Breve; unica chiamata a `png_sig_cmp` | `png_sig_cmp` | `GdiLoadPngEx` |
| `802dea9c` | `png_zalloc` | 128 | Testi: `Potential overflow in png_zalloc()` | `png_malloc`, `png_warning` | via puntatore: `png_create_read_struct_2`, `png_read_init_3` |
| `802deb1c` | `png_zfree` | 8 | Breve; unica chiamata a `png_free` | `png_free` | `png_free_data`, `png_read_destroy` |
| `802deb24` | `png_reset_crc` | 52 |  | `crc32` | `png_read_finish_row`, `png_read_info`, `png_read_row`, `png_read_end` |
| `802deb58` | `png_calculate_crc` | 104 |  | `crc32` | `png_crc_read` |
| `802debc0` | `png_info_init_3` | 128 |  | `memset`, `png_destroy_struct`, `png_create_struct` | `png_info_init`, `png_create_info_struct`, `png_info_destroy` |
| `802dec40` | `png_info_init` | 36 | Breve; unica chiamata a `png_info_init_3` | `png_info_init_3` | — |
| `802dec64` | `png_create_info_struct` | 88 |  | `png_create_struct_2`, `png_info_init_3` | `GdiLoadPngEx` |
| `802decbc` | `png_data_freer` | 96 | Testi: `Unknown freer parameter in png_data_freer.` | `png_warning` | — |
| `802ded1c` | `png_free_data` | 1236 |  | `png_free`, `png_zfree` | `png_set_hIST`, `png_set_PLTE`, `png_set_iCCP`, `png_set_tRNS`, `png_set_rows` +3 |
| `802df1f0` | `png_info_destroy` | 116 |  | `png_free_data`, `png_info_init_3`, `png_free` | `png_destroy_info_struct`, `png_read_destroy` |
| `802df264` | `png_destroy_info_struct` | 104 |  | `png_info_destroy`, `png_destroy_struct_2` | — |
| `802df2cc` | `png_get_io_ptr` | 20 |  | — | — |
| `802df2e0` | `png_init_io` | 16 |  | — | — |
| `802df2f0` | `png_convert_to_rfc1123` | 344 | Testi: `%d %s %d %02d:%02d:%02d +0000`. Dati: `short_months.0` | `snprintf`, `png_malloc` | — |
| `802df448` | `png_get_copyright` | 12 | Testi: `libpng version 1.2.24 - December 14, 2007    C…` | — | — |
| `802df454` | `png_get_libpng_ver` | 12 | Testi: `1.2.24` | — | — |
| `802df460` | `png_get_header_ver` | 12 | Testi: `1.2.24` | — | — |
| `802df46c` | `png_get_header_version` | 12 | Testi: `libpng version 1.2.24 - December 14, 2007` | — | — |
| `802df478` | `png_handle_as_unknown` | 160 |  | `memcmp` | `png_handle_unknown`, `png_read_info`, `png_read_end` |
| `802df518` | `png_reset_zstream` | 28 |  | `inflateReset` | — |
| `802df534` | `png_access_version_number` | 8 | Restituisce sempre 10224 | — | — |
| `802df53c` | `png_mmx_support` | 8 | Restituisce sempre -1 | — | — |
| `802df544` | `inflate_table` | 1412 | Dati: `dbase.2`, `dext.3`, `lbase.0` +2 | — | `inflate` |
| `802dfac8` | `png_set_bgr` | 28 |  | — | `png_read_png` |
| `802dfae4` | `png_set_swap` | 40 |  | — | `png_read_png` |
| `802dfb0c` | `png_set_packing` | 48 |  | — | — |
| `802dfb3c` | `png_set_packswap` | 44 |  | — | `png_read_png` |
| `802dfb68` | `png_set_shift` | 52 |  | — | `png_read_png` |
| `802dfb9c` | `png_set_interlace_handling` | 52 |  | — | `png_read_image` |
| `802dfbd0` | `png_set_filler` | 116 |  | — | `png_set_add_alpha` |
| `802dfc44` | `png_set_add_alpha` | 60 |  | `png_set_filler` | — |
| `802dfc80` | `png_set_swap_alpha` | 28 |  | — | `png_read_png` |
| `802dfc9c` | `png_set_invert_alpha` | 28 |  | — | `png_read_png` |
| `802dfcb8` | `png_set_invert_mono` | 28 |  | — | `png_read_png` |
| `802dfcd4` | `png_do_invert` | 188 |  | — | `png_do_read_transformations` |
| `802dfd90` | `png_do_swap` | 80 |  | — | `png_do_read_transformations` |
| `802dfde0` | `png_do_packswap` | 116 | Dati: `onebppswaptable`, `twobppswaptable`, `fourbppswaptable` | — | `png_do_read_transformations` |
| `802dfe54` | `png_do_strip_filler` | 848 |  | — | `png_do_read_transformations` |
| `802e01a4` | `png_do_bgr` | 300 |  | — | `png_do_read_transformations` |
| `802e02d0` | `png_set_user_transform_info` | 28 |  | — | — |
| `802e02ec` | `png_get_user_transform_ptr` | 20 |  | — | — |
| `802e0300` | `png_create_read_struct_2` | 716 | Testi: `Application was compiled with png.h from libpng-…`, `Application  is  running with png.c from libpng-…`, `Incompatible libpng version in application and l…` +4. Dati: `png_libpng_ver` | `png_create_struct_2`, `setjmp`, `png_set_mem_fn`, `png_set_error_fn`, `snprintf` +8 | `GdiLoadPngEx`, `png_create_read_struct` |
| `802e05cc` | `png_create_read_struct` | 36 | Breve; unica chiamata a `png_create_read_struct_2` | `png_create_read_struct_2` | — |
| `802e05f0` | `png_read_init_3` | 520 | Testi: `1.2.3`, `zlib version`, `Unknown zlib error` +2. Dati: `png_libpng_ver` | `memset`, `png_malloc`, `inflateInit_`, `png_error`, `png_set_read_fn` +3 | `png_read_init_2` |
| `802e07f8` | `png_read_init_2` | 292 | Testi: `Application was compiled with png.h from libpng-…`, `Application  is  running with png.c from libpng-…`, `The png struct allocated by the application for …` +1. Dati: `png_libpng_ver` | `png_read_init_3`, `snprintf`, `png_warning`, `png_error` | `png_read_init` |
| `802e091c` | `png_read_init` | 20 | Breve; unica chiamata a `png_read_init_2`. Testi: `1.0.6 or earlier` | `png_read_init_2` | — |
| `802e0930` | `png_read_info` | 1804 | Testi: `Missing IHDR before IDAT`, `Not a PNG file`, `PNG file corrupted by ASCII conversion` +1. Dati: `png_IDAT`, `png_IHDR`, `png_IEND` +17 | `png_read_data`, `png_get_uint_31`, `png_reset_crc`, `png_crc_read`, `memcmp` +23 | `GdiLoadPngEx`, `png_read_png` |
| `802e103c` | `png_read_update_info` | 140 | Testi: `Ignoring extra png_read_update_info() call; row …` | `png_warning`, `png_read_transform_info`, `png_read_start_row` | `png_read_png` |
| `802e10c8` | `png_start_read_image` | 40 |  | `png_read_start_row` | — |
| `802e10f0` | `png_read_row` | 1360 | Testi: `Not enough image data`, `Decompression error`, `Extra compressed data`. Dati: `png_IDAT`, `png_pass_dsp_mask`, `png_pass_mask` | `png_crc_finish`, `png_read_data`, `png_get_uint_31`, `png_reset_crc`, `png_crc_read` +11 | `png_read_rows`, `png_read_image` |
| `802e1640` | `png_read_rows` | 248 |  | `png_read_row` | — |
| `802e1738` | `png_read_image` | 168 |  | `png_set_interlace_handling`, `png_read_row` | `GdiLoadPngEx`, `png_read_png` |
| `802e17e0` | `png_read_end` | 1312 | Testi: `Too many IDAT's found`. Dati: `png_IHDR`, `png_IEND`, `png_IDAT` +18 | `png_crc_finish`, `png_read_data`, `png_get_uint_31`, `png_reset_crc`, `png_crc_read` +23 | `GdiLoadPngEx`, `png_read_png` |
| `802e1d00` | `png_read_destroy` | 828 |  | `png_info_destroy`, `png_free`, `inflateEnd`, `memset`, `png_zfree` | `png_destroy_read_struct` |
| `802e203c` | `png_destroy_read_struct` | 276 |  | `png_read_destroy`, `png_free_data`, `png_destroy_struct_2` | `GdiLoadPngEx` |
| `802e2150` | `png_set_read_status_fn` | 16 |  | — | — |
| `802e2160` | `png_read_png` | 728 | Testi: `Image is too high to process with png_read_png()` | `png_read_info`, `png_read_update_info`, `png_free_data`, `png_read_image`, `png_read_end` +15 | — |
