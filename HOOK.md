# Picture Perfect Pricing
## Is a pretty photo worth the price?

**Your new summer job** is data analyst at *Brownstone & Bloom*, a small (fictional) New York City company that manages 40 Airbnb listings for local hosts. On your first Monday, your manager Dana drops a quote on your desk: **$300 per listing for a professional photo shoot. That's $12,000 for the whole portfolio.**

> "Everyone says better photos sell. But does a better photo actually let us **charge more**, or does it just look nice? Before I spend twelve grand, I want numbers. Can you have an answer by Friday?"

**Why this is a real question.** On Airbnb, the main photo is the first thing a traveler sees, and research has linked professional photos to more bookings. But bookings are not price. A listing's price mostly depends on what it offers: how many bedrooms, whether it is the whole apartment, and whether it is in Manhattan or Queens. Nobody has told Dana whether photo quality adds anything *on top of that*.

**What you have to work with.** A dataset of 1,972 real NYC Airbnb listings from Inside Airbnb, with price, room type, size and borough for each one. There's a twist: every listing's main photo has already been scored by AI image-quality models originally built by Google Research. One model rates technical quality (blur, noise, lighting), one rates aesthetic appeal, and one judges how much the photo looks like a "good photo." You don't need to train a single neural network. The hard part is turning those scores into a decision.

**Your mission.** Build two models of nightly price: one that knows only what the listing offers, and one that also sees how good its photo is. Test them on listings they have never seen, figure out what a better photo is worth in percent and in dollars, and then **write Dana a one-page memo with your recommendation.** You decide what "worth it" means, and you have to defend that choice.

**What you'll walk away with:** real regression experience on messy real-world data, the habit of testing models honestly, and practice explaining statistics to someone who just wants to know whether to spend the money.

**Start here:** https://github.com/taravidyababu/DS4002-CS3-Picture-Perfect-Pricing
Open the README, then the rubric. Dana is waiting.
