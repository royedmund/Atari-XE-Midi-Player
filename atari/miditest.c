/* Atari XL/XE SIO identification diagnostic; cc65 target atari. */
#include <stdio.h>
#include <string.h>
#include <stdint.h>

#define DCB ((volatile unsigned char *)0x0300)
#ifndef MIDI_DEVICE
#define MIDI_DEVICE 0x6D
#endif

extern unsigned char sio_call(void);
static unsigned char reply[8];

int main(void)
{
    unsigned char s;
    unsigned int p = (unsigned int)reply;
    unsigned int i;
    DCB[0] = MIDI_DEVICE;
    DCB[1] = 1;
    DCB[2] = 0x49;
    DCB[3] = 0x40;
    DCB[4] = (unsigned char)p;
    DCB[5] = (unsigned char)(p >> 8);
    DCB[6] = 2;
    DCB[7] = 0;
    DCB[8] = sizeof(reply);
    DCB[9] = 0;
    DCB[10] = 0;
    DCB[11] = 0;
    puts("ATARI XE MIDI SIO TEST");
    s = sio_call();
    printf("SIO STATUS: $%02X\n", (unsigned int)s);
    if (s != 1) return 1;
    for (i = 0; i < sizeof(reply); ++i)
        printf("%02X ", (unsigned int)reply[i]);
    puts("");
    if (memcmp(reply, "MIDI", 4) != 0) {
        puts("UNEXPECTED DEVICE SIGNATURE");
        return 2;
    }
    printf("MIDI DEVICE V%u.%u\n", (unsigned int)reply[4],
           (unsigned int)reply[5]);
    puts("IDENTIFICATION PASSED");
    return 0;
}
