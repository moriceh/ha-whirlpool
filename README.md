# Whirlpool Appliances (Extended) — HACS

Custom Home Assistant integration overriding the built-in `whirlpool` integration with extended oven support (powered by [`moriceh/whirlpool-sixth-sense@oven-extended`](https://github.com/moriceh/whirlpool-sixth-sense/tree/oven-extended)).

## Features added over Home Assistant Core

- Support for `DDM_COOKING_BIO_SELF_CLEAN_MEAT_PROBE_TOURMALINE_V1`
- Dynamic cook mode discovery from Whirlpool `/api/v2/DeviceDataModel`
- Additional oven entities:
  - **Binary sensors**: Door, Door lock, Meat probe, Cleaning status
  - **Sensors**: Cook time elapsed, Cook time remaining, Preheat time remaining, Clean mode, Kitchen timer state/remaining/total
  - **Numbers**: Display brightness, Kitchen timer (minutes)
  - **Button**: Cancel kitchen timer
  - **Switches**: Control lock (child lock), Sabbath mode
- Multi-language translations (`de`, `en`, `es`, `fr`, `it`, `nl`, `pl`, `pt`)

## Installation via HACS

1. Open **HACS** → **Integrations** → **⋮** → **Custom repositories**
2. Add `https://github.com/moriceh/ha-whirlpool` with category **Integration**
3. Install **Whirlpool Appliances (Extended)** and restart Home Assistant.
