import reflex as rx
from about.constants import asset_url
from about.pages.index import index  # noqa: F401
from about.styles.styles import STYLESHEETS, GLOBAL_STYLE

app = rx.App(
    enable_state=False,
    stylesheets=STYLESHEETS,
    style=GLOBAL_STYLE,  # type: ignore
    head_components=[
        rx.el.link(rel="icon", type="image/png", sizes="32x32", href=asset_url("/favicon-32x32.png")),
        rx.el.link(rel="icon", type="image/png", sizes="16x16", href=asset_url("/favicon-16x16.png")),
        rx.el.link(rel="icon", type="image/x-icon", href=asset_url("/favicon.ico")),
        rx.el.link(rel="shortcut icon", href=asset_url("/favicon.ico")),
    ],
)
