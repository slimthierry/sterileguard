import type { SterilizationCycle, CycleStatus } from '@sterileguard/types';

interface CycleTimelineProps {
  cycles: SterilizationCycle[];
}

const statusColors: Record<CycleStatus, string> = {
  in_progress: 'var(--color-status-warning)',
  completed: 'var(--color-status-info)',
  validated: 'var(--color-status-good)',
  failed: 'var(--color-status-critical)',
};

const statusLabels: Record<CycleStatus, string> = {
  in_progress: 'En cours',
  completed: 'Complete',
  validated: 'Valide',
  failed: 'Echoue',
};

export function CycleTimeline({ cycles }: CycleTimelineProps) {
  return (
    <div className="space-y-4">
      {cycles.map((cycle, index) => (
        <div key={cycle.id} className="flex gap-4">
          <div className="flex flex-col items-center">
            <div
              className="h-3 w-3 rounded-full"
              style={{ backgroundColor: statusColors[cycle.status] }}
            />
            {index < cycles.length - 1 && (
              <div className="w-0.5 flex-1" style={{ backgroundColor: 'var(--color-border)' }} />
            )}
          </div>
          <div className="flex-1 pb-4">
            <div className="flex items-center gap-2">
              <span className="text-sm font-semibold" style={{ color: 'var(--color-text-primary)' }}>
                {cycle.batch_number}
              </span>
              <span
                className="sg-badge"
                style={{
                  backgroundColor: statusColors[cycle.status] + '20',
                  color: statusColors[cycle.status],
                }}
              >
                {statusLabels[cycle.status]}
              </span>
            </div>
            <p className="mt-1 text-xs" style={{ color: 'var(--color-text-muted)' }}>
              {cycle.cycle_type} - {cycle.temperature_celsius}C / {cycle.pressure_bar}bar / {cycle.duration_minutes}min
            </p>
            <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>
              {cycle.started_at}
            </p>
          </div>
        </div>
      ))}
    </div>
  );
}
