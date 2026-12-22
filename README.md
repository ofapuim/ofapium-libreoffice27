# Ofapium Office

Ofapium Office is a desktop office suite based on the LibreOffice codebase.

## Applications

- **Writer** — documents and word processing
- **Calc** — spreadsheets
- **Impress** — presentations
- **Draw** — diagrams and vector graphics
- **Base** — databases
- **Math** — formula editing

## Branding

The Ofapium visual identity uses a blue-to-violet gradient and the circular white **of** mark.
Brand assets and icon-generation sources are in `branding/ofapium/`.

To generate the platform icon assets from a complete source checkout:

```sh
python3 branding/ofapium/generate_intro.py
```

The branding generator uses only the Python standard library. It writes Ofapium application icons for the Colibre themes, macOS, Windows, and Linux desktop launchers.

## Build

Ofapium Office uses the normal LibreOffice build system. See `README.md` in the upstream LibreOffice documentation and `autogen.sh` for the supported build prerequisites and configuration options.

## Compatibility

Ofapium Office retains support for common office formats, including ODF and Microsoft Office formats.
