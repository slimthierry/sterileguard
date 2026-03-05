import { useState } from 'react';

const MOCK_CASES = [
  { id: 1, patientIpp: 'IPP-2025-00001', patientName: 'Jean D.', department: 'Reanimation', type: 'bloodstream', organism: 'MRSA', icd10: 'A41.02', status: 'confirmed', source: 'nosocomial', date: '2025-01-12', linkedInstrument: null },
  { id: 2, patientIpp: 'IPP-2025-00023', patientName: 'Marie L.', department: 'Chirurgie', type: 'surgical_site', organism: 'E. coli', icd10: 'T81.4', status: 'suspected', source: 'nosocomial', date: '2025-01-14', linkedInstrument: 'INSTR-0042' },
  { id: 3, patientIpp: 'IPP-2025-00047', patientName: 'Pierre M.', department: 'Medecine', type: 'urinary', organism: 'K. pneumoniae', icd10: 'N39.0', status: 'resolved', source: 'community', date: '2025-01-10', linkedInstrument: null },
  { id: 4, patientIpp: 'IPP-2025-00089', patientName: 'Sophie B.', department: 'Reanimation', type: 'pneumonia', organism: 'P. aeruginosa', icd10: 'J95.851', status: 'confirmed', source: 'nosocomial', date: '2025-01-15', linkedInstrument: null },
];

const typeLabels: Record<string, string> = {
  surgical_site: 'Site operatoire',
  urinary: 'Urinaire',
  bloodstream: 'Bacteriemie',
  pneumonia: 'Pneumonie',
  other: 'Autre',
};

const statusLabels: Record<string, string> = {
  suspected: 'Suspecte',
  confirmed: 'Confirmee',
  resolved: 'Resolue',
  fatal: 'Fatale',
};

const statusBadge: Record<string, string> = {
  suspected: 'sg-badge-warning',
  confirmed: 'sg-badge-critical',
  resolved: 'sg-badge-good',
  fatal: 'sg-badge-critical',
};

export function InfectionsPage() {
  const [showForm, setShowForm] = useState(false);
  const [filterType, setFilterType] = useState('');
  const [filterStatus, setFilterStatus] = useState('');

  const filtered = MOCK_CASES.filter((c) => {
    if (filterType && c.type !== filterType) return false;
    if (filterStatus && c.status !== filterStatus) return false;
    return true;
  });

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>Infections</h1>
          <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
            Declaration de cas, suivi par patient IPP, lien avec les instruments sources potentiels
          </p>
        </div>
        <button className="sg-btn-primary" onClick={() => setShowForm(!showForm)}>
          + Declarer un cas
        </button>
      </div>

      {/* New Case Form */}
      {showForm && (
        <div className="sg-card">
          <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            Nouveau cas d'infection
          </h3>
          <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>IPP Patient</label>
              <input className="sg-input" placeholder="IPP-2025-XXXXX" />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Nom du patient</label>
              <input className="sg-input" placeholder="Nom complet" />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Departement</label>
              <select className="sg-input">
                <option>Reanimation</option>
                <option>Chirurgie</option>
                <option>Medecine</option>
                <option>Maternite</option>
                <option>Urgences</option>
              </select>
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Type d'infection</label>
              <select className="sg-input">
                <option value="surgical_site">Site operatoire</option>
                <option value="urinary">Urinaire</option>
                <option value="bloodstream">Bacteriemie</option>
                <option value="pneumonia">Pneumonie</option>
                <option value="other">Autre</option>
              </select>
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Organisme</label>
              <select className="sg-input">
                <option value="">Selectionner...</option>
                <option>MRSA</option>
                <option>E. coli</option>
                <option>K. pneumoniae</option>
                <option>P. aeruginosa</option>
                <option>C. difficile</option>
                <option>Candida albicans</option>
              </select>
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Code CIM-10</label>
              <input className="sg-input" placeholder="Ex: A41.02" />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Source</label>
              <select className="sg-input">
                <option value="nosocomial">Nosocomiale</option>
                <option value="community">Communautaire</option>
              </select>
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Date de detection</label>
              <input className="sg-input" type="date" />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Instrument lie (optionnel)</label>
              <input className="sg-input" placeholder="Code instrument" />
            </div>
          </div>
          <div className="mt-4">
            <label className="mb-1 block text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>Notes</label>
            <textarea className="sg-input" rows={3} placeholder="Notes supplementaires..." />
          </div>
          <div className="mt-4 flex justify-end gap-3">
            <button className="sg-input max-w-[120px] cursor-pointer text-center" onClick={() => setShowForm(false)}>Annuler</button>
            <button className="sg-btn-primary">Declarer le cas</button>
          </div>
        </div>
      )}

      {/* Filters */}
      <div className="flex flex-wrap gap-3">
        <select value={filterType} onChange={(e) => setFilterType(e.target.value)} className="sg-input max-w-[200px]">
          <option value="">Tous les types</option>
          <option value="surgical_site">Site operatoire</option>
          <option value="urinary">Urinaire</option>
          <option value="bloodstream">Bacteriemie</option>
          <option value="pneumonia">Pneumonie</option>
        </select>
        <select value={filterStatus} onChange={(e) => setFilterStatus(e.target.value)} className="sg-input max-w-[200px]">
          <option value="">Tous les statuts</option>
          <option value="suspected">Suspecte</option>
          <option value="confirmed">Confirmee</option>
          <option value="resolved">Resolue</option>
        </select>
      </div>

      {/* Cases Table */}
      <div className="sg-card overflow-x-auto p-0">
        <table className="w-full text-sm">
          <thead>
            <tr style={{ borderBottom: '2px solid var(--color-border)' }}>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>IPP</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Patient</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Departement</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Type</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Organisme</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>CIM-10</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Statut</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Source</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Date</th>
              <th className="px-4 py-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Instrument</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((c) => (
              <tr key={c.id} className="cursor-pointer transition-colors" style={{ borderBottom: '1px solid var(--color-border)' }}>
                <td className="px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>{c.patientIpp}</td>
                <td className="px-4 py-3 font-medium" style={{ color: 'var(--color-text-primary)' }}>{c.patientName}</td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{c.department}</td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{typeLabels[c.type]}</td>
                <td className="px-4 py-3 font-medium" style={{ color: 'var(--color-text-primary)' }}>{c.organism}</td>
                <td className="px-4 py-3 font-mono text-xs" style={{ color: 'var(--color-text-muted)' }}>{c.icd10}</td>
                <td className="px-4 py-3"><span className={`sg-badge ${statusBadge[c.status]}`}>{statusLabels[c.status]}</span></td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-secondary)' }}>{c.source}</td>
                <td className="px-4 py-3" style={{ color: 'var(--color-text-muted)' }}>{c.date}</td>
                <td className="px-4 py-3 font-mono text-xs" style={{ color: c.linkedInstrument ? 'var(--color-status-warning)' : 'var(--color-text-muted)' }}>
                  {c.linkedInstrument || '-'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
