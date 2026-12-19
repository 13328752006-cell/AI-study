SELECT title,salary_max,city
FROM jobs
WHERE city = "杭州"
AND salary_max >= 12
ORDER BY salary_max DESC;