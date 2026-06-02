import type { Alert, Location } from '../types';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api';

export async function getLocations(): Promise<Location[]> {
  const res = await fetch(`${API_BASE}/locations`);
  if (!res.ok) throw new Error('Failed to load locations');
  return res.json();
}

export async function getAlerts(): Promise<Alert[]> {
  const res = await fetch(`${API_BASE}/alerts`);
  if (!res.ok) throw new Error('Failed to load alerts');
  return res.json();
}

export async function assessLocation(locationId: number): Promise<Alert> {
  const res = await fetch(`${API_BASE}/alerts/assess/${locationId}`, { method: 'POST' });
  if (!res.ok) throw new Error('Failed to assess location');
  return res.json();
}
