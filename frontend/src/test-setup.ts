import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { ɵresolveComponentResources as resolveComponentResources } from '@angular/core';
import { getTestBed } from '@angular/core/testing';
import {
  BrowserTestingModule,
  platformBrowserTesting,
} from '@angular/platform-browser/testing';

// Angular JIT compiler keeps templateUrl / styleUrl as-is until
// resolveComponentResources() fetches and inlines them.
// In a jsdom / Node environment there is no browser fetch, so we read
// the files directly from disk using the URL that Angular passes in.
await resolveComponentResources((url: string) => {
  try {
    const filePath = fileURLToPath(new URL(url, import.meta.url));
    const content = readFileSync(filePath, 'utf-8');
    return Promise.resolve(new Response(content));
  } catch {
    return Promise.resolve(new Response(''));
  }
});

getTestBed().initTestEnvironment(
  BrowserTestingModule,
  platformBrowserTesting(),
  { teardown: { destroyAfterEach: true } }
);
