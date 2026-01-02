SELECT
    strftime('%Y', Order_Date) AS "Rok", 
    SUM(Sales) AS "Suma sprzedaży", 
    SUM(Profit) AS "Suma zysku",
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS "Marża zysku (%)"
FROM
    Superstore
GROUP BY 
    "Rok"
ORDER BY 
    "Rok";