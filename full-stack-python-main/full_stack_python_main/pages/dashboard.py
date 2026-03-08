import reflex as rx 

from ..articles.list import article_public_list_component
from ..blog.list import blog_post_list_item
from ..blog import state

def dashboard_component() -> rx.Component:
    return rx.box(
        rx.heading("Welcome back", size='2'),
        rx.divider(margin_top='1em', margin_bottom='1em'),
        rx.vstack(
            rx.heading("Articles", size='4'),
            article_public_list_component(columns=3, limit=10),
            rx.divider(margin_top='2em', margin_bottom='2em'),
            rx.heading("Your Blog Posts", size='4'),
            rx.link(
                rx.button("New Blog Post"),
                href="/blog/add"
            ),
            rx.foreach(state.BlogPostState.posts, blog_post_list_item),
            spacing="4",
            align="start",
        ),
        min_height="85vh",
    )