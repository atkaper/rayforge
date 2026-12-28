const siteNav = require('./static/site-nav.json');

const navbarItem = (item, position) => {
  if (item.type === 'localeDropdown') {
    return { type: 'localeDropdown', position };
  }

  const entry = { label: item.label, position };

  if (item.className) {
    entry.className = item.className;
  }

  // Marks the shop app link for the plain-anchor navbar item renderer.
  if (item.shop) {
    entry.shop = true;
  }

  if (item.feature) {
    entry.feature = item.feature;
  }

  if (item.external || item.absolute) {
    entry.href = item.href;

    // Keep app routes like /shop/ unprefixed on localized pages (the shop
    // has one path, not /fr/shop/).
    if (item.absolute) {
      entry.prependBaseUrlToHref = false;
      entry.autoAddBaseUrl = false;
    }
  } else {
    entry.to = item.href;
  }

  return entry;
};

module.exports = {
  title: 'Rayforge',
  tagline:
    'Free open-source laser cutter, CNC, and knife cutting software — the LightBurn alternative for GRBL, Marlin, Ruida, Smoothieware, and xTool machines',
  url: 'https://rayforge.org',
  baseUrl: '/',
  onBrokenLinks: 'warn',
  favicon: 'images/favicon.png',

  organizationName: 'barebaric',
  projectName: 'rayforge',

  customFields: {
    latestVersion: process.env.RAYFORGE_VERSION || '0.0.0',
    isPrerelease: process.env.IS_PRERELEASE === 'true',
  },

  i18n: {
    defaultLocale: siteNav.locales[0].code,
    locales: siteNav.locales.map((locale) => locale.code),
    localeConfigs: Object.fromEntries(
      siteNav.locales.map((locale) => [locale.code, { baseUrl: locale.href }]),
    ),
  },

  future: {
    v4: {
      removeLegacyPostBuildHeadAttribute: true,
    },
    faster: true,
  },

  presets: [
    [
      '@docusaurus/preset-classic',
      {
        docs: {
          path: 'docs',
          routeBasePath: 'docs',
          sidebarPath: require.resolve('./sidebars.js'),
          editUrl: 'https://github.com/rayforge-org/rayforge/tree/main/website/',
          remarkPlugins: [require('./src/plugins/remark-affiliate')],
        },
        blog: {
          path: 'blog',
          routeBasePath: 'blog',
          blogTitle: 'Rayforge Blog',
          blogDescription: 'News, release notes, tutorials, and tips about Rayforge — free laser cutting and engraving software',
          postsPerPage: 10,
          remarkPlugins: [require('./src/plugins/remark-affiliate')],
        },
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
        sitemap: {
          changefreq: 'weekly',
          priority: 0.5,
          ignorePatterns: ['/search'],
          filename: 'sitemap.xml',
        },
      },
    ],
  ],

  plugins: [
    require('./src/plugins/sitemap-index'),
    [
      require.resolve("@easyops-cn/docusaurus-search-local"),
      {
        hashed: true,
        language: ["en", "de", "es", "fr", "pt", "zh"],
        indexBlog: true,
        indexDocs: true,
        explicitSearchResultPath: true,
      },
    ],
    [
      '@docusaurus/theme-mermaid',
      {
        mermaid: {
          theme: 'base',
          themeVariables: {
            primaryColor: '#fff3e0',
            primaryTextColor: '#e65100',
            primaryBorderColor: '#ffb74d',
            lineColor: '#5f27cd',
            secondaryColor: '#e1f5fe',
            tertiaryColor: '#f3e5f5',
            background: '#ffffff',
            mainBkg: '#fff3e0',
            secondBkg: '#fff3e0',
            nodeBkg: '#fff3e0',
            nodeBorder: '#ffb74d',
            clusterBkg: '#fff3e0',
            clusterBorder: '#ffb74d',
            titleColor: '#e65100',
          },
        },
      },
    ],
  ],

  markdown: {
    mermaid: true,
    format: 'detect',
    hooks: {
      onBrokenMarkdownLinks: 'warn',
    },
  },

  stylesheets: [
    {
      href: 'https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Open+Sans:wght@400;500;600;700&family=Roboto+Condensed:wght@600;700&display=swap',
      rel: 'stylesheet',
    },
  ],

  scripts: [],

  headTags: [
    // Load runtime feature flags before first paint so a deployment can hide
    // navigation items or point analytics at an environment-specific Umami
    // website without rebuilding the site.
    {
      tagName: 'script',
      attributes: {},
      innerHTML:
        "document.write('<script src=\"/feature-flags/flags.js?t=' + Math.floor(Date.now() / 300000) + '\"><\\/script>');",
    },
    {
      tagName: 'script',
      attributes: {},
      innerHTML:
        "(function(){var f=window.RAYFORGE_FEATURE_FLAGS||{};var r=document.documentElement;['shopMenu'].forEach(function(n){var a='data-rayforge-feature-'+n.replace(/[A-Z]/g,function(c){return '-'+c.toLowerCase();});r.setAttribute(a,f[n]===false?'false':'true');});var u=f.umami;if(!u||!u.src||!u.websiteId)return;var s=document.createElement('script');s.async=true;s.src=u.src;s.setAttribute('data-website-id',u.websiteId);if(u.domains)s.setAttribute('data-domains',u.domains);document.head.appendChild(s);})();",
    },
    // Apply the stored color theme before first paint, avoiding a light flash
    // for dark-mode visitors while the rest of the page hydrates.
    {
      tagName: 'script',
      attributes: {},
      innerHTML:
        "(function(){var t='light';try{t=window.localStorage.getItem('theme')==='dark'?'dark':'light'}catch(e){}document.documentElement.setAttribute('data-theme',t)})();",
    },
    // JSON-LD: SoftwareApplication schema
    {
      tagName: 'script',
      attributes: {
        type: 'application/ld+json',
      },
      innerHTML: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'SoftwareApplication',
        name: 'Rayforge',
        description:
          'Free open-source laser cutter, CNC, and knife cutting software for GRBL, Marlin, Ruida, Smoothieware, and xTool machines. Design, simulate, and control your machine with AI-powered tools, 3D preview, and a built-in sketcher.',
        url: 'https://rayforge.org',
        applicationCategory: 'DesignApplication',
        operatingSystem: 'Linux, Windows, macOS',
        offers: {
          '@type': 'Offer',
          price: '0',
          priceCurrency: 'USD',
        },
        author: {
          '@type': 'Organization',
          name: 'barebaric',
          url: 'https://github.com/barebaric',
        },
        screenshot: 'https://rayforge.org/screenshots/main-standard.webp',
        featureList: [
          'AI-powered design generation',
          '3D simulation and preview',
          'Parametric 2D sketcher',
          'GRBL, Marlin, Ruida, Smoothieware, and xTool support',
          'CNC and knife cutting',
          'Rotary axis support',
          'Material and recipe management',
          'Path optimization',
          'Multi-step workflows and setups',
          'Camera calibration',
        ].join(', '),
        license: 'https://github.com/rayforge-org/rayforge/blob/main/LICENSE',
        programmingLanguage: 'Python',
        installUrl: 'https://rayforge.org/docs/getting-started/installation',
      }),
    },
    // JSON-LD: Organization schema
    {
      tagName: 'script',
      attributes: {
        type: 'application/ld+json',
      },
      innerHTML: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'Organization',
        name: 'Rayforge',
        url: 'https://rayforge.org',
        logo: 'https://rayforge.org/images/icon.svg',
        sameAs: [
          'https://github.com/rayforge-org/rayforge',
          'https://discord.gg/sTHNdTtpQJ',
        ],
      }),
    },
    // JSON-LD: WebSite schema with search action
    {
      tagName: 'script',
      attributes: {
        type: 'application/ld+json',
      },
      innerHTML: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'WebSite',
        name: 'Rayforge',
        url: 'https://rayforge.org',
      }),
    },
  ],

  themeConfig: {
    metadata: [
      {
        name: 'keywords',
        content:
          'laser cutter software, laser engraving software, LightBurn alternative, free laser software, open source laser software, GRBL, Marlin, Ruida, xTool, CNC software, knife cutting software, laser cutting software, laser control software, G-code sender, Rayforge',
      },
      { name: 'author', content: 'Rayforge Contributors' },
      { name: 'robots', content: 'index, follow' },
      { property: 'og:type', content: 'website' },
      { property: 'og:site_name', content: 'Rayforge' },
      { property: 'og:image', content: 'https://rayforge.org/images/social.webp' },
      { property: 'og:image:width', content: '1280' },
      { property: 'og:image:height', content: '640' },
      { property: 'og:image:alt', content: 'Rayforge - Free Open Source Laser Cutter Software' },
      { name: 'twitter:card', content: 'summary_large_image' },
      { name: 'twitter:title', content: 'Rayforge - Free Open Source Laser Cutter Software' },
      {
        name: 'twitter:description',
        content:
          'The complete creative studio for your laser cutter, CNC router, and knife cutter. Design, simulate, and control — with AI-powered tools, 3D preview, and a built-in sketcher.',
      },
      { name: 'twitter:image', content: 'https://rayforge.org/images/social.webp' },
      { name: 'twitter:image:alt', content: 'Rayforge - Free Open Source Laser Cutter Software' },
    ],
    navbar: {
      title: siteNav.brand.title,
      logo: {
        alt: 'Rayforge Logo',
        src: siteNav.brand.logo.replace(/^\//, ''),
      },
      items: [
        ...siteNav.left.map((item) => navbarItem(item, 'left')),
        ...siteNav.right.map((item) => navbarItem(item, 'right')),
      ],
    },
    footer: {
      style: 'dark',
      copyright: `Copyright © ${new Date().getFullYear()} Rayforge Contributors`,
    },
  },
};
