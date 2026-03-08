import reflex as rx

from ..ui.base import base_page

from . import state
from .notfound import blog_post_not_found
# @rx.page(route='/about')
class ToggleState(rx.State):
    can_edit: bool = False

    def toggle(self):
        self.can_edit = not self.can_edit
        return self.can_edit
def blog_post_detail_page() -> rx.Component:
    edit_link = rx.link("Edit", href=f"{state.BlogPostState.blog_post_edit_url}")
    edit_link_el = rx.cond(
        ToggleState.can_edit,
        edit_link,
        rx.fragment("")
    )

    toggle_ui = rx.hstack(
        rx.text("Enable Feature"),
        rx.switch(
            is_checked=ToggleState.can_edit,
            on_change=ToggleState.toggle,
        ),
        rx.text(
            rx.cond(
                ToggleState.can_edit,
                "Current value: TRUE",
                "Current value: FALSE",
            )
        ),
    )

    my_child = rx.cond(state.BlogPostState.post, rx.vstack(
            rx.hstack(
                rx.heading(state.BlogPostState.post.title, size="9"),
                edit_link_el,
                align='end'
            ),
            rx.text("User info id ", state.BlogPostState.post.userinfo_id),
            rx.text("User info: ", state.BlogPostState.post.userinfo.to_string()),
            rx.text("User: ", state.BlogPostState.post.userinfo.user.to_string()),
            rx.text(state.BlogPostState.post.publish_date),
            rx.text(
                state.BlogPostState.post.content,
                white_space='pre-wrap'
            ),
            spacing="5",
            align="center",
            min_height="85vh"
        ),
        blog_post_not_found()
        )
    return base_page(my_child)
