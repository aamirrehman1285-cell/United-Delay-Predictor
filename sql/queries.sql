SELECT COUNT(*) AS total_flights
FROM flights;

SELECT COUNT(*) AS uniited_ewr_flights
FROM flights
WHERE OP_UNIQUE_CARRIER = 'UA'
AND DEST = 'EWR';

SELECT
    COUNT(*) AS total_flights,
    SUM(ARR_DEL15) AS delayed_flight,
    AVG(ARR_DEL15) * 100 AS delayed_percentage
FROM flights
WHERE OP_UNIQUE_CARRIER = 'UA'
AND DEST = 'EWR'
AND CANCELLED = 0
AND DIVERTED = 0
AND ARR_DEL15 IS NOT NULL;