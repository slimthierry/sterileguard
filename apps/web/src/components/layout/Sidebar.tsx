import { NavLink } from 'react-router-dom';

const navItems = [
  { to: '/dashboard', label: 'Tableau de bord', icon: 'LayoutDashboard' },
  { to: '/instruments', label: 'Instruments', icon: 'Wrench' },
  { to: '/sterilization', label: 'Sterilisation', icon: 'FlaskConical' },
  { to: '/infections', label: 'Infections', icon: 'Bug' },
  { to: '/surveillance', label: 'Surveillance', icon: 'Activity' },
  { to: '/departments', label: 'Departements', icon: 'Building2' },
  { to: '/audit', label: 'Audit', icon: 'ScrollText' },
];

const iconMap: Record<string, string> = {
  LayoutDashboard: 'M4 5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5Zm10 0a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1V5ZM4 15a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-4Zm10 0a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1v-4Z',
  Wrench: 'M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76Z',
  FlaskConical: 'M10 2v7.527a2 2 0 0 1-.211.896L4.72 20.55a1 1 0 0 0 .9 1.45h12.76a1 1 0 0 0 .9-1.45l-5.069-10.127A2 2 0 0 1 14 9.527V2M8.5 2h7M6.87 14h10.26',
  Bug: 'M8 2l1.88 1.88M14.12 3.88 16 2M9 7.13v-1a3.003 3.003 0 1 1 6 0v1M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6M12 20v-9M6.53 9C4.6 8.8 3 7.1 3 5M6 13H2M6 17H2M20.97 5c0 2.1-1.6 3.8-3.5 4M18 13h4M18 17h4',
  Activity: 'M22 12h-4l-3 9L9 3l-3 9H2',
  Building2: 'M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18ZM6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2M10 6h4M10 10h4M10 14h4M10 18h4',
  ScrollText: 'M8 21h12a2 2 0 0 0 2-2v-2H10v2a2 2 0 1 1-4 0V5a2 2 0 1 0-4 0v3h4M2 8h12M14 8V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v12',
};

export function Sidebar() {
  return (
    <aside
      className="flex w-64 flex-col"
      style={{ backgroundColor: 'var(--color-sidebar-bg)' }}
    >
      <div className="flex h-16 items-center gap-3 px-6" style={{ borderBottom: '1px solid var(--color-sidebar-hover)' }}>
        <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand-500">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
          </svg>
        </div>
        <div>
          <h1 className="text-sm font-bold" style={{ color: 'var(--color-sidebar-text)' }}>
            SterileGuard
          </h1>
          <p className="text-xs" style={{ color: 'var(--color-sidebar-text)', opacity: 0.6 }}>
            Module SIH
          </p>
        </div>
      </div>

      <nav className="flex-1 space-y-1 px-3 py-4">
        {navItems.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-colors ${
                isActive ? 'text-white' : ''
              }`
            }
            style={({ isActive }) => ({
              backgroundColor: isActive ? 'var(--color-sidebar-active)' : 'transparent',
              color: isActive ? '#ffffff' : 'var(--color-sidebar-text)',
            })}
          >
            <svg
              width="18"
              height="18"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            >
              <path d={iconMap[item.icon]} />
            </svg>
            {item.label}
          </NavLink>
        ))}
      </nav>

      <div className="px-4 py-3" style={{ borderTop: '1px solid var(--color-sidebar-hover)' }}>
        <p className="text-xs" style={{ color: 'var(--color-sidebar-text)', opacity: 0.5 }}>
          SterileGuard v1.0.0
        </p>
      </div>
    </aside>
  );
}
