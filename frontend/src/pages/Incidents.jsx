const cardStyle = {
  backgroundColor: 'white',
  padding: '20px',
  borderRadius: '12px',
  boxShadow: '0 10px 20px rgba(15, 23, 42, 0.08)',
};

const incidents = [
  {
    id: 101,
    title: 'VPN instável para time financeiro',
    service: 'VPN Corporativa',
    priority: 'Alta',
    status: 'Em atendimento',
    assignee: 'Camila Santos',
  },
  {
    id: 102,
    title: 'ERP fora do ar',
    service: 'ERP',
    priority: 'Crítica',
    status: 'Aberto',
    assignee: 'Sem responsável',
  },
];

export default function Incidents() {
  return (
    <section style={cardStyle}>
      <h2>Incidentes</h2>
      <p>Lista com filtros por status, prioridade, serviço e responsável.</p>
      <table style={{ width: '100%', marginTop: '12px', borderCollapse: 'collapse' }}>
        <thead>
          <tr style={{ textAlign: 'left', borderBottom: '1px solid #e2e8f0' }}>
            <th>ID</th>
            <th>Título</th>
            <th>Serviço</th>
            <th>Prioridade</th>
            <th>Status</th>
            <th>Responsável</th>
          </tr>
        </thead>
        <tbody>
          {incidents.map((incident) => (
            <tr key={incident.id} style={{ borderBottom: '1px solid #f1f5f9' }}>
              <td>{incident.id}</td>
              <td>{incident.title}</td>
              <td>{incident.service}</td>
              <td>{incident.priority}</td>
              <td>{incident.status}</td>
              <td>{incident.assignee}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
