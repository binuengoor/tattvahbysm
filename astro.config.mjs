// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// When the site moves to its own domain, change these two lines to
// 'https://tattvahbysm.com' and '/', and site_url in public/admin/config.yml.
// Search engines are told to stay away for as long as the address ends in github.io.
const site = 'https://binuengoor.github.io';
const base = '/tattvahbysm';

const at = (/** @type {string} */ path) => `${base.replace(/\/$/, '')}${path}`;

export default defineConfig({
  site,
  base,
  trailingSlash: 'always',
  integrations: [sitemap()],
  // Addresses from the old Shopify site
  redirects: {
    '/collections/all': at('/catalog/'),
    '/collections': at('/catalog/'),
    '/pages/contact': at('/contact/'),
  },
});
