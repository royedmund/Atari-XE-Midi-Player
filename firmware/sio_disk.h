#pragma once
#include <stdbool.h>
#include <stdint.h>
void sio_disk_mount(void);
bool sio_disk_mounted(void);
void sio_disk_command(uint8_t cmd,uint16_t sector);
