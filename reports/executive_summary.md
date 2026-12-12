# Executive Summary: Hotel Revenue & Channel Optimization Analysis

**Prepared For:** Hotel General Manager & Revenue Director  
**Prepared By:** Nick Akuro, Hospitality Revenue Analytics Consultant  
**Dataset:** Hotel Booking Demand Dataset (119,208 Valid Bookings)

---

## 1. Big Idea
Across **119,208 valid reservations**, the properties generated **$25.99M in net realized revenue** at a realized Average Daily Rate (ADR) of **$100.17**, but suffered **$16.72M in lost revenue** due to a **37.08% overall cancellation rate**. Recovering just **10% of this canceled revenue** through stricter advance-booking deposit rules and direct-channel incentives would add **$1.67M directly to top-line revenue** without acquiring a single new guest.

---

## 2. Key Findings
1. **Severe Revenue Leakage from Cancellations:** Out of $42.71M in total expected booking value, **39.15% ($16,721,837.10)** evaporated due to cancellations prior to check-in.
2. **Distribution Channel Risk (Statistically Validated):** Cancellation behavior varies significantly across booking channels (Chi-Square test, p < 0.001). Third-party Online Travel Agencies (Online TA) drive the highest booking volume but exhibit elevated cancellation rates alongside 15%–20% commission costs, whereas Direct and Corporate channels deliver far higher net retention.
3. **Advance Lead Time Drives Cancellations:** Canceled reservations are booked significantly further in advance than completed stays (Mann-Whitney U test, p < 0.001). Bookings made more than 90 days ahead carry the highest cancellation risk as travelers hold speculative reservations under flexible policies.
4. **Repeat Guest Value:** Repeat guests demonstrate substantially lower cancellation rates and fewer operational room-reassignment issues than first-time OTA guests, making retention a high-margin lever.

---

## 3. Actionable Recommendations
1. **Tiered Deposit Policy for Long Lead Times (90+ Days):** Require a **20%–30% partially non-refundable deposit** (or strict 14-day cancellation cutoff) on Online TA and Group bookings made more than 90 days before arrival to deter speculative holds.
2. **Direct-Booking Conversion Perks:** Shift marketing spend from broad OTA discounts to low-cost direct-website perks (e.g., complimentary breakfast, late checkout, or priority room assignment) to capture direct guests and eliminate 15%–20% OTA commission leakage.
3. **Dynamic Peak-Season Pricing & Repeat Loyalty:** Increase ADR by 8%–12% during peak summer demand windows when short-lead demand is inelastic, and launch an automated post-stay email offer targeting first-time direct guests to grow the repeat-guest segment.

---

## 4. Quantified Business Impact
* **Conservative Scenario (5% reduction in lost cancellation revenue):** Recovers **~$836,092** in realized room revenue.
* **Target Scenario (10% reduction in lost cancellation revenue):** Recovers **~$1,672,184** in realized room revenue, plus an estimated **3%–5% margin lift** on every booking shifted from OTAs to direct channels.

---

## 5. Limitations & Next Steps
* **Historical Scope:** The dataset reflects European city and resort properties (2015–2017); local elasticity and seasonal peaks should be calibrated against current property PMS data.
* **Missing Room Capacity & Commission Costs:** Total available room counts and exact channel commission rates are omitted from the public dataset, preventing direct calculation of **RevPAR** and **Net RevPAR (NRevPAR)**. Integrating daily room inventory and OTA commission schedules is the recommended Phase 2 priority.
