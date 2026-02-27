import type { DepartmentHeatmapData } from '@sterileguard/types';

interface InfectionHeatmapProps {
  data: DepartmentHeatmapData[];
  departments: string[];
  infectionTypes: string[];
}

const severityColors: Record<string, string> = {
  low: 'var(--color-status-good)',
  medium: 'var(--color-status-warning)',
  high: 'var(--color-status-critical)',
};

export function InfectionHeatmap({ data, departments, infectionTypes }: InfectionHeatmapProps) {
  const getCell = (dept: string, type: string): DepartmentHeatmapData | undefined => {
    return data.find((d) => d.department_name === dept && d.infection_type === type);
  };

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm">
        <thead>
          <tr style={{ borderBottom: '2px solid var(--color-border)' }}>
            <th className="px-3 py-2 text-left font-medium" style={{ color: 'var(--color-text-muted)' }}>
              Departement
            </th>
            {infectionTypes.map((type) => (
              <th key={type} className="px-3 py-2 text-center font-medium" style={{ color: 'var(--color-text-muted)' }}>
                {type}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {departments.map((dept) => (
            <tr key={dept} style={{ borderBottom: '1px solid var(--color-border)' }}>
              <td className="px-3 py-2 font-medium" style={{ color: 'var(--color-text-primary)' }}>
                {dept}
              </td>
              {infectionTypes.map((type) => {
                const cell = getCell(dept, type);
                return (
                  <td key={type} className="px-3 py-2 text-center">
                    {cell ? (
                      <span
                        className="inline-flex h-8 w-8 items-center justify-center rounded text-xs font-bold text-white"
                        style={{ backgroundColor: severityColors[cell.severity] }}
                      >
                        {cell.count}
                      </span>
                    ) : (
                      <span
                        className="inline-flex h-8 w-8 items-center justify-center rounded text-xs"
                        style={{ backgroundColor: 'var(--color-bg-tertiary)', color: 'var(--color-text-muted)' }}
                      >
                        0
                      </span>
                    )}
                  </td>
                );
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
