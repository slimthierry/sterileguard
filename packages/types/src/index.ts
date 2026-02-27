// ============================================================
// SterileGuard - Shared Type Definitions
// ============================================================

// --- Enums ---

export type UserRole =
  | 'admin'
  | 'medecin_hygieniste'
  | 'infirmier_hygieniste'
  | 'technicien_sterilisation'
  | 'cadre_bloc'
  | 'pharmacien';

export type InstrumentType = 'surgical' | 'endoscope' | 'dental' | 'ophthalmic';

export type InstrumentStatus =
  | 'in_use'
  | 'available'
  | 'in_sterilization'
  | 'maintenance'
  | 'retired';

export type CycleType = 'steam' | 'plasma' | 'eto' | 'dry_heat';

export type IndicatorResult = 'pending' | 'passed' | 'failed';

export type CycleStatus = 'in_progress' | 'completed' | 'validated' | 'failed';

export type InfectionType =
  | 'surgical_site'
  | 'urinary'
  | 'bloodstream'
  | 'pneumonia'
  | 'other';

export type InfectionSource = 'community' | 'nosocomial';

export type InfectionStatus = 'suspected' | 'confirmed' | 'resolved' | 'fatal';

export type DepartmentType = 'surgery' | 'icu' | 'medicine' | 'maternity' | 'emergency';

export type AutoclaveStatus = 'operational' | 'maintenance' | 'out_of_service';

export type WebhookEvent =
  | 'infection_detected'
  | 'sterilization_failure'
  | 'instrument_recall';

export type AlertSeverity = 'info' | 'warning' | 'critical';

// --- Models ---

export interface User {
  id: number;
  email: string;
  name: string;
  role: UserRole;
  service: string | null;
  created_at: string;
}

export interface Department {
  id: number;
  name: string;
  code: string;
  type: DepartmentType;
  bed_count: number;
  created_at: string;
}

export interface DepartmentWithStats extends Department {
  infection_count: number;
  infection_rate: number;
  instrument_count: number;
}

export interface Instrument {
  id: number;
  code: string;
  name: string;
  type: InstrumentType;
  category: string | null;
  department_id: number | null;
  sterilization_cycle_count: number;
  max_sterilization_cycles: number;
  status: InstrumentStatus;
  last_sterilization_date: string | null;
  next_maintenance_date: string | null;
  created_at: string;
}

export interface Autoclave {
  id: number;
  name: string;
  model: string | null;
  serial_number: string;
  location: string | null;
  department_id: number | null;
  last_maintenance_date: string | null;
  next_maintenance_date: string | null;
  status: AutoclaveStatus;
  created_at: string;
}

export interface SterilizationCycle {
  id: number;
  batch_number: string;
  autoclave_id: number;
  cycle_type: CycleType;
  temperature_celsius: number;
  pressure_bar: number;
  duration_minutes: number;
  operator_id: number;
  biological_indicator_result: IndicatorResult;
  chemical_indicator_result: IndicatorResult;
  status: CycleStatus;
  started_at: string;
  completed_at: string | null;
  validated_by: number | null;
  validated_at: string | null;
  created_at: string;
}

export interface SterilizationCycleDetail extends SterilizationCycle {
  instrument_ids: number[];
}

export interface InfectionCase {
  id: number;
  patient_ipp: string;
  patient_name: string;
  department_id: number;
  infection_type: InfectionType;
  organism: string | null;
  icd10_code: string | null;
  detection_date: string;
  source: InfectionSource;
  status: InfectionStatus;
  linked_instrument_id: number | null;
  notes: string | null;
  reported_by: number;
  created_at: string;
}

export interface AuditLog {
  id: number;
  user_id: number | null;
  action: string;
  entity_type: string;
  entity_id: string | null;
  details: Record<string, unknown>;
  ip_address: string | null;
  timestamp: string;
}

// --- API Response Types ---

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
  user_id: number;
  email: string;
  name: string;
  role: UserRole;
}

// --- Dashboard Types ---

export interface InfectionRateGauge {
  department_id: number;
  department_name: string;
  current_rate: number;
  benchmark: number;
  status: 'good' | 'warning' | 'critical';
}

export interface SterilizationComplianceMetric {
  total_cycles: number;
  completed_cycles: number;
  failed_cycles: number;
  compliance_percentage: number;
}

export interface ExpiringInstrument {
  id: number;
  code: string;
  name: string;
  sterilization_cycle_count: number;
  max_sterilization_cycles: number;
  remaining_cycles: number;
}

export interface AlertItem {
  id: string;
  type: WebhookEvent;
  message: string;
  severity: AlertSeverity;
  timestamp: string;
}

export interface DashboardData {
  infection_rate_gauges: InfectionRateGauge[];
  sterilization_compliance: SterilizationComplianceMetric;
  expiring_instruments: ExpiringInstrument[];
  pending_cycles: SterilizationCycle[];
  alerts: AlertItem[];
  total_instruments: number;
  total_departments: number;
  total_infections_this_month: number;
}

// --- Surveillance Types ---

export interface InfectionRateByDepartment {
  department_id: number;
  department_name: string;
  infection_count: number;
  patient_days: number;
  rate_per_1000: number;
  benchmark: number;
}

export interface InfectionTrend {
  period: string;
  infection_count: number;
  rate_per_1000: number;
}

export interface DepartmentHeatmapData {
  department_id: number;
  department_name: string;
  infection_type: InfectionType;
  count: number;
  severity: 'low' | 'medium' | 'high';
}
