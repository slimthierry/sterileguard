export function DashboardPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold" style={{ color: 'var(--color-text-primary)' }}>
          Tableau de bord
        </h1>
        <p className="text-sm" style={{ color: 'var(--color-text-muted)' }}>
          Vue d'ensemble de la surveillance des infections et de la sterilisation
        </p>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-4">
        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>
            Infections ce mois
          </p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-status-warning)' }}>
            12
          </p>
          <p className="mt-1 text-xs" style={{ color: 'var(--color-text-muted)' }}>
            +3 depuis la semaine derniere
          </p>
        </div>

        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>
            Conformite sterilisation
          </p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-status-good)' }}>
            98.2%
          </p>
          <p className="mt-1 text-xs" style={{ color: 'var(--color-text-muted)' }}>
            156 cycles ce mois
          </p>
        </div>

        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>
            Instruments actifs
          </p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-brand-500)' }}>
            1,247
          </p>
          <p className="mt-1 text-xs" style={{ color: 'var(--color-text-muted)' }}>
            23 en maintenance
          </p>
        </div>

        <div className="sg-card">
          <p className="text-sm font-medium" style={{ color: 'var(--color-text-muted)' }}>
            Cycles en attente
          </p>
          <p className="mt-1 text-3xl font-bold" style={{ color: 'var(--color-status-info)' }}>
            5
          </p>
          <p className="mt-1 text-xs" style={{ color: 'var(--color-text-muted)' }}>
            2 a valider
          </p>
        </div>
      </div>

      {/* Infection Rate Gauges */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <div className="sg-card">
          <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            Taux d'infection par departement
          </h3>
          <div className="space-y-4">
            {[
              { name: 'Chirurgie', rate: 3.2, benchmark: 5.0, status: 'good' },
              { name: 'Reanimation', rate: 7.8, benchmark: 5.0, status: 'critical' },
              { name: 'Medecine', rate: 4.1, benchmark: 5.0, status: 'good' },
              { name: 'Maternite', rate: 1.5, benchmark: 5.0, status: 'good' },
              { name: 'Urgences', rate: 5.9, benchmark: 5.0, status: 'warning' },
            ].map((dept) => (
              <div key={dept.name} className="flex items-center gap-4">
                <span className="w-28 text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>
                  {dept.name}
                </span>
                <div className="flex-1">
                  <div className="h-3 rounded-full" style={{ backgroundColor: 'var(--color-bg-tertiary)' }}>
                    <div
                      className="h-3 rounded-full"
                      style={{
                        width: `${Math.min(dept.rate / 10 * 100, 100)}%`,
                        backgroundColor: `var(--color-status-${dept.status})`,
                      }}
                    />
                  </div>
                </div>
                <span className="w-20 text-right text-sm font-bold" style={{ color: `var(--color-status-${dept.status})` }}>
                  {dept.rate}/1000
                </span>
                <span className={`sg-badge sg-badge-${dept.status}`}>
                  {dept.status === 'good' ? 'Conforme' : dept.status === 'warning' ? 'Attention' : 'Critique'}
                </span>
              </div>
            ))}
          </div>
          <p className="mt-3 text-xs" style={{ color: 'var(--color-text-muted)' }}>
            Benchmark national : 5.0 infections / 1000 jours-patients
          </p>
        </div>

        <div className="sg-card">
          <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            Alertes recentes
          </h3>
          <div className="space-y-3">
            {[
              { type: 'critical', icon: 'X', message: 'Cycle BATCH-2025-042 echoue - Indicateur biologique positif', time: 'Il y a 2h' },
              { type: 'warning', icon: '!', message: 'Infection MRSA detectee - Patient IPP-2025-00156 (Reanimation)', time: 'Il y a 4h' },
              { type: 'warning', icon: '!', message: '5 instruments proches du nombre max de cycles de sterilisation', time: 'Il y a 6h' },
              { type: 'info', icon: 'i', message: 'Maintenance prevue autoclave AC-003 dans 3 jours', time: 'Il y a 1j' },
            ].map((alert, i) => (
              <div
                key={i}
                className="flex items-start gap-3 rounded-lg p-3"
                style={{ backgroundColor: 'var(--color-surface-hover)' }}
              >
                <span
                  className="mt-0.5 flex h-5 w-5 flex-shrink-0 items-center justify-center rounded-full text-[10px] font-bold text-white"
                  style={{
                    backgroundColor: alert.type === 'critical' ? 'var(--color-status-critical)' :
                      alert.type === 'warning' ? 'var(--color-status-warning)' : 'var(--color-status-info)',
                  }}
                >
                  {alert.icon}
                </span>
                <div className="flex-1">
                  <p className="text-sm" style={{ color: 'var(--color-text-primary)' }}>{alert.message}</p>
                  <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>{alert.time}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Expiring Instruments */}
      <div className="sg-card">
        <h3 className="mb-4 text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
          Instruments proches de la limite de cycles
        </h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr style={{ borderBottom: '1px solid var(--color-border)' }}>
                <th className="pb-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Code</th>
                <th className="pb-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Nom</th>
                <th className="pb-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Cycles effectues</th>
                <th className="pb-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Max cycles</th>
                <th className="pb-3 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>Restant</th>
              </tr>
            </thead>
            <tbody>
              {[
                { code: 'INSTR-0042', name: 'Pince Kocher', cycles: 495, max: 500, remaining: 5 },
                { code: 'INSTR-0108', name: 'Ciseau Mayo', cycles: 488, max: 500, remaining: 12 },
                { code: 'INSTR-0215', name: 'Ecarteur Farabeuf', cycles: 472, max: 500, remaining: 28 },
              ].map((instr) => (
                <tr key={instr.code} style={{ borderBottom: '1px solid var(--color-border)' }}>
                  <td className="py-3 font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>{instr.code}</td>
                  <td className="py-3" style={{ color: 'var(--color-text-primary)' }}>{instr.name}</td>
                  <td className="py-3" style={{ color: 'var(--color-text-secondary)' }}>{instr.cycles}</td>
                  <td className="py-3" style={{ color: 'var(--color-text-secondary)' }}>{instr.max}</td>
                  <td className="py-3">
                    <span className={`sg-badge ${instr.remaining <= 10 ? 'sg-badge-critical' : 'sg-badge-warning'}`}>
                      {instr.remaining}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
