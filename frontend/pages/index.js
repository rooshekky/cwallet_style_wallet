export default function Home() {
  return (
    <div className="shell">
      <div className="container">
        <div className="topbar">
          <div className="brand">
            <div className="logo">CW</div>
            <div>
              <h1>CWallet Style Starter</h1>
              <p>Telegram login linking + real ETH wallet generation</p>
            </div>
          </div>
          <div className="nav">
            <a href="/signup">Sign up</a>
            <a href="/login">Login</a>
          </div>
        </div>
        <div className="card hero">
          <span className="pill">CWallet-inspired UI</span>
          <div className="balance">$12,840.52</div>
          <p className="muted">Sleek starter wallet with auth, demo balances, Telegram bot linking, and Ethereum wallet creation on signup.</p>
          <div className="row" style={{marginTop: 14}}>
            <a className="btn" href="/signup">Create account</a>
            <a className="btn secondary" href="/login">Sign in</a>
          </div>
        </div>
      </div>
    </div>
  );
}
