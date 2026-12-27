-- 1 Overall
SELECT COUNT(*) loans, SUM(loan_amount) total_disbursed, ROUND(AVG(defaulted)*100,2) default_rate_pct FROM loans;
-- 2 Credit band
SELECT CASE WHEN credit_score<600 THEN '<600' WHEN credit_score<680 THEN '600-679' WHEN credit_score<740 THEN '680-739' ELSE '740+' END band, COUNT(*) loans, ROUND(AVG(defaulted)*100,2) default_rate_pct FROM loans GROUP BY band;
-- 3 Employment / 4 City / 5 High-risk / 6 Income band: see results/*.csv
SELECT employment, COUNT(*) loans, ROUND(AVG(defaulted)*100,2) default_rate_pct FROM loans GROUP BY employment;
SELECT city, COUNT(*) loans, ROUND(AVG(defaulted)*100,2) default_rate_pct FROM loans GROUP BY city;
SELECT COUNT(*) high_risk_loans, ROUND(AVG(defaulted)*100,2) default_rate_pct FROM loans WHERE credit_score<650 AND dti_ratio>0.5;
