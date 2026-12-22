import { matters } from '../data/matters.js';
import { site as s } from '../data/site.js';
export const GET = ({ site }) => new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${['/', '/mr/', ...matters.map((m) => `/practice/${m.slug}/`), '/ipc-to-bns/', '/about/', '/contact/', '/disclaimer/'].map((p) => `<url><loc>${new URL(p, site)}</loc><lastmod>${s.reviewed}</lastmod></url>`).join('')}</urlset>`, { headers: { 'Content-Type': 'application/xml' } });
