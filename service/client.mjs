// The one place the official Anthropic SDK is imported. The handler (ask.mjs) never imports it: it is
// given the client this returns, so the tests run with no package installed. Kept inside service/ so that
// a bundler resolving the import finds service/node_modules, the only folder with a package.json.

import Anthropic from '@anthropic-ai/sdk';

// The SDK retries rate limits, overloads and dropped connections on its own (twice by default); a request
// that still fails reaches the handler as an error, and the page answers on the device.
export function makeClient(apiKey) {
  return new Anthropic({ apiKey });
}
