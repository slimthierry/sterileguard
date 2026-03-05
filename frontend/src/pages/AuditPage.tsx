import { useState } from 'react';

const MOCK_LOGS = [
  { id: 1, user: 'Dr. Martin', action: 'create_infection_case', entity: 'infection_case', entityId: '45', details: 'Patient IPP-2025-00156, MRSA, Reanimation', ip: '10.0.1.42', timestamp: '2025-01-15 14:32:10' },
  { id: 2, user: 'P. Moreau', action: 'create_sterilization_cycle', entity: 'sterilization_cycle', entityId: '89', details: 'BATCH-2025-089, steam, 3 instruments', ip: '10.0.2.15', timestamp: '2025-01-15 14:15:22' },
  { id: 3, user: 'Admin', action: 'create_user', entity: 'user', entityId: '12', details: 'nouveau@hopital.fr, role: infirmier_hygieniste', ip: '10.0.0.5', timestamp: '2025-01-15 13:45:00' },
  { id: 4, user: 'L. Petit', action: 'validate_sterilization_cycle', entity: 'sterilization_cycle', entityId: '88', details: 'BATCH-2025-088, validated, bio: passed, chem: passed', ip: '10.0.2.18', timestamp: '2025-01-15 12:30:15' },
  { id: 5, user: 'Dr. Martin', action: 'update_infection_case', entity: 'infection_case', entityId: '42', details: 'Status: suspected -> confirmed', ip: '10.0.1.42', timestamp: '2025-01-15 11:20:45' },
  { id: 6, user: 'P. Moreau', action: 'create_instrument', entity: 'instrument', entityId: '1248', details: 'INSTR-1248, Pince chirurgicale, Chirurgie', ip: '10.0.2.15', timestamp: '2025-01-15 10:05:30' },
  { id: 7, user: 'S. Bernard', action: 'POST /api/v1/sterilization/cycles', entity: 'http_request', entityId: null, details: 'status: 201, 45ms', ip: '10.0.2.20', timestamp: '2025-01-15 09:48:12' },
  { id: 8, user: 'Dr. Martin', action: 'login', entity: 'user', entityId: '3', details: 'email: martin@hopital.fr', ip: '10.0.1.42', timestamp: '2025-01-15 08:00:01' },
];

const actionColors: Record<string, string> = {
  create: '#0D9488',
  update: '#3b82f6',
  delete: '#ef4444',
  validate: '#10b981',
  login: '#8b5cf6',
  POST: '#0D9488',
  PUT: '#3b82f6',
  DELETE: '#ef4444',
};

function getActionColor(action: string): string {
  for (const [key, color] of Object.entries(actionColors)) {
    if (action.includes(key)) return color;
  }
  return '#6b7280';
}

export function AuditPage() {
  const [search, setSearch] = useState('');
  const [filterEntity, setFilterEntity] = useState('');

  const filtered = MOCK_LOGS.filter((log) => {
    if (search && !log.action.toLowerCase().includes(search.toLowerCase()) && !log.details.toLowerCase().includes(search.toLowerCase()) && !log.user.toLowerCase().includes(search.toLowerCase())) {
      return false;
    }
    if (filterEntity && log.entity !== filterEntity) return false;
    return true;
  });

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>Audit</h1>
        <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
          Journal d'audit recherchable - toutes les actions sont tracees
        </p>
      </div>

      {/* Filters */}
      <div className="flex flex-wrap gap-3">
        <input
          type="text"
          placeholder="Rechercher dans l'audit..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="sg-input max-w-xs"
        />
        <select
          value={filterEntity}
          onChange={(e) => setFilterEntity(e.target.value)}
          className="sg-input max-w-[200px]"
        >
          <option value="">Toutes les entites</option>
          <option value="user">Utilisateur</option>
          <option value="instrument">Instrument</option>
          <option value="sterilization_cycle">Cycle sterilisation</option>
          <option value="infection_case">Cas d'infection</option>
          <option value="department">Departement</option>
          <option value="http_request">Requete HTTP</option>
        </select>
        <input type="date" className="sg-input max-w-[180px]" />
        <input type="date" className="sg-input max-w-[180px]" />
      </div>

      {/* Audit Log Table */}
      <div className="sg-card overflow-x-auto p-0">
        <table className="w-full text-sm">
          <thead>
            <tr style={{ borderBottom: '2px solid var(--color-border)' }}>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Horodatage</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Utilisateur</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Action</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Entite</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>ID</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Details</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>IP</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((log) => (
              <tr key={log.id} style={{ borderBottom: '1px solid var(--color-border)' }}>
                <td className="whitespace-nowrap px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-text-muted)' }}>
                  {log.timestamp}
                </td>
                <td className="px-4 py-3 font-medium" style={{ color: 'var(--color-text-primary)' }}>
                  {log.user}
                </td>
                <td className="px-4 py-3">
                  <span
                    className="rounded px-2 py-0.5 text-xs font-medium"
                    style={{
                      backgroundColor: getActionColor(log.action) + '20',
                      color: getActionColor(log.action),
                    }}
                  >
                    {log.action}
                  </span>
                </td>
                <td className="px-4 py-3 text-xs" style={{ color: 'var(--color-text-secondary)' }}>
                  {log.entity}
                </td>
                <td className="px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>
                  {log.entityId || '-'}
                </td>
                <td className="max-w-xs truncate px-4 py-3 text-xs" style={{ color: 'var(--color-text-muted)' }}>
                  {log.details}
                </td>
                <td className="px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-text-muted)' }}>
                  {log.ip}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="flex items-center justify-between">
        <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
          Affichage de {filtered.length} sur {MOCK_LOGS.length} entrees
        </p>
        <div className="flex gap-2">
          <button className="sg-input max-w-[100px] cursor-pointer text-center text-sm">Precedent</button>
          <button className="sg-input max-w-[100px] cursor-pointer text-center text-sm">Suivant</button>
        </div>
      </div>
    </div>
  );
}
