export type RiskLevel = 'green' | 'yellow' | 'orange' | 'red';

export interface Location {
  id: number;
  country: string;
  state: string;
  locality?: string;
  name: string;
  latitude: number;
  longitude: number;
}

export interface Alert {
  id: number;
  location_id: number;
  hazard_type: string;
  risk_level: RiskLevel;
  title: string;
  message: string;
  status: string;
  source: string;
  recommended_actions?: string[];
  created_at: string;
}
