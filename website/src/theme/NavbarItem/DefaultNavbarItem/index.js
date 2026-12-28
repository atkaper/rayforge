import React from 'react';
import DefaultNavbarItem from '@theme-original/NavbarItem/DefaultNavbarItem';
import {translate} from '@docusaurus/Translate';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import siteNav from '../../../../static/site-nav.json';
import {localizedItemLabel} from '../../../../static/site-header.js';
import styles from './styles.module.css';

export default function NavbarItemWrapper(props) {
  const {i18n} = useDocusaurusContext();

  if (props.type === 'localeDropdown' || props.type === 'search') {
    return <DefaultNavbarItem {...props} />;
  }
  // The shop is a separate app on the same origin. A plain anchor makes the
  // browser navigate to it; a Docusaurus Link would be handled by the
  // client-side router and show the website's 404 page instead.
  if (props.shop) {
    const shopItem =
      (siteNav.left || []).find((item) => item.shop) || {label: props.label};
    const label = localizedItemLabel(shopItem, i18n.currentLocale);
    const feature = props.feature || shopItem.feature || 'shopMenu';
    let href = props.href || '/shop/';
    if (i18n.currentLocale && i18n.currentLocale !== i18n.defaultLocale) {
      const separator = href.includes('?') ? '&' : '?';
      const shopLocale =
        (siteNav.locales || []).find(
          (entry) => entry.code === i18n.currentLocale,
        )?.shop || i18n.currentLocale.replace(/-/g, '_');
      href = `${href}${separator}locale=${encodeURIComponent(shopLocale)}`;
    }
    if (props.mobile) {
      return (
        <li
          className="menu__list-item"
          data-rfh-shop="true"
          data-rfh-feature={feature}
        >
          <a
            href={href}
            className="menu__link"
            data-rfh-shop="true"
            data-rfh-feature={feature}
          >
            {label}
          </a>
        </li>
      );
    }
    return (
      <a
        href={href}
        className="navbar__item navbar__link"
        data-rfh-shop="true"
        data-rfh-feature={feature}
      >
        {label}
      </a>
    );
  }
  if (props.label === 'Patreon') {
    if (props.mobile) {
      return (
        <li className="menu__list-item">
          <a
            href="https://www.patreon.com/c/knipknap"
            target="_blank"
            rel="noopener noreferrer"
            className="menu__link"
          >
            {translate({
              id: 'navbar.patreon.link',
              message: 'Become a Patron',
              description: 'Patreon link in mobile navbar',
            })}
          </a>
        </li>
      );
    }
    return (
      <a
        href="https://www.patreon.com/c/knipknap"
        target="_blank"
        rel="noopener noreferrer"
        className={styles.patreonLink}
      >
        <img
          src="https://c5.patreon.com/external/logo/become_a_patron_button.png"
          alt="Become a Patron"
          className={styles.patreonImg}
        />
      </a>
    );
  }
  return <DefaultNavbarItem {...props} />;
}
