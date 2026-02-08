const cardStyle = {
  backgroundColor: 'white',
  padding: '20px',
  borderRadius: '12px',
  boxShadow: '0 10px 20px rgba(15, 23, 42, 0.08)',
};

const metrics = [
  { label: 'Abertos', value: 12 },
  { label: 'Em atendimento', value: 5 },
  { label: 'Resolvidos', value: 8 },
  { label: 'Críticos (7 dias)', value: 2 },
];

export default function Dashboard() {
  return (
    <section style={cardStyle}>
      <h2>Dashboard</h2>
      <p>Resumo dos incidentes dos últimos 7 dias.</p>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))', gap: '12px' }}>
        {metrics.map((metric) => (
          <div
            key={metric.label}
            style={{ backgroundColor: '#eff6ff', borderRadius: '10px', padding: '12px' }}
          >
            <strong style={{ fontSize: '18px' }}>{metric.value}</strong>
            <div style={{ fontSize: '13px', color: '#475569' }}>{metric.label}</div>
          </div>
        ))}
      </div>
    </section>
  );
}
