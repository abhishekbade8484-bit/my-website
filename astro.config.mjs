import { defineConfig } from 'astro/config';
// SITE_URL wins; on Vercel the production domain is picked up automatically.
const vercel = process.env.VERCEL_PROJECT_PRODUCTION_URL;
export default defineConfig({
  site: process.env.SITE_URL || (vercel ? `https://${vercel}` : 'http://localhost:4321'),
  trailingSlash: 'always',
  build: { inlineStylesheets: 'auto' },
});
