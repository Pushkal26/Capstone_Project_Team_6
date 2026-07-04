"""
Phase 7 - Final Presentation
Airline Delay Intelligence Platform
Builds the capstone deck from the actual EDA/statistical/recommendation
findings and the charts in visuals/.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()
title_slide_layout = prs.slide_layouts[0]
bullet_slide_layout = prs.slide_layouts[1]
title_only_layout = prs.slide_layouts[5]

VIS = "visuals/"


def add_bullets(slide, first_text, bullets):
    """bullets: list of (text, level) tuples"""
    tf = slide.placeholders[1].text_frame
    tf.text = first_text
    for text, level in bullets:
        p = tf.add_paragraph()
        p.text = text
        p.level = level


def add_picture_slide(title, image_path, caption=None):
    slide = prs.slides.add_slide(title_only_layout)
    slide.shapes.title.text = title
    left = Inches(0.6)
    top = Inches(1.3)
    slide.shapes.add_picture(image_path, left, top, height=Inches(5.5))
    if caption:
        box = slide.shapes.add_textbox(Inches(0.6), Inches(6.9), Inches(9), Inches(0.6))
        box.text_frame.text = caption
        box.text_frame.paragraphs[0].font.size = Pt(14)
        box.text_frame.paragraphs[0].font.color.rgb = RGBColor(0x52, 0x51, 0x4E)
    return slide


# --- Slide 1: Title ---
slide1 = prs.slides.add_slide(title_slide_layout)
slide1.shapes.title.text = "Airline Delay Intelligence Platform"
slide1.placeholders[1].text = (
    "Analyzing Flight Delays & Airport Performance\n"
    "427,666 airport-carrier-month records | 2003-2026 | U.S. DOT Data"
)

# --- Slide 2: The Business Problem ---
slide2 = prs.slides.add_slide(bullet_slide_layout)
slide2.shapes.title.text = "The Business Problem"
add_bullets(slide2, "Millions of passengers face flight delays annually.", [
    ("The Impact:", 0),
    ("Plummeting passenger satisfaction", 1),
    ("Skyrocketing operational costs", 1),
    ("Missed connections & cascading schedule failures", 1),
    ("Poor airport resource utilization", 1),
    ("The Solution: Data-driven operational efficiency.", 0),
])

# --- Slide 3: The Data ---
slide3 = prs.slides.add_slide(bullet_slide_layout)
slide3.shapes.title.text = "The Data Fueling Our Platform"
add_bullets(slide3, "Source: U.S. DOT Monthly Airline Operational Statistics", [
    ("Scope: 427,666 records | 38 carriers | 428 airports | 2003-2026", 0),
    ("Grain: one row per (year, month, carrier, airport)", 0),
    ("Key Metrics:", 0),
    ("Volume: Arriving, Cancelled, and Diverted flights", 1),
    ("Performance: Total delays (>=15 min) and specific delay durations", 1),
    ("Root Causes (Counts & Minutes): Carrier, Weather, NAS, Security, Late Aircraft", 1),
])

# --- Slide 4: Data Quality ---
slide4 = prs.slides.add_slide(bullet_slide_layout)
slide4.shapes.title.text = "Data Quality Report — Key Findings"
add_bullets(slide4, "Dataset is very clean overall.", [
    ("0 duplicate rows; 0 violations of flight-volume logic", 1),
    ("<0.02% inconsistency between cause counts/minutes and totals", 1),
    ("664 rows (0.16%) fully missing metrics — dropped as 'not reported'", 1),
    ("3 rows with negligible negative values — clipped to 0", 1),
    ("14 carrier codes & 33 airport codes reused across names over time", 1),
    ("-> resolved via canonical name mapping (latest name per code)", 2),
])

# --- Slide 5: Key Analytical Questions ---
slide5 = prs.slides.add_slide(bullet_slide_layout)
slide5.shapes.title.text = "Key Analytical Questions"
add_bullets(slide5, "Airline Performance: Which carriers are most/least punctual?", [
    ("Airport Bottlenecks: Which airports drive cancellations & delays?", 0),
    ("Root Cause Analysis: Is weather dominant, or carrier operations?", 0),
    ("Seasonal Trends: How do delays fluctuate across months/seasons?", 0),
    ("Statistical Significance: Are these differences real or noise?", 0),
])

# --- Slide 6: Delay cause breakdown ---
add_picture_slide(
    "What Causes Flight Delays?", VIS + "01_delay_cause_breakdown.png",
    "Late Aircraft (34.8%) and NAS (31.7%) dominate; true 'Weather' is only 3.6% in isolation.")

# --- Slide 7: Seasonality ---
add_picture_slide(
    "Delays Are Highly Seasonal", VIS + "02_monthly_delay_trend.png",
    "Delay rate peaks in summer (Jun-Aug); lowest in shoulder months (Sep-Oct, Feb).")

# --- Slide 8: Airline performance ---
add_picture_slide(
    "Airline Performance — Highest Delay Rate", VIS + "03_top10_airlines_worst.png",
    "Low-cost/leisure carriers (JetBlue, Frontier, Allegiant) cluster at the high-delay end.")

add_picture_slide(
    "Airline Performance — Most Punctual", VIS + "04_top10_airlines_best.png",
    "Aloha (7.1%) and Hawaiian (10.6%) lead — island geography, fewer connections/weather exposure.")

# --- Slide 9: Airport performance ---
add_picture_slide(
    "Airport Bottlenecks — Delay Rate", VIS + "05_top10_airports_delay.png",
    "Newark (EWR) is the only major hub in the worst-delay list, reflecting NY/NJ airspace congestion.")

add_picture_slide(
    "Airport Bottlenecks — Cancellation Rate", VIS + "06_top10_airports_cancellation.png",
    "Terrain/weather-exposed regional airports (Aspen, Kalamazoo) show 3-4x average cancellation rates.")

# --- Slide 10: Yearly trends ---
add_picture_slide(
    "Flight Volume by Year", VIS + "07_yearly_flight_volume.png",
    "Steady growth with a sharp 2020 pandemic dip, followed by full recovery by 2023-2025.")

add_picture_slide(
    "Delay Rate Trend by Year", VIS + "08_yearly_delay_rate_trend.png",
    "Cyclical 17-24% band; 2020 is a clear outlier (9.3%) due to collapsed traffic, not improved operations.")

# --- Slide 11: Correlation & composition ---
add_picture_slide(
    "Delay Causes Are Interlinked", VIS + "09_delay_cause_correlation.png",
    "Carrier and Late Aircraft delay are highly correlated (r=0.85) — confirms a cascading-failure pattern.")

add_picture_slide(
    "Delay Cause Composition Is Shifting", VIS + "11_delay_cause_share_over_time.png",
    "Carrier-caused delay share rose from ~28% pre-2020 to 36-39% since — a post-pandemic operational signal.")

# --- Slide 12: Statistical Analysis ---
slide12 = prs.slides.add_slide(bullet_slide_layout)
slide12.shapes.title.text = "Statistical Analysis — Are These Differences Real?"
add_bullets(slide12, "ANOVA: delay rate differs significantly by carrier (F=623.9, p<0.001)", [
    ("ANOVA: delay rate differs significantly by airport (F=47.7, p<0.001)", 0),
    ("Correlation: busier airports show slightly higher delay rates (r=0.05, p<0.001)", 0),
    ("Chi-square: delay cause mix shifts significantly by season (p<0.001)", 0),
    ("Regression: no significant long-term trend in delay rate (2003-2025)", 0),
    ("-> Delays are a persistent structural issue, not a trend that self-corrects.", 1),
])

# --- Slide 13: Dashboard ---
slide13 = prs.slides.add_slide(bullet_slide_layout)
slide13.shapes.title.text = "The Interactive Dashboard"
add_bullets(slide13, "Built with Streamlit + Plotly (dashboard/app.py)", [
    ("Dynamic Filters: Year range, Month, Airline, Airport, Delay Cause", 0),
    ("Top KPIs: Total Flights, Delay Rate, Avg Delay Duration, Cancellation Rate", 0),
    ("Visualizations: Delay Cause Breakdown, Monthly Trend, Airline & Airport", 0),
    ("Rankings, Yearly Trend — all recompute live as filters change", 1),
])

# --- Slide 14: Business Recommendations ---
slide14 = prs.slides.add_slide(bullet_slide_layout)
slide14.shapes.title.text = "Driving Business Value"
add_bullets(slide14, "For Airlines:", [
    ("Add schedule buffers at hub pinch points to break the cascading-delay chain", 1),
    ("Invest in maintenance/crew resilience — carrier-controlled delay share is rising", 1),
    ("For Airports:", 0),
    ("Prioritize congestion relief at high-delay major hubs (e.g. Newark)", 1),
    ("Build weather/terrain contingency plans at high-cancellation regional airports", 1),
    ("For Operations/Regulators:", 0),
    ("Pre-position staffing/ATC capacity ahead of summer & December peaks", 1),
    ("Treat 2020 as a structural break, not a trend point, in future benchmarking", 1),
])

# --- Slide 15: Closing ---
slide15 = prs.slides.add_slide(bullet_slide_layout)
slide15.shapes.title.text = "Summary & Next Steps"
add_bullets(slide15, "Delays are driven by cascading operational failures, not just weather.", [
    ("Carrier and airport identity both matter, statistically confirmed.", 0),
    ("No natural improvement over time — structural intervention is needed.", 0),
    ("Next: pilot tighter turnaround policies at worst-performing carrier/hub pairs", 0),
    ("and track impact live via the dashboard.", 1),
])

prs.save("presentation/Airline_Delay_Final.pptx")
print("Presentation successfully created as 'presentation/Airline_Delay_Final.pptx'")
