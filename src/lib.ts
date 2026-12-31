import type { ImageMetadata } from 'astro';
import { getCollection, type CollectionEntry } from 'astro:content';
import homeFile from './content/site/home.json';
import settingsFile from './content/site/settings.json';

// The editor may leave out fields that were left empty.
export const home = { ...homeFile, closer: homeFile.closer ?? [] };
export const settings = { ...settingsFile, whatsapp: settingsFile.whatsapp ?? '', instagram: settingsFile.instagram ?? '' };
export type Piece = CollectionEntry<'pieces'>;

const base = import.meta.env.BASE_URL.replace(/\/$/, '');
export const link = (path: string) => `${base}${path}`;

const photos = import.meta.glob<{ default: ImageMetadata }>('/src/assets/{pieces,site}/*.{jpg,jpeg,png,webp,avif,gif,JPG,JPEG,PNG,WEBP}', { eager: true });
/** Finds a photo saved by the editor. A missing one is skipped with a warning, so one bad photo cannot stop the site from publishing. */
export function photo(path?: string | null): ImageMetadata | undefined {
  if (!path) return;
  const found = photos[path] ?? photos[decodeURI(path)];
  if (!found) console.warn(`Photo not found, skipped: ${path}`);
  return found?.default;
}

export async function allPieces(): Promise<Piece[]> {
  const list = await getCollection('pieces', (p) => !p.data.hidden);
  return list.sort((a, b) => a.data.order - b.data.order || a.data.name.localeCompare(b.data.name));
}

export const digits = (s: string) => s.replace(/\D/g, '');
