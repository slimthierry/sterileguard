/**
 * Webhook client for sending SterileGuard events to external systems.
 */

import type { WebhookEvent } from '@sterileguard/types';
import type { WebhookEventPayload } from './events';

export { type WebhookEvent as WebhookEventType };

interface WebhookConfig {
  urls: string[];
  secret?: string;
  timeout?: number;
}

interface WebhookDeliveryResult {
  url: string;
  status: number | null;
  success: boolean;
  error?: string;
}

export class WebhookClient {
  private config: WebhookConfig;

  constructor(config: WebhookConfig) {
    this.config = {
      timeout: 10000,
      ...config,
    };
  }

  async send<E extends WebhookEvent>(
    event: E,
    payload: WebhookEventPayload[E],
  ): Promise<WebhookDeliveryResult[]> {
    const body = JSON.stringify({
      event,
      timestamp: new Date().toISOString(),
      data: payload,
    });

    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      'X-SterileGuard-Event': event,
    };

    if (this.config.secret) {
      const signature = await this.computeSignature(body, this.config.secret);
      headers['X-SterileGuard-Signature'] = `sha256=${signature}`;
    }

    const results: WebhookDeliveryResult[] = [];

    for (const url of this.config.urls) {
      try {
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), this.config.timeout);

        const response = await fetch(url, {
          method: 'POST',
          headers,
          body,
          signal: controller.signal,
        });

        clearTimeout(timeoutId);

        results.push({
          url,
          status: response.status,
          success: response.ok,
        });
      } catch (error: unknown) {
        results.push({
          url,
          status: null,
          success: false,
          error: error instanceof Error ? error.message : 'Unknown error',
        });
      }
    }

    return results;
  }

  private async computeSignature(body: string, secret: string): Promise<string> {
    if (typeof crypto !== 'undefined' && crypto.subtle) {
      const encoder = new TextEncoder();
      const key = await crypto.subtle.importKey(
        'raw',
        encoder.encode(secret),
        { name: 'HMAC', hash: 'SHA-256' },
        false,
        ['sign'],
      );
      const signature = await crypto.subtle.sign('HMAC', key, encoder.encode(body));
      return Array.from(new Uint8Array(signature))
        .map((b) => b.toString(16).padStart(2, '0'))
        .join('');
    }
    return 'signature-not-available';
  }
}
