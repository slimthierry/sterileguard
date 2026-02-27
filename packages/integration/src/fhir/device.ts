/**
 * FHIR Device resource mapping for instruments.
 *
 * Maps SterileGuard Instrument to/from FHIR R4 Device resource.
 * Reference: https://www.hl7.org/fhir/device.html
 */

import type { Instrument, InstrumentStatus } from '@sterileguard/types';

interface FHIRDevice {
  resourceType: 'Device';
  id?: string;
  status: string;
  deviceName: Array<{ name: string; type: string }>;
  type?: {
    coding: Array<{ system: string; code: string; display?: string }>;
    text?: string;
  };
  serialNumber?: string;
  property?: Array<{
    type: { text: string };
    valueQuantity?: { value: number };
  }>;
}

const DEVICE_STATUS_MAP: Record<InstrumentStatus, string> = {
  available: 'active',
  in_use: 'active',
  in_sterilization: 'active',
  maintenance: 'inactive',
  retired: 'entered-in-error',
};

const REVERSE_STATUS_MAP: Record<string, InstrumentStatus> = {
  active: 'available',
  inactive: 'maintenance',
  'entered-in-error': 'retired',
};

export function toFHIRDevice(instrument: Instrument): FHIRDevice {
  return {
    resourceType: 'Device',
    id: String(instrument.id),
    status: DEVICE_STATUS_MAP[instrument.status],
    deviceName: [{
      name: instrument.name,
      type: 'user-friendly-name',
    }],
    type: {
      coding: [{
        system: 'http://sterileguard.local/instrument-type',
        code: instrument.type,
        display: instrument.type.replace('_', ' '),
      }],
      text: instrument.type,
    },
    serialNumber: instrument.code,
    property: [
      {
        type: { text: 'sterilization_cycle_count' },
        valueQuantity: { value: instrument.sterilization_cycle_count },
      },
      {
        type: { text: 'max_sterilization_cycles' },
        valueQuantity: { value: instrument.max_sterilization_cycles },
      },
    ],
  };
}

export function fromFHIRDevice(device: FHIRDevice): Partial<Instrument> {
  const typeCode = device.type?.coding?.[0]?.code;

  return {
    name: device.deviceName?.[0]?.name || '',
    code: device.serialNumber || '',
    type: (typeCode as Instrument['type']) || 'surgical',
    status: REVERSE_STATUS_MAP[device.status] || 'available',
  };
}
