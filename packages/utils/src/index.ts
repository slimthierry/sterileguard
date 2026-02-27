import type { CycleStatus, InfectionStatus, InstrumentStatus, UserRole } from '@sterileguard/types';

/**
 * Calculate infection rate per 1000 patient-days.
 */
export function calculateInfectionRate(infectionCount: number, patientDays: number): number {
  if (patientDays <= 0) return 0;
  return Math.round((infectionCount / patientDays) * 1000 * 100) / 100;
}

/**
 * Estimate patient-days for a department.
 */
export function calculatePatientDays(bedCount: number, days: number, occupancyRate = 0.85): number {
  return Math.floor(bedCount * days * occupancyRate);
}

/**
 * Determine rate status compared to benchmark.
 */
export function getRateStatus(rate: number, benchmark: number): 'good' | 'warning' | 'critical' {
  if (rate <= benchmark) return 'good';
  if (rate <= benchmark * 1.5) return 'warning';
  return 'critical';
}

/**
 * Format a date string for display.
 */
export function formatDate(dateString: string | null): string {
  if (!dateString) return '-';
  return new Intl.DateTimeFormat('fr-FR', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).format(new Date(dateString));
}

/**
 * Format a datetime string for display.
 */
export function formatDateTime(dateString: string | null): string {
  if (!dateString) return '-';
  return new Intl.DateTimeFormat('fr-FR', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  }).format(new Date(dateString));
}

/**
 * Get a human-readable label for instrument status.
 */
export function getInstrumentStatusLabel(status: InstrumentStatus): string {
  const labels: Record<InstrumentStatus, string> = {
    available: 'Disponible',
    in_use: 'En utilisation',
    in_sterilization: 'En sterilisation',
    maintenance: 'Maintenance',
    retired: 'Retire',
  };
  return labels[status] || status;
}

/**
 * Get a human-readable label for cycle status.
 */
export function getCycleStatusLabel(status: CycleStatus): string {
  const labels: Record<CycleStatus, string> = {
    in_progress: 'En cours',
    completed: 'Complete',
    validated: 'Valide',
    failed: 'Echoue',
  };
  return labels[status] || status;
}

/**
 * Get a human-readable label for infection status.
 */
export function getInfectionStatusLabel(status: InfectionStatus): string {
  const labels: Record<InfectionStatus, string> = {
    suspected: 'Suspecte',
    confirmed: 'Confirmee',
    resolved: 'Resolue',
    fatal: 'Fatale',
  };
  return labels[status] || status;
}

/**
 * Get a human-readable label for user role.
 */
export function getUserRoleLabel(role: UserRole): string {
  const labels: Record<UserRole, string> = {
    admin: 'Administrateur',
    medecin_hygieniste: 'Medecin Hygieniste',
    infirmier_hygieniste: 'Infirmier Hygieniste',
    technicien_sterilisation: 'Technicien Sterilisation',
    cadre_bloc: 'Cadre de Bloc',
    pharmacien: 'Pharmacien',
  };
  return labels[role] || role;
}

/**
 * Calculate remaining sterilization cycles for an instrument.
 */
export function getRemainingCycles(currentCycles: number, maxCycles: number): number {
  return Math.max(0, maxCycles - currentCycles);
}

/**
 * Check if an instrument is nearing its lifecycle limit.
 */
export function isNearingLifecycleLimit(currentCycles: number, maxCycles: number, threshold = 50): boolean {
  return getRemainingCycles(currentCycles, maxCycles) <= threshold;
}

/**
 * Generate a batch number for sterilization cycles.
 */
export function generateBatchNumber(): string {
  const now = new Date();
  const year = now.getFullYear();
  const random = Math.floor(Math.random() * 10000).toString().padStart(4, '0');
  return `BATCH-${year}-${random}`;
}
