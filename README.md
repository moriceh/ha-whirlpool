# Whirlpool Appliances (Extended) for Home Assistant

Custom Home Assistant integration (HACS) extending the official `whirlpool` integration with:

- Support for additional Whirlpool EU oven models (including `DDM_COOKING_BIO_SELF_CLEAN_MEAT_PROBE_TOURMALINE_V1`)
- Dynamic cook mode discovery per oven via Whirlpool's `/api/v2/DeviceDataModel` (DDM)
- Extra oven entities:
  - **Binary sensors**: door open, door lock, meat probe plugged in, self-clean running
  - **Sensors**: cook time elapsed, cook time remaining, preheat time remaining, clean mode, kitchen timer state/remaining/total
  - **Numbers**: display brightness (`%`), kitchen timer (`min`)
  - **Buttons**: cancel kitchen timer
  - **Switches**: control lock (child lock), Sabbath mode
- Official Whirlpool translations in 8 languages (`de`, `en`, `es`, `fr`, `it`, `nl`, `pl`, `pt`)

## Installation via HACS

1. Open **HACS** → **Integrations** → **⋮** → **Custom repositories**
2. Add `https://github.com/moriceh/ha-whirlpool` with category **Integration**
3. Install **Whirlpool Appliances (Extended)** and restart Home Assistant
