SELECT
    Order_Date AS "Data Zamówienia",
    Category AS "Kategoria",
    Sales AS "Sprzedaż",
    Profit AS "Zysk",
    ABS(Profit) AS "Wartość zysku/straty"
FROM
    Superstore
WHERE
    Profit > 0 OR Profit < 0 
ORDER BY
   "Wartość zysku/straty" DESC
LIMIT 5;