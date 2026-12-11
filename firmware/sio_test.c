/* Identification-only SIO peripheral. No USB host or MIDI yet.
 * External non-inverting open-drain TX and safe input interfaces required.
 * Independently power Pico; do not connect Atari +5V.
 */
#include <stdint.h>
#include <stdbool.h>
#include "pico/stdlib.h"
#include "hardware/uart.h"
#ifndef MIDI_DEVICE
#define MIDI_DEVICE 0x6d
#endif
#define PORT uart0
#define TX_PIN 0
#define RX_PIN 1
#define CMD_PIN 2

static uint8_t checksum(const uint8_t *p, unsigned n)
{
    unsigned sum = 0;
    while (n--) {
        sum += *p++;
        sum = (sum & 255u) + (sum >> 8);
    }
    return (uint8_t)sum;
}

static void send_bytes(const uint8_t *p, unsigned n)
{
    uart_write_blocking(PORT, p, n);
    uart_tx_wait_blocking(PORT);
}

static void send_byte(uint8_t b) { send_bytes(&b, 1); }

int main(void)
{
    uint8_t frame[5];
    static const uint8_t id[8] = {'M','I','D','I',0,1,0,0};
    /* Steady LED confirms firmware has reached main(), even if SIO is idle. */
    gpio_init(PICO_DEFAULT_LED_PIN);
    gpio_set_dir(PICO_DEFAULT_LED_PIN, GPIO_OUT);
    gpio_put(PICO_DEFAULT_LED_PIN, true);

    uart_init(PORT, 19200);
    uart_set_format(PORT, 8, 1, UART_PARITY_NONE);
    uart_set_hw_flow(PORT, false, false);
    gpio_set_function(TX_PIN, GPIO_FUNC_UART);
    gpio_set_function(RX_PIN, GPIO_FUNC_UART);
    gpio_init(CMD_PIN);
    gpio_set_dir(CMD_PIN, GPIO_IN);
    gpio_pull_up(CMD_PIN);
    /* Wait for an idle bus rather than starting mid-command. */
    while (!gpio_get(CMD_PIN)) tight_loop_contents();
    while (true) {
        unsigned n = 0;
        bool invalid = false;
        while (gpio_get(CMD_PIN)) {
            if (uart_is_readable(PORT)) (void)uart_getc(PORT);
        }
        uint64_t deadline = time_us_64() + 20000;
        while (!gpio_get(CMD_PIN)) {
            while (uart_is_readable(PORT)) {
                uint8_t b = (uint8_t)uart_getc(PORT);
                if (n < sizeof frame) frame[n++] = b;
                else invalid = true;
            }
            if (time_us_64() >= deadline) {
                invalid = true;
                break;
            }
        }
        if (invalid) {
            while (!gpio_get(CMD_PIN)) {
                if (uart_is_readable(PORT)) (void)uart_getc(PORT);
            }
            continue;
        }
        /* The last byte should have finished before /COMMAND rises. */
        while (uart_is_readable(PORT)) {
            uint8_t b = (uint8_t)uart_getc(PORT);
            if (n < sizeof frame) frame[n++] = b;
            else invalid = true;
        }
        if (invalid || n != sizeof frame ||
            frame[0] != MIDI_DEVICE || checksum(frame, 4) != frame[4])
            continue;
        sleep_us(1000);
        if (!gpio_get(CMD_PIN)) continue;
        if (frame[1] != 0x49 || frame[2] || frame[3]) {
            send_byte(0x4e);
            continue;
        }
        send_byte(0x41);
        sleep_us(1000);
        send_byte(0x43);
        sleep_us(1000);
        send_bytes(id, sizeof id);
        send_byte(checksum(id, sizeof id));
    }
}
