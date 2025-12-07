/**
 * Site Configuration
 * Metadata dan informasi website
 */

export const siteConfig = {
  name: 'Next.js Template',
  description: 'Modern Next.js Frontend Template dengan Clean Architecture',
  url: 'https://example.com',
  author: 'MCI Team',
  links: {
    github: 'https://github.com',
  },
} as const;

export type SiteConfig = typeof siteConfig;
