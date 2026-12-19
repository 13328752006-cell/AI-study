SELECT city,
    COUNT(*) AS 岗位数,
    ROUND(AVG(salary_max),1) AS 平均最高薪资
FROM jobs
GROUP BY city
ORDER BY 岗位数 DESC;
