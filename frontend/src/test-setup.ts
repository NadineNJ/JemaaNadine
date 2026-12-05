import { getTestBed } from '@angular/core/testing';
import { resolveComponentResources } from '@angular/core';
import {
  BrowserTestingModule,
  platformBrowserTesting,
} from '@angular/platform-browser/testing';

/**
 * Vitest runs in jsdom which has no real `fetch`.
 * Angular's resolveComponentResources() uses fetch to load templateUrl/styleUrl
 * at JIT compile time.  We provide a fake that returns empty content so the
 * JIT compiler never tries to reach the filesystem.
 *
 * The angularInlineResources Vitest plugin already rewrites templateUrl/styleUrl
 * to inline template/styles in the source, so by the time the TestBed sees the
 * component the URLs are already gone — this fetch stub is just a safety net.
 */
globalThis.fetch = (url: RequestInfo | URL) => {
  const urlStr = url.toString();
  if (urlStr.endsWith('.html')) {
    return Promise.resolve(new Response('', { status: 200 }));
  }
  if (urlStr.endsWith('.css')) {
    return Promise.resolve(new Response('', { status: 200 }));
  }
  return Promise.reject(new Error(`Unexpected fetch in tests: ${urlStr}`));
};

// Resolve all component resources (templateUrl / styleUrl) before any test
// runs. Without this, Angular's JIT compiler throws "Component 'X' is not
// resolved" when configureTestingModule() is called.
await resolveComponentResources(url => fetch(url));

getTestBed().initTestEnvironment(
  BrowserTestingModule,
  platformBrowserTesting(),
  { teardown: { destroyAfterEach: true } },
);
