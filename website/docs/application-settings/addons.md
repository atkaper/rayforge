---
description:
  "Install and manage add-ons in Rayforge. Extend functionality with community-built plugins for
  your laser cutting workflow."
---

# Addons

![Addons Settings](/screenshots/app-settings-addons.webp)

The Addons page shows installed extension addons and allows you to manage them.

## Overview

Addons are extensions that add functionality to Rayforge. They can provide:

- New operations
- Import/export filters
- Machine drivers
- UI enhancements
- Material libraries

## Online Services

The **Enable external addon services** setting controls access to the online registry, remote
installation, and Gumroad and Patreon license services. When disabled, built-in and already
installed local addons remain available, but Rayforge makes no external addon-service requests.

## Installed Addons

The addon list shows all installed addons with:

- **Name**: The addon's display name
- **Version**: Current installed version
- **Description**: Brief description of functionality
- **Status**: Whether enabled or disabled
- **Enable switch**: Turn the addon on or off

## Built-in Addons

Rayforge ships with built-in addons already installed. They appear in the Installed Addons list with
a built-in icon and do not need to be downloaded or installed. Built-in addons cannot be
uninstalled, but you can enable or disable them with the switch on their row.

Some addons require another addon. If a required addon is disabled, enabling the addon opens an
**Enable Dependencies?** dialog that lists the missing addons; choose **Enable All** to enable the
addon together with its requirements.

## Addon Details

![Addon Detail View](/screenshots/app-settings-addons-detail.webp)

Click an addon row — in the installed addons list or in the Addon Registry dialog — to open its
detail view. The detail view shows:

- **Screenshots**: A swipeable gallery, when the addon's author provides screenshots
- **Description**: A longer description of what the addon does, with Markdown formatting
- **Author, version, and license**
- A link to the addon's repository
- The **Install**, **Update**, or **Unlock** action, depending on the addon's state

Screenshots and the long description are loaded from the online registry. When external addon
services are disabled or the registry cannot be reached, the detail view still shows the addon's
local information.

## Managing Addons

### Enabling and Disabling Addons

Each installed addon row has a switch on the right. Turn it on to enable the addon and off to
disable it. Changes take effect immediately. If the addon requires disabled dependencies, confirm
the **Enable Dependencies?** prompt with **Enable All**.

### Installing Addons

Built-in addons are already installed; skip this section for them.

1. Open the **Addons** page in Application Settings
2. Click **Install New Addon...**
3. In the **Addon Registry** dialog, browse the available addons. Click an addon row to open its
   detail view, or click **Install** on its row
4. Confirm the installation (community addons show a trust warning)
5. Wait for the installation to complete; the addon appears in the Installed Addons list

To install an addon that is not in the registry, click **Install from URL...**, enter the Git
repository URL in the **Manual Install** dialog, and click **Install**.

Installing from the registry or a remote URL requires **Enable external addon services**. When
external services are disabled, built-in and locally installed addons remain available.

### Updating Addons

When updates are available, an indicator appears in the Addon Registry dialog. Click **Update** to
install available updates.

### Removing Addons

1. Find the addon in the Installed Addons list
2. Click the uninstall button on its row
3. Confirm the removal by clicking **Uninstall**

Built-in addons cannot be uninstalled; disable them with the switch instead.

<!-- prettier-ignore-start -->
:::warning
Removing an addon may affect documents that use its features.
:::
<!-- prettier-ignore-end -->

## Community Addons

Addons that were not created by the Rayforge team are marked as community addons with a dedicated
icon in the addon lists.

When you install a community addon, a confirmation dialog explains that the addon is not provided by
Rayforge itself and shows a link to the addon's repository. Open the link in your browser to review
the code and its author before continuing.

<!-- prettier-ignore-start -->
:::warning
Addons run with the same access to your computer and your files as Rayforge itself. Only install
community addons if you trust their authors.
:::
<!-- prettier-ignore-end -->

## Addon Sources

Addons can be installed from:

- **Repositories**: Git repositories containing addons
- **Official registry**: Curated addons from the Rayforge team

## Related Topics

- [AI Workpiece Generator](../addons/ai-workpiece-generator.md) - Generate designs from text prompts
- [Machines](machines) - Machine configuration
- [Materials](materials) - Material libraries
- [Recipes](recipes) - Operation recipes
