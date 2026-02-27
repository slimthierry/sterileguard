import type { Instrument, InstrumentStatus } from '@sterileguard/types';

interface InstrumentCardProps {
  instrument: Instrument;
  onClick?: () => void;
}

const statusConfig: Record<InstrumentStatus, { label: string; badge: string }> = {
  available: { label: 'Disponible', badge: 'sg-badge-good' },
  in_use: { label: 'En utilisation', badge: 'sg-badge-warning' },
  in_sterilization: { label: 'En sterilisation', badge: 'sg-badge-warning' },
  maintenance: { label: 'Maintenance', badge: 'sg-badge-critical' },
  retired: { label: 'Retire', badge: 'sg-badge-critical' },
};

export function InstrumentCard({ instrument, onClick }: InstrumentCardProps) {
  const remaining = instrument.max_sterilization_cycles - instrument.sterilization_cycle_count;
  const config = statusConfig[instrument.status];

  return (
    <div className="sg-card cursor-pointer transition-all hover:shadow-md" onClick={onClick}>
      <div className="flex items-start justify-between">
        <div>
          <p className="text-sm font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            {instrument.name}
          </p>
          <p className="font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>
            {instrument.code}
          </p>
        </div>
        <span className={`sg-badge ${config.badge}`}>{config.label}</span>
      </div>

      <div className="mt-3 grid grid-cols-2 gap-2 text-xs">
        <div>
          <span style={{ color: 'var(--color-text-muted)' }}>Type</span>
          <p className="font-medium" style={{ color: 'var(--color-text-primary)' }}>{instrument.type}</p>
        </div>
        <div>
          <span style={{ color: 'var(--color-text-muted)' }}>Categorie</span>
          <p className="font-medium" style={{ color: 'var(--color-text-primary)' }}>{instrument.category || '-'}</p>
        </div>
        <div>
          <span style={{ color: 'var(--color-text-muted)' }}>Cycles</span>
          <p className="font-medium" style={{ color: 'var(--color-text-primary)' }}>
            {instrument.sterilization_cycle_count} / {instrument.max_sterilization_cycles}
          </p>
        </div>
        <div>
          <span style={{ color: 'var(--color-text-muted)' }}>Restant</span>
          <p className="font-medium" style={{ color: remaining <= 50 ? 'var(--color-status-warning)' : 'var(--color-text-primary)' }}>
            {remaining}
          </p>
        </div>
      </div>
    </div>
  );
}
