export function DepartmentsPage() {
  const departments = [
    { id: 1, name: 'Chirurgie Generale', code: 'CHIR', type: 'surgery', beds: 45, infections: 8, rate: 3.2, instruments: 312 },
    { id: 2, name: 'Reanimation', code: 'REA', type: 'icu', beds: 20, infections: 12, rate: 7.8, instruments: 156 },
    { id: 3, name: 'Medecine Interne', code: 'MED', type: 'medicine', beds: 60, infections: 6, rate: 2.1, instruments: 89 },
    { id: 4, name: 'Maternite', code: 'MAT', type: 'maternity', beds: 35, infections: 3, rate: 1.5, instruments: 124 },
    { id: 5, name: 'Urgences', code: 'URG', type: 'emergency', beds: 25, infections: 5, rate: 3.8, instruments: 201 },
    { id: 6, name: 'Bloc Operatoire', code: 'BLOC', type: 'surgery', beds: 12, infections: 4, rate: 4.2, instruments: 487 },
  ];

  const typeLabels: Record<string, string> = {
    surgery: 'Chirurgie',
    icu: 'Soins intensifs',
    medicine: 'Medecine',
    maternity: 'Maternite',
    emergency: 'Urgences',
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>Departements</h1>
          <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
            Liste des departements, lits, taux d'infection, instruments assignes
          </p>
        </div>
        <button className="sg-btn-primary">+ Nouveau departement</button>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
        {departments.map((dept) => {
          const rateStatus = dept.rate <= 5.0 ? 'good' : dept.rate <= 7.5 ? 'warning' : 'critical';

          return (
            <div key={dept.id} className="sg-card cursor-pointer transition-all hover:shadow-md">
              <div className="mb-3 flex items-center justify-between">
                <div>
                  <h3 className="text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
                    {dept.name}
                  </h3>
                  <p className="text-xs font-mono" style={{ color: 'var(--color-brand-500)' }}>
                    {dept.code}
                  </p>
                </div>
                <span
                  className="rounded-lg px-2 py-1 text-xs font-medium"
                  style={{ backgroundColor: 'var(--color-bg-tertiary)', color: 'var(--color-text-secondary)' }}
                >
                  {typeLabels[dept.type]}
                </span>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div className="rounded-lg p-2" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
                  <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>Lits</p>
                  <p className="text-lg font-bold" style={{ color: 'var(--color-text-primary)' }}>{dept.beds}</p>
                </div>
                <div className="rounded-lg p-2" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
                  <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>Instruments</p>
                  <p className="text-lg font-bold" style={{ color: 'var(--color-brand-500)' }}>{dept.instruments}</p>
                </div>
                <div className="rounded-lg p-2" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
                  <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>Infections</p>
                  <p className="text-lg font-bold" style={{ color: dept.infections > 5 ? 'var(--color-status-warning)' : 'var(--color-text-primary)' }}>
                    {dept.infections}
                  </p>
                </div>
                <div className="rounded-lg p-2" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
                  <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>Taux/1000</p>
                  <p className="text-lg font-bold" style={{ color: `var(--color-status-${rateStatus})` }}>
                    {dept.rate}
                  </p>
                </div>
              </div>

              <div className="mt-3">
                <div className="flex items-center justify-between text-xs" style={{ color: 'var(--color-text-muted)' }}>
                  <span>Taux d'infection</span>
                  <span className={`sg-badge sg-badge-${rateStatus}`}>
                    {rateStatus === 'good' ? 'Conforme' : rateStatus === 'warning' ? 'Attention' : 'Critique'}
                  </span>
                </div>
                <div className="mt-1 h-2 rounded-full" style={{ backgroundColor: 'var(--color-bg-tertiary)' }}>
                  <div
                    className="h-2 rounded-full"
                    style={{
                      width: `${Math.min(dept.rate / 10 * 100, 100)}%`,
                      backgroundColor: `var(--color-status-${rateStatus})`,
                    }}
                  />
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
