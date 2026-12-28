# Fabbrica, taratura e registro: funzioni, parte 2 di 2

[Inizio](../README.md) · [Fabbrica, taratura e registro](README.md) · [precedente](funzioni-01.md)

## Programmazione FPGA (JTAG)

105 funzioni, da `8074a244` a `80752368`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8074a244` | `dp_check_action` | 432 | Testi: `User Error: Action not found...`, `User Error: Data file does not contain the data…`. Dati: `Action_code`, `error_code`, `support_status` | `dp_display_text` | `dp_perform_action` |
| `8074a3f4` | `dp_read_idcode_action` | 192 | Testi: `IDCODE:`. Dati: `opcode`, `global_buf1`, `global_ulong` | `dp_goto_state`, `dp_shift_in`, `dp_shift_in_out`, `dp_display_text`, `dp_display_value` | `dp_perform_action` |
| `8074a4b4` | `dp_check_device_ID` | 2004 | Testi: `%s`, `dp_check_device_ID------------------------------…`, `global_buf1[0] : 0x%x` +9. Dati: `opcode`, `global_buf1`, `device_ID` +7 | `Printf_B`, `dp_goto_state`, `dp_shift_in`, `dp_shift_in_out`, `dp_get_bytes` +2 | `dp_perform_action` |
| `8074ac88` | `dp_vnr` | 220 | Dati: `device_ID` | `dp_goto_state`, `dp_shift_in` | `dp_initialize`, `dp_program_urow`, `dp_read_factory_row`, `dp_read_urow`, `dp_verify_from` +1 |
| `8074ad64` | `dp_load_bsr` | 100 | Testi: `Setting BSR Configurations...`. Dati: `opcode` | `dp_display_text`, `dp_goto_state`, `dp_shift_in` | `dp_initialize` |
| `8074adc8` | `dp_exit` | 260 | Dati: `opcode`, `global_uchar` | `dp_goto_state`, `dp_shift_in`, `dp_delay`, `dp_shift_in_out`, `dp_wait_cycles` | `dp_perform_action` |
| `8074aecc` | `dp_check_security_settings` | 1916 | Testi: `B_OFF`, `FROM Write/Erase is protected by pass key.`, `A valid pass key needs to be provided.` +26. Dati: `Action_code`, `support_status`, `device_security_flags` +1 | `dp_verify_enc_key`, `dp_display_text` | `dp_perform_action` |
| `8074b648` | `dp_initialize` | 572 | Testi: `Initializing Target Device...`. Dati: `opcode`, `global_uchar`, `error_code` +4 | `dp_display_text`, `dp_load_bsr`, `dp_vnr`, `dp_goto_state`, `dp_shift_in` +6 | `dp_perform_action` |
| `8074b884` | `dp_verify_action` | 408 | Dati: `support_status`, `bol_eol_verify`, `error_code` | `dp_enc_verify_array`, `dp_verify_array`, `dp_verify_from`, `dp_verify_nvm_block` | `dp_perform_action` |
| `8074ba1c` | `dp_poll_erase` | 208 | Dati: `opcode`, `global_ulong`, `global_uchar` +1 | `dp_goto_state`, `dp_shift_in`, `dp_delay`, `dp_shift_in_out` | `dp_exe_erase` |
| `8074baec` | `dp_poll_device` | 192 | Dati: `opcode`, `global_uchar`, `global_ulong` +1 | `dp_goto_state`, `dp_shift_in`, `dp_delay`, `dp_shift_in_out` | `dp_program_urow`, `dp_exe_program`, `dp_exe_verify`, `dp_enc_program_rlock`, `dp_program_rlock` +7 |
| `8074bbac` | `dp_program_urow` | 1080 | Testi: `Programming UROW...`. Dati: `global_uchar`, `global_buf1`, `opcode` +4 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay` +4 | `dp_exe_erase` |
| `8074bfe4` | `dp_output_security` | 524 | Testi: `Security Setting :`, `===============================================…`, `FlashROM Write/Erase protected by pass key.` +11. Dati: `device_security_flags`, `device_family` | `dp_display_text` | `dp_device_info_action` |
| `8074c1f0` | `dp_read_factory_row` | 272 | Testi: `Reading Factory Row...`, `FSN:`. Dati: `opcode`, `global_buf1` | `dp_display_text`, `dp_vnr`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +3 | `dp_device_info_action` |
| `8074c300` | `dp_read_urow` | 188 | Testi: `ACTEL_SLOG_UROW =`. Dati: `opcode`, `global_buf2`, `cycle_count` | `dp_vnr`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay` +3 | `dp_exe_erase`, `dp_verify_device_info_action`, `dp_device_info_action` |
| `8074c3bc` | `dp_exe_erase` | 272 | Testi: `Failed Erease Operation`. Dati: `global_buf1`, `opcode`, `error_code` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_poll_erase`, `dp_program_urow` +2 | `dp_erase`, `dp_erase_all_action`, `dp_erase_array`, `dp_erase_from`, `dp_erase_security` |
| `8074c4cc` | `dp_erase` | 256 | Testi: `Erase...`. Dati: `support_status`, `global_buf1`, `global_uchar` | `dp_display_text`, `dp_flush_global_buf1`, `dp_exe_erase`, `dp_get_bytes` | `dp_program_action`, `dp_erase_action` |
| `8074c5cc` | `dp_program_action` | 792 | Dati: `support_status`, `error_code`, `bol_eol_verify` | `dp_erase`, `dp_enc_program_array`, `dp_enc_verify_array`, `dp_enc_program_rlock`, `dp_program_array` +10 | `dp_perform_action` |
| `8074c8e4` | `dp_erase_action` | 72 | Dati: `support_status`, `device_security_flags` | `dp_erase` | `dp_perform_action` |
| `8074c92c` | `dp_erase_all_action` | 84 | Testi: `Erase FPGA Array, FlashROM and Security Settings…`. Dati: `device_security_flags`, `global_buf1` | `dp_display_text`, `dp_exe_erase` | `dp_perform_action` |
| `8074c980` | `dp_verify_device_info_action` | 448 | Testi: `Verifying device info...`, `User LOCK Setting Error...`, `UROW Setting Error...` +1. Dati: `device_family`, `device_security_flags`, `global_ulong` +5 | `dp_display_text`, `dp_get_bytes`, `dp_read_urow` | `dp_perform_action` |
| `8074cb40` | `dp_display_urow` | 132 | Testi: `User information:`, `CYCLE COUNT:`, `CHECKSUM =` +2. Dati: `cycle_count`, `global_buf2` | `dp_display_text`, `dp_display_value`, `dp_display_array` | `dp_device_info_action` |
| `8074cbc4` | `dp_read_silsig` | 148 | Testi: `SILSIG:`. Dati: `opcode`, `global_buf1` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_shift_in_out`, `dp_display_text` +1 | `dp_device_info_action` |
| `8074cc58` | `dp_device_info_action` | 100 | Dati: `device_security_flags`, `support_status` | `dp_read_silsig`, `dp_read_urow`, `dp_display_urow`, `dp_read_from`, `dp_read_factory_row` +1 | `dp_perform_action` |
| `8074ccbc` | `dp_perform_action` | 828 | Testi: `Action_code`, `Action not found...`. Dati: `error_code`, `Action_code`, `support_status` | `dp_check_device_ID`, `dp_exit`, `dp_initialize`, `dp_read_device_security`, `dp_check_action` +22 | `dp_top`, `dp_get_device_info` |
| `8074cff8` | `dp_top` | 176 | Testi: `FPGA CPU DOWNLOADER START`, `CRC CHECK START`, `CRC CHECK END` +2. Dati: `error_code` | `dp_gpio_init`, `TM_DrawMessagePos`, `dp_init_vars`, `dp_check_image_crc`, `dp_get_support_status` +2 | `dp_main` |
| `8074d0a8` | `dp_init_aes` | 124 | Dati: `opcode` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay` | `dp_enc_verify_array`, `dp_enc_program_array`, `dp_enc_data_authentication`, `dp_enc_program_from`, `dp_enc_program_nvm_block` +2 |
| `8074d124` | `dp_do_shift_in` | 392 | Dati: `bit_buf`, `idx`, `data_buf` +1 | `dp_jtag_tms_tdi` | `dp_shift_in`, `dp_shift_in_out`, `dp_get_and_shift_in` |
| `8074d2ac` | `dp_shift_in` | 364 | Dati: `current_jtag_state`, `dp_preir_length`, `dp_postir_length` +5 | `dp_do_shift_in` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_vnr`, `dp_load_bsr`, `dp_exit` +34 |
| `8074d418` | `dp_do_shift_in_out` | 620 | Dati: `bit_buf`, `idx`, `data_buf` +1 | `dp_jtag_tms_tdi_tdo` | `dp_shift_in_out` |
| `8074d684` | `dp_shift_in_out` | 368 | Dati: `current_jtag_state`, `dp_preir_length`, `dp_postir_length` +5 | `dp_do_shift_in_out`, `dp_do_shift_in` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_exit`, `dp_initialize`, `dp_poll_erase` +18 |
| `8074d7f4` | `dp_get_and_shift_in` | 608 | Dati: `current_jtag_state`, `requested_bytes`, `return_bytes` +7 | `dp_do_shift_in`, `dp_get_data` | `dp_enc_program_rlock`, `dp_program_rlock`, `dp_load_row_data`, `dp_load_enc_row_data`, `dp_program_from` +7 |
| `8074da54` | `dp_get_and_shift_in_out` | 160 | Testi: `Error: Page buffer size is not big enough...`. Dati: `requested_bytes`, `return_bytes`, `page_buffer_ptr` | `dp_get_data`, `dp_shift_in_out`, `dp_display_text` | `dp_enc_program_nvm_block` |
| `8074daf4` | `dp_get_bytes` | 272 | Testi: `dp_get_bytes`, `%s`, `var_ID : %d byte_index:%d requested_bytes:%d` +2. Dati: `return_bytes` | `Printf_B`, `dp_get_data` | `dp_check_device_ID`, `dp_initialize`, `dp_program_urow`, `dp_erase`, `dp_verify_device_info_action` +16 |
| `8074dc04` | `dp_get_data_block_address` | 280 | Dati: `current_var_ID`, `current_block_address`, `image_size_dp` | `dp_get_bytes` | `dp_get_data` |
| `8074dd1c` | `dp_get_data` | 204 | Dati: `current_block_address`, `image_buffer_dp`, `image_size_dp` +1 | `dp_get_data_block_address` | `dp_get_and_shift_in`, `dp_get_and_shift_in_out`, `dp_get_bytes`, `dp_check_image_crc` |
| `8074dde8` | `dp_erase_array` | 68 | Testi: `Erase FPGA Array...`. Dati: `global_buf1` | `dp_display_text`, `dp_flush_global_buf1`, `dp_exe_erase` | `dp_erase_array_action`, `dp_program_array_action` |
| `8074de2c` | `dp_erase_array_action` | 24 | Breve; unica chiamata a `dp_erase_array`. Dati: `device_security_flags` | `dp_erase_array` | `dp_perform_action` |
| `8074de44` | `dp_exe_program` | 84 | Dati: `opcode` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_poll_device` | `dp_program_array`, `dp_enc_program_array` |
| `8074de98` | `dp_exe_verify` | 580 | Testi: `Verify 0 failed Row Number :`, `Verify 1 failed Row Number :`. Dati: `opcode`, `bol_eol_verify`, `error_code` +3 | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_poll_device` +3 | `dp_verify_array`, `dp_enc_verify_array` |
| `8074e0dc` | `dp_reset_address` | 128 | Dati: `opcode`, `global_uchar` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` | `dp_verify_array`, `dp_program_array`, `dp_enc_verify_array`, `dp_enc_program_array`, `dp_enc_data_authentication` |
| `8074e15c` | `dp_increment_address` | 128 | Dati: `opcode`, `global_uchar` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` | `dp_verify_array`, `dp_program_array`, `dp_enc_verify_array`, `dp_enc_program_array` |
| `8074e1dc` | `dp_enc_program_rlock` | 332 | Testi: `Programming Rlock...`. Dati: `opcode`, `DataIndex`, `device_SD` +2 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` +2 | `dp_program_action`, `dp_program_array_action` |
| `8074e328` | `dp_program_rlock` | 404 | Testi: `Programming RLOCK...`, `Failed to program RLOCK`. Dati: `opcode`, `DataIndex`, `device_SD` +3 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` +1 | `dp_program_action`, `dp_program_array_action` |
| `8074e4bc` | `dp_load_row_data` | 240 | Dati: `opcode`, `device_SD`, `SDNumber` +2 | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` | `dp_verify_array`, `dp_program_array` |
| `8074e5ac` | `dp_verify_array` | 272 | Testi: `Verifying FPGA Array...`. Dati: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_reset_address`, `dp_load_row_data`, `dp_exe_verify`, `dp_increment_address` | `dp_verify_action`, `dp_program_action`, `dp_verify_array_action`, `dp_program_array_action` |
| `8074e6bc` | `dp_program_array` | 284 | Testi: `Programming FPGA Array...`, `Failed to program FPGA Array at row`. Dati: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_reset_address`, `dp_load_row_data`, `dp_exe_program`, `dp_increment_address` +1 | `dp_program_action`, `dp_program_array_action` |
| `8074e7d8` | `dp_load_enc_row_data` | 244 | Dati: `opcode`, `device_SD`, `SDNumber` +2 | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_delay` | `dp_enc_verify_array`, `dp_enc_program_array`, `dp_enc_data_authentication` |
| `8074e8cc` | `dp_enc_verify_array` | 280 | Testi: `Verifying FPGA Array...`. Dati: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_init_aes`, `dp_reset_address`, `dp_load_enc_row_data`, `dp_exe_verify` +1 | `dp_verify_action`, `dp_program_action`, `dp_verify_array_action`, `dp_program_array_action` |
| `8074e9e4` | `dp_verify_array_action` | 108 | Dati: `support_status`, `bol_eol_verify`, `error_code` | `dp_enc_verify_array`, `dp_verify_array` | `dp_perform_action` |
| `8074ea50` | `dp_enc_program_array` | 292 | Testi: `Programming FPGA Array...`, `Failed to program FPGA Array at row`. Dati: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_init_aes`, `dp_reset_address`, `dp_load_enc_row_data`, `dp_exe_program` +2 | `dp_program_action`, `dp_program_array_action` |
| `8074eb74` | `dp_exe_authentication` | 176 | Testi: `Failed to authenticate the encrypted data.`. Dati: `opcode`, `global_uchar`, `error_code` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_shift_in_out` +1 | `dp_enc_data_authentication` |
| `8074ec24` | `dp_enc_data_authentication` | 300 | Testi: `Performing Data Authentication...`. Dati: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_init_aes`, `dp_reset_address`, `dp_load_enc_row_data`, `dp_exe_authentication` | `dp_program_action`, `dp_enc_data_authentication_action`, `dp_program_array_action` |
| `8074ed50` | `dp_enc_data_authentication_action` | 8 | Breve; unica chiamata a `dp_enc_data_authentication` | `dp_enc_data_authentication` | `dp_perform_action` |
| `8074ed58` | `dp_program_array_action` | 276 | Dati: `support_status`, `error_code`, `bol_eol_verify` | `dp_erase_array`, `dp_enc_program_array`, `dp_enc_data_authentication`, `dp_enc_verify_array`, `dp_enc_program_rlock` +3 | `dp_perform_action` |
| `8074ee6c` | `dp_erase_from` | 168 | Testi: `Erase FlashROM...`. Dati: `global_buf1`, `device_security_flags`, `global_uchar` | `dp_display_text`, `dp_flush_global_buf1`, `dp_get_bytes`, `dp_exe_erase` | `dp_erase_from_action`, `dp_program_from_action` |
| `8074ef14` | `dp_erase_from_action` | 32 | Breve; unica chiamata a `dp_erase_from`. Dati: `device_security_flags` | `dp_erase_from` | `dp_perform_action` |
| `8074ef34` | `dp_program_from` | 436 | Testi: `Programming FlashROM...`. Dati: `global_uint`, `DataIndex`, `ucFRomAddressMask` +3 | `dp_display_text`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in` +2 | `dp_program_action`, `dp_program_from_action` |
| `8074f0e8` | `dp_verify_from` | 572 | Testi: `Verifying FlashROM...`. Dati: `global_uint`, `ucFRomAddressMask`, `FromRowNumber` +4 | `dp_display_text`, `dp_vnr`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in` +4 | `dp_verify_action`, `dp_program_action`, `dp_verify_from_action`, `dp_program_from_action` |
| `8074f324` | `dp_verify_from_action` | 56 | Dati: `support_status` | `dp_verify_from` | `dp_perform_action` |
| `8074f35c` | `dp_enc_program_from` | 464 | Testi: `Programming FlashROM...`. Dati: `global_uint`, `DataIndex`, `opcode` +3 | `dp_display_text`, `dp_get_bytes`, `dp_init_aes`, `dp_goto_state`, `dp_shift_in` +4 | `dp_program_action`, `dp_program_from_action` |
| `8074f52c` | `dp_program_from_action` | 144 | Dati: `error_code`, `support_status` | `dp_erase_from`, `dp_enc_program_from`, `dp_program_from`, `dp_verify_from` | `dp_perform_action` |
| `8074f5bc` | `dp_read_from` | 388 | Testi: `FlashROM Information:`, `===============================================…`. Dati: `FromRowNumber`, `global_buf1`, `opcode` | `dp_display_text`, `dp_vnr`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +3 | `dp_device_info_action` |
| `8074f740` | `dp_goto_state` | 620 | Dati: `current_jtag_state`, `global_jtag_i` | `dp_jtag_tms`, `dp_jtag_init` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_vnr`, `dp_load_bsr`, `dp_exit` +36 |
| `8074f9ac` | `dp_wait_cycles` | 124 | Dati: `global_jtag_i` | `dp_jtag_tms` | `dp_exit`, `dp_initialize`, `dp_program_urow`, `dp_read_factory_row`, `dp_read_urow` +28 |
| `8074fa28` | `dp_verify_nvm_block` | 1256 | Testi: `Verifying NVM block`. Dati: `NumOfPart`, `DataIndex`, `Par` +5 | `dp_display_text`, `dp_display_value`, `dp_get_bytes`, `dp_flush_global_buf2`, `dp_goto_state` +4 | `dp_verify_action`, `dp_verify_nvm_action` |
| `8074ff10` | `dp_verify_nvm_action` | 244 | Dati: `support_status`, `error_code` | `dp_verify_nvm_block` | `dp_perform_action` |
| `80750004` | `dp_program_nvm_block` | 1260 | Testi: `Programming NVM block`. Dati: `NumOfPart`, `DataIndex`, `Par` +6 | `dp_display_text`, `dp_display_value`, `dp_get_bytes`, `dp_flush_global_buf2`, `dp_goto_state` +5 | `dp_program_action`, `dp_program_nvm_action` |
| `807504f0` | `dp_enc_program_nvm_block` | 744 | Testi: `Programming NVM block`. Dati: `NumOfPart`, `DataIndex`, `Par` +3 | `dp_display_text`, `dp_display_value`, `dp_get_bytes`, `dp_init_aes`, `dp_goto_state` +4 | `dp_program_action`, `dp_program_nvm_action` |
| `807507d8` | `dp_program_nvm_action` | 384 | Dati: `support_status`, `error_code` | `dp_enc_program_nvm_block`, `dp_program_nvm_block` | `dp_perform_action` |
| `80750958` | `dp_erase_security` | 88 | Testi: `Erase Security...`. Dati: `device_security_flags`, `global_buf1` | `dp_display_text`, `dp_flush_global_buf1`, `dp_exe_erase` | `dp_erase_security_action`, `dp_program_security_action` |
| `807509b0` | `dp_erase_security_action` | 24 | Breve; unica chiamata a `dp_erase_security`. Dati: `device_security_flags` | `dp_erase_security` | `dp_perform_action` |
| `807509c8` | `dp_write_sec_key` | 116 | Dati: `opcode` | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_poll_device` | `dp_program_security` |
| `80750a3c` | `dp_program_ulock` | 872 | Dati: `device_family`, `global_uint`, `global_buf1` +4 | `dp_flush_global_buf1`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +3 | `dp_program_security` |
| `80750da4` | `dp_match_security` | 384 | Dati: `opcode`, `global_buf1`, `support_status` +1 | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_delay` +2 | `dp_initialize`, `dp_program_security` |
| `80750f24` | `dp_verify_enc_key` | 196 | Dati: `opcode`, `global_buf1`, `error_code` | `dp_init_aes`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` +2 | `dp_check_security_settings`, `dp_initialize`, `dp_write_enc_key` |
| `80750fe8` | `dp_write_enc_key` | 148 | Dati: `opcode`, `error_code` | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_poll_device` +1 | `dp_program_security` |
| `8075107c` | `dp_program_security` | 196 | Testi: `Programming Security...`. Dati: `error_code`, `support_status`, `device_security_flags` | `dp_display_text`, `dp_write_sec_key`, `dp_match_security`, `dp_write_enc_key`, `dp_program_ulock` | `dp_program_action`, `dp_program_security_action` |
| `80751140` | `dp_program_security_action` | 80 | Dati: `error_code`, `support_status` | `dp_erase_security`, `dp_program_security` | `dp_perform_action` |
| `80751190` | `dp_read_device_security` | 344 | Testi: `Reading Security...`. Dati: `device_family`, `opcode`, `global_uint` +2 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_flush_global_buf2` +1 | `dp_perform_action` |
| `807512e8` | `dp_program_silsig` | 392 | Testi: `Programming SILSIG...`. Dati: `device_family`, `global_buf1`, `device_security_flags` +4 | `dp_display_text`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +1 | `dp_program_action` |
| `80751470` | `dp_verify_m7_dmk` | 520 | Testi: `Failed to verify AES Sec...`, `Error: M7 Device Detected. Data file is not com…`, `Error: M7 Device is not Detected. Data file is …` +1. Dati: `global_buf1`, `opcode`, `global_buf2` +3 | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_shift_in_out` +2 | `dp_verify_id_dmk` |
| `80751678` | `dp_verify_m1_dmk` | 520 | Testi: `Failed to verify AES Sec...`, `Error: M1 Device Detected. Data file is not com…`, `Error: M1 Device is not Detected. Data file is …` +1. Dati: `global_buf1`, `opcode`, `global_buf2` +3 | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_shift_in_out` +2 | `dp_verify_id_dmk` |
| `80751880` | `dp_verify_id_dmk` | 100 | Dati: `return_bytes`, `error_code` | `dp_get_bytes`, `dp_init_aes`, `dp_verify_m7_dmk`, `dp_verify_m1_dmk` | `dp_perform_action` |
| `807518e4` | `dp_delay` | 48 |  | — | `dp_exit`, `dp_initialize`, `dp_poll_erase`, `dp_poll_device`, `dp_program_urow` +19 |
| `80751914` | `dp_clock` | 64 |  | `I43_SetGPIOEx`, `dp_delay` | `dp_jtag_tms`, `dp_jtag_tms_tdi` |
| `80751954` | `dp_jtag_init` | 104 |  | `I43_SetGPIOEx`, `dp_delay` | `dp_goto_state` |
| `807519bc` | `dp_jtag_tms` | 40 |  | `I43_SetGPIOEx`, `dp_clock` | `dp_goto_state`, `dp_wait_cycles` |
| `807519e4` | `dp_jtag_tms_tdi` | 68 |  | `I43_SetGPIOEx`, `dp_clock` | `dp_do_shift_in` |
| `80751a28` | `dp_jtag_tms_tdi_tdo` | 136 |  | `I43_SetGPIOEx`, `dp_delay`, `GpioGroupGet` | `dp_do_shift_in_out` |
| `80751ab0` | `dp_display_text` | 16 | Breve; unica chiamata a `Printf_B` | `Printf_B` | `dp_check_action`, `dp_read_idcode_action`, `dp_check_device_ID`, `dp_load_bsr`, `dp_check_security_settings` +38 |
| `80751ac0` | `dp_display_value` | 80 | Testi: `%lX`, `%ldn` | `Printf_B` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_display_urow`, `dp_exe_verify`, `dp_program_array` +5 |
| `80751b10` | `dp_display_array` | 164 | Testi: `%ld`, `%lX` | `Printf_B` | `dp_read_factory_row`, `dp_read_urow`, `dp_display_urow`, `dp_read_silsig`, `dp_read_from` |
| `80751bb4` | `delay` | 28 |  | — | — |
| `80751bf4` | `sendchar` | 48 |  | — | — |
| `80751c24` | `readchar` | 56 |  | — | — |
| `80751e08` | `dp_get_device_info` | 128 | Testi: `dp_get_device_info Start`, `dp_get_device_info End`. Dati: `Action_code` | `Printf_FB`, `CCD_PowerOff`, `read_file_sram`, `dp_gpio_init`, `dp_init_vars` +4 | `PM_Fpga` |
| `80751e88` | `dp_main` | 228 | Testi: `BATTERY NOT FULL`, `dp_program Error : Low Battery`, `dp_main`. Dati: `Action_code` | `GetBatLevel`, `ConfigGet`, `OSDClearPart`, `OSDTextMsg`, `Printf_FB` +5 | `PM_Fpga`, `FirmwareUpgradeStandard` |
| `80751f6c` | `dp_flush_global_buf1` | 60 | Dati: `global_uchar`, `global_buf1` | — | `dp_erase`, `dp_erase_array`, `dp_erase_from`, `dp_erase_security`, `dp_program_ulock` |
| `80751fa8` | `dp_flush_global_buf2` | 60 | Dati: `global_uchar`, `global_buf2` | — | `dp_verify_nvm_block`, `dp_program_nvm_block`, `dp_program_ulock`, `dp_read_device_security` |
| `80751fe4` | `dp_get_support_status` | 200 | Dati: `global_uint`, `support_status`, `global_ulong` +1 | `dp_get_bytes` | `dp_top`, `dp_get_device_info` |
| `807520ac` | `dp_init_vars` | 20 | Dati: `device_security_flags`, `error_code` | — | `dp_top`, `dp_get_device_info` |
| `807520c0` | `dp_compute_crc` | 112 | Dati: `global_uint`, `global_jtag_i`, `global_uchar` +1 | — | `dp_check_image_crc` |
| `80752130` | `dp_check_image_crc` | 568 | Testi: `%s`, `dp_check_image_crc------------------------------…`, `before --------- image_size_dp : %d` +5. Dati: `image_size_dp`, `requested_bytes`, `global_uint` +5 | `Printf_B`, `dp_get_bytes`, `dp_get_data`, `dp_compute_crc`, `dp_display_text` +1 | `dp_top`, `dp_get_device_info` |
| `80752368` | `dp_gpio_init` | 296 |  | `I43_SetGPIOEx`, `OsThreadSleepMS`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `dp_top`, `dp_get_device_info` |

## Hce/System/Columbus/Jtag\_Downloader/dpuser.c

1 funzioni, da `80751c5c` a `80751c5c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80751c5c` | `read_file_sram` | 428 | Testi: `i:\TOP.dat`, `NETWORK_MENU_USB_COMPUTER`, `ETWORK_MENU_USB_COMPUTER` +10. Dati: `image_buffer_dp` | `DirectFsFileOpen`, `DirectPoolAllocEx`, `Printf_B`, `DirectFsFileRead`, `DirectFsFileClose` +3 | `dp_get_device_info`, `dp_main` |

## Funzioni sparse

4 funzioni, da `80753030` a `80754f54`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80753030` | `LogFile_WriteLogText` | 100 | Testi: `File Write Err!` | `strlen`, `DirectFsFileWrite`, `Printf_B` | `LogFile_WriteLogFileHeader`, `LogFile_CheckScript` |
| `80753094` | `LogFile_WriteLogFileHeader` | 284 | Testi: `COLUMBUS-IE`, `COLUMBUS-LB`, `COLUMBUS-IEL` +2 | `LogFile_Type_ForHeader_ModelName`, `I43_GetClock`, `GetFWVersion_FOR_LogFileHeader`, `LogFile_GetOISVersion`, `sprintf` +1 | `LogFile_CheckScript` |
| `807531b0` | `LogFile_CheckScript` | 7588 | Testi: `i:\DSC_Log.txt`, `i:\SAMSUNG_DSC_LOG_FILE.TXT`, `File Open Err!` +158. Dati: `gLogHeader`, `gLogDataArray_Check`, `gLog_str` +3 | `DirectFsFileOpen`, `DirectFsFileClose`, `Set_LogFile_Write_Flag`, `InitLogFile`, `GetNumOfLogData` +7 | `Card_MountInternalDrive`, `MountMedia` |
| `80754f54` | `LogFile_CheckButtons` | 92 |  | `IsTeleButtonPressed`, `IsSh1ButtonPressed`, `Set_LogFile_Write_Flag` | — |
