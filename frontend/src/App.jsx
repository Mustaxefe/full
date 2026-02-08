import Dashboard from './pages/Dashboard.jsx';
import Incidents from './pages/Incidents.jsx';
import Login from './pages/Login.jsx';
import Users from './pages/Users.jsx';

const layoutStyle = {
  fontFamily: 'Inter, system-ui, sans-serif',
  color: '#111827',
  backgroundColor: '#f9fafb',
  minHeight: '100vh',
};

const headerStyle = {
  backgroundColor: '#111827',
  color: 'white',
  padding: '16px 24px',
};

const navStyle = {
  display: 'flex',
  gap: '16px',
  fontSize: '14px',
  marginTop: '8px',
};

export default function App() {
  return (
    <div style={layoutStyle}>
      <header style={headerStyle}>
        <h1>Mini ITSM</h1>
        <nav style={navStyle}>
          <span>Dashboard</span>
          <span>Incidentes</span>
          <span>Detalhe</span>
          <span>Usuários</span>
        </nav>
      </header>
      <main style={{ padding: '24px', display: 'grid', gap: '24px' }}>
        <Login />
        <Dashboard />
        <Incidents />
        <Users />
      </main>
    </div>
  );
}
