# Generic libraries

[Home](../README.md)

Code not specific to the camera: C library, C++, libpng, zlib, XML, FreeType and HarfBuzz.

**1,693 functions**, 515 KB of code.

## Most called functions

`memset` (610), `fprintf` (475), `memcpy` (347), `sscanf` (242), `sprintf` (222), `strlen` (192), `__assfail` (119), `strcmp` (116), `strcpy` (100), `__muldf3` (94), `__adddf3` (88), `__floatsidf` (81)

## Largest functions

`TT_RunIns` (11,028 bytes), `GPOS_Do_Glyph_Lookup` (9,412 bytes), `GSUB_Do_Glyph_Lookup` (8,000 bytes), `inflate` (6,972 bytes), `Load_ChainContextSubst` (5,692 bytes), `Load_ChainContextPos` (5,668 bytes), `vfprintf` (5,620 bytes), `HB_IndicShape` (5,588 bytes), `png_init_read_transformations` (4,908 bytes), `_HB_GSUB_Load_SubTable` (4,664 bytes), `ps_hints_apply` (4,584 bytes), `png_do_background` (4,568 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| C library: primitives | deduced | 16 | `800008e0`–`80000bac` | [funzioni-01](funzioni-01.md) |
| C library: strings and memory | deduced | 25 | `80052020`–`800535d4` | [funzioni-01](funzioni-01.md) |
| C library: printf and stdio | deduced | 27 | `801b94d8`–`801bb808` | [funzioni-01](funzioni-01.md) |
| Independent/Xml/xmlparse.c | certain | 79 | `802459b4`–`8024ab94` | [funzioni-01](funzioni-01.md) |
| Between Independent/Xml/xmlparse.c and Independent/Xml/Xml.c | deduced | 3 | `8024b78c`–`8024b880` | [funzioni-01](funzioni-01.md) |
| Independent/Xml/Xml.c | certain | 4 | `8024b8c8`–`8024bc04` | [funzioni-01](funzioni-01.md) |
| Between Independent/Xml/Xml.c and Ip/CA\_Calibration/CA\_apifunc.cc | deduced | 132 | `8024bd00`–`80253e04` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/gthr-ztx.c | certain | 1 | `802c55e0`–`802c55e0` | [funzioni-01](funzioni-01.md) |
| C++ runtime: exceptions | deduced | 56 | `802c5628`–`802c9ce4` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/unwind-dw2-fde.c | certain | 20 | `802c5a30`–`802c657c` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/unwind-dw2.c | certain | 20 | `802c76a8`–`802c8e84` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/unwind.c | certain | 6 | `802c9084`–`802c9750` | [funzioni-01](funzioni-01.md) |
| Independent/Cpp/libsupc++/vterminate.cc | certain | 1 | `802c9d08`–`802c9d08` | [funzioni-01](funzioni-01.md) |
| C++ runtime | deduced | 65 | `802c9e4c`–`802cc2c4` | [funzioni-02](funzioni-02.md) |
| Independent/Cpp/libsupc++/eh\_globals.cc | certain | 5 | `802cbdb4`–`802cbf04` | [funzioni-02](funzioni-02.md) |
| Independent/Cpp/libsupc++/eh\_alloc.cc | certain | 2 | `802cbff0`–`802cc10c` | [funzioni-02](funzioni-02.md) |
| Independent/Cpp/libsupc++/eh\_terminate.cc | certain | 1 | `802cc1f8`–`802cc1f8` | [funzioni-02](funzioni-02.md) |
| libpng and zlib | deduced | 262 | `802cc2f4`–`802e2160` | [funzioni-02](funzioni-02.md) |
| C library | deduced | 69 | `80808358`–`8080efe4` | [funzioni-03](funzioni-03.md) |
| Floating point | deduced | 23 | `8080f4a8`–`80810ce0` | [funzioni-03](funzioni-03.md) |
| FreeType and font handling | deduced | 400 | `80854750`–`80869408` | [funzioni-04](funzioni-04.md) |
| FreeType and font handling (continued) | deduced | 288 | `80869708`–`808836f4` | [funzioni-05](funzioni-05.md) |
| HarfBuzz (complex scripts) | deduced | 163 | `80883728`–`8089f488` | [funzioni-06](funzioni-06.md) |
| C library: math | deduced | 25 | `808b7c88`–`808b9afc` | [funzioni-06](funzioni-06.md) |
