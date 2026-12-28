import React, { useEffect, useMemo, useRef } from 'react';
import { useHistory, useLocation } from '@docusaurus/router';
import { useColorMode } from '@docusaurus/theme-common';
import { useNavbarMobileSidebar } from '@docusaurus/theme-common/internal';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import siteNav from '../../../../static/site-nav.json';
import {
  renderHeader,
  hydrateHeader,
  updateHeader,
} from '../../../../static/site-header.js';
import '../../../../static/site-header.css';

/**
 * The navbar bar itself is the shared Rayforge header component
 * (website/static/site-header.js). The same component is mounted by the
 * shop, so the site and the shop render one header implementation.
 *
 * The Docusaurus mobile sidebar (including the docs sidebar on mobile) and
 * the color-mode context still come from the original Navbar layout.
 */
export default function NavbarContent() {
  const location = useLocation();
  const history = useHistory();
  const { i18n } = useDocusaurusContext();
  const { colorMode, setColorMode } = useColorMode();
  const mobileSidebar = useNavbarMobileSidebar();
  const rootRef = useRef(null);
  const mobileSidebarRef = useRef(mobileSidebar);
  mobileSidebarRef.current = mobileSidebar;

  const locale = i18n.currentLocale;
  const localeBaseUrl = i18n.localeConfigs?.[locale]?.baseUrl || '/';
  const shopLocale =
    (siteNav.locales || []).find((entry) => entry.code === locale)?.shop ||
    locale.replace(/-/g, '_');

  const options = {
    host: 'site',
    standalone: false,
    pathname: location?.pathname || '/',
    locale,
    defaultLocale: i18n.defaultLocale || 'en',
    shopLocale,
    localeBaseUrl,
    showThemeToggle: true,
    mobileMenuOpen: Boolean(mobileSidebar?.shown),
  };
  const optionsRef = useRef(options);
  optionsRef.current = options;

  const initialOptions = useMemo(() => options, []);
  const initialHtml = useMemo(
    () => renderHeader(siteNav, initialOptions),
    [initialOptions],
  );

  useEffect(() => {
    const root = rootRef.current;
    if (!root) {
      return undefined;
    }

    const dispose = hydrateHeader(root, siteNav, {
      ...optionsRef.current,
      navigate: (href) => history.push(href),
      onToggleTheme: () => {
        const current =
          document.documentElement.getAttribute('data-theme') === 'dark'
            ? 'dark'
            : 'light';
        setColorMode(current === 'dark' ? 'light' : 'dark');
      },
      onToggleMobileMenu: () => mobileSidebarRef.current?.toggle?.(),
    });

    return dispose;
  }, [history, setColorMode]);

  useEffect(() => {
    const root = rootRef.current;
    if (!root) {
      return;
    }

    updateHeader(root, siteNav, {
      ...options,
      navigate: (href) => history.push(href),
    });
  }, [
    location?.pathname,
    locale,
    localeBaseUrl,
    colorMode,
    mobileSidebar?.shown,
  ]);

  return (
    <div
      ref={rootRef}
      className="rfh-root"
      dangerouslySetInnerHTML={{ __html: initialHtml }}
    />
  );
}
