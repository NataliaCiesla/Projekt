SELECT
    Category AS "Kategoria", 
    CASE 
        WHEN strftime('%m', Order_Date) = '01' THEN '01. Styczeń'
        WHEN strftime('%m', Order_Date) = '02' THEN '02. Luty'
        WHEN strftime('%m', Order_Date) = '03' THEN '03. Marzec'
        WHEN strftime('%m', Order_Date) = '04' THEN '04. Kwiecień'
        WHEN strftime('%m', Order_Date) = '05' THEN '05. Maj'
        WHEN strftime('%m', Order_Date) = '06' THEN '06. Czerwiec'
        WHEN strftime('%m', Order_Date) = '07' THEN '07. Lipiec'
        WHEN strftime('%m', Order_Date) = '08' THEN '08. Sierpień'
        WHEN strftime('%m', Order_Date) = '09' THEN '09. Wrzesień'
        WHEN strftime('%m', Order_Date) = '10' THEN '10. Październik'
        WHEN strftime('%m', Order_Date) = '11' THEN '11. Listopad'
        WHEN strftime('%m', Order_Date) = '12' THEN '12. Grudzień'
        ELSE 'Błąd Etykiety'
    END AS "Miesiąc",
    ROUND(AVG(Sales), 2) AS "Średnia sprzedaż",
    ROUND(AVG(Profit), 2) AS "Średnia zysku"
FROM
    Superstore
GROUP BY 
    Category, strftime('%m', Order_Date)
ORDER BY 
    Category, strftime('%m', Order_Date); 