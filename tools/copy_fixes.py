"""Copy corrections applied at build time on top of the live-site text in content/pages.json.

Only clear typos, grammar slips and leftover junk are fixed here. Facts (prices, phone
numbers, fees, promotions) are NOT changed: they are listed for the client to confirm in
docs/CLIENT-QUESTIONS.md. Each entry: page path ("*" = every page), old text, new text.
build_pages.py reports any entry that no longer matches, so stale fixes are easy to spot.
"""

FIXES = [
    # --- site-wide
    ("*", "Katong Shopping Center", "Katong Shopping Centre"),
    ("*", "Employment Agency Ptd Ltd", "Employment Agency Pte Ltd"),
    ("*", "Counseling", "Counselling"),
    ("*", "counseling", "counselling"),
    ("*", " ?", "?"),
    ("*", " !", "!"),
    ("*", "Philippino", "Filipino"),
    ("*", "Considering to hire", "Considering hiring"),
    ("*", "considering to hire", "considering hiring"),

    # --- about-us
    ("about-us", "United Channel act as a mediator", "United Channel acts as a mediator"),
    ("about-us", "one of our top priority", "one of our top priorities"),

    # --- achievements / awards
    ("achievements", "that established in 2007", "that was established in 2007"),
    ("awards", "that established in 2007", "that was established in 2007"),
    ("achievements", "employ domestic helper.", "employ domestic helpers."),
    ("awards", "employ domestic helper.", "employ domestic helpers."),
    ("achievements", "positive feedbacks and is well-recommended", "positive feedback and are well recommended"),
    ("awards", "positive feedbacks and is well-recommended", "positive feedback and are well recommended"),

    # --- aircon
    ("aircon-servicing/cleaning", "is able to handles", "is able to handle"),
    ("aircon-servicing/cleaning", "single invertor", "single inverter"),
    ("aircon-servicing/cleaning", "United Channels aircon", "United Channel's aircon"),
    ("aircon-servicing/cleaning", "you an trust us", "you can trust us"),
    ("aircon-servicing/cleaning", "you will becoming", "you will become"),
    ("aircon-servicing", "Our dedicated of professional technician provides", "Our dedicated team of professional technicians provides"),
    ("aircon-servicing", "old/Worn out parts", "old/worn-out parts"),
    ("aircon-servicing/installation", "United Channel work with", "United Channel works with"),
    ("aircon-servicing/installation", "United Channel understand that", "United Channel understands that"),
    ("aircon-servicing/installation", "Enquire about Your Aircon Installation or replacement Today", "Enquire About Your Aircon Installation or Replacement Today"),
    ("aircon-servicing/maintenance-and-repair", "maintenance and repair company", "maintenance and repair companies"),
    ("aircon-servicing/maintenance-and-repair", "colling system", "cooling system"),
    ("aircon-servicing/maintenance-and-repair", "United channel Difference", "United Channel Difference"),

    # --- maid services
    ("airport-shuttle-service", "do not have a time", "do not have the time"),
    ("airport-shuttle-service", "big luggages", "heavy luggage"),
    ("arrangement-medical-check-up", "United Channel do arrange", "United Channel does arrange"),
    ("arrangement-medical-check-up", "Looking for a maid services", "Looking for maid services"),
    ("cancellation-work-permit", "largest Myanmar maid agency", "largest Myanmar maid agencies"),
    ("consultation-counselling", "emotional unstable", "emotionally unstable"),
    ("direct-hire-application", "that accompanied with Direct Hiring", "that comes with Direct Hiring"),
    ("direct-hire-application", "Employment Agency seek to provide", "Employment Agency seeks to provide"),
    ("holiday-drop-off", "have your maid to stay in with us", "have your maid stay with us"),
    ("holiday-drop-off", "We have maid dormitory", "We have a maid dormitory"),
    ("holiday-drop-off", "one of the best maid agency ", "one of the best maid agencies "),
    ("holiday-drop-off", "going for a holidays", "going on holiday"),
    ("housing-services", "your maids is retrained", "your maids are retrained"),
    ("housing-services", "well being", "well-being"),
    ("overseas-local-training", "will be assess by the trainers and base on", "will be assessed by the trainers and based on"),
    ("overseas-local-training", "images that shows", "images that show"),
    ("personal-medical-insurance", "financial jargons", "financial jargon"),
    ("personal-medical-insurance", "Interested to hire", "Interested in hiring"),
    ("renewal-work-permit", "United Channel provide ", "United Channel provides "),
    ("renewal-work-permit", "the employer do not want", "the employer does not want"),
    ("new-maid-transfer", "Settling-in-Program", "Settling-In Programme"),
    ("recruitments", "We specializes in job pertaining", "We specialise in jobs pertaining"),
    ("recruitments", "under go", "undergo"),
    ("recruitments", "These useful tips often includes", "These useful tips often include"),
    ("*", "Traveling to SG", "Travelling to Singapore"),
    ("training-center", "Safety training are taught", "Safety training is taught"),
    ("uc-cleaning", "Our cleaning services is extended", "Our cleaning services are extended"),
    ("uc-cleaning", "micro organism", "micro-organisms"),
    ("uc-cleaning", "Over 1,000+", "Over 1,000"),
    ("uc-cleaning", "3 days notice", "3 days' notice"),
    ("uc-cleaning", "kindly fill up the form on the right", "kindly fill in the enquiry form"),

    # --- guides
    ("common-mistakes-in-choosing-a-maid-agency-in-singapore", "selection prices", "selection process"),
    ("domestic-helper-singapore", "Prospect Domestic", "Prospective Domestic"),
    ("domestic-helper-singapore", "clarify your stands", "clarify your stand"),
    ("domestic-helper-singapore", "you should about her responsibilities in her past employer", "you should ask about her responsibilities with her past employer"),
    ("domestic-helper-singapore", "What were here daily tasks", "What were her daily tasks"),
    ("domestic-helpers-in-singapore", "plenty of experiences", "plenty of experience"),
    ("domestic-helpers-in-singapore", "read a something", "read something"),
    ("domestic-helpers-in-singapore", "in all her works", "in all her work"),
    ("domestic-helpers-singapore", "Many employers perceived", "Many employers perceive"),
    ("maid-agency", "has always seek", "has always sought"),
    ("maid-agency", "this was setup", "this was set up"),
    ("maid-agency", "of a high standards", "of a high standard"),
    ("maid-agency", "put in a lot of efforts", "put in a lot of effort"),
    ("maid-agency-in-sg", "These Following Mistakes", "the Following Mistakes"),
    ("maid-agency-in-sg", "return the main", "return the maid"),
    ("maid-agency-in-sg", "a peace of mind", "peace of mind"),
    ("maid-agency-in-sg", "is not highly discouraged", "is highly discouraged"),
    ("maid-agency-in-sg", "A guarantee refund", "A guaranteed refund"),
    ("myanmar-maid", "Most of the times", "Most of the time"),
    ("myanmar-maid", "They will less likely", "They are less likely"),
    ("myanmar-maid-in-singapore", "There are full documentation", "There is full documentation"),
    ("myanmar-maid-promo", "one of th largest", "one of the largest"),
    ("myanmar-maid-promo", "at anytime", "at any time"),
    ("myanmar-maid-promo", "open everyday", "open every day"),
    ("myanmar-maid-singapore", "request for some information", "request some information"),
    ("myanmar-maids-singapore", "an insight of", "an insight into"),
    ("myanmar-maids-singapore", "over confident", "overconfident"),

    # --- FAQ
    ("faq", "which have been accessed by their trainers", "which have been assessed by their trainers"),
    ("faq", "due to various reason,", "due to various reasons,"),
    ("faq", "even though consent were given", "even though consent was given"),
    ("faq", "the one whom initiated", "the one who initiated"),
    ("faq", "additional maid :", "additional maid:"),
]
