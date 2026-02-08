const cardStyle = {
  backgroundColor: 'white',
  padding: '20px',
  borderRadius: '12px',
  boxShadow: '0 10px 20px rgba(15, 23, 42, 0.08)',
};

const users = [
  { id: 1, name: 'Camila Santos', role: 'Analista' },
  { id: 2, name: 'João Martins', role: 'Admin' },
  { id: 3, name: 'Paula Reis', role: 'Leitor' },
];

export default function Users() {
  return (
    <section style={cardStyle}>
      <h2>Usuários</h2>
      <p>Gerenciamento de acesso (admin).</p>
      <ul style={{ marginTop: '12px', display: 'grid', gap: '8px' }}>
        {users.map((user) => (
          <li key={user.id} style={{ backgroundColor: '#f8fafc', padding: '10px', borderRadius: '8px' }}>
            <strong>{user.name}</strong> — {user.role}
          </li>
        ))}
      </ul>
    </section>
  );
}
