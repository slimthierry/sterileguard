/**
 * Webhook event definitions for SterileGuard.
 *
 * Events:
 * - infection_detected: New infection case reported
 * - sterilization_failure: Sterilization cycle failed
 * - instrument_recall: Instrument recalled due to failed cycle
 */

import type { WebhookEvent } from '@sterileguard/types';

export interface InfectionDetectedPayload {
  case_id: number;
  patient_ipp: string;
  infection_type: string;
  department_id: number;
  source: string;
  organism?: string;
  severity?: string;
}

export interface SterilizationFailurePayload {
  cycle_id: number;
  batch_number: string;
  biological_result: string;
  chemical_result: string;
  autoclave_id?: number;
  instrument_ids?: number[];
}

export interface InstrumentRecallPayload {
  instrument_id: number;
  instrument_code: string;
  reason: string;
  related_cycle_id?: number;
  affected_patients?: string[];
}

export type WebhookEventPayload = {
  infection_detected: InfectionDetectedPayload;
  sterilization_failure: SterilizationFailurePayload;
  instrument_recall: InstrumentRecallPayload;
};

export const WEBHOOK_EVENTS: Record<WebhookEvent, { label: string; description: string }> = {
  infection_detected: {
    label: 'Infection detectee',
    description: 'Declenchee lors de la declaration d\'un nouveau cas d\'infection nosocomiale',
  },
  sterilization_failure: {
    label: 'Echec de sterilisation',
    description: 'Declenchee lorsqu\'un cycle de sterilisation echoue (indicateur biologique ou chimique)',
  },
  instrument_recall: {
    label: 'Rappel d\'instrument',
    description: 'Declenchee lorsqu\'un instrument doit etre rappele suite a un echec de sterilisation',
  },
};
