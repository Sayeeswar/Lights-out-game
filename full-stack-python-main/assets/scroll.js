window.addEventListener("scroll", () => {
  if (window.scrollY > 120) {
    window.reflex.call("LandingState.reveal_articles")
  }
})