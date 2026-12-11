• Source & Licence: Hotel Booking Demand Dataset by Nuno Antonio, Ana Almeida, and Luis Nunes (Data in Brief, Volume 22, February 2019). Licence: CC BY 4.0. Accessed: December 11, 2026.
• Table Grain:
	• bookings: One row per hotel reservation (booking_id), capturing dates, lead time, ADR, channel, and cancellation outcome.
	• guest_profiles: One row per reservation guest profile (guest_id), capturing party size, country, repeat status, and room preferences.
• Ethics & Privacy Statement (Section 3.23):
	• Personal/Sensitive Fields: The raw dataset contains no direct PII (names, emails, phone numbers, or credit card numbers were already stripped by the authors). Quasi-identifiers include country, agent ID, company ID, and exact reservation_status_date.
	• Mitigation: Surrogate integer keys (booking_id, guest_id) are generated; raw agent and company IDs are excluded from public dashboard outputs; all published charts and Excel summaries aggregate data by month, hotel type, or market segment so no individual stay can be re-identified.
