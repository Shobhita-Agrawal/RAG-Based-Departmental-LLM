Systems BIOS/Software

Project Tetra BIOS/Software Requirements Brief, v0.1, 04/10/2024

<!-- image -->

## 1 Table of Contents

[0.	Table of Contents	2](.)

[1.	Revision History	4](.)

[2.	Overview	5](.)

[3.	Identifying a Vengeance a/i5X00 PC	5](.)

[4.	Universal BIOS Specification	5](.)

[4.1 BIOS Logo Graphics	5](.)

[4.2 BIOS Shortcut Keys	5](.)

[4.3 Proprietary Features	6](.)

[4.4 CORSAIR-exclusive BIOS Branch	6](.)

[4.5 Update Cadence	6](.)

[4.6 Memory Requirements	6](.)

[4.7 Resizable BAR Support	6](.)

[4.7.1 Graphics Card Resizable BAR VBIOS Update	6](.)

[4.8 Power Limits	6](.)

[4.9 Intel Adaptive Boost Technology	6](.)

[4.10 Trusted Computing	6](.)

[4.11 Power Saving Technologies	7](.)

[5.	Operating System Image Specification (Windows 11)	7](.)

[5.1 Drivers	7](.)

[5.1.1 NVIDIA Control Panels	7](.)

[5.2 iCUE	7](.)

[5.2.1 GeForce Experience	7](.)

[5.3 Windows 11 Security	7](.)

[5.4 Desktop Shortcuts	7](.)

[5.5 Taskbar	7](.)

[5.6 System Tray	8](.)

[5.7 Start Menu	8](.)

[5.7.1 Pinned to Start Menu	8](.)

[5.7.2 All Apps	8](.)

[5.8 Windows Personalization	9](.)

[5.8.1 Background	9](.)

[5.8.2 Colors	10](.)

[5.8.3 Themes	10](.)

[5.8.4 Lock Screen	11](.)

[5.9 Microsoft Edge	11](.)

[5.10 Major Windows Update Cadence	11](.)

[5.11 Update Cadence	11](.)

[6.	Cooler Specification	12](.)

[6.1 CORSAIR iCUE LINK H150i RGB	12](.)

[7.	iCUE Specification	12](.)

[7.1 Home Screen Tile	12](.)

[7.2 Dominator Titanium	12](.)

[7.3 iCUE LINK System Hub	12](.)

[7.4 CORSAIR iCUE LINK H150i RGB	12](.)

[7.5 Preloaded Profiles	12](.)

[7.5.1 Default Profile	13](.)

[7.5.2 Selectable Profiles	13](.)

## 2 Revision History

## 3 Overview

This document provides a universal, uniform specification for the software experiences of Corsair Vengeance (Project Tetra) systems. This specification covers BIOS functionality and the Windows user experience. “Tetra” is a Corsair mATX-based gaming PC.

## 4 Identifying a Vengeance a/i5X00 PC

A “Tetra” Vengeance PC is identified by reading the DMI from the motherboard. Any PN that begins with “CS-903” should appear as “VENGEANCE PC” in iCUE (see section 7).

## 5 Universal BIOS Specification

### 4.1 BIOS Logo Graphics

The BIOS graphics should all include a Corsair-specific logo in the following resolutions:

- Boot splash screen (1024x768 px)
- Loading screen (400x300 px)

[\\beast\Marketing Design Files\_ CORSAIR 2023 Brand Guide INTERNAL USE\CORSAIR Logo 2022](file:/\\beast\Marketing%20Design%20Files\_%20CORSAIR%202023%20Brand%20Guide%20INTERNAL%20USE\CORSAIR%20Logo%202022)

<!-- image -->

Figure 1 CORSAIR Vengeance BIOS Splash Screen

<!-- image -->

Figure 2 CORSAIR Vengeance Boot Screen

### 4.2 BIOS Shortcut Keys

The BIOS should use the following shortcut keys:

    - **DEL:**     - Enters BIOS.
    - **F8:**     - Enters Recovery.
    - **F11:**     - Selects boot drive.

The location for these shortcuts will not be changed. Keep board vendor’s design.

### 4.3 Proprietary Features

Motherboard proprietary features (such as ASUS Armory Crate) should be disabled and hidden.

### 4.4 CORSAIR-exclusive BIOS Branch

Motherboard BIOSs need to be a specific, separate branch from their retail counterparts. End-users should not be able to use the update functionality built into the BIOS to flash a retail BIOS to the motherboard.

### 4.5 Update Cadence

BIOS updates should be released only if at least one of the following conditions is met:

- Security fixes
- Resolving existing issues (i.e., performance problems, stability)
- Adding features deemed necessary by marketing or engineering.

These updates need to be made publicly available to end users who wish to update and must be applicable through the BIOS Update functionality of the motherboard.

BIOS updates will be reviewed on a quarterly basis for EOL’d and discontinued SKUs. After a SKU has been EOL’d for 2 years, an unencapsulated BIOS will be provided allowing customers to flash the BIOS with a retail version moving forward.

### 4.6 Memory Requirements

BIOSs should ship with XMP enabled by default.

### 4.7 Resizable BAR Support

Resizable BAR support should be available on platforms that support it and enabled by default.

#### 4.7.1 Graphics Card Resizable BAR VBIOS Update

If possible, graphics cards that can support Resizable BAR should ship with the required VBIOS installed. VBIOS updates made after launch should be provided on the website.

### 4.8 Power Limits

Each system’s CPU power limits should be configured based upon the overall cooling capacity of the system, targeting a blend of acoustics and performance. These limits should be defined in BIOS to ensure the system is able to operate safely and without overheating, and end customers **should** ***not*** **be able to override them** .

### 4.9 Intel Adaptive Boost Technology

Intel’s Adaptive Boost Technology should be disabled by default on all motherboards which support it.

### 4.10 Trusted Computing

The following trusted computing features must be enabled by default:

    - **Trusted Platform Module:**     - A TPM module must be present (PTT on Intel) and should be enabled by default.
    - **Secure Boot:**     - Secure Boot must be enabled by default.

### 4.11 Power Saving Technologies

The following power saving technologies should be enabled by default:

- Up to S5 power state
- Wake on LAN and Wake on USB should be set to “Off.”

## 6 Operating System Image Specification (Windows 11)

### 5.1 Drivers

All drivers necessary for basic functionality should be installed for the hardware itself (i.e., NVIDIA GeForce driver, Intel chipset drivers, and so on).

#### 5.1.1 NVIDIA Control Panels

The appropriate control panel for the graphics card should be installed by default.

### 5.2 iCUE

The latest version of iCUE should be included and the shortcut should be located on the top left side of the screen with the other shortcuts. iCUE application should also be present in the system tray.

#### 5.2.1 GeForce Experience

NVIDIA’s GeForce Experience software should be included, and the shortcut should be located on the top left side of the screen with the other shortcuts. The GeForce Experience application should also be present in the system tray.

### 5.3 Windows 11 Security

Some security settings in Windows 11 can have a negative impact on performance and may not be appropriate for Corsair customers.

Under Core Isolation in the Windows 11 Security app, “Memory integrity” should be disabled .

### 5.4 Desktop Shortcuts

The only shortcuts on the desktop should be:

- Recycle Bin
- Microsoft Edge
- Corsair Diagnostics
- iCUE
- GeForce Experience

### 5.5 Taskbar

The taskbar should be aligned “Center” by default.

The only shortcuts that should be pinned to the taskbar are:

- Start
- Search
- Copilot
- Desktops
- Widgets
- Chat
- File Explorer
- Microsoft Edge
- Microsoft Store
- Xbox Game Pass
- Office install

Except Xbox Game Pass, these are all the default shortcuts of Windows 11.

### 5.6 System Tray

The only applications that should be in the system tray by default are:

- Bluetooth
- Windows Security
- Microsoft Teams
- Microsoft OneDrive
    - NVIDIA Control Panel     - *(if applicable)*
    - GeForce Experience     - *(if applicable)*
- iCUE

### 5.7 Start Menu

Applications in the Windows Start Menu are separated into two sections: Pinned and All Apps.

#### 5.7.1 Pinned to Start Menu

The applications pinned to the Start Menu should be consistent with a standard Windows 11 installation, with the following additions:

    - CORSAIR Diagnostics     - *(Ultra-X)*
- CORSAIR iCUE
- <!-- image -->

Figure 3 New Corsair Diagnostics icon (left) &amp; Corsair iCUE icon (right)

#### 5.7.2 All Apps

Under “All Apps”, there should be a folder labeled “CORSAIR.” Within that folder should be the following shortcuts:

    - CORSAIR Diagnostics     - *(Ultra-X)*
- CORSAIR iCUE

### 5.8 Windows Personalization

The following specifications pertain to the subsections of the Windows 11 “Personalization” settings menu. However, unlike Windows 10, Windows 11’s “Personalization” menu also has a shortcut to allow the user to choose between six default themes under the heading “Select a theme to apply.”

The default themes available should be, in this order:

    - CORSAIR (light)     - *(details in Themes section,*     - *this is the default*     - *)*
    - CORSAIR (dark)     - *(details in Themes section)*
    - CORSAIR (high contrast)     - *(details in Themes section)*
- Windows (light)
- Windows (dark)

And whichever remaining two Windows 11 default themes are present.

#### 5.8.1 Background

Corsair Vengeance Wallpaper is available here:

[\\beast\Marketing Design Files\_ CORSAIR 2023 Brand Guide INTERNAL USE\Wallpapers 2022](file:/\\beast\Marketing%20Design%20Files\_%20CORSAIR%202023%20Brand%20Guide%20INTERNAL%20USE\Wallpapers%202022)

<!-- image -->

CORSAIR image should be selectable as the background wallpaper in addition to the defaults included with Windows 11:

    - CORSAIR (light) – A wallpaper designed to match the Windows “Light” color mode.     - (Default.)
- CORSAIR (dark) – A wallpaper designed to match the Windows “Dark” color mode.
- CORSAIR (high contrast) – A wallpaper specifically designed for accessibility and color blindness.

#### 5.8.2 Colors

The following settings should be default in the Colors tab:

    - **Choose your mode:**     - Light
    - **Transparency effects:**     - On
    - **Accent color:**     - Automatic
        - **Show accent color on Start and taskbar:**         - Off
        - **Show accent color on title bars and windows borders:**         - Off

#### 5.8.3 Themes

The following themes (per section 4.8 header) should be available with these settings:

|                                                     | CORSAIR (light)                   | CORSAIR (dark)                    | CORSAIR (high contrast)           |
|-----------------------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|
| Wallpaper                                           | Wallpaper 2022 RGB_02 (3840x2160) | Wallpaper 2022 RGB 02 (3840x2160) | Wallpaper 2022 RGB 02 (3840x2160) |
| Mode                                                | Light                             | Dark                              | Dark                              |
| Transparency effects                                | On                                | On                                | On                                |
| Accent color                                        | Automatic                         | Automatic                         | Automatic                         |
| Show accent color on Start and taskbar              | Off                               | Off                               | Off                               |
| Show accent color on title bars and windows borders | Off                               | Off                               | Off                               |

#### 5.8.4 Lock Screen

The lock screen tab should have the following settings:

<!-- image -->

*Lock screen (3840x2160 px).*

    - **Personalize your lock screen:**     - Picture
    - Picture should be set to a CORSAIR Windows lock screen image.  Artwork is available now.
        - **Get fun facts, tips, tricks, and more on your lock screen:**         - Unchecked
    - **Lock screen status:**     - None
    - **Show the lock screen background picture on the sign-in screen:**     - On

### 5.9 Microsoft Edge

If possible, Microsoft Edge’s homepage should be set to [www.corsair.com](http:/www.corsair.com) , and a bookmark for corsair.com should also be included.

### 5.10 Major Windows Update Cadence

For major Windows updates (i.e., Windows 11, 23H2, Windows 11), the update should be publicly available for at least one month before being incorporated.

### 5.11 Update Cadence

The operating system images for all CORSAIR products that are not EOL should target a bi-monthly cadence with the latest drivers, software versions, patches, and fixes. All drivers, software versions, patches, and fixes should be publicly available for at least one month before being incorporated unless otherwise specifically required (i.e., launch drivers for new graphics cards, new chipsets).

## 7 Cooler Specification

If there is an iCUE-enabled cooler present in the system, it’s out of box default is outlined in this section.

### 6.1 CORSAIR iCUE LINK H150i RGB

APPLIES TO: ALL

Needs to have Static Color lighting effect preloaded out of the box. This lighting effect is a Static Color across all LEDs on the pump cap, with the RGB value **#82beff** .

This is to ensure it has its signature lighting and proper configuration out of the box.

## 8 iCUE Specification

### 7.1 Home Screen Tile

The home screen tile should be titled as “VENGEANCE PC” and use an image to be provided at a later date.

### 7.2 Dominator Titanium

The Dominator Titanium DRAM should be running with “Enable full software control” checked by default.

Dominator Titanium hardware lighting should default to a Static Color across all LEDs on each DIMM with the RGB value **#82d2ff** . Out of the box software lighting should be the “Default” profile (see section 6.5).

### 7.3 iCUE LINK System Hub

iCUE LINK System Hub should appear in iCUE as “VENGEANCE PC”.

Default, out of the box hardware lighting should be a Static Color across all LEDs with the RGB value **#ffffff** . Out of the box software lighting should be the “Default” profile (see section 6.5).

### 7.4 CORSAIR iCUE LINK H150i RGB

No changes are required from default operation. Out of the box software lighting should be the “Default” profile (see section 6.5).