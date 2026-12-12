# Atari keyboard navigation convention

All current and future MiDi PICO Player navigation views must support the four physical Atari cursor keys without CTRL. CTRL-modified arrows remain aliases.

| Direction | Plain key | OS CH plain / CTRL |
|---|---|---|
| Up | - | $0E / $8E |
| Down | = | $0F / $8F |
| Left | + | $06 / $86 |
| Right | * | $07 / $87 |

Use a shared CH input decoder and named directional constants in every menu, directory hierarchy, submenu, playlist, channel and instrument selection view. Preserve OS keyboard repeat and existing Return, Space, Escape and R actions. Text entry may treat punctuation literally during editing. Do not require simultaneous key presses for directional navigation.

The V0.3.9 panel already normalized the plain scan codes; the keyboard-only revision makes both forms explicit and adds on-screen hints. Current flat browser uses up/down for file selection, left/right for pages; the playback panel uses left/right for channel selection. Hierarchical directory navigation is not yet implemented; apply this convention when it is added. No Pico firmware changes required.

The separately delivered MIDIPICO-KEYS-source.zip contains the revised Atari generator, tests and resources. Mocked 6502 tests passed for all 256 CH values, both forms of all four directions, repeated navigation events, page crossing, channel bounds and existing playback/stop regressions. BOOT-KEYS.ATR preserves the eleven other files byte-for-byte; MIDIPICO-KEYS.XEX is 9633 bytes (SHA256 515da5992d93d76f655aacd7f1aa2b51195d708489261c66bcbc013f73dc5165). Real keyboard autorepeat and physical Atari testing remain pending. Source archive and boot disk are separate deliverables, not uploaded here.
