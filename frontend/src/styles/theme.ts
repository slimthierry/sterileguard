/**
 * SterileGuard Theme Configuration
 *
 * Brand color: Teal #0D9488
 * Storage key: sterileguard-theme
 */

export const STORAGE_KEY = 'sterileguard-theme' as const;

export const brand = {
  50: '#F0FDFA',
  100: '#CCFBF1',
  200: '#99F6E4',
  300: '#5EEAD4',
  400: '#2DD4BF',
  500: '#0D9488',
  600: '#0D9488',
  700: '#0F766E',
  800: '#115E59',
  900: '#134E4A',
  950: '#042F2E',
} as const;

export const status = {
  good: '#10b981',
  warning: '#f59e0b',
  critical: '#ef4444',
  info: '#0D9488',
} as const;

export const lightTheme = {
  bgPrimary: '#ffffff',
  bgSecondary: '#f8fffe',
  bgTertiary: '#f0fdfa',
  textPrimary: '#134E4A',
  textSecondary: '#115E59',
  textMuted: '#5f7a77',
  border: '#CCFBF1',
  borderStrong: '#99F6E4',
  surface: '#ffffff',
  surfaceHover: '#f0fdfa',
  surfaceActive: '#CCFBF1',
  sidebarBg: '#042F2E',
  sidebarText: '#CCFBF1',
  sidebarHover: '#134E4A',
  sidebarActive: '#0D9488',
} as const;

export const darkTheme = {
  bgPrimary: '#042F2E',
  bgSecondary: '#0a3d3b',
  bgTertiary: '#134E4A',
  textPrimary: '#CCFBF1',
  textSecondary: '#99F6E4',
  textMuted: '#5EEAD4',
  border: '#115E59',
  borderStrong: '#0F766E',
  surface: '#0a3d3b',
  surfaceHover: '#134E4A',
  surfaceActive: '#115E59',
  sidebarBg: '#021716',
  sidebarText: '#99F6E4',
  sidebarHover: '#042F2E',
  sidebarActive: '#0D9488',
} as const;

export type Theme = 'light' | 'dark';

export function getStoredTheme(): Theme {
  if (typeof window === 'undefined') return 'light';
  const stored = localStorage.getItem(STORAGE_KEY);
  if (stored === 'dark' || stored === 'light') return stored;
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

export function setStoredTheme(theme: Theme): void {
  if (typeof window === 'undefined') return;
  localStorage.setItem(STORAGE_KEY, theme);
}

export function applyTheme(theme: Theme): void {
  if (typeof document === 'undefined') return;
  if (theme === 'dark') {
    document.documentElement.classList.add('dark');
  } else {
    document.documentElement.classList.remove('dark');
  }
}
