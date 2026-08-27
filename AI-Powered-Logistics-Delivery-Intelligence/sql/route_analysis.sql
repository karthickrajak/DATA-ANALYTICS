-- AI-Powered Logistics & Delivery Intelligence
-- Route Analysis
-- Day 5 SQL Analytics


-- ============================================
-- 1. CUSTOMER LOCATION PERFORMANCE
-- ============================================

SELECT
    Customer_Location,
    COUNT(*) AS total_deliveries,
    ROUND(AVG(Distance_KM), 2) AS avg_distance_km,
    ROUND(AVG(Actual_Time_Min), 2) AS avg_delivery_time,
    ROUND(AVG(Fuel_Cost), 2) AS avg_fuel_cost,

    ROUND(
        SUM(
            CASE
                WHEN Delivery_Status = 'Delayed'
                THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS delay_percentage

FROM deliveries

GROUP BY Customer_Location

ORDER BY delay_percentage DESC;


-- ============================================
-- 2. ROUTE EFFICIENCY
-- ============================================

SELECT
    Customer_Location,

    ROUND(
        AVG(Estimated_Time_Min / Actual_Time_Min),
        3
    ) AS route_efficiency,

    ROUND(AVG(Actual_Time_Min), 2)
        AS avg_actual_time,

    ROUND(AVG(Estimated_Time_Min), 2)
        AS avg_estimated_time,

    ROUND(
        AVG(Actual_Time_Min - Estimated_Time_Min),
        2
    ) AS avg_delay_minutes

FROM deliveries

GROUP BY Customer_Location

ORDER BY route_efficiency ASC;


-- ============================================
-- 3. LOCATION + TRAFFIC + WEATHER ANALYSIS
-- ============================================

SELECT
    Customer_Location,
    Traffic_Level,
    Weather,

    COUNT(*) AS deliveries,

    ROUND(AVG(Distance_KM), 2)
        AS avg_distance,

    ROUND(AVG(Actual_Time_Min), 2)
        AS avg_delivery_time,

    ROUND(
        SUM(
            CASE
                WHEN Delivery_Status = 'Delayed'
                THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS delay_percentage

FROM deliveries

GROUP BY
    Customer_Location,
    Traffic_Level,
    Weather

HAVING COUNT(*) >= 20

ORDER BY delay_percentage DESC;