import reflex as rx

class LandingState(rx.State):
    show_articles: bool = False

    def trigger(self):
        self.show_articles = True
def landing_component() -> rx.Component:
    return rx.box(

        rx.vstack(

            rx.cond(
                ~LandingState.show_articles,

                # HERO TEXT
                rx.heading(
                    "Welcome to SaaS",
                    class_name="hero-text"
                ),

                # ARTICLES
                rx.vstack(
                    rx.heading("Recent Articles", size="6"),
                    rx.box("AI Workflow Tricks", class_name="card"),
                    rx.box("Scaling SaaS Backend", class_name="card"),
                    rx.box("Modern UI Patterns", class_name="card"),
                    class_name="articles",
                )
            ),

            align="center",
            justify="center",
            height="100vh",
        ),

        on_scroll=LandingState.trigger,
        height="200vh",
    )