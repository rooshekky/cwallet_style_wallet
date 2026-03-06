import { useEffect, useMemo, useState } from "react";
import { api } from "../lib/api";

export default function Dashboard() {
  const [me, setMe] = useState(null);
  const [assets, setAssets] = useState([]);
  const [txs, setTxs] = useState([]);
  const [symbol, setSymbol] = useState("USDT");
  const [amount, setAmount] = useState("25");
  const [notice, setNotice] = useState("");

  const total = useMemo(() => {
    const prices = { BTC: 69000, ETH: 3600, USDT: 1 };
    return assets.reduce((sum, a) => sum + (prices[a.symbol] || 0) * a.amount, 0);
  }, [assets]);

  async function refresh() {
    try {
      const [meData, balData, txData] = await Promise.all([api("/me"), api("/wallet/balances"), api("/wallet/txs")]);
      setMe(meData); setAssets(balData.assets); setTxs(txData.transactions);
    } catch (e) { setNotice(e.message); }
  }

  useEffect(() => { refresh(); }, []);

  async function send(e) {
    e.preventDefault();
    try {
      await api("/wallet/send", { method: "POST", body: JSON.stringify({ symbol, amount: Number(amount), note: "Web send" }) });
      setNotice("Transfer created");
      refresh();
    } catch (e) { setNotice(e.message); }
  }

  async function ensureEth() {
    try {
      const data = await api("/wallet/create-eth", { method: "POST" });
      setNotice(`ETH wallet ready: ${data.address}`);
      refresh();
    } catch (e) { setNotice(e.message); }
  }

  return (
    <div className="shell"><div className="container">
      <div className="topbar">
        <div className="brand"><div className="logo">CW</div><div><h1>Wallet Dashboard</h1><p>CWallet-inspired basics with ETH + Telegram</p></div></div>
        <div className="nav"><a href="/link-telegram">Link Telegram</a></div>
      </div>
      <div className="grid">
        <div>
          <div className="card hero">
            <div className="muted">Portfolio value</div>
            <div className="balance">${total.toLocaleString(undefined, { maximumFractionDigits: 2 })}</div>
            <div className="row">
              <button className="btn" onClick={ensureEth}>Generate / Check ETH wallet</button>
              <a className="btn secondary" href="/link-telegram">Telegram bot link</a>
            </div>
            {me?.eth_address ? <div className="alert small">ETH address: {me.eth_address}</div> : null}
            {notice ? <div className="alert">{notice}</div> : null}
          </div>
          <div className="card" style={{marginTop:22}}>
            <h2 style={{marginTop:0}}>Assets</h2>
            {assets.map((a) => (
              <div key={a.symbol} className="asset">
                <div className="coin"><div className="coin-badge">{a.symbol.slice(0,2)}</div><div><div>{a.symbol}</div><div className="muted small">Main balance</div></div></div>
                <strong>{a.amount}</strong>
              </div>
            ))}
          </div>
          <div className="card" style={{marginTop:22}}>
            <h2 style={{marginTop:0}}>Recent activity</h2>
            {txs.map((t, i) => (
              <div key={i} className="tx"><div><strong>{t.kind}</strong> {t.amount} {t.symbol}</div><div className="muted small">{t.note}</div></div>
            ))}
          </div>
        </div>
        <div>
          <div className="card">
            <h2 style={{marginTop:0}}>Quick send</h2>
            <form className="form" onSubmit={send}>
              <select className="select" value={symbol} onChange={(e)=>setSymbol(e.target.value)}>
                <option>BTC</option><option>ETH</option><option>USDT</option>
              </select>
              <input className="input" value={amount} onChange={(e)=>setAmount(e.target.value)} />
              <button className="btn" type="submit">Send asset</button>
            </form>
          </div>
          <div className="card" style={{marginTop:22}}>
            <h2 style={{marginTop:0}}>Account</h2>
            <p className="small muted">{me ? me.email : "Loading..."}</p>
            <p className="small">Telegram: <strong>{me?.telegram_username || "Not linked"}</strong></p>
            <p className="small">ETH wallet: <strong>{me?.eth_address ? "Ready" : "Not created"}</strong></p>
          </div>
        </div>
      </div>
    </div></div>
  );
}
