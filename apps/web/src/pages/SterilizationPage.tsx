import { useState } from 'react';

const MOCK_CYCLES = [
  { id: 1, batch: 'BATCH-2025-001', autoclave: 'Autoclave A1', type: 'steam', status: 'validated', temp: 134, pressure: 2.1, duration: 18, operator: 'P. Moreau', biological: 'passed', chemical: 'passed', startedAt: '2025-01-15 08:30', completedAt: '2025-01-15 08:48' },
  { id: 2, batch: 'BATCH-2025-002', autoclave: 'Autoclave A2', type: 'plasma', status: 'completed', temp: 50, pressure: 0.5, duration: 45, operator: 'L. Petit', biological: 'pending', chemical: 'pending', startedAt: '2025-01-15 09:00', completedAt: '2025-01-15 09:45' },
  { id: 3, batch: 'BATCH-2025-003', autoclave: 'Autoclave A1', type: 'steam', status: 'in_progress', temp: 134, pressure: 2.1, duration: 18, operator: 'P. Moreau', biological: 'pending', chemical: 'pending', startedAt: '2025-01-15 10:00', completedAt: null },
  { id: 4, batch: 'BATCH-2025-004', autoclave: 'Autoclave A3', type: 'eto', status: 'failed', temp: 55, pressure: 1.0, duration: 180, operator: 'S. Bernard', biological: 'failed', chemical: 'passed', startedAt: '2025-01-14 14:00', completedAt: '2025-01-14 17:00' },
];

const statusLabels: Record<string, string> = {
  in_progress: 'En cours',
  completed: 'Complete',
  validated: 'Valide',
  failed: 'Echoue',
};

const statusColors: Record<string, string> = {
  in_progress: 'sg-badge-warning',
  completed: 'sg-badge-warning',
  validated: 'sg-badge-good',
  failed: 'sg-badge-critical',
};

const indicatorColors: Record<string, string> = {
  pending: 'sg-badge-warning',
  passed: 'sg-badge-good',
  failed: 'sg-badge-critical',
};

export function SterilizationPage() {
  const [showForm, setShowForm] = useState(false);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>Sterilisation</h1>
          <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
            Enregistrement des cycles, selection des instruments, validation des resultats
          </p>
        </div>
        <button className="sg-btn-primary" onClick={() => setShowForm(!showForm)}>
          + Nouveau cycle
        </button>
      </div>

      {/* New Cycle Form */}
      {showForm && (
        <div className="sg-card">
          <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            Nouveau cycle de sterilisation
          </h3>
          <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Numero de lot</label>
              <input className="sg-input" placeholder="BATCH-2025-XXX" />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Autoclave</label>
              <select className="sg-input">
                <option>Autoclave A1 - Getinge GSS67H</option>
                <option>Autoclave A2 - Sterrad NX</option>
                <option>Autoclave A3 - 3M Steri-Vac</option>
              </select>
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Type de cycle</label>
              <select className="sg-input">
                <option value="steam">Vapeur (134C / 2.1bar / 18min)</option>
                <option value="plasma">Plasma H2O2 (50C / 0.5bar / 45min)</option>
                <option value="eto">Oxyde d'ethylene (55C / 1.0bar / 180min)</option>
                <option value="dry_heat">Chaleur seche (170C / 1.0bar / 60min)</option>
              </select>
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Temperature (C)</label>
              <input className="sg-input" type="number" defaultValue={134} />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Pression (bar)</label>
              <input className="sg-input" type="number" step="0.1" defaultValue={2.1} />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Duree (min)</label>
              <input className="sg-input" type="number" defaultValue={18} />
            </div>
          </div>
          <div className="mt-4 flex justify-end gap-3">
            <button className="sg-input max-w-[120px] cursor-pointer text-center" onClick={() => setShowForm(false)}>
              Annuler
            </button>
            <button className="sg-btn-primary">Demarrer le cycle</button>
          </div>
        </div>
      )}

      {/* Cycle Timeline */}
      <div className="sg-card">
        <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
          Historique des cycles
        </h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr style={{ borderBottom: '2px solid var(--color-border)' }}>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Lot</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Autoclave</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Type</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Statut</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Ind. bio.</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Ind. chim.</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Operateur</th>
                <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Debut</th>
              </tr>
            </thead>
            <tbody>
              {MOCK_CYCLES.map((cycle) => (
                <tr key={cycle.id} className="cursor-pointer transition-colors" style={{ borderBottom: '1px solid var(--color-border)' }}>
                  <td className="px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>{cycle.batch}</td>
                  <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{cycle.autoclave}</td>
                  <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{cycle.type}</td>
                  <td className="px-4 py-3">
                    <span className={`sg-badge ${statusColors[cycle.status]}`}>{statusLabels[cycle.status]}</span>
                  </td>
                  <td className="px-4 py-3">
                    <span className={`sg-badge ${indicatorColors[cycle.biological]}`}>{cycle.biological}</span>
                  </td>
                  <td className="px-4 py-3">
                    <span className={`sg-badge ${indicatorColors[cycle.chemical]}`}>{cycle.chemical}</span>
                  </td>
                  <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{cycle.operator}</td>
                  <td className="px-4 py-3" style={{ color: 'var(--color-text-muted)' }}>{cycle.startedAt}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
