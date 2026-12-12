-- Q1: Overall Revenue & Cancellation Leakage by Hotel Type
SELECT
    hotel,
    COUNT(booking_id) AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2) AS cancellation_rate_pct,
    ROUND(AVG(CASE WHEN is_canceled = 0 THEN adr END), 2) AS realized_adr,
    ROUND(SUM(realized_revenue), 2) AS total_realized_revenue,
    ROUND(SUM(expected_revenue - realized_revenue), 2) AS lost_revenue_to_cancellations
FROM bookings
GROUP BY hotel;

-- Q2: Channel & Market Segment Performance (GROUP BY with HAVING)
SELECT
    market_segment,
    distribution_channel,
    COUNT(booking_id) AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2) AS cancellation_rate_pct,
    ROUND(AVG(adr), 2) AS avg_adr,
    ROUND(SUM(realized_revenue), 2) AS net_realized_revenue
FROM bookings
GROUP BY market_segment, distribution_channel
HAVING COUNT(booking_id) >= 500
ORDER BY net_realized_revenue DESC;

-- Q3: Repeat vs. First-Time Guest Value & Room Reassignment Friction (JOIN)
SELECT
    b.hotel,
    CASE WHEN g.is_repeated_guest = 1 THEN 'Repeat Guest' ELSE 'First-Time Guest' END AS guest_segment,
    COUNT(b.booking_id) AS bookings,
    ROUND(AVG(b.is_canceled) * 100, 2) AS cancellation_rate_pct,
    ROUND(AVG(b.adr), 2) AS avg_adr,
    ROUND(AVG(CASE WHEN g.reserved_room_type != g.assigned_room_type THEN 1.0 ELSE 0.0 END) * 100, 2) AS room_reassignment_pct
FROM bookings b
JOIN guest_profiles g ON b.guest_id = g.guest_id
GROUP BY b.hotel, guest_segment;

-- Q4: Monthly Revenue Trend & Running Cumulative Revenue (WINDOW FUNCTION)
WITH monthly_rev AS (
    SELECT
        hotel,
        arrival_year_month,
        COUNT(booking_id) AS completed_stays,
        ROUND(AVG(adr), 2) AS monthly_adr,
        ROUND(SUM(realized_revenue), 2) AS monthly_revenue
    FROM bookings
    WHERE is_canceled = 0
    GROUP BY hotel, arrival_year_month
)
SELECT
    hotel,
    arrival_year_month,
    completed_stays,
    monthly_adr,
    monthly_revenue,
    ROUND(SUM(monthly_revenue) OVER (
        PARTITION BY hotel
        ORDER BY arrival_year_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS cumulative_revenue
FROM monthly_rev
ORDER BY hotel, arrival_year_month;

-- Q5: Lead-Time Risk Tiers & Cancellation Impact
SELECT
    CASE
        WHEN lead_time <= 7 THEN '0-7 Days (Last Minute)'
        WHEN lead_time <= 30 THEN '8-30 Days (Short)'
        WHEN lead_time <= 90 THEN '31-90 Days (Medium)'
        ELSE '90+ Days (Advance)'
    END AS lead_time_tier,
    COUNT(booking_id) AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2) AS cancellation_rate_pct,
    ROUND(SUM(expected_revenue - realized_revenue), 2) AS lost_revenue
FROM bookings
GROUP BY lead_time_tier
ORDER BY cancellation_rate_pct ASC;
