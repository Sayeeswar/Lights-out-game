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
- Bruh what is this about how are things getting aligned 