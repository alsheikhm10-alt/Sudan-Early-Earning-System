import { AlertTriangle } from 'lucide-react';
import type { Alert } from '../types';
import { RiskBadge } from './RiskBadge';

export function AlertCard({ alert }: { alert: Alert }) {
  return (
    <article className="alert-card">
      <div className="alert-card-top">
        <AlertTriangle />
        <RiskBadge level={alert.risk_level} />
      </div>
      <h3>{alert.title}</h3>
      <p>{alert.message}</p>
      {alert.recommended_actions && (
        <ul>
          {alert.recommended_actions.slice(0, 3).map((action) => <li key={action}>{action}</li>)}
        </ul>
      )}
      <small>Source: {alert.source}</small>
    </article>
  );
}
