# Factory, calibration and logging: functions, part 2 of 2

[Home](../README.md) · [Factory, calibration and logging](README.md) · [previous](funzioni-01.md)

## FPGA programming (JTAG)

105 functions, `8074a244` to `80752368`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8074a244` | `dp_check_action` | 432 | Texts: `User Error: Action not found...`, `User Error: Data file does not contain the data…`. Data: `Action_code`, `error_code`, `support_status` | `dp_display_text` | `dp_perform_action` |
| `8074a3f4` | `dp_read_idcode_action` | 192 | Texts: `IDCODE:`. Data: `opcode`, `global_buf1`, `global_ulong` | `dp_goto_state`, `dp_shift_in`, `dp_shift_in_out`, `dp_display_text`, `dp_display_value` | `dp_perform_action` |
| `8074a4b4` | `dp_check_device_ID` | 2004 | Texts: `%s`, `dp_check_device_ID------------------------------…`, `global_buf1[0] : 0x%x` +9. Data: `opcode`, `global_buf1`, `device_ID` +7 | `Printf_B`, `dp_goto_state`, `dp_shift_in`, `dp_shift_in_out`, `dp_get_bytes` +2 | `dp_perform_action` |
| `8074ac88` | `dp_vnr` | 220 | Data: `device_ID` | `dp_goto_state`, `dp_shift_in` | `dp_initialize`, `dp_program_urow`, `dp_read_factory_row`, `dp_read_urow`, `dp_verify_from` +1 |
| `8074ad64` | `dp_load_bsr` | 100 | Texts: `Setting BSR Configurations...`. Data: `opcode` | `dp_display_text`, `dp_goto_state`, `dp_shift_in` | `dp_initialize` |
| `8074adc8` | `dp_exit` | 260 | Data: `opcode`, `global_uchar` | `dp_goto_state`, `dp_shift_in`, `dp_delay`, `dp_shift_in_out`, `dp_wait_cycles` | `dp_perform_action` |
| `8074aecc` | `dp_check_security_settings` | 1916 | Texts: `B_OFF`, `FROM Write/Erase is protected by pass key.`, `A valid pass key needs to be provided.` +26. Data: `Action_code`, `support_status`, `device_security_flags` +1 | `dp_verify_enc_key`, `dp_display_text` | `dp_perform_action` |
| `8074b648` | `dp_initialize` | 572 | Texts: `Initializing Target Device...`. Data: `opcode`, `global_uchar`, `error_code` +4 | `dp_display_text`, `dp_load_bsr`, `dp_vnr`, `dp_goto_state`, `dp_shift_in` +6 | `dp_perform_action` |
| `8074b884` | `dp_verify_action` | 408 | Data: `support_status`, `bol_eol_verify`, `error_code` | `dp_enc_verify_array`, `dp_verify_array`, `dp_verify_from`, `dp_verify_nvm_block` | `dp_perform_action` |
| `8074ba1c` | `dp_poll_erase` | 208 | Data: `opcode`, `global_ulong`, `global_uchar` +1 | `dp_goto_state`, `dp_shift_in`, `dp_delay`, `dp_shift_in_out` | `dp_exe_erase` |
| `8074baec` | `dp_poll_device` | 192 | Data: `opcode`, `global_uchar`, `global_ulong` +1 | `dp_goto_state`, `dp_shift_in`, `dp_delay`, `dp_shift_in_out` | `dp_program_urow`, `dp_exe_program`, `dp_exe_verify`, `dp_enc_program_rlock`, `dp_program_rlock` +7 |
| `8074bbac` | `dp_program_urow` | 1080 | Texts: `Programming UROW...`. Data: `global_uchar`, `global_buf1`, `opcode` +4 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay` +4 | `dp_exe_erase` |
| `8074bfe4` | `dp_output_security` | 524 | Texts: `Security Setting :`, `===============================================…`, `FlashROM Write/Erase protected by pass key.` +11. Data: `device_security_flags`, `device_family` | `dp_display_text` | `dp_device_info_action` |
| `8074c1f0` | `dp_read_factory_row` | 272 | Texts: `Reading Factory Row...`, `FSN:`. Data: `opcode`, `global_buf1` | `dp_display_text`, `dp_vnr`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +3 | `dp_device_info_action` |
| `8074c300` | `dp_read_urow` | 188 | Texts: `ACTEL_SLOG_UROW =`. Data: `opcode`, `global_buf2`, `cycle_count` | `dp_vnr`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay` +3 | `dp_exe_erase`, `dp_verify_device_info_action`, `dp_device_info_action` |
| `8074c3bc` | `dp_exe_erase` | 272 | Texts: `Failed Erease Operation`. Data: `global_buf1`, `opcode`, `error_code` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_poll_erase`, `dp_program_urow` +2 | `dp_erase`, `dp_erase_all_action`, `dp_erase_array`, `dp_erase_from`, `dp_erase_security` |
| `8074c4cc` | `dp_erase` | 256 | Texts: `Erase...`. Data: `support_status`, `global_buf1`, `global_uchar` | `dp_display_text`, `dp_flush_global_buf1`, `dp_exe_erase`, `dp_get_bytes` | `dp_program_action`, `dp_erase_action` |
| `8074c5cc` | `dp_program_action` | 792 | Data: `support_status`, `error_code`, `bol_eol_verify` | `dp_erase`, `dp_enc_program_array`, `dp_enc_verify_array`, `dp_enc_program_rlock`, `dp_program_array` +10 | `dp_perform_action` |
| `8074c8e4` | `dp_erase_action` | 72 | Data: `support_status`, `device_security_flags` | `dp_erase` | `dp_perform_action` |
| `8074c92c` | `dp_erase_all_action` | 84 | Texts: `Erase FPGA Array, FlashROM and Security Settings…`. Data: `device_security_flags`, `global_buf1` | `dp_display_text`, `dp_exe_erase` | `dp_perform_action` |
| `8074c980` | `dp_verify_device_info_action` | 448 | Texts: `Verifying device info...`, `User LOCK Setting Error...`, `UROW Setting Error...` +1. Data: `device_family`, `device_security_flags`, `global_ulong` +5 | `dp_display_text`, `dp_get_bytes`, `dp_read_urow` | `dp_perform_action` |
| `8074cb40` | `dp_display_urow` | 132 | Texts: `User information:`, `CYCLE COUNT:`, `CHECKSUM =` +2. Data: `cycle_count`, `global_buf2` | `dp_display_text`, `dp_display_value`, `dp_display_array` | `dp_device_info_action` |
| `8074cbc4` | `dp_read_silsig` | 148 | Texts: `SILSIG:`. Data: `opcode`, `global_buf1` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_shift_in_out`, `dp_display_text` +1 | `dp_device_info_action` |
| `8074cc58` | `dp_device_info_action` | 100 | Data: `device_security_flags`, `support_status` | `dp_read_silsig`, `dp_read_urow`, `dp_display_urow`, `dp_read_from`, `dp_read_factory_row` +1 | `dp_perform_action` |
| `8074ccbc` | `dp_perform_action` | 828 | Texts: `Action_code`, `Action not found...`. Data: `error_code`, `Action_code`, `support_status` | `dp_check_device_ID`, `dp_exit`, `dp_initialize`, `dp_read_device_security`, `dp_check_action` +22 | `dp_top`, `dp_get_device_info` |
| `8074cff8` | `dp_top` | 176 | Texts: `FPGA CPU DOWNLOADER START`, `CRC CHECK START`, `CRC CHECK END` +2. Data: `error_code` | `dp_gpio_init`, `TM_DrawMessagePos`, `dp_init_vars`, `dp_check_image_crc`, `dp_get_support_status` +2 | `dp_main` |
| `8074d0a8` | `dp_init_aes` | 124 | Data: `opcode` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay` | `dp_enc_verify_array`, `dp_enc_program_array`, `dp_enc_data_authentication`, `dp_enc_program_from`, `dp_enc_program_nvm_block` +2 |
| `8074d124` | `dp_do_shift_in` | 392 | Data: `bit_buf`, `idx`, `data_buf` +1 | `dp_jtag_tms_tdi` | `dp_shift_in`, `dp_shift_in_out`, `dp_get_and_shift_in` |
| `8074d2ac` | `dp_shift_in` | 364 | Data: `current_jtag_state`, `dp_preir_length`, `dp_postir_length` +5 | `dp_do_shift_in` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_vnr`, `dp_load_bsr`, `dp_exit` +34 |
| `8074d418` | `dp_do_shift_in_out` | 620 | Data: `bit_buf`, `idx`, `data_buf` +1 | `dp_jtag_tms_tdi_tdo` | `dp_shift_in_out` |
| `8074d684` | `dp_shift_in_out` | 368 | Data: `current_jtag_state`, `dp_preir_length`, `dp_postir_length` +5 | `dp_do_shift_in_out`, `dp_do_shift_in` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_exit`, `dp_initialize`, `dp_poll_erase` +18 |
| `8074d7f4` | `dp_get_and_shift_in` | 608 | Data: `current_jtag_state`, `requested_bytes`, `return_bytes` +7 | `dp_do_shift_in`, `dp_get_data` | `dp_enc_program_rlock`, `dp_program_rlock`, `dp_load_row_data`, `dp_load_enc_row_data`, `dp_program_from` +7 |
| `8074da54` | `dp_get_and_shift_in_out` | 160 | Texts: `Error: Page buffer size is not big enough...`. Data: `requested_bytes`, `return_bytes`, `page_buffer_ptr` | `dp_get_data`, `dp_shift_in_out`, `dp_display_text` | `dp_enc_program_nvm_block` |
| `8074daf4` | `dp_get_bytes` | 272 | Texts: `dp_get_bytes`, `%s`, `var_ID : %d byte_index:%d requested_bytes:%d` +2. Data: `return_bytes` | `Printf_B`, `dp_get_data` | `dp_check_device_ID`, `dp_initialize`, `dp_program_urow`, `dp_erase`, `dp_verify_device_info_action` +16 |
| `8074dc04` | `dp_get_data_block_address` | 280 | Data: `current_var_ID`, `current_block_address`, `image_size_dp` | `dp_get_bytes` | `dp_get_data` |
| `8074dd1c` | `dp_get_data` | 204 | Data: `current_block_address`, `image_buffer_dp`, `image_size_dp` +1 | `dp_get_data_block_address` | `dp_get_and_shift_in`, `dp_get_and_shift_in_out`, `dp_get_bytes`, `dp_check_image_crc` |
| `8074dde8` | `dp_erase_array` | 68 | Texts: `Erase FPGA Array...`. Data: `global_buf1` | `dp_display_text`, `dp_flush_global_buf1`, `dp_exe_erase` | `dp_erase_array_action`, `dp_program_array_action` |
| `8074de2c` | `dp_erase_array_action` | 24 | Short; only call is to `dp_erase_array`. Data: `device_security_flags` | `dp_erase_array` | `dp_perform_action` |
| `8074de44` | `dp_exe_program` | 84 | Data: `opcode` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_poll_device` | `dp_program_array`, `dp_enc_program_array` |
| `8074de98` | `dp_exe_verify` | 580 | Texts: `Verify 0 failed Row Number :`, `Verify 1 failed Row Number :`. Data: `opcode`, `bol_eol_verify`, `error_code` +3 | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_poll_device` +3 | `dp_verify_array`, `dp_enc_verify_array` |
| `8074e0dc` | `dp_reset_address` | 128 | Data: `opcode`, `global_uchar` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` | `dp_verify_array`, `dp_program_array`, `dp_enc_verify_array`, `dp_enc_program_array`, `dp_enc_data_authentication` |
| `8074e15c` | `dp_increment_address` | 128 | Data: `opcode`, `global_uchar` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` | `dp_verify_array`, `dp_program_array`, `dp_enc_verify_array`, `dp_enc_program_array` |
| `8074e1dc` | `dp_enc_program_rlock` | 332 | Texts: `Programming Rlock...`. Data: `opcode`, `DataIndex`, `device_SD` +2 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` +2 | `dp_program_action`, `dp_program_array_action` |
| `8074e328` | `dp_program_rlock` | 404 | Texts: `Programming RLOCK...`, `Failed to program RLOCK`. Data: `opcode`, `DataIndex`, `device_SD` +3 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` +1 | `dp_program_action`, `dp_program_array_action` |
| `8074e4bc` | `dp_load_row_data` | 240 | Data: `opcode`, `device_SD`, `SDNumber` +2 | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` | `dp_verify_array`, `dp_program_array` |
| `8074e5ac` | `dp_verify_array` | 272 | Texts: `Verifying FPGA Array...`. Data: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_reset_address`, `dp_load_row_data`, `dp_exe_verify`, `dp_increment_address` | `dp_verify_action`, `dp_program_action`, `dp_verify_array_action`, `dp_program_array_action` |
| `8074e6bc` | `dp_program_array` | 284 | Texts: `Programming FPGA Array...`, `Failed to program FPGA Array at row`. Data: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_reset_address`, `dp_load_row_data`, `dp_exe_program`, `dp_increment_address` +1 | `dp_program_action`, `dp_program_array_action` |
| `8074e7d8` | `dp_load_enc_row_data` | 244 | Data: `opcode`, `device_SD`, `SDNumber` +2 | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_delay` | `dp_enc_verify_array`, `dp_enc_program_array`, `dp_enc_data_authentication` |
| `8074e8cc` | `dp_enc_verify_array` | 280 | Texts: `Verifying FPGA Array...`. Data: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_init_aes`, `dp_reset_address`, `dp_load_enc_row_data`, `dp_exe_verify` +1 | `dp_verify_action`, `dp_program_action`, `dp_verify_array_action`, `dp_program_array_action` |
| `8074e9e4` | `dp_verify_array_action` | 108 | Data: `support_status`, `bol_eol_verify`, `error_code` | `dp_enc_verify_array`, `dp_verify_array` | `dp_perform_action` |
| `8074ea50` | `dp_enc_program_array` | 292 | Texts: `Programming FPGA Array...`, `Failed to program FPGA Array at row`. Data: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_init_aes`, `dp_reset_address`, `dp_load_enc_row_data`, `dp_exe_program` +2 | `dp_program_action`, `dp_program_array_action` |
| `8074eb74` | `dp_exe_authentication` | 176 | Texts: `Failed to authenticate the encrypted data.`. Data: `opcode`, `global_uchar`, `error_code` | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_shift_in_out` +1 | `dp_enc_data_authentication` |
| `8074ec24` | `dp_enc_data_authentication` | 300 | Texts: `Performing Data Authentication...`. Data: `device_rows`, `DataIndex`, `RowNumber` +1 | `dp_display_text`, `dp_init_aes`, `dp_reset_address`, `dp_load_enc_row_data`, `dp_exe_authentication` | `dp_program_action`, `dp_enc_data_authentication_action`, `dp_program_array_action` |
| `8074ed50` | `dp_enc_data_authentication_action` | 8 | Short; only call is to `dp_enc_data_authentication` | `dp_enc_data_authentication` | `dp_perform_action` |
| `8074ed58` | `dp_program_array_action` | 276 | Data: `support_status`, `error_code`, `bol_eol_verify` | `dp_erase_array`, `dp_enc_program_array`, `dp_enc_data_authentication`, `dp_enc_verify_array`, `dp_enc_program_rlock` +3 | `dp_perform_action` |
| `8074ee6c` | `dp_erase_from` | 168 | Texts: `Erase FlashROM...`. Data: `global_buf1`, `device_security_flags`, `global_uchar` | `dp_display_text`, `dp_flush_global_buf1`, `dp_get_bytes`, `dp_exe_erase` | `dp_erase_from_action`, `dp_program_from_action` |
| `8074ef14` | `dp_erase_from_action` | 32 | Short; only call is to `dp_erase_from`. Data: `device_security_flags` | `dp_erase_from` | `dp_perform_action` |
| `8074ef34` | `dp_program_from` | 436 | Texts: `Programming FlashROM...`. Data: `global_uint`, `DataIndex`, `ucFRomAddressMask` +3 | `dp_display_text`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in` +2 | `dp_program_action`, `dp_program_from_action` |
| `8074f0e8` | `dp_verify_from` | 572 | Texts: `Verifying FlashROM...`. Data: `global_uint`, `ucFRomAddressMask`, `FromRowNumber` +4 | `dp_display_text`, `dp_vnr`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in` +4 | `dp_verify_action`, `dp_program_action`, `dp_verify_from_action`, `dp_program_from_action` |
| `8074f324` | `dp_verify_from_action` | 56 | Data: `support_status` | `dp_verify_from` | `dp_perform_action` |
| `8074f35c` | `dp_enc_program_from` | 464 | Texts: `Programming FlashROM...`. Data: `global_uint`, `DataIndex`, `opcode` +3 | `dp_display_text`, `dp_get_bytes`, `dp_init_aes`, `dp_goto_state`, `dp_shift_in` +4 | `dp_program_action`, `dp_program_from_action` |
| `8074f52c` | `dp_program_from_action` | 144 | Data: `error_code`, `support_status` | `dp_erase_from`, `dp_enc_program_from`, `dp_program_from`, `dp_verify_from` | `dp_perform_action` |
| `8074f5bc` | `dp_read_from` | 388 | Texts: `FlashROM Information:`, `===============================================…`. Data: `FromRowNumber`, `global_buf1`, `opcode` | `dp_display_text`, `dp_vnr`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +3 | `dp_device_info_action` |
| `8074f740` | `dp_goto_state` | 620 | Data: `current_jtag_state`, `global_jtag_i` | `dp_jtag_tms`, `dp_jtag_init` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_vnr`, `dp_load_bsr`, `dp_exit` +36 |
| `8074f9ac` | `dp_wait_cycles` | 124 | Data: `global_jtag_i` | `dp_jtag_tms` | `dp_exit`, `dp_initialize`, `dp_program_urow`, `dp_read_factory_row`, `dp_read_urow` +28 |
| `8074fa28` | `dp_verify_nvm_block` | 1256 | Texts: `Verifying NVM block`. Data: `NumOfPart`, `DataIndex`, `Par` +5 | `dp_display_text`, `dp_display_value`, `dp_get_bytes`, `dp_flush_global_buf2`, `dp_goto_state` +4 | `dp_verify_action`, `dp_verify_nvm_action` |
| `8074ff10` | `dp_verify_nvm_action` | 244 | Data: `support_status`, `error_code` | `dp_verify_nvm_block` | `dp_perform_action` |
| `80750004` | `dp_program_nvm_block` | 1260 | Texts: `Programming NVM block`. Data: `NumOfPart`, `DataIndex`, `Par` +6 | `dp_display_text`, `dp_display_value`, `dp_get_bytes`, `dp_flush_global_buf2`, `dp_goto_state` +5 | `dp_program_action`, `dp_program_nvm_action` |
| `807504f0` | `dp_enc_program_nvm_block` | 744 | Texts: `Programming NVM block`. Data: `NumOfPart`, `DataIndex`, `Par` +3 | `dp_display_text`, `dp_display_value`, `dp_get_bytes`, `dp_init_aes`, `dp_goto_state` +4 | `dp_program_action`, `dp_program_nvm_action` |
| `807507d8` | `dp_program_nvm_action` | 384 | Data: `support_status`, `error_code` | `dp_enc_program_nvm_block`, `dp_program_nvm_block` | `dp_perform_action` |
| `80750958` | `dp_erase_security` | 88 | Texts: `Erase Security...`. Data: `device_security_flags`, `global_buf1` | `dp_display_text`, `dp_flush_global_buf1`, `dp_exe_erase` | `dp_erase_security_action`, `dp_program_security_action` |
| `807509b0` | `dp_erase_security_action` | 24 | Short; only call is to `dp_erase_security`. Data: `device_security_flags` | `dp_erase_security` | `dp_perform_action` |
| `807509c8` | `dp_write_sec_key` | 116 | Data: `opcode` | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_poll_device` | `dp_program_security` |
| `80750a3c` | `dp_program_ulock` | 872 | Data: `device_family`, `global_uint`, `global_buf1` +4 | `dp_flush_global_buf1`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +3 | `dp_program_security` |
| `80750da4` | `dp_match_security` | 384 | Data: `opcode`, `global_buf1`, `support_status` +1 | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_delay` +2 | `dp_initialize`, `dp_program_security` |
| `80750f24` | `dp_verify_enc_key` | 196 | Data: `opcode`, `global_buf1`, `error_code` | `dp_init_aes`, `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles` +2 | `dp_check_security_settings`, `dp_initialize`, `dp_write_enc_key` |
| `80750fe8` | `dp_write_enc_key` | 148 | Data: `opcode`, `error_code` | `dp_goto_state`, `dp_shift_in`, `dp_get_and_shift_in`, `dp_wait_cycles`, `dp_poll_device` +1 | `dp_program_security` |
| `8075107c` | `dp_program_security` | 196 | Texts: `Programming Security...`. Data: `error_code`, `support_status`, `device_security_flags` | `dp_display_text`, `dp_write_sec_key`, `dp_match_security`, `dp_write_enc_key`, `dp_program_ulock` | `dp_program_action`, `dp_program_security_action` |
| `80751140` | `dp_program_security_action` | 80 | Data: `error_code`, `support_status` | `dp_erase_security`, `dp_program_security` | `dp_perform_action` |
| `80751190` | `dp_read_device_security` | 344 | Texts: `Reading Security...`. Data: `device_family`, `opcode`, `global_uint` +2 | `dp_display_text`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_flush_global_buf2` +1 | `dp_perform_action` |
| `807512e8` | `dp_program_silsig` | 392 | Texts: `Programming SILSIG...`. Data: `device_family`, `global_buf1`, `device_security_flags` +4 | `dp_display_text`, `dp_get_bytes`, `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles` +1 | `dp_program_action` |
| `80751470` | `dp_verify_m7_dmk` | 520 | Texts: `Failed to verify AES Sec...`, `Error: M7 Device Detected. Data file is not com…`, `Error: M7 Device is not Detected. Data file is …` +1. Data: `global_buf1`, `opcode`, `global_buf2` +3 | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_shift_in_out` +2 | `dp_verify_id_dmk` |
| `80751678` | `dp_verify_m1_dmk` | 520 | Texts: `Failed to verify AES Sec...`, `Error: M1 Device Detected. Data file is not com…`, `Error: M1 Device is not Detected. Data file is …` +1. Data: `global_buf1`, `opcode`, `global_buf2` +3 | `dp_goto_state`, `dp_shift_in`, `dp_wait_cycles`, `dp_delay`, `dp_shift_in_out` +2 | `dp_verify_id_dmk` |
| `80751880` | `dp_verify_id_dmk` | 100 | Data: `return_bytes`, `error_code` | `dp_get_bytes`, `dp_init_aes`, `dp_verify_m7_dmk`, `dp_verify_m1_dmk` | `dp_perform_action` |
| `807518e4` | `dp_delay` | 48 |  | — | `dp_exit`, `dp_initialize`, `dp_poll_erase`, `dp_poll_device`, `dp_program_urow` +19 |
| `80751914` | `dp_clock` | 64 |  | `I43_SetGPIOEx`, `dp_delay` | `dp_jtag_tms`, `dp_jtag_tms_tdi` |
| `80751954` | `dp_jtag_init` | 104 |  | `I43_SetGPIOEx`, `dp_delay` | `dp_goto_state` |
| `807519bc` | `dp_jtag_tms` | 40 |  | `I43_SetGPIOEx`, `dp_clock` | `dp_goto_state`, `dp_wait_cycles` |
| `807519e4` | `dp_jtag_tms_tdi` | 68 |  | `I43_SetGPIOEx`, `dp_clock` | `dp_do_shift_in` |
| `80751a28` | `dp_jtag_tms_tdi_tdo` | 136 |  | `I43_SetGPIOEx`, `dp_delay`, `GpioGroupGet` | `dp_do_shift_in_out` |
| `80751ab0` | `dp_display_text` | 16 | Short; only call is to `Printf_B` | `Printf_B` | `dp_check_action`, `dp_read_idcode_action`, `dp_check_device_ID`, `dp_load_bsr`, `dp_check_security_settings` +38 |
| `80751ac0` | `dp_display_value` | 80 | Texts: `%lX`, `%ldn` | `Printf_B` | `dp_read_idcode_action`, `dp_check_device_ID`, `dp_display_urow`, `dp_exe_verify`, `dp_program_array` +5 |
| `80751b10` | `dp_display_array` | 164 | Texts: `%ld`, `%lX` | `Printf_B` | `dp_read_factory_row`, `dp_read_urow`, `dp_display_urow`, `dp_read_silsig`, `dp_read_from` |
| `80751bb4` | `delay` | 28 |  | — | — |
| `80751bf4` | `sendchar` | 48 |  | — | — |
| `80751c24` | `readchar` | 56 |  | — | — |
| `80751e08` | `dp_get_device_info` | 128 | Texts: `dp_get_device_info Start`, `dp_get_device_info End`. Data: `Action_code` | `Printf_FB`, `CCD_PowerOff`, `read_file_sram`, `dp_gpio_init`, `dp_init_vars` +4 | `PM_Fpga` |
| `80751e88` | `dp_main` | 228 | Texts: `BATTERY NOT FULL`, `dp_program Error : Low Battery`, `dp_main`. Data: `Action_code` | `GetBatLevel`, `ConfigGet`, `OSDClearPart`, `OSDTextMsg`, `Printf_FB` +5 | `PM_Fpga`, `FirmwareUpgradeStandard` |
| `80751f6c` | `dp_flush_global_buf1` | 60 | Data: `global_uchar`, `global_buf1` | — | `dp_erase`, `dp_erase_array`, `dp_erase_from`, `dp_erase_security`, `dp_program_ulock` |
| `80751fa8` | `dp_flush_global_buf2` | 60 | Data: `global_uchar`, `global_buf2` | — | `dp_verify_nvm_block`, `dp_program_nvm_block`, `dp_program_ulock`, `dp_read_device_security` |
| `80751fe4` | `dp_get_support_status` | 200 | Data: `global_uint`, `support_status`, `global_ulong` +1 | `dp_get_bytes` | `dp_top`, `dp_get_device_info` |
| `807520ac` | `dp_init_vars` | 20 | Data: `device_security_flags`, `error_code` | — | `dp_top`, `dp_get_device_info` |
| `807520c0` | `dp_compute_crc` | 112 | Data: `global_uint`, `global_jtag_i`, `global_uchar` +1 | — | `dp_check_image_crc` |
| `80752130` | `dp_check_image_crc` | 568 | Texts: `%s`, `dp_check_image_crc------------------------------…`, `before --------- image_size_dp : %d` +5. Data: `image_size_dp`, `requested_bytes`, `global_uint` +5 | `Printf_B`, `dp_get_bytes`, `dp_get_data`, `dp_compute_crc`, `dp_display_text` +1 | `dp_top`, `dp_get_device_info` |
| `80752368` | `dp_gpio_init` | 296 |  | `I43_SetGPIOEx`, `OsThreadSleepMS`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `dp_top`, `dp_get_device_info` |

## Hce/System/Columbus/Jtag\_Downloader/dpuser.c

1 function, `80751c5c` to `80751c5c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80751c5c` | `read_file_sram` | 428 | Texts: `i:\TOP.dat`, `NETWORK_MENU_USB_COMPUTER`, `ETWORK_MENU_USB_COMPUTER` +10. Data: `image_buffer_dp` | `DirectFsFileOpen`, `DirectPoolAllocEx`, `Printf_B`, `DirectFsFileRead`, `DirectFsFileClose` +3 | `dp_get_device_info`, `dp_main` |

## Scattered functions

4 functions, `80753030` to `80754f54`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80753030` | `LogFile_WriteLogText` | 100 | Texts: `File Write Err!` | `strlen`, `DirectFsFileWrite`, `Printf_B` | `LogFile_WriteLogFileHeader`, `LogFile_CheckScript` |
| `80753094` | `LogFile_WriteLogFileHeader` | 284 | Texts: `COLUMBUS-IE`, `COLUMBUS-LB`, `COLUMBUS-IEL` +2 | `LogFile_Type_ForHeader_ModelName`, `I43_GetClock`, `GetFWVersion_FOR_LogFileHeader`, `LogFile_GetOISVersion`, `sprintf` +1 | `LogFile_CheckScript` |
| `807531b0` | `LogFile_CheckScript` | 7588 | Texts: `i:\DSC_Log.txt`, `i:\SAMSUNG_DSC_LOG_FILE.TXT`, `File Open Err!` +158. Data: `gLogHeader`, `gLogDataArray_Check`, `gLog_str` +3 | `DirectFsFileOpen`, `DirectFsFileClose`, `Set_LogFile_Write_Flag`, `InitLogFile`, `GetNumOfLogData` +7 | `Card_MountInternalDrive`, `MountMedia` |
| `80754f54` | `LogFile_CheckButtons` | 92 |  | `IsTeleButtonPressed`, `IsSh1ButtonPressed`, `Set_LogFile_Write_Flag` | — |
