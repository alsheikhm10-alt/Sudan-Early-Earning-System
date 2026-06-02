import { useEffect, useState } from 'react';
import { Header } from './components/Header';
import { AlertCard } from './components/AlertCard';
import { assessLocation, getAlerts, getLocations } from './services/api';
import type { Alert, Location } from './types';
import './styles.css';

function App() {
  const [locations, setLocations] = useState<Location[]>([]);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [selected, setSelected] = useState<number | ''>('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    getLocations().then(setLocations).catch(console.error);
    getAlerts().then(setAlerts).catch(console.error);
  }, []);

  async function runAssessment() {
    if (!selected) return;
    setLoading(true);
    try {
      const alert = await assessLocation(Number(selected));
      setAlerts((prev) => [alert, ...prev]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <Header />
      <main>
        <section className="hero">
          <div>
            <p className="eyebrow">Multi-hazard early warning for Sudan</p>
            <h1>Clean, fast disaster alerts before risks become emergencies.</h1>
            <p className="hero-text">
              Monitor flood, heat, wind and dust risks using weather data, local thresholds and manual admin warnings.
            </p>
          </div>
          <div className="control-panel">
            <label>Assess location</label>
            <select value={selected} onChange={(e) => setSelected(e.target.value ? Number(e.target.value) : '')}>
              <option value="">Choose a Sudan location</option>
              {locations.map((loc) => (
                <option key={loc.id} value={loc.id}>{loc.name} — {loc.state}</option>
              ))}
            </select>
            <button onClick={runAssessment} disabled={!selected || loading}>
              {loading ? 'Checking...' : 'Run risk assessment'}
            </button>
          </div>
        </section>

        <section id="dashboard" className="dashboard-grid">
          <div className="map-placeholder">
            <h2>Sudan Risk Map</h2>
            <p>Map layer placeholder. Add Leaflet/Mapbox polygons in the next iteration.</p>
            <div className="legend">
              <span className="risk risk-green">GREEN</span>
              <span className="risk risk-yellow">YELLOW</span>
              <span className="risk risk-orange">ORANGE</span>
              <span className="risk risk-red">RED</span>
            </div>
          </div>
          <div className="stats">
            <h2>System status</h2>
            <p><strong>{locations.length}</strong> monitored locations</p>
            <p><strong>{alerts.length}</strong> active alerts</p>
            <p><strong>4</strong> hazard types in MVP</p>
          </div>
        </section>

        <section id="alerts">
          <h2>Active Alerts</h2>
          <div className="alert-grid">
            {alerts.length === 0 ? <p>No active alerts yet. Run an assessment to generate a demo alert.</p> : alerts.map((alert) => <AlertCard key={alert.id} alert={alert} />)}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
