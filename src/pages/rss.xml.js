import { posts } from '../data/posts.js';
import { site as s } from '../data/site.js';
const x = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
export const GET = async ({ site }) => new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>${s.title}: Law explained</title><link>${new URL('/blog/', site)}</link><description>Plain articles on law for readers in Pune.</description><language>en-in</language>${(await posts()).map((p) => `<item><title>${x(p.data.title)}</title><link>${new URL(`/blog/${p.id}/`, site)}</link><guid>${new URL(`/blog/${p.id}/`, site)}</guid><pubDate>${p.data.date.toUTCString()}</pubDate><description>${x(p.data.desc)}</description></item>`).join('')}</channel></rss>`, { headers: { 'Content-Type': 'application/xml' } });
