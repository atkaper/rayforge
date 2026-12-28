/*
 * Default runtime feature flags for the Rayforge website and shared header.
 *
 * A deployment can replace this file (for example with a Kubernetes ConfigMap)
 * to switch flags without rebuilding the site. Disabled navigation items are
 * hidden before first paint by site-header.css.
 */
window.RAYFORGE_FEATURE_FLAGS = Object.assign(
  {
    shopMenu: true,
  },
  window.RAYFORGE_FEATURE_FLAGS || {},
);
