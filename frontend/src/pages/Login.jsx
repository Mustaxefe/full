const cardStyle = {
  backgroundColor: 'white',
  padding: '20px',
  borderRadius: '12px',
  boxShadow: '0 10px 20px rgba(15, 23, 42, 0.08)',
};

export default function Login() {
  return (
    <section style={cardStyle}>
      <h2>Login</h2>
      <p>Autenticação com JWT e refresh token.</p>
      <div style={{ display: 'flex', gap: '12px', marginTop: '12px' }}>
        <input placeholder="Email" style={{ flex: 1, padding: '8px' }} />
        <input placeholder="Senha" type="password" style={{ flex: 1, padding: '8px' }} />
        <button style={{ padding: '8px 16px', backgroundColor: '#2563eb', color: 'white' }}>
          Entrar
        </button>
      </div>
    </section>
  );
}
