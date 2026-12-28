import React from 'react';
import clsx from 'clsx';
import { useNavbarMobileSidebar } from '@docusaurus/theme-common/internal';
import NavbarMobileSidebar from '@theme/Navbar/MobileSidebar';

/**
 * Hosts the shared header component and keeps the original Docusaurus
 * mobile sidebar (with the docs sidebar navigation) working.
 */
export default function NavbarLayout({ children }) {
  const mobileSidebar = useNavbarMobileSidebar();

  return (
    <div
      className={clsx(
        'rfh-host',
        mobileSidebar.shown && 'navbar-sidebar--show',
      )}
    >
      {children}
      <div
        role="presentation"
        className="navbar-sidebar__backdrop"
        onClick={mobileSidebar.toggle}
      />
      <NavbarMobileSidebar />
    </div>
  );
}
