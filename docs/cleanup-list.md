# Webflow cleanup list (for approval, nothing below is deleted yet)

Site `silal-io` (`6af6abc2f949633d954e70a8`). Backup before any change: `6b24ac79f121439559641942` (2026-12-18 03:46 UTC).
Order: build the new Home and About first, check them on staging, then delete in this order: elements, components, interactions, CMS, styles, variables.

## 1. Old Home page content (page `Home`)
- `main.page-wrapper` with 7 old sections (`section` ×3, `#mapSec`, `.io-why`, unnamed "The site" section, `.io-press`)
- `footer.io-footer`

## 2. Components (5)
| Component | Group | Instances |
|---|---|---|
| News Feature | Innovation Oasis | 1 |
| Method Step | Innovation Oasis | 0 |
| Site Place | Innovation Oasis | 0 |
| Site Place Card | Innovation Oasis | 1 |
| Method Step Card | Home | 1 |

## 3. Interactions (2) — DONE 2026-12-18 (deleted, site has 0 Interactions)
- `i-ed14fab3` Button Hover (site-wide, hover)
- `i-d6638482` Hero Text Scroll (Home, scroll)

## 4. CMS collections (3) and their template pages
- Method Steps (`6afaac1899e8bf9da932bf54`), template /method-steps
- Site Places (`6afaac1999e8bf9da932bf88`), template /site-places
- News (`6afaac19ff16938ceaa1bc79`), template /news
The API cannot delete a collection: this step is manual in Webflow (CMS panel, collection settings, Delete collection).

## 5. Variables (Base collection, 12 old)
Black, Blue, White Smoke, text-black-secondary, White, Green Yellow, Map / No data, Map / Low, Map / Medium, Map / High, Map / UAE, Site / Ground.
Plus the draft collection **Silal tokens** (`collection-a4a6e633-b97d-6335-daa1-5f40011f1924`, made in this build, used by no style).

**Correction 2026-12-23: do NOT delete "Silal tokens" yet.** The published CSS shows about 80 Style panel values linked to it (`var(--_silal-tokens---color-primary-ink)` 48×, `--color-primary` 31×, `--color-primary-deep` 1×, plus 10 space/text values), for example `.button.button--primary` and `.training-request__price`. Deleting the collection would break those colours. First relink every such value to the Base collection Variable of the same name (same values), check the published CSS has no `--_silal-tokens---` left, then delete.

## 6. Styles: 435 old styles (incl. combos)
Five were renamed on 2026-12-18 so the new BEM names start clean: `section`, `container`, `grid`, `hero`, `button` are now `legacy-*` (old elements unchanged).

- **align** (1): `.align-center`
- **aspect** (4): `.aspect-ratio-landscape`, `.aspect-ratio-portrait`, `.aspect-ratio-square`, `.aspect-ratio-widescreen`
- **background** (4): `.background-color-alternate`, `.background-color-primary`, `.background-color-secondary`, `.background-color-tertiary`
- **body** (5): `.body-large`, `.body-large.text-black-secondary`, `.body-lead`, `.body-lead.text-black`, `.body-lead.text-blue`
- **btn** (12): `.btn-line`, `.btn-line-wrapper`, `.btn-line-wrapper.variant-6`, `.btn-line.is-1`, `.btn-line.is-1.variant-7`, `.btn-line.is-2`, `.btn-line.is-2.variant-8`, `.btn-text`, `.btn-text.is-1`, `.btn-text.is-1.variant-4`, `.btn-text.is-2`, `.btn-text.is-2.variant-5`
- **legacy** (6): `.legacy-button`, `.legacy-container`, `.legacy-grid`, `.legacy-hero`, `.legacy-hero.is-2`, `.legacy-section`
- **button** (14): `.button-2`, `.button-2.is-form-submit`, `.button-2.is-icon`, `.button-2.is-large`, `.button-2.is-secondary`, `.button-2.is-small`, `.button-2.is-text`, `.button-group`, `.button-inner`, `.button-inner.variant-2`, `.button-text-wrapper`, `.button-text-wrapper.variant-3`, `.button-underline-black`, `.button-underline-black.variant`
- **color** (2): `.color-graind`, `.color-graind.is-gradient`
- **container** (5): `.container-large`, `.container-large-2`, `.container-large-3`, `.container-medium`, `.container-small`
- **eye** (1): `.eye-brow`
- **form** (15): `.form_checkbox`, `.form_checkbox-icon`, `.form_checkbox-label`, `.form_component`, `.form_field-wrapper`, `.form_form`, `.form_input`, `.form_input.is-select-input`, `.form_input.is-text-area`, `.form_label`, `.form_message-error`, `.form_message-success`, `.form_radio`, `.form_radio-icon`, `.form_radio-label`
- **fs** (45): `.fs-styleguide_1-col`, `.fs-styleguide_2-col`, `.fs-styleguide_2-col.is-align-start`, `.fs-styleguide_3-col`, `.fs-styleguide_3-col.is-align-start`, `.fs-styleguide_4-col`, `.fs-styleguide_background`, `.fs-styleguide_background-space`, `.fs-styleguide_buttons`, `.fs-styleguide_classes`, `.fs-styleguide_colors`, `.fs-styleguide_component`, `.fs-styleguide_empty-box`, `.fs-styleguide_header`, `.fs-styleguide_header-block`, `.fs-styleguide_heading-header`, `.fs-styleguide_heading-medium`, `.fs-styleguide_headings`, `.fs-styleguide_hero-label`, `.fs-styleguide_icons`, `.fs-styleguide_item`, `.fs-styleguide_item-header`, `.fs-styleguide_item-wrapper`, `.fs-styleguide_item.is-stretch`, `.fs-styleguide_label`, `.fs-styleguide_label.is-tag`, `.fs-styleguide_margins`, `.fs-styleguide_max-width`, `.fs-styleguide_message`, `.fs-styleguide_other-tags`, `.fs-styleguide_paddings`, `.fs-styleguide_row`, `.fs-styleguide_section`, `.fs-styleguide_section-header`, `.fs-styleguide_section.is-vertical`, `.fs-styleguide_spacer-box`, `.fs-styleguide_spacers`, `.fs-styleguide_spacing`, `.fs-styleguide_spacing-all`, `.fs-styleguide_spacing-directions`, `.fs-styleguide_spacing-sizes`, `.fs-styleguide_structure`, `.fs-styleguide_text-classes`, `.fs-styleguide_utility-classes`, `.fs-styleguide_webflow-elements`
- **global** (1): `.global-styles`
- **heading** (12): `.heading`, `.heading-style-h1`, `.heading-style-h1-2`, `.heading-style-h1-3`, `.heading-style-h1.is-hero`, `.heading-style-h1.text-blue`, `.heading-style-h2`, `.heading-style-h2.text-black-secondary`, `.heading-style-h3`, `.heading-style-h4`, `.heading-style-h5`, `.heading-style-h6`
- **hero** (4): `.hero-eyebrow`, `.hero-image`, `.hero-shade`, `.hero-sub`
- **hide** (4): `.hide`, `.hide-mobile-landscape`, `.hide-mobile-portrait`, `.hide-tablet`
- **hp** (15): `.hp-about`, `.hp-about-body-wrapper`, `.hp-about-cta-wrapper`, `.hp-about.is-hero`, `.hp-heading-about-wrapper`, `.hp-hero-container`, `.hp-hero-container-2`, `.hp-hero-content`, `.hp-hero-wrapper`, `.hp-hero-wrapper.is-hero`, `.hp-method`, `.hp-method-body`, `.hp-method-img`, `.hp-method-item`, `.hp-method-list`
- **icon** (6): `.icon-1x1-large`, `.icon-1x1-medium`, `.icon-1x1-small`, `.icon-height-large`, `.icon-height-medium`, `.icon-height-small`
- **image** (3): `.image`, `.image-2`, `.image-wrapp-hero`
- **inherit** (1): `.inherit-color`
- **io** (115): `.io-arrow-link`, `.io-caption`, `.io-caption-num`, `.io-corners`, `.io-data`, `.io-feature`, `.io-feature-excerpt`, `.io-feature-text`, `.io-feature-title`, `.io-feature-title-link`, `.io-figure`, `.io-footer`, `.io-footer-address`, `.io-footer-bottom`, `.io-footer-brand`, `.io-footer-cols`, `.io-footer-grid`, `.io-footer-group`, `.io-footer-h`, `.io-footer-id`, `.io-footer-legal`, `.io-footer-legal-link`, `.io-footer-link`, `.io-footer-list`, `.io-footer-mark`, `.io-footer-news`, `.io-footer-news-text`, `.io-footer-rule`, `.io-footer-url`, `.io-footer-wordmark`, `.io-frame`, `.io-frame-img`, `.io-hx-card`, `.io-hx-card-body`, `.io-hx-card-btn`, `.io-hx-card-img`, `.io-hx-card-out`, `.io-hx-card-q`, `.io-hx-card-text`, `.io-hx-card-title`, `.io-hx-cards`, `.io-hx-curtain`, `.io-hx-list`, `.io-hx-panel`, `.io-hx-stage`, `.io-hx-title`, `.io-map-chip`, `.io-map-chip.is-off`, `.io-map-chips`, `.io-map-dot`, `.io-map-grid`, `.io-map-key`, `.io-map-legend`, `.io-map-note`, `.io-map-scale`, `.io-map-side`, `.io-map-stmt`, `.io-map-swatch`, `.io-map-swatch.is-high`, `.io-map-swatch.is-low`, `.io-map-swatch.is-medium`, `.io-meta`, `.io-meta-cat`, `.io-meta-date`, `.io-newsletter`, `.io-newsletter-button`, `.io-newsletter-input`, `.io-newsletter-wrap`, `.io-press`, `.io-press-date`, `.io-press-eyebrow`, `.io-press-row`, `.io-site-bar`, `.io-site-body`, `.io-site-card`, `.io-site-cards`, `.io-site-count`, `.io-site-count-num`, `.io-site-count-pill`, `.io-site-curtain`, `.io-site-eyebrow`, `.io-site-gallery-btn`, `.io-site-head`, `.io-site-item`, `.io-site-label`, `.io-site-lines`, `.io-site-list`, `.io-site-meta`, `.io-site-note`, `.io-site-panel`, `.io-site-photo`, `.io-site-photos`, `.io-site-shade`, `.io-site-small`, `.io-site-stage`, `.io-site-tab`, `.io-site-tab.is-on`, `.io-site-tabs`, `.io-site-text`, `.io-site-title`, `.io-text`, `.io-text.io-nowrap`, `.io-why`, `.io-why-blue`, `.io-why-body`, `.io-why-eyebrow`, `.io-why-h2`, `.io-why-img`, `.io-why-lead`, `.io-why-media`, `.io-why-quote`, `.io-why-statement`, `.io-why-sticky`, `.io-why-text`, `.io-wrap`
- **layer** (1): `.layer`
- **line** (1): `.line-eye-brow`
- **main** (5): `.main-content-text-home`, `.main-content-text-home.is-hero`, `.main-content-wrapp`, `.main-content-wrapp.is-hero`, `.main-wrapper`
- **margin** (21): `.margin-0`, `.margin-bottom`, `.margin-custom1`, `.margin-custom2`, `.margin-custom3`, `.margin-horizontal`, `.margin-huge`, `.margin-large`, `.margin-left`, `.margin-medium`, `.margin-right`, `.margin-small`, `.margin-tiny`, `.margin-top`, `.margin-vertical`, `.margin-xhuge`, `.margin-xlarge`, `.margin-xsmall`, `.margin-xxhuge`, `.margin-xxlarge`, `.margin-xxsmall`
- **max** (11): `.max-width-full`, `.max-width-full-mobile-landscape`, `.max-width-full-mobile-portrait`, `.max-width-full-tablet`, `.max-width-large`, `.max-width-medium`, `.max-width-small`, `.max-width-xlarge`, `.max-width-xsmall`, `.max-width-xxlarge`, `.max-width-xxsmall`
- **nav** (7): `.nav_brand`, `.nav_button`, `.nav_component`, `.nav_container`, `.nav_logo`, `.nav_menu`, `.nav_menu_link`
- **overflow** (6): `.overflow-auto`, `.overflow-hidden`, `.overflow-scroll`, `.overflow-scroll-div`, `.overflow-scroll-text`, `.overflow-visible`
- **padding** (30): `.padding-0`, `.padding-bottom`, `.padding-custom1`, `.padding-custom2`, `.padding-custom3`, `.padding-global`, `.padding-global.padding-section-large`, `.padding-horizontal`, `.padding-horizontal.padding-medium`, `.padding-horizontal.padding-medium`, `.padding-horizontal.padding-medium`, `.padding-huge`, `.padding-large`, `.padding-left`, `.padding-medium`, `.padding-right`, `.padding-section-large`, `.padding-section-medium`, `.padding-section-small`, `.padding-small`, `.padding-tiny`, `.padding-top`, `.padding-vertical`, `.padding-vertical.padding-huge`, `.padding-xhuge`, `.padding-xlarge`, `.padding-xsmall`, `.padding-xxhuge`, `.padding-xxlarge`, `.padding-xxsmall`
- **page** (1): `.page-wrapper`
- **pointer** (2): `.pointer-events-auto`, `.pointer-events-none`
- **section** (1): `.section-2`
- **spacer** (11): `.spacer-huge`, `.spacer-large`, `.spacer-medium`, `.spacer-small`, `.spacer-tiny`, `.spacer-xhuge`, `.spacer-xlarge`, `.spacer-xsmall`, `.spacer-xxhuge`, `.spacer-xxlarge`, `.spacer-xxsmall`
- **spacing** (1): `.spacing-clean`
- **stats** (2): `.stats-card`, `.stats-card-wrapper`
- **sticky** (1): `.sticky-content`
- **tag** (1): `.tag`
- **text** (39): `.text`, `.text-align-center`, `.text-align-left`, `.text-align-right`, `.text-black`, `.text-black-secondary`, `.text-blue`, `.text-color-alternate`, `.text-color-primary`, `.text-color-secondary`, `.text-display-medium`, `.text-display-medium.text-blue`, `.text-link_arrow`, `.text-link_arrow.is-1`, `.text-link_arrow.is-2`, `.text-link_icon`, `.text-rich-text`, `.text-size-large`, `.text-size-medium`, `.text-size-regular`, `.text-size-small`, `.text-size-tiny`, `.text-size-tiny.text-black-secondary`, `.text-style-2lines`, `.text-style-3lines`, `.text-style-allcaps`, `.text-style-italic`, `.text-style-link`, `.text-style-muted`, `.text-style-nowrap`, `.text-style-quote`, `.text-style-strikethrough`, `.text-weight-bold`, `.text-weight-light`, `.text-weight-medium`, `.text-weight-normal`, `.text-weight-semibold`, `.text-weight-xbold`, `.text-white-secondary`
- **track** (1): `.track-sticky`
- **utility** (3): `.utility-page-content`, `.utility-page-form`, `.utility-page-wrap`
- **wrapper** (1): `.wrapper`
- **z** (2): `.z-index-1`, `.z-index-2`
- **zz** (1): `.zz-probe__link.is-active`
- **** (2): `a`, `p`
- **lockquote** (1): `blockquote`
- **ody** (1): `body`
- **1** (1): `h1`
- **2** (1): `h2`
- **3** (1): `h3`
- **4** (1): `h4`
- **5** (1): `h5`
- **6** (1): `h6`
- **abel** (1): `label`

## 7. Test styles made during this build (34 + today's probes)
`zz-probe*`, `zz-dup*`, `zz-mq` (no elements use them).
