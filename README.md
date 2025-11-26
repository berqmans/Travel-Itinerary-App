# Travel-Itinerary-App
Travel Itinerary Planner (Streamlit)
===================================

This script implements a simple travel itinerary planner using the Streamlit
framework. The goal of the app is to demonstrate how common principles from
Microsoft’s Human‑AI eXperience (HAX) guidelines can be applied when designing
a Large Language Model (LLM) powered service. Because this environment does
not provide an API key for any proprietary LLMs, the app uses a tiny,
pre‑defined data set of attractions for three major cities (Singapore, London,
and New York). It then assembles an itinerary based on the user’s selected
city, number of days, and preferred activity types.

Key HAX guidelines implemented in this prototype include:

* **G1 – Make clear what the system can do.** A blurb at the top
  explains that the system creates simple itineraries from a limited data
  set. Example inputs are provided to help the user understand the
  supported tasks.
* **G2 – Make clear how well the system can do what it can do.** An
  informational box clarifies that the AI may make mistakes and that the
  coverage of attractions is limited, aligning with guidance to set
  realistic expectations about performance【912658709017562†L90-L100】.
* **G7 – Support efficient invocation.** Users explicitly click a
  “Generate Itinerary” button to invoke the planner and can reset the
  interface at any time【483297434553501†L90-L99】. This gives manual
  control over when the AI runs.
* **G9 – Support efficient correction.** Generated itineraries are
  displayed with editable text inputs so users can refine or replace
  individual activities before saving【946149238313554†L92-L99】.
* **G11 – Make clear why the system did what it did.** Each itinerary
  item includes an explanation stating which preference category it came
  from and why it was selected【756417609979530†L90-L101】.

To run this app locally, install `streamlit` (e.g., with `pip install
streamlit`) and execute `streamlit run travel_itinerary_app.py`. The app
launches in your browser. Note that the AI logic is intentionally simple to
highlight design rather than algorithmic sophistication.
