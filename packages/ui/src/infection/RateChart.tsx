import type { InfectionRateByDepartment } from '@sterileguard/types';

interface RateChartProps {
  data: InfectionRateByDepartment[];
}

export function RateChart({ data }: RateChartProps) {
  const maxRate = Math.max(...data.map((d) => d.rate_per_1000), ...data.map((d) => d.benchmark)) * 1.2;

  return (
    <div className="space-y-3">
      {data.map((dept) => {
        const rateWidth = (dept.rate_per_1000 / maxRate) * 100;
        const benchmarkPos = (dept.benchmark / maxRate) * 100;
        const status = dept.rate_per_1000 <= dept.benchmark ? 'good' :
          dept.rate_per_1000 <= dept.benchmark * 1.5 ? 'warning' : 'critical';

        return (
          <div key={dept.department_id} className="flex items-center gap-3">
            <span className="w-32 text-sm font-medium" style={{ color: 'var(--color-text-secondary)' }}>
              {dept.department_name}
            </span>
            <div className="relative flex-1">
              <div className="h-4 rounded-full" style={{ backgroundColor: 'var(--color-bg-tertiary)' }}>
                <div
                  className="h-4 rounded-full"
                  style={{
                    width: `${Math.min(rateWidth, 100)}%`,
                    backgroundColor: `var(--color-status-${status})`,
                  }}
                />
              </div>
              <div
                className="absolute top-0 h-4 w-0.5"
                style={{
                  left: `${benchmarkPos}%`,
                  backgroundColor: 'var(--color-text-primary)',
                  opacity: 0.5,
                }}
                title={`Benchmark: ${dept.benchmark}/1000`}
              />
            </div>
            <span className="w-20 text-right text-sm font-bold" style={{ color: `var(--color-status-${status})` }}>
              {dept.rate_per_1000}/1000
            </span>
          </div>
        );
      })}
      <p className="text-xs" style={{ color: 'var(--color-text-muted)' }}>
        La ligne verticale represente le benchmark national
      </p>
    </div>
  );
}
