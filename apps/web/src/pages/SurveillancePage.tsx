export function SurveillancePage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>Surveillance</h1>
        <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
          Taux d'infection dans le temps, comparaison par departement, repartition des organismes
        </p>
      </div>

      {/* Period selector */}
      <div className="flex gap-3">
        <select className="sg-input max-w-[200px]">
          <option>30 derniers jours</option>
          <option>90 derniers jours</option>
          <option>6 derniers mois</option>
          <option>12 derniers mois</option>
        </select>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 gap-4 md:grid-cols-4">
        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Total infections</p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-text-primary)' }}>47</p>
        </div>
        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Nosocomiales</p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-status-critical)' }}>68.1%</p>
        </div>
        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Taux moyen</p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-status-warning)' }}>4.3/1000</p>
        </div>
        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>Benchmark national</p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-status-good)' }}>5.0/1000</p>
        </div>
      </div>

      {/* Infection Trends */}
      <div className="sg-card">
        <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
          Evolution des infections
        </h3>
        <div className="flex h-48 items-end gap-2">
          {[3, 5, 2, 7, 4, 6, 3, 8, 5, 4, 6, 3].map((val, i) => (
            <div key={i} className="flex flex-1 flex-col items-center gap-1">
              <div
                className="w-full rounded-t"
                style={{
                  height: `${val * 20}px`,
                  backgroundColor: val > 5 ? 'var(--color-status-warning)' : 'var(--color-brand-500)',
                  opacity: 0.8,
                }}
              />
              <span className="text-[10px]" style={{ color: 'var(--color-text-muted)' }}>S{i + 1}</span>
            </div>
          ))}
        </div>
        <p className="mt-2 text-xs text-center" style={{ color: 'var(--color-text-muted)' }}>
          Nombre d'infections par semaine
        </p>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        {/* Infection by Type */}
        <div className="sg-card">
          <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            Repartition par type
          </h3>
          <div className="space-y-3">
            {[
              { type: 'Site operatoire', count: 15, pct: 31.9, color: '#0D9488' },
              { type: 'Bacteriemie', count: 12, pct: 25.5, color: '#ef4444' },
              { type: 'Pneumonie', count: 10, pct: 21.3, color: '#f59e0b' },
              { type: 'Urinaire', count: 8, pct: 17.0, color: '#3b82f6' },
              { type: 'Autre', count: 2, pct: 4.3, color: '#8b5cf6' },
            ].map((item) => (
              <div key={item.type} className="flex items-center gap-3">
                <div className="h-3 w-3 rounded-full" style={{ backgroundColor: item.color }} />
                <span className="w-32 text-sm" style={{ color: 'var(--color-text-secondary)' }}>{item.type}</span>
                <div className="flex-1">
                  <div className="h-2 rounded-full" style={{ backgroundColor: 'var(--color-bg-tertiary)' }}>
                    <div className="h-2 rounded-full" style={{ width: `${item.pct}%`, backgroundColor: item.color }} />
                  </div>
                </div>
                <span className="w-12 text-right text-sm font-medium" style={{ color: 'var(--color-text-primary)' }}>{item.count}</span>
                <span className="w-14 text-right text-xs" style={{ color: 'var(--color-text-muted)' }}>{item.pct}%</span>
              </div>
            ))}
          </div>
        </div>

        {/* Organism Breakdown */}
        <div className="sg-card">
          <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            Repartition par organisme
          </h3>
          <div className="space-y-3">
            {[
              { organism: 'MRSA', count: 10, pct: 21.3 },
              { organism: 'E. coli', count: 8, pct: 17.0 },
              { organism: 'P. aeruginosa', count: 7, pct: 14.9 },
              { organism: 'K. pneumoniae', count: 6, pct: 12.8 },
              { organism: 'C. difficile', count: 5, pct: 10.6 },
              { organism: 'Candida albicans', count: 4, pct: 8.5 },
              { organism: 'Autres', count: 7, pct: 14.9 },
            ].map((item) => (
              <div key={item.organism} className="flex items-center justify-between rounded-lg px-3 py-2" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
                <span className="text-sm font-medium" style={{ color: 'var(--color-text-primary)' }}>{item.organism}</span>
                <div className="flex items-center gap-2">
                  <span className="text-sm font-bold" style={{ color: 'var(--color-brand-500)' }}>{item.count}</span>
                  <span className="text-xs" style={{ color: 'var(--color-text-muted)' }}>({item.pct}%)</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Department Heatmap */}
      <div className="sg-card">
        <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
          Carte de chaleur par departement
        </h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr style={{ borderBottom: '2px solid var(--color-border)' }}>
                <th className="px-4 py-2 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Departement</th>
                <th className="px-4 py-2 text-center font-medium" style={{ color: 'var(--color-text-muted)' }}>Site op.</th>
                <th className="px-4 py-2 text-center font-medium" style={{ color: 'var(--color-text-muted)' }}>Urinaire</th>
                <th className="px-4 py-2 text-center font-medium" style={{ color: 'var(--color-text-muted)' }}>Bacteriemie</th>
                <th className="px-4 py-2 text-center font-medium" style={{ color: 'var(--color-text-muted)' }}>Pneumonie</th>
                <th className="px-4 py-2 text-center font-medium" style={{ color: 'var(--color-text-muted)' }}>Total</th>
              </tr>
            </thead>
            <tbody>
              {[
                { dept: 'Reanimation', surg: 2, uri: 3, blood: 6, pneu: 5, total: 16 },
                { dept: 'Chirurgie', surg: 8, uri: 1, blood: 2, pneu: 1, total: 12 },
                { dept: 'Medecine', surg: 1, uri: 3, blood: 2, pneu: 3, total: 9 },
                { dept: 'Maternite', surg: 3, uri: 1, blood: 1, pneu: 0, total: 5 },
                { dept: 'Urgences', surg: 1, uri: 0, blood: 1, pneu: 1, total: 3 },
              ].map((row) => (
                <tr key={row.dept} style={{ borderBottom: '1px solid var(--color-border)' }}>
                  <td className="px-4 py-2 font-medium" style={{ color: 'var(--color-text-primary)' }}>{row.dept}</td>
                  {[row.surg, row.uri, row.blood, row.pneu].map((val, i) => (
                    <td key={i} className="px-4 py-2 text-center">
                      <span
                        className="inline-flex h-8 w-8 items-center justify-center rounded text-xs font-bold text-white"
                        style={{
                          backgroundColor: val === 0 ? 'var(--color-bg-tertiary)' :
                            val < 3 ? 'var(--color-status-good)' :
                            val < 5 ? 'var(--color-status-warning)' : 'var(--color-status-critical)',
                          color: val === 0 ? 'var(--color-text-muted)' : '#ffffff',
                        }}
                      >
                        {val}
                      </span>
                    </td>
                  ))}
                  <td className="px-4 py-2 text-center font-bold" style={{ color: 'var(--color-text-primary)' }}>{row.total}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
