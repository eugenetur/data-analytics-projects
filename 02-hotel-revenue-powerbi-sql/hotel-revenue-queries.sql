-- Original hotel exercise tables for 2018, 2019 and 2020.
-- Revenue is the sum of booked nights multiplied by average daily rate.

WITH hotels AS (
    SELECT * FROM new_schema.year2018
    UNION ALL
    SELECT * FROM new_schema.year2019
    UNION ALL
    SELECT * FROM new_schema.year2020
)
SELECT
    arrival_date_year,
    hotel,
    ROUND(SUM((stays_in_week_nights + stays_in_weekend_nights) * adr), 2) AS revenue
FROM hotels
GROUP BY arrival_date_year, hotel;

-- Join bookings to the market-segment discount lookup.

WITH hotels AS (
    SELECT * FROM new_schema.year2018
    UNION ALL
    SELECT * FROM new_schema.year2019
    UNION ALL
    SELECT * FROM new_schema.year2020
)
SELECT hotels.*, discount_market_segment.*
FROM hotels
JOIN discount_market_segment
    ON hotels.market_segment = discount_market_segment.market_segment;

-- Keep every booking when joining meal costs.

WITH hotels AS (
    SELECT * FROM new_schema.year2018
    UNION ALL
    SELECT * FROM new_schema.year2019
    UNION ALL
    SELECT * FROM new_schema.year2020
)
SELECT hotels.*, cost_meal.*
FROM hotels
LEFT JOIN new_schema.cost_meal AS cost_meal
    ON cost_meal.meal = hotels.meal;
