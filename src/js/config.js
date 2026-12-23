/*!
 * Silal · Innovation Oasis · site config
 * The only place to change hosts and endpoints after export.
 * Loaded before motion.js (both with defer).
 */
window.SILAL_CONFIG = {
  /* Public site origin. PENDING: io-silal.ae is a placeholder until the client confirms the domain.
     Also used by: canonical tags, sitemap.xml, robots.txt, OG/Twitter tags, JSON-LD, llms.txt
     (those are static files/tags: run tools/set-origin.py after changing it). */
  origin: 'https://io-silal.ae',

  /* Base URL for 3D, data and script files. Same folder structure as the final host (assets/3d, assets/data, assets/js).
     Now: GitHub repo lainwebsite/silal-io-assets through jsDelivr, pinned to a tag.
     After migration: '/' (or the CDN of the new host). Keep the trailing slash. */
  assetBase: 'https://cdn.jsdelivr.net/gh/lainwebsite/silal-io-assets@b47def2a957552cb77c512dfe46ac0676dc7376e/',

  /* Subresource Integrity for files loaded from assetBase (sha384). Empty string = no check. */
  sri: {
    'assets/3d/bundle.js': 'sha384-FfytxUHi2Enwssp+zOxptr7BXjBPwNG1QJXyytYKoCGynV0+nns8bqwgja311bn4',
    'assets/3d/helix.glb': 'sha384-vO3vsyNaJ5QIGAjT1VeJXyGwxlfIaLMMy13mYXpVUT3g+4+KTSu/wZjKPapce6tW'
  },

  /* Newsletter: POST endpoint (Strapi for now). Empty = the form shows a "not available yet" message.
     format 'strapi' sends { data: { email } }, 'plain' sends { email }. */
  newsletterEndpoint: '',
  newsletterFormat: 'strapi',
  /* Course request form (/courses/<slug>): POST endpoint, same format switch. Empty = "not open yet" message. */
  requestEndpoint: '',

  /* 3D: devices at or below this memory (GB, navigator.deviceMemory) get the static image only. */
  lowMemoryGB: 4
};
