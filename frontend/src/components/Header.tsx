import { ShieldAlert } from 'lucide-react';

export function Header() {
  return (
    <header className="header">
      <div className="brand"><ShieldAlert size={28} /> SudanAlert</div>
      <nav>
        <a href="#dashboard">Dashboard</a>
        <a href="#alerts">Alerts</a>
        <a href="#subscribe">Subscribe</a>
      </nav>
    </header>
  );
}
