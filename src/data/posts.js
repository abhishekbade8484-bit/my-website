import { getCollection } from 'astro:content';
import { matters } from './matters.js';
const order = ['police-notice-section-35-bnss', 'cheque-bounce-time-limits', 'mutual-consent-divorce-pune', 'property-papers-7-12-index-ii', 'full-and-final-settlement-not-paid', 'consumer-complaint-e-jagriti'];
const rank = (p) => (order.indexOf(p.id) + 1 || 99);
export const matterOf = (p) => matters.find((m) => m.slug === p.data.matter);
export const minutes = (p) => Math.max(2, Math.round(p.body.split(/\s+/).length / 200));
export const day = (d) => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
// Newest first.
export const posts = async () => (await getCollection('blog', (p) => !p.data.draft)).sort((a, b) => b.data.date - a.data.date || rank(a) - rank(b));
