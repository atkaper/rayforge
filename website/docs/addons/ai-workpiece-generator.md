---
description:
  "Generate laser-ready designs from text descriptions using AI. The AI Workpiece Generator creates
  vector shapes from your prompts."
---

# AI Workpiece Generator

Create laser-cut designs from text descriptions using artificial intelligence.

## Overview

The AI Workpiece Generator addon lets you create designs by simply describing what you want. Type a
description like "a simple star shape" or "a gear with 8 teeth" and the AI will generate a workpiece
ready for your laser cutter.

The AI Workpiece Generator is a built-in addon: it is already installed with Rayforge and does not
need to be downloaded. It is normally enabled by default. If it is disabled or missing from the
Tools menu, enable it in Application Settings.

![AI Workpiece Generator Dialog](/screenshots/addon-ai-workpiece-generator.webp)

## Enabling the Addon

1. Open Application Settings and select **Addons**
2. Find **AI Workpiece Generator** in the Installed Addons list
3. Turn on the switch on its row
4. If the **Enable Dependencies?** dialog appears because **Sketcher** is disabled, click **Enable
   All**

The command **Generate Workpiece with AI...** then appears in the **Tools** menu.

## Requirements

Before using this addon, you need to configure an AI provider in **AI Providers** under Application
Settings. See [AI Provider](../application-settings/ai-provider.md) for setup instructions.

## Using the Generator

1. Open **Tools → Generate Workpiece with AI...**
2. Enter a description of the shape you want to create
3. Specify the dimensions in millimeters
4. Click **Generate** to create your design
5. The generated workpiece will appear on your canvas

## Tips for Best Results

- **Be specific**: "a 5-pointed star with sharp points" works better than "a star"
- **Keep it simple**: The AI works best with straightforward geometric designs
- **Specify details**: Include important details like number of teeth, corners, or symmetry
- **Use physical descriptions**: Describe the shape, not the cutting parameters

## Example Prompts

- "a simple heart shape"
- "a gear with 12 teeth"
- "a hexagon with a circular hole in the center"
- "an arrow pointing right"
- "a snowflake with 6 arms"

## Related Topics

- [AI Provider](../application-settings/ai-provider.md) - Configure AI providers
- [Sketcher](../features/sketcher/index.md) - Draw shapes manually
