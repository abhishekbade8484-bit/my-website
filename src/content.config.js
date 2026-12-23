import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
// Add a post: put a .md file in src/content/blog. Its file name becomes the address.
export const collections = { blog: defineCollection({ loader: glob({ pattern: '*.md', base: './src/content/blog' }), schema: z.object({
  title: z.string(), metaTitle: z.string().max(62), desc: z.string().max(165), matter: z.string(), date: z.coerce.date(), updated: z.coerce.date().optional(), short: z.string(),
  tool: z.array(z.string()).optional(), sources: z.array(z.array(z.string())).default([]), draft: z.boolean().default(false) }) }) };
