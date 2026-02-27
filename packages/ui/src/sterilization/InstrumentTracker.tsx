import type { Instrument } from '@sterileguard/types';

interface InstrumentTrackerProps {
  instrument: Instrument;
}

export function InstrumentTracker({ instrument }: InstrumentTrackerProps) {
  const remaining = instrument.max_sterilization_cycles - instrument.sterilization_cycle_count;
  const percentage = (instrument.sterilization_cycle_count / instrument.max_sterilization_cycles) * 100;

  const getColor = () => {
    if (remaining <= 10) return 'var(--color-status-critical)';
    if (remaining <= 50) return 'var(--color-status-warning)';
    return 'var(--color-status-good)';
  };

  return (
    <div className="sg-card">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-semibold" style={{ color: 'var(--color-text-primary)' }}>
            {instrument.name}
          </p>
          <p className="font-mono text-xs" style={{ color: 'var(--color-brand-500)' }}>
            {instrument.code}
          </p>
        </div>
        <span
          className="sg-badge"
          style={{
            backgroundColor: getColor() + '20',
            color: getColor(),
          }}
        >
          {remaining} cycles restants
        </span>
      </div>

      <div className="mt-3">
        <div className="flex justify-between text-xs" style={{ color: 'var(--color-text-muted)' }}>
          <span>{instrument.sterilization_cycle_count} cycles</span>
          <span>{instrument.max_sterilization_cycles} max</span>
        </div>
        <div className="mt-1 h-2 rounded-full" style={{ backgroundColor: 'var(--color-bg-tertiary)' }}>
          <div
            className="h-2 rounded-full transition-all"
            style={{
              width: `${Math.min(percentage, 100)}%`,
              backgroundColor: getColor(),
            }}
          />
        </div>
      </div>
    </div>
  );
}
