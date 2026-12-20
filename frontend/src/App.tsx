import { useEffect, useState } from "react";

const API_URL = "http://127.0.0.1:8000";

// These mirror the Pydantic models in backend/main.py
interface Client {
  name: string;
  net_invested: number;
}

interface Holding {
  ticker: string;
  net_quantity: number;
}

async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_URL}${path}`);
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return response.json();
}

function App() {
  const [clients, setClients] = useState<Client[]>([]);
  const [selected, setSelected] = useState<string | null>(null);
  const [holdings, setHoldings] = useState<Holding[]>([]);
  const [error, setError] = useState<string | null>(null);

  // Runs once when the page loads
  useEffect(() => {
    getJson<Client[]>("/clients")
      .then(setClients)
      .catch((e: Error) => setError(e.message));
  }, []);

  // Runs every time a different client is selected
  useEffect(() => {
    if (!selected) return;
    getJson<Holding[]>(`/clients/${encodeURIComponent(selected)}/holdings`)
      .then(setHoldings)
      .catch((e: Error) => setError(e.message));
  }, [selected]);

  return (
    <div>
      <h1>Mini Cockpit</h1>
      {error && <p className="error">{error}</p>}

      <h2>Clients</h2>
      <table>
        <thead>
          <tr>
            <th>Name</th>
            <th>Net invested (EUR)</th>
          </tr>
        </thead>
        <tbody>
          {clients.map((c) => (
            <tr
              key={c.name}
              className={c.name === selected ? "clickable selected" : "clickable"}
              onClick={() => setSelected(c.name)}
            >
              <td>{c.name}</td>
              <td>{c.net_invested.toFixed(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>

      {selected && (
        <>
          <h2>Holdings: {selected}</h2>
          <table>
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Quantity</th>
              </tr>
            </thead>
            <tbody>
              {holdings.map((h) => (
                <tr key={h.ticker}>
                  <td>{h.ticker}</td>
                  <td>{h.net_quantity}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </>
      )}
    </div>
  );
}

export default App;