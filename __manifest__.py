{
    "name": "RBee Web Branding for Web Responsive",
    "summary": "White-labels the OCA web_responsive apps menu with RBee Web "
    "branding and a link to the Red Barn client portal",
    "author": "Red Barn",
    "website": "https://www.mythinkredbarn.com",
    "version": "18.0.1.0.1",
    "category": "Hidden/Tools",
    "license": "LGPL-3",
    "depends": ["web_responsive"],
    "assets": {
        "web.assets_backend": [
            # web_responsive 19.0 targets `this.ui.isSmall`, but newer Odoo 19
            # core uses `env.isSmall`, which crashes the web client on load.
            # The replacement matches either form, so it works on both cores.
            (
                "replace",
                "web_responsive/static/src/components/apps_menu/apps_menu.xml",
                "rb_web_responsive_brand/static/src/xml/web_responsive_apps_menu.xml",
            ),
            "rb_web_responsive_brand/static/src/scss/brand.scss",
            "rb_web_responsive_brand/static/src/xml/apps_menu.xml",
        ],
        "web.assets_web_dark": [
            "rb_web_responsive_brand/static/src/scss/brand.dark.scss",
        ],
    },
    "installable": True,
    "auto_install": False,
}
