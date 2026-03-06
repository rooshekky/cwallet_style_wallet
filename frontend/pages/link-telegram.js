import { useState } from "react";
import { api } from "../lib/api";

export default function LinkTelegram() {
  const [data, setData] = useState(null);
  const [msg, setMsg] = useState("");

  async function generate() {
    try {
      const res = await api("/telegram/link-code", { method: "POST" });
      setData(res);
      setMsg("Open the deep link in Telegram to finish linking.");
    } catch (e) { setMsg(e.message); }
  }

  return (
    <div className="shell"><div className="container"><div className="card" style={{maxWidth:760, margin:"20px auto"}}>
      <div className="brand" style={{marginBottom:18}}><div className="logo">TG</div><div><h1>Link Telegram Bot</h1><p>Uses a Telegram deep link with /start code</p></div></div>
      <button className="btn" onClick={generate}>Generate link code</button>
      {data ? <div className="alert"><div><strong>Bot:</strong> {data.bot}</div><div><strong>Code:</strong> {data.code}</div><div style={{marginTop:8}}><a className="link" href={data.deep_link} target="_blank" rel="noreferrer">Open Telegram deep link</a></div></div> : null}
      {msg ? <div className="alert">{msg}</div> : null}
      <div className="alert small">Run backend/app/telegram_bot.py as a separate Railway service using the same database and TELEGRAM_BOT_TOKEN.</div>
    </div></div></div>
  );
}
