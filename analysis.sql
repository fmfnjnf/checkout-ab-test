SELECT variant,count(*) AS n,sum(paid) AS buyers,avg(paid) AS conversion
FROM experiment GROUP BY variant ORDER BY variant;
