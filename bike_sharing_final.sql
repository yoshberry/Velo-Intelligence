USE bike_sharing;

SHOW TABLES;

SELECT COUNT(*) FROM day;
SELECT COUNT(*) FROM hour;
SELECT COUNT(*) FROM season;
SELECT COUNT(*) FROM weathersit;

DESCRIBE day;

DESCRIBE hour;

SELECT * 
FROM season;

SELECT * 
FROM weathersit;

SHOW CREATE TABLE day;
SHOW CREATE TABLE hour;

SELECT DISTINCT season
FROM day
ORDER BY season;

SELECT DISTINCT weathersit
FROM day
ORDER BY weathersit;

SELECT DISTINCT season
FROM hour
ORDER BY season;

SELECT DISTINCT weathersit
FROM hour
ORDER BY weathersit;

-- Check missing values in day
SELECT
    COUNT(*) AS total_rows,
    COUNT(dteday) AS date_values,
    COUNT(season) AS season_values,
    COUNT(weathersit) AS weather_values,
    COUNT(cnt) AS rental_values
FROM day;

-- Check missing values in hour
SELECT
    COUNT(*) AS total_rows,
    COUNT(dteday) AS date_values,
    COUNT(season) AS season_values,
    COUNT(weathersit) AS weather_values,
    COUNT(cnt) AS rental_values
FROM hour;

-- Check duplicate records in day
SELECT
    instant,
    COUNT(*) AS occurrences
FROM day
GROUP BY instant
HAVING COUNT(*) > 1;

-- Check duplicate records in hour
SELECT
    instant,
    COUNT(*) AS occurrences
FROM hour
GROUP BY instant
HAVING COUNT(*) > 1;

-- Check whether daily rental totals are consistent
-- 1. Count total records
SELECT COUNT(*) AS total_rows
FROM day;

-- 2. Count matching rental totals
SELECT COUNT(*) AS matching_rows
FROM day
WHERE cnt = casual + registered;

-- 3. Count mismatching rental totals
SELECT COUNT(*) AS mismatching_rows
FROM day
WHERE cnt != casual + registered;

-- Check whether hourly rental totals are consistent
-- 1. Count total records
SELECT COUNT(*) AS total_rows
FROM hour;

-- 2. Count matching rental totals
SELECT COUNT(*) AS matching_rows
FROM hour
WHERE cnt = casual + registered;

-- 3. Count mismatching rental totals
SELECT COUNT(*) AS mismatching_rows
FROM hour
WHERE cnt != casual + registered;

-- Check for zero or negative daily rental counts
SELECT *
FROM day
WHERE cnt <= 0;

-- Check for zero or negative hourly rental counts
SELECT *
FROM hour
WHERE cnt <= 0;

-- Check minimum and maximum daily rental counts
SELECT
    MIN(cnt) AS minimum_rentals,
    MAX(cnt) AS maximum_rentals
FROM day;

-- Check minimum and maximum hourly rental counts
SELECT
    MIN(cnt) AS minimum_rentals,
    MAX(cnt) AS maximum_rentals
FROM hour;

-- Check for zero or negative casual rentals in day
SELECT *
FROM day
WHERE casual <= 0;

-- Check for zero or negative registered rentals in day
SELECT *
FROM day
WHERE registered <= 0;

-- Check for zero or negative casual rentals in hour
SELECT *
FROM hour
WHERE casual <= 0;

-- Check for negative casual rentals in hour
SELECT *
FROM hour
WHERE casual < 0;

-- Check for negative casual rentals in day
SELECT *
FROM day
WHERE casual < 0;

-- Check date range in day
SELECT
    MIN(dteday) AS earliest_date,
    MAX(dteday) AS latest_date
FROM day;

-- Check date range in hour
SELECT
    MIN(dteday) AS earliest_date,
    MAX(dteday) AS latest_date
FROM hour;

-- Count distinct dates in day
SELECT
COUNT(DISTINCT dteday) AS distinct_dates
FROM day;

-- Count distinct dates in hour
SELECT
COUNT(DISTINCT dteday) AS distinct_dates
FROM hour;

-- Check hourly records per date
SELECT dteday,
COUNT(*) AS hourly_records
FROM hour
GROUP BY dteday
HAVING COUNT(*) != 24;

-- Count dates with fewer than 24 hourly records
SELECT
COUNT(*) AS dates_with_missing_hours
FROM hour
GROUP BY dteday
HAVING COUNT(*) < 24;

-- Count dates with fewer than 24 hourly records
SELECT COUNT(*) AS dates_with_fewer_than_24_records
FROM (SELECT dteday
    FROM hour
    GROUP BY dteday
    HAVING COUNT(*) < 24
) AS dates_with_fewer_records;

-- Identify dates with fewer than 12 hourly records
SELECT dteday,
COUNT(*) AS hourly_records
FROM hour
GROUP BY dteday
HAVING COUNT(*) < 12
ORDER BY hourly_records ASC;

-- Inspect hourly records for 29 October 2012
SELECT *
FROM hour
WHERE dteday = '2012-10-29';

-- Inspect hourly records for 30 October 2012
SELECT *
FROM hour
WHERE dteday = '2012-10-30';

-- Inspect hourly records for 27 January 2011
SELECT *
FROM hour
WHERE dteday = '2011-01-27';

-- Check whether the three dates exist in the daily dataset
SELECT *
FROM day
WHERE dteday IN (
    '2011-01-27',
    '2012-10-29',
    '2012-10-30'
);

-- Compare daily rental totals with hourly rental totals

SELECT d.dteday, d.cnt AS daily_rentals,
SUM(h.cnt) AS hourly_rentals
FROM day d
JOIN hour h
ON d.dteday = h.dteday
GROUP BY d.dteday, d.cnt
HAVING d.cnt != SUM(h.cnt);

-- Check minimum and maximum daily temperature
SELECT
MIN(temp) AS minimum_temperature,
MAX(temp) AS maximum_temperature
FROM day;

-- Check minimum and maximum daily humidity
SELECT
MIN(hum) AS minimum_humidity,
MAX(hum) AS maximum_humidity
FROM day;

-- Check minimum and maximum daily windspeed
SELECT
MIN(windspeed) AS minimum_windspeed,
MAX(windspeed) AS maximum_windspeed
FROM day;

-- Check minimum and maximum hourly temperature
SELECT
MIN(temp) AS minimum_temperature,
MAX(temp) AS maximum_temperature
FROM hour;

-- Check minimum and maximum hourly humidity
SELECT
MIN(hum) AS minimum_humidity,
MAX(hum) AS maximum_humidity
FROM hour;

-- Check minimum and maximum hourly windspeed
SELECT
MIN(windspeed) AS minimum_windspeed,
MAX(windspeed) AS maximum_windspeed
FROM hour;

-- Check daily rentals by season
SELECT s.season,
COUNT(*) AS total_records
FROM day d
JOIN season s
ON d.season = s.digit
GROUP BY s.season
ORDER BY s.season;

-- Check daily rentals by weather condition
SELECT w.weather,
COUNT(*) AS total_records
FROM day d
JOIN weathersit w
ON d.weathersit = w.digit
GROUP BY w.weather, w.digit
ORDER BY w.digit;

-- Check hourly rentals by season
SELECT s.season,
COUNT(*) AS total_records
FROM hour h
JOIN season s
ON h.season = s.digit
GROUP BY s.season
ORDER BY s.season;

-- Check hourly rentals by weather condition
SELECT
w.weather,
COUNT(*) AS total_records
FROM hour h
JOIN weathersit w
ON h.weathersit = w.digit
GROUP BY w.digit, w.weather
ORDER BY w.digit;

-- Check daily records by year
SELECT yr,
COUNT(*) AS total_records
FROM day
GROUP BY yr
ORDER BY yr;

-- Check hourly records by year
SELECT yr,
COUNT(*) AS total_records
FROM hour
GROUP BY yr
ORDER BY yr;

-- Check daily records by weekday
SELECT weekday,
COUNT(*) AS total_records
FROM day
GROUP BY weekday
ORDER BY weekday;

-- Check hourly records by weekday
SELECT weekday,
COUNT(*) AS total_records
FROM hour
GROUP BY weekday
ORDER BY weekday;

-- Check daily records by month
SELECT mnth,
COUNT(*) AS total_records
FROM day
GROUP BY mnth
ORDER BY mnth;

-- Check hourly records by month
SELECT mnth,
COUNT(*) AS total_records
FROM hour
GROUP BY mnth
ORDER BY mnth;

-- Check daily records by holiday status
SELECT holiday,
COUNT(*) AS total_records
FROM day
GROUP BY holiday
ORDER BY holiday;

-- Check hourly records by holiday status
SELECT holiday,
COUNT(*) AS total_records
FROM hour
GROUP BY holiday
ORDER BY holiday;

-- Check daily records by working-day status
SELECT workingday,
COUNT(*) AS total_records
FROM day
GROUP BY workingday
ORDER BY workingday;

-- Check hourly records by working-day status
SELECT workingday,
COUNT(*) AS total_records
FROM hour
GROUP BY workingday
ORDER BY workingday;

-- Check hourly records by hour of the day
SELECT hr,
COUNT(*) AS total_records
FROM hour
GROUP BY hr
ORDER BY hr;

-- Check minimum and maximum hourly record IDs
SELECT
MIN(instant) AS minimum_id,
MAX(instant) AS maximum_id,
COUNT(*) AS total_records
FROM hour;

-- Check minimum and maximum daily record IDs
SELECT
MIN(instant) AS minimum_id,
MAX(instant) AS maximum_id,
COUNT(*) AS total_records
FROM day;

-- Check data type of date columns
DESCRIBE day;
DESCRIBE hour;

-- Inspect hourly windspeed values
SELECT DISTINCT windspeed
FROM hour
ORDER BY windspeed;

-- Inspect the hourly table definition
SHOW CREATE TABLE hour;

-- Check the hourly windspeed column definition
SELECT COLUMN_NAME, DATA_TYPE, COLUMN_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = 'bike_sharing'
AND TABLE_NAME = 'hour'
AND COLUMN_NAME = 'windspeed';

-- Check current hourly windspeed values
SELECT instant, windspeed
FROM hour
ORDER BY instant
LIMIT 10;

-- Check windspeed for record 6
SELECT instant, windspeed
FROM hour
WHERE instant = 6;

-- Create a new staging table with correct data types

CREATE TABLE hour_csv_staging (
    instant INT,
    dteday DATE,
    season INT,
    yr INT,
    mnth INT,
    hr INT,
    holiday INT,
    weekday INT,
    workingday INT,
    weathersit INT,
    temp DOUBLE,
    atemp DOUBLE,
    hum DOUBLE,
    windspeed DOUBLE,
    casual INT,
    registered INT,
    cnt INT
);

-- Verify staging table structure
DESCRIBE hour_csv_staging;

-- Verify restored hourly windspeed value
SELECT instant, windspeed
FROM hour_csv_staging
WHERE instant = 6;

-- Check total records in staging table
SELECT
COUNT(*) AS total_records,
COUNT(DISTINCT instant) AS unique_ids,
MIN(instant) AS minimum_id,
MAX(instant) AS maximum_id
FROM hour_csv_staging;

-- Compare original and staging table record counts
SELECT
(SELECT COUNT(*) FROM hour) AS original_records,
(SELECT COUNT(*) FROM hour_csv_staging) AS staging_records;

-- Find staging records without a matching original ID
SELECT s.instant
FROM hour_csv_staging s
LEFT JOIN hour h
ON s.instant = h.instant
WHERE h.instant IS NULL;

-- Correct the hourly windspeed data type
ALTER TABLE hour
MODIFY COLUMN windspeed DOUBLE;

-- Restore original hourly windspeed values
UPDATE hour h
JOIN hour_csv_staging s
ON h.instant = s.instant
SET h.windspeed = s.windspeed;

-- Verify restored hourly windspeed value
SELECT instant, windspeed
FROM hour
WHERE instant = 6;

-- Compare original and restored hourly windspeed values
SELECT COUNT(*) AS total_records,
SUM(h.windspeed = s.windspeed) AS matching_records,
SUM(h.windspeed != s.windspeed) AS mismatching_records
FROM hour h
JOIN hour_csv_staging s
ON h.instant = s.instant;

DESCRIBE hour; 

-- Remove temporary staging table
DROP TABLE hour_csv_staging;

SHOW TABLES;
