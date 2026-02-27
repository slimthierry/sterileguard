import { useState } from 'react';

const MOCK_INSTRUMENTS = [
  { id: 1, code: 'INSTR-0001', name: 'Pince Kocher', type: 'surgical', category: 'Pinces', status: 'available', department: 'Chirurgie', cycles: 145, maxCycles: 500, lastSterilization: '2025-01-15' },
  { id: 2, code: 'INSTR-0002', name: 'Ciseau Mayo courbe', type: 'surgical', category: 'Ciseaux', status: 'in_sterilization', department: 'Chirurgie', cycles: 230, maxCycles: 500, lastSterilization: '2025-01-14' },
  { id: 3, code: 'INSTR-0003', name: 'Endoscope flexible', type: 'endoscope', category: 'Endoscopes', status: 'in_use', department: 'Medecine', cycles: 89, maxCycles: 300, lastSterilization: '2025-01-13' },
  { id: 4, code: 'INSTR-0004', name: 'Daviers 150S', type: 'dental', category: 'Daviers', status: 'maintenance', department: 'Dentaire', cycles: 340, maxCycles: 400, lastSterilization: '2025-01-10' },
  { id: 5, code: 'INSTR-0005', name: 'Phacoemetrie', type: 'ophthalmic', category: 'Optique', status: 'available', department: 'Ophtalmologie', cycles: 56, maxCycles: 200, lastSterilization: '2025-01-12' },
];

const statusLabels: Record<string, string> = {
  available: 'Disponible',
  in_use: 'En utilisation',
  in_sterilization: 'En sterilisation',
  maintenance: 'Maintenance',
  retired: 'Retire',
};

const statusBadge: Record<string, string> = {
  available: 'sg-badge-good',
  in_use: 'sg-badge-warning',
  in_sterilization: 'sg-badge-warning',
  maintenance: 'sg-badge-critical',
  retired: 'sg-badge-critical',
};

export function InstrumentsPage() {
  const [search, setSearch] = useState('');
  const [filterType, setFilterType] = useState('');
  const [filterStatus, setFilterStatus] = useState('');

  const filtered = MOCK_INSTRUMENTS.filter((i) => {
    if (search && !i.name.toLowerCase().includes(search.toLowerCase()) && !i.code.toLowerCase().includes(search.toLowerCase())) return false;
    if (filterType && i.type !== filterType) return false;
    if (filterStatus && i.status !== filterStatus) return false;
    return true;
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>Instruments</h1>
          <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
            Registre des instruments, tracabilite par code-barres, planification de maintenance
          </p>
        </div>
        <button className="sg-btn-primary">+ Nouvel instrument</button>
      </div>

      {/* Filters */}
      <div className="flex flex-wrap gap-3">
        <input
          type="text"
          placeholder="Rechercher par code ou nom..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="sg-input max-w-xs"
        />
        <select
          value={filterType}
          onChange={(e) => setFilterType(e.target.value)}
          className="sg-input max-w-[200px]"
        >
          <option value="">Tous les types</option>
          <option value="surgical">Chirurgical</option>
          <option value="endoscope">Endoscope</option>
          <option value="dental">Dentaire</option>
          <option value="ophthalmic">Ophtalmique</option>
        </select>
        <select
          value={filterStatus}
          onChange={(e) => setFilterStatus(e.target.value)}
          className="sg-input max-w-[200px]"
        >
          <option value="">Tous les statuts</option>
          <option value="available">Disponible</option>
          <option value="in_use">En utilisation</option>
          <option value="in_sterilization">En sterilisation</option>
          <option value="maintenance">Maintenance</option>
          <option value="retired">Retire</option>
        </select>
      </div>

      {/* Instruments Table */}
      <div className="sg-card overflow-x-auto p-0">
        <table className="w-full text-sm">
          <thead>
            <tr style={{ borderBottom: '2px solid var(--color-border)' }}>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Code</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Nom</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Type</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Departement</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Statut</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Cycles</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Derniere sterilisation</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((instr) => (
              <tr key={instr.id} className="cursor-pointer transition-colors" style={{ borderBottom: '1px solid var(--color-border)' }}>
                <td className="px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>{instr.code}</td>
                <td className="px-4 py-3 font-medium" style={{ color: 'var(--color-text-primary)' }}>{instr.name}</td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{instr.type}</td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{instr.department}</td>
                <td className="px-4 py-3">
                  <span className={`sg-badge ${statusBadge[instr.status]}`}>{statusLabels[instr.status]}</span>
                </td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>
                  {instr.cycles} / {instr.maxCycles}
                </td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-muted)' }}>{instr.lastSterilization}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
