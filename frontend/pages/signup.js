import { useState } from "react";
import { useRouter } from "next/router";

export default function Signup() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");
  const router = useRouter();

  async function submit(e) {
    e.preventDefault();
    setMsg("");
    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/auth/signup`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    const data = await res.json();
    if (!res.ok) return setMsg(data.detail || "Create account failed");
    localStorage.setItem("token", data.token);
    router.push("/dashboard");
  }

  return (
    <div className="shell"><div className="container"><div className="card" style={{maxWidth:460, margin:"40px auto"}}>
      <div className="brand" style={{marginBottom:18}}><div className="logo">CW</div><div><h1>Create account</h1><p>Simple starter auth flow</p></div></div>
      <form className="form" onSubmit={submit}>
        <input className="input" placeholder="Email" value={email} onChange={(e)=>setEmail(e.target.value)} />
        <input className="input" type="password" placeholder="Password" value={password} onChange={(e)=>setPassword(e.target.value)} />
        <button className="btn" type="submit">Create account</button>
      </form>
      {msg ? <div className="alert">{msg}</div> : null}
    </div></div></div>
  );
}
