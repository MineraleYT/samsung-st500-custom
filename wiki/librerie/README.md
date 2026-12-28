# Librerie generiche

[Inizio](../README.md)

Codice non specifico della fotocamera: libreria C, C++, libpng, zlib, XML, FreeType e HarfBuzz.

**1.693 funzioni**, 515 KB di codice.

## Funzioni più richiamate

`memset` (610), `fprintf` (475), `memcpy` (347), `sscanf` (242), `sprintf` (222), `strlen` (192), `__assfail` (119), `strcmp` (116), `strcpy` (100), `__muldf3` (94), `__adddf3` (88), `__floatsidf` (81)

## Funzioni più grandi

`TT_RunIns` (11.028 byte), `GPOS_Do_Glyph_Lookup` (9.412 byte), `GSUB_Do_Glyph_Lookup` (8.000 byte), `inflate` (6.972 byte), `Load_ChainContextSubst` (5.692 byte), `Load_ChainContextPos` (5.668 byte), `vfprintf` (5.620 byte), `HB_IndicShape` (5.588 byte), `png_init_read_transformations` (4.908 byte), `_HB_GSUB_Load_SubTable` (4.664 byte), `ps_hints_apply` (4.584 byte), `png_do_background` (4.568 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Libreria C: primitive | dedotto | 16 | `800008e0`–`80000bac` | [funzioni-01](funzioni-01.md) |
| Libreria C: stringhe e memoria | dedotto | 25 | `80052020`–`800535d4` | [funzioni-01](funzioni-01.md) |
| Libreria C: printf e stdio | dedotto | 27 | `801b94d8`–`801bb808` | [funzioni-01](funzioni-01.md) |
| Independent/Xml/xmlparse.c | file certo | 79 | `802459b4`–`8024ab94` | [funzioni-01](funzioni-01.md) |
| Tra Independent/Xml/xmlparse.c e Independent/Xml/Xml.c | dedotto | 3 | `8024b78c`–`8024b880` | [funzioni-01](funzioni-01.md) |
| Independent/Xml/Xml.c | file certo | 4 | `8024b8c8`–`8024bc04` | [funzioni-01](funzioni-01.md) |
| Tra Independent/Xml/Xml.c e Ip/CA\_Calibration/CA\_apifunc.cc | dedotto | 132 | `8024bd00`–`80253e04` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/gthr-ztx.c | file certo | 1 | `802c55e0`–`802c55e0` | [funzioni-01](funzioni-01.md) |
| Runtime C++: eccezioni | dedotto | 56 | `802c5628`–`802c9ce4` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/unwind-dw2-fde.c | file certo | 20 | `802c5a30`–`802c657c` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/unwind-dw2.c | file certo | 20 | `802c76a8`–`802c8e84` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/unwind.c | file certo | 6 | `802c9084`–`802c9750` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/libsupc++/vterminate.cc | file certo | 1 | `802c9d08`–`802c9d08` | [funzioni-01](funzioni-01.md) |
| Runtime C++ | dedotto | 65 | `802c9e4c`–`802cc2c4` | [funzioni-02](funzioni-02.md) |
| Independent/Cpp/libsupc++/eh\_globals.cc | file certo | 5 | `802cbdb4`–`802cbf04` | [funzioni-02](funzioni-02.md) |
| Independent/Cpp/libsupc++/eh\_alloc.cc | file certo | 2 | `802cbff0`–`802cc10c` | [funzioni-02](funzioni-02.md) |
| Independent/Cpp/libsupc++/eh\_terminate.cc | file certo | 1 | `802cc1f8`–`802cc1f8` | [funzioni-02](funzioni-02.md) |
| libpng e zlib | dedotto | 262 | `802cc2f4`–`802e2160` | [funzioni-02](funzioni-02.md) |
| Libreria C | dedotto | 69 | `80808358`–`8080efe4` | [funzioni-03](funzioni-03.md) |
| Virgola mobile | dedotto | 23 | `8080f4a8`–`80810ce0` | [funzioni-03](funzioni-03.md) |
| FreeType e gestione font | dedotto | 400 | `80854750`–`80869408` | [funzioni-04](funzioni-04.md) |
| FreeType e gestione font (continua) | dedotto | 288 | `80869708`–`808836f4` | [funzioni-05](funzioni-05.md) |
| HarfBuzz (scritture complesse) | dedotto | 163 | `80883728`–`8089f488` | [funzioni-06](funzioni-06.md) |
| Libreria C: matematica | dedotto | 25 | `808b7c88`–`808b9afc` | [funzioni-06](funzioni-06.md) |
