"""Enquire 'Platform of interest' chips: selected state in brand colours (owner 2026-12-18: "untuk select dibuat warna atau opsi lain").
Three review options A/B/C via a small 'Chip' pill (review only). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/ivp-enquire.html'
s=open(P).read()
CK="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M3.5 8.5 6.5 11.5 12.5 5' fill='none' stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\")"
CSS='''<style id="chipCss">
.e_chips span{transition:border-color .25s,background .25s,color .25s,padding .25s}
.e_chips label:hover span{border-color:#1a6f96}
.e_chips span::before{content:"";flex:none;width:0;margin-right:-8px;height:14px;transition:width .2s;background:currentColor;-webkit-mask:CK center/14px no-repeat;mask:CK center/14px no-repeat}
html body .e_chips span::before{display:none!important}
/* A: IO Ink fill */
html:not([data-chip]) .e_chips input:checked+span,html[data-chip="a"] .e_chips input:checked+span{border-color:#1a6f96;background:#1a6f96;color:#fff}
html:not([data-chip]) .e_chips input:checked+span::before,html[data-chip="a"] .e_chips input:checked+span::before{width:14px;margin-right:0}
/* B: light tint + IO Ink border/text */
html[data-chip="b"] .e_chips input:checked+span{border-color:#1a6f96;background:#e8f4f9;color:#1a6f96}
html[data-chip="b"] .e_chips input:checked+span::before{width:14px;margin-right:0}
/* C: white, thick IO Ink border */
html[data-chip="c"] .e_chips span::before{width:14px;height:14px;margin-right:0;border-radius:50%;background:none;border:1px solid #c9cacb;-webkit-mask:none;mask:none;box-sizing:border-box}
html[data-chip="c"] .e_chips input:checked+span{border-color:#1a6f96;background:#fff;color:#1a6f96;box-shadow:inset 0 0 0 1px #1a6f96}
html[data-chip="c"] .e_chips input:checked+span::before{border:4px solid #1a6f96}
.e_chips input:checked+span b{color:inherit}
.chip_fab{position:fixed;right:16px;bottom:24px;z-index:70;display:flex;gap:6px;align-items:center;padding:6px 8px 6px 14px;border-radius:999px;background:#fff;box-shadow:0 4px 24px rgba(0,0,0,.18);font-family:"Readex Pro",Arial,sans-serif}
.chip_fab span{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#7f8284;margin-right:4px}
.chip_fab button{border:1px solid #1a6f96;background:#fff;color:#1a6f96;border-radius:999px;padding:5px 12px;font:inherit;font-size:12px;cursor:pointer}
.chip_fab button[aria-pressed="true"]{background:#3ca7d2;border-color:#3ca7d2;color:#fff}
</style>'''.replace('CK',CK)
FAB='<nav class="chip_fab" aria-label="Chip style (review)"><span>Chip</span><button type="button" data-c="a" aria-pressed="true">A</button><button type="button" data-c="b" aria-pressed="false">B</button><button type="button" data-c="c" aria-pressed="false">C</button></nav>'
JS='<script id="chipJs">(function(){var f=document.querySelector(".chip_fab");if(!f)return;[].forEach.call(f.querySelectorAll("button"),function(b){b.addEventListener("click",function(){document.documentElement.setAttribute("data-chip",b.dataset.c);[].forEach.call(f.querySelectorAll("button"),function(x){x.setAttribute("aria-pressed",x===b?"true":"false")})})})})();</script>'
s=re.sub(r'<style id="chipCss">.*?</style>','',s,flags=re.S);s=re.sub(r'<script id="chipJs">.*?</script>','',s,flags=re.S);s=re.sub(r'<nav class="chip_fab".*?</nav>','',s,flags=re.S)
s=s.replace('</head>',CSS+'</head>',1)
k=s.rfind('</body>');ins=FAB+JS
s=(s[:k]+ins+s[k:]) if k>=0 else s+ins
open(P,'w').write(s);print('ok')
