/**
 * SterileGuard SIH Integration Module
 *
 * Provides FHIR-compatible data exchange and webhook event handling
 * for integration with the Hospital Information System.
 */

export { toFHIRCondition, fromFHIRCondition } from './fhir/condition';
export { toFHIRDevice, fromFHIRDevice } from './fhir/device';
export { WebhookEventType, WebhookClient } from './webhooks/client';
export { WEBHOOK_EVENTS, type WebhookEventPayload } from './webhooks/events';
