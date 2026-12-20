-- Query 1: what does each client currently hold?
SELECT client,
       ticker,
       SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS net_quantity
FROM trades
GROUP BY client, ticker
HAVING net_quantity > 0
ORDER BY client, ticker;

-- Query 2: how much money is each client net invested?
SELECT client,
       ROUND(SUM(CASE WHEN side = 'BUY' THEN quantity * price
                      ELSE -quantity * price END), 2) AS net_invested
FROM trades
GROUP BY client
ORDER BY client;

