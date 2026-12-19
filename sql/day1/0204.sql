SELECT industry,
    COUNT(*) AS 岗位数
FROM jobs
GROUP BY industry
ORDER BY 岗位数 DESC;
