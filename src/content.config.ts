import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const words = z.string().nullish().transform((v) => v?.trim() ?? '');
const list = z.array(z.string()).nullish().transform((v) => (v ?? []).filter((x) => x.trim()));

// One file per piece, written by the editor at /admin/. Photos are paths such as
// /src/assets/pieces/onam-kurta.webp (see src/lib.ts).
const pieces = defineCollection({
  loader: glob({ pattern: '*.yaml', base: './src/content/pieces' }),
  schema: z.object({
    name: z.string(),
    photo: words,
    for: z.enum(['Women', 'Men', 'Children']),
    availability: z.enum(['Made to order', 'Coming soon', 'Private commission']),
    description: words,
    details: list,
    closeups: list,
    home: z.boolean().default(true),
    hidden: z.boolean().default(false),
    order: z.number().nullish().transform((v) => v ?? 50),
  }),
});

export const collections = { pieces };
