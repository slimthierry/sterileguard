import type {
  AuditLog,
  DashboardData,
  Department,
  DepartmentWithStats,
  InfectionCase,
  Instrument,
  LoginRequest,
  LoginResponse,
  PaginatedResponse,
  SterilizationCycle,
  SterilizationCycleDetail,
  User,
} from '@sterileguard/types';

const API_BASE = '/api/v1';

function getAuthHeaders(): HeadersInit {
  const token = localStorage.getItem('sterileguard-token');
  return {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };
}

async function request<T>(url: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE}${url}`, {
    ...options,
    headers: {
      ...getAuthHeaders(),
      ...options.headers,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Erreur reseau' }));
    throw new Error(error.detail || `Erreur HTTP ${response.status}`);
  }

  if (response.status === 204) return undefined as T;
  return response.json();
}

// --- Auth ---
export const authApi = {
  login: (data: LoginRequest) =>
    request<LoginResponse>('/auth/login', { method: 'POST', body: JSON.stringify(data) }),

  getMe: () => request<User>('/auth/me'),

  register: (data: { email: string; name: string; password: string; role: string; service?: string }) =>
    request<User>('/auth/register', { method: 'POST', body: JSON.stringify(data) }),
};

// --- Instruments ---
export const instrumentsApi = {
  list: (params?: { skip?: number; limit?: number; status?: string; type?: string; department_id?: number }) => {
    const query = new URLSearchParams();
    if (params?.skip) query.set('skip', String(params.skip));
    if (params?.limit) query.set('limit', String(params.limit));
    if (params?.status) query.set('status', params.status);
    if (params?.type) query.set('type', params.type);
    if (params?.department_id) query.set('department_id', String(params.department_id));
    return request<PaginatedResponse<Instrument>>(`/instruments?${query}`);
  },

  get: (id: number) => request<Instrument>(`/instruments/${id}`),

  create: (data: Partial<Instrument>) =>
    request<Instrument>('/instruments', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: number, data: Partial<Instrument>) =>
    request<Instrument>(`/instruments/${id}`, { method: 'PUT', body: JSON.stringify(data) }),

  delete: (id: number) =>
    request<void>(`/instruments/${id}`, { method: 'DELETE' }),
};

// --- Sterilization ---
export const sterilizationApi = {
  listCycles: (params?: { skip?: number; limit?: number; status?: string; autoclave_id?: number }) => {
    const query = new URLSearchParams();
    if (params?.skip) query.set('skip', String(params.skip));
    if (params?.limit) query.set('limit', String(params.limit));
    if (params?.status) query.set('status', params.status);
    if (params?.autoclave_id) query.set('autoclave_id', String(params.autoclave_id));
    return request<PaginatedResponse<SterilizationCycle>>(`/sterilization/cycles?${query}`);
  },

  getCycle: (id: number) => request<SterilizationCycleDetail>(`/sterilization/cycles/${id}`),

  createCycle: (data: {
    batch_number: string;
    autoclave_id: number;
    cycle_type: string;
    temperature_celsius: number;
    pressure_bar: number;
    duration_minutes: number;
    instrument_ids: number[];
    started_at: string;
  }) => request<SterilizationCycleDetail>('/sterilization/cycles', { method: 'POST', body: JSON.stringify(data) }),

  completeCycle: (id: number, data: Partial<SterilizationCycle>) =>
    request<SterilizationCycle>(`/sterilization/cycles/${id}/complete`, { method: 'PUT', body: JSON.stringify(data) }),

  validateCycle: (id: number, data: { biological_indicator_result: string; chemical_indicator_result: string }) =>
    request<SterilizationCycle>(`/sterilization/cycles/${id}/validate`, { method: 'PUT', body: JSON.stringify(data) }),
};

// --- Infections ---
export const infectionsApi = {
  list: (params?: { skip?: number; limit?: number; department_id?: number; infection_type?: string; status?: string; source?: string; patient_ipp?: string }) => {
    const query = new URLSearchParams();
    if (params?.skip) query.set('skip', String(params.skip));
    if (params?.limit) query.set('limit', String(params.limit));
    if (params?.department_id) query.set('department_id', String(params.department_id));
    if (params?.infection_type) query.set('infection_type', params.infection_type);
    if (params?.status) query.set('status', params.status);
    if (params?.source) query.set('source', params.source);
    if (params?.patient_ipp) query.set('patient_ipp', params.patient_ipp);
    return request<PaginatedResponse<InfectionCase>>(`/infections?${query}`);
  },

  get: (id: number) => request<InfectionCase>(`/infections/${id}`),

  create: (data: Partial<InfectionCase>) =>
    request<InfectionCase>('/infections', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: number, data: Partial<InfectionCase>) =>
    request<InfectionCase>(`/infections/${id}`, { method: 'PUT', body: JSON.stringify(data) }),

  delete: (id: number) =>
    request<void>(`/infections/${id}`, { method: 'DELETE' }),
};

// --- Departments ---
export const departmentsApi = {
  list: (params?: { skip?: number; limit?: number }) => {
    const query = new URLSearchParams();
    if (params?.skip) query.set('skip', String(params.skip));
    if (params?.limit) query.set('limit', String(params.limit));
    return request<PaginatedResponse<Department>>(`/departments?${query}`);
  },

  get: (id: number) => request<DepartmentWithStats>(`/departments/${id}`),

  create: (data: Partial<Department>) =>
    request<Department>('/departments', { method: 'POST', body: JSON.stringify(data) }),

  update: (id: number, data: Partial<Department>) =>
    request<Department>(`/departments/${id}`, { method: 'PUT', body: JSON.stringify(data) }),

  delete: (id: number) =>
    request<void>(`/departments/${id}`, { method: 'DELETE' }),
};

// --- Dashboard ---
export const dashboardApi = {
  get: () => request<DashboardData>('/dashboard'),
};

// --- Surveillance ---
export const surveillanceApi = {
  getDashboard: (params?: { period_start?: string; period_end?: string }) => {
    const query = new URLSearchParams();
    if (params?.period_start) query.set('period_start', params.period_start);
    if (params?.period_end) query.set('period_end', params.period_end);
    return request<unknown>(`/surveillance/dashboard?${query}`);
  },
};

// --- Audit ---
export const auditApi = {
  listLogs: (params?: { skip?: number; limit?: number; user_id?: number; action?: string; entity_type?: string; search?: string }) => {
    const query = new URLSearchParams();
    if (params?.skip) query.set('skip', String(params.skip));
    if (params?.limit) query.set('limit', String(params.limit));
    if (params?.user_id) query.set('user_id', String(params.user_id));
    if (params?.action) query.set('action', params.action);
    if (params?.entity_type) query.set('entity_type', params.entity_type);
    if (params?.search) query.set('search', params.search);
    return request<PaginatedResponse<AuditLog>>(`/audit/logs?${query}`);
  },
};
