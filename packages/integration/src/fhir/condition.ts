/**
 * FHIR Condition resource mapping for infection cases.
 *
 * Maps SterileGuard InfectionCase to/from FHIR R4 Condition resource.
 * Reference: https://www.hl7.org/fhir/condition.html
 */

import type { InfectionCase, InfectionStatus } from '@sterileguard/types';

interface FHIRCondition {
  resourceType: 'Condition';
  id?: string;
  clinicalStatus: {
    coding: Array<{ system: string; code: string }>;
  };
  verificationStatus: {
    coding: Array<{ system: string; code: string }>;
  };
  category: Array<{
    coding: Array<{ system: string; code: string; display: string }>;
  }>;
  code: {
    coding: Array<{ system: string; code: string; display?: string }>;
    text?: string;
  };
  subject: {
    reference: string;
    display?: string;
  };
  onsetDateTime?: string;
  recordedDate?: string;
  note?: Array<{ text: string }>;
}

const CLINICAL_STATUS_MAP: Record<InfectionStatus, string> = {
  suspected: 'active',
  confirmed: 'active',
  resolved: 'resolved',
  fatal: 'resolved',
};

const VERIFICATION_STATUS_MAP: Record<InfectionStatus, string> = {
  suspected: 'unconfirmed',
  confirmed: 'confirmed',
  resolved: 'confirmed',
  fatal: 'confirmed',
};

export function toFHIRCondition(infectionCase: InfectionCase): FHIRCondition {
  const coding: Array<{ system: string; code: string; display?: string }> = [];

  if (infectionCase.icd10_code) {
    coding.push({
      system: 'http://hl7.org/fhir/sid/icd-10',
      code: infectionCase.icd10_code,
      display: infectionCase.infection_type,
    });
  }

  return {
    resourceType: 'Condition',
    id: String(infectionCase.id),
    clinicalStatus: {
      coding: [{
        system: 'http://terminology.hl7.org/CodeSystem/condition-clinical',
        code: CLINICAL_STATUS_MAP[infectionCase.status],
      }],
    },
    verificationStatus: {
      coding: [{
        system: 'http://terminology.hl7.org/CodeSystem/condition-ver-status',
        code: VERIFICATION_STATUS_MAP[infectionCase.status],
      }],
    },
    category: [{
      coding: [{
        system: 'http://terminology.hl7.org/CodeSystem/condition-category',
        code: 'encounter-diagnosis',
        display: 'Encounter Diagnosis',
      }],
    }],
    code: {
      coding,
      text: infectionCase.infection_type,
    },
    subject: {
      reference: `Patient/${infectionCase.patient_ipp}`,
      display: infectionCase.patient_name,
    },
    onsetDateTime: infectionCase.detection_date,
    recordedDate: infectionCase.created_at,
    note: infectionCase.notes ? [{ text: infectionCase.notes }] : [],
  };
}

export function fromFHIRCondition(condition: FHIRCondition): Partial<InfectionCase> {
  const icd10Code = condition.code.coding.find(
    (c) => c.system === 'http://hl7.org/fhir/sid/icd-10'
  );

  const patientIpp = condition.subject.reference.replace('Patient/', '');

  return {
    patient_ipp: patientIpp,
    patient_name: condition.subject.display || '',
    infection_type: (condition.code.text as InfectionCase['infection_type']) || 'other',
    icd10_code: icd10Code?.code || null,
    detection_date: condition.onsetDateTime || new Date().toISOString(),
    notes: condition.note?.[0]?.text || null,
  };
}
