Review-only section variations for the Precision Breeding artifact page (not on the site).
`<section-id>/<OPT>.html|css|js` replace the section body after its `.x_head`; option A = the site page's own body.
Build: convert the site page for the artifact, then `python3 inject.py base.html out.html` (inject.py reads the folders next to it).
When the owner picks an option, move it onto the site page and delete its folder here.
