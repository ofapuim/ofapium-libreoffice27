# Ofapium Office – branding

- `generate_assets.py` régénère tous les visuels à partir de `logo-source.png` (votre favicon).
- `ofapium-autogen.sh` (racine) lance `autogen.sh` avec `--with-product-name="Ofapium Office"`,
  `--with-vendor="Ofapium"` et `--with-branding=ofapium-brand`.
- Le nom affiché dans l'interface vient de `--with-product-name` (variable %PRODUCTNAME%).
- Les icônes Linux `main` et `startcenter` (sysui/desktop/icons) sont remplacées par votre logo.

Non traité volontairement : mentions de licence/copyright « LibreOffice », URLs, `donate2.png`
(image « Faire un don » d'origine, reprise par défaut), icônes individuelles Writer/Calc/Impress/…,
icônes Windows (.ico) et macOS (.icns).
