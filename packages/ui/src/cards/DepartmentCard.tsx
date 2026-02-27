import type { DepartmentWithStats, DepartmentType } from '@sterileguard/types';

interface DepartmentCardProps {
  department: DepartmentWithStats;
  onClick?: () => void;
}

const typeLabels: Record<DepartmentType, string> = {
  surgery: 'Chirurgie',
  icu: 'Soins intensifs',
  medicine: 'Medecine',
  maternity: 'Maternite',
  emergency: 'Urgences',
};

export function DepartmentCard({ department, onClick }: DepartmentCardProps) {
  const rateStatus = department.infection_rate <= 5.0 ? 'good' :
    department.infection_rate <= 7.5 ? 'warning' : 'critical';

  return (
    <div className="sg-card cursor-pointer transition-all hover:shadow-md" onClick={onClick}>
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            {department.name}
          </h3>
          <p className="font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>
            {department.code}
          </p>
        </div>
        <span
          className="rounded-lg px-2 py-1 text-xs font-medium"
          style={{ backgroundColor: 'var(--color-bg-tertiary)', color: 'var(--color-text-secondary)' }}
        >
          {typeLabels[department.type]}
        </span>
      </div>

      <div className="mt-3 grid grid-cols-3 gap-2">
        <div className="rounded-lg p-2 text-center" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
          <p className="text-lg font-bold" style={{ color: 'var(--color-text-primary)' }}>{department.bed_count}</p>
          <p className="text-[10px]" style={{ color: 'var(--color-text-muted)' }}>Lits</p>
        </div>
        <div className="rounded-lg p-2 text-center" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
          <p className="text-lg font-bold" style={{ color: 'var(--color-brand-500)' }}>{department.instrument_count}</p>
          <p className="text-[10px]" style={{ color: 'var(--color-text-muted)' }}>Instruments</p>
        </div>
        <div className="rounded-lg p-2 text-center" style={{ backgroundColor: 'var(--color-surface-hover)' }}>
          <p className="text-lg font-bold" style={{ color: `var(--color-status-${rateStatus})` }}>
            {department.infection_rate}
          </p>
          <p className="text-[10px]" style={{ color: 'var(--color-text-muted)' }}>Taux/1000</p>
        </div>
      </div>
    </div>
  );
}
