import sqlite3
from contextlib import closing

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

DB_PATH = "data/cockpit.db"

app = FastAPI(title="Mini Cockpit API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
)


class Client(BaseModel):
    name: str
    net_invested: float


class Holding(BaseModel):
    ticker: str
    net_quantity: int


def run_query(sql: str, params: tuple = ()) -> list[dict]:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(sql, params).fetchall()]


@app.get("/clients", response_model=list[Client])
def list_clients() -> list[Client]:
    rows = run_query(
        """
        SELECT client AS name,
               ROUND(SUM(CASE WHEN side = 'BUY' THEN quantity * price
                              ELSE -quantity * price END), 2) AS net_invested
        FROM trades
        GROUP BY client
        ORDER BY client
        """
    )
    return [Client(**row) for row in rows]


@app.get("/clients/{name}/holdings", response_model=list[Holding])
def client_holdings(name: str) -> list[Holding]:
    rows = run_query(
        """
        SELECT ticker,
               SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS net_quantity
        FROM trades
        WHERE client = ?
        GROUP BY ticker
        HAVING net_quantity > 0
        ORDER BY ticker
        """,
        (name,),
    )
    if not rows:
        raise HTTPException(status_code=404, detail="Client not found or has no holdings")
    return [Holding(**row) for row in rows]