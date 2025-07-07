<!-- image -->

## PRODUCT REQUIREMENTS DOCUMENT

## Ringtail

<!-- image -->

Corsair Proprietary and Confidential

© 2023 Corsair Memory, Inc.

This document and its contents are proprietary to Corsair Memory, Inc. and are intended for the sole purpose of evaluation by the recipient in order to respond to a Request for Proposal.  Corsair does not grant the right to copy this document in its entirety or any excerpt except as needed to evaluate the requirements and provide a response. Permission to share requirements with subcontractors must be requested from Corsair and may be granted only at its discretion.

## 1 Table of Contents

| 1 Table of Contents.......................................................................................................................2          | 1 Table of Contents.......................................................................................................................2          |    |
|------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|----|
| 2 Revision History .........................................................................................................................3        | 2 Revision History .........................................................................................................................3        |    |
| 3 Marketing Requirements............................................................................................................4                | 3 Marketing Requirements............................................................................................................4                |    |
| 4 Product Regions.........................................................................................................................4          | 4 Product Regions.........................................................................................................................4          |    |
| 5 Required Features .....................................................................................................................4           | 5 Required Features .....................................................................................................................4           |    |
| 6 Platform Definition......................................................................................................................6         | 6 Platform Definition......................................................................................................................6         |    |
| 7 CMF & ID Requirements............................................................................................................6                 | 7 CMF & ID Requirements............................................................................................................6                 |    |
| 7.1 Ringtail Visual Example..............................................................................................................            | 7.1 Ringtail Visual Example..............................................................................................................            | 6  |
| 7.2 CMF............................................................................................................................................. | 7.2 CMF............................................................................................................................................. | 6  |
| 8 Mechanical Overview.................................................................................................................9              | 8 Mechanical Overview.................................................................................................................9              |    |
| 8.1 Dimensions .................................................................................................................................     | 8.1 Dimensions .................................................................................................................................     | 9  |
| 8.2 Vo lum e & Weight ........................................................................................................................       | 8.2 Vo lum e & Weight ........................................................................................................................       | 9  |
| 9 Software & Firmware Requirements..........................................................................................9                        | 9 Software & Firmware Requirements..........................................................................................9                        |    |
| 10Out-of-Box Experience & Packaging Requirements...............................................................10                                    | 10Out-of-Box Experience & Packaging Requirements...............................................................10                                    |    |
| 11Regulatory Compliance............................................................................................................10                | 11Regulatory Compliance............................................................................................................10                |    |
| 12RELIABILITY AND TEST SPECIFICATIONS.........................................................................10                                     | 12RELIABILITY AND TEST SPECIFICATIONS.........................................................................10                                     |    |
| 12.1                                                                                                                                                 | Qualification Test..................................................................................................................                 | 11 |
| 12.2                                                                                                                                                 | Environmental Test ..............................................................................................................                    | 11 |
| 12.3                                                                                                                                                 | Reliability test specification..................................................................................................                     | 11 |

Product Requirements Document

' Ringtail '

## 2 Revision History

Rev.

Description

Date

0.1



Preliminary version based on MRD 0.5

2025/6/5

|   Rev. | Description                            | Date     |
|--------|----------------------------------------|----------|
|    0.1 |  Preliminary version based on MRD 0.5 | 2025/6/5 |

## 3 Marketing Requirements

Project Ringtail is Corsair's first compact AI -first desktop built around AMD's Ryzen AI Max+ 395 platform. Designed to meet the needs of developers, creators, and B2B integrators, it offers highperformance local AI Compute in a 4.4L form factor. The system targets Generative &amp; Edge AI applications, local inference, media workflows, and low-noise desktop environments.

## Market Opportunity:

- -AI-at-the-edge and local inference are displacing reliance on cloud infrastructure.
- - Rising costs of cloud GPUs have created demand for personal, high-memory AI systems.
- - Competitors include Apple Mac Studio, GMK EVO-X2, HP ZBook Ultra, Framework Desktop, and emerging Copilot+ PCs.
- - Ringtail sits uniquely at the intersection of pro-level performance and compact desktop reliability.

## 4 Product Regions

## Region

| United States                  | Yes   |
|--------------------------------|-------|
| Canada                         | Yes   |
| UK & EU                        | Yes   |
| Denmark                        | Yes   |
| Finland                        | Yes   |
| Norway                         | Yes   |
| Sweden                         | Yes   |
| France                         | Yes   |
| Germany                        | Yes   |
| Italy                          | Yes   |
| Spain                          | Yes   |
| Kingdom of Saudia Arabia - KSA | Yes   |
| United Arab Emirates - UAE     | Yes   |
| Hong Kong                      | Yes   |
| Japan                          | Yes   |
| Singapore                      | Yes   |

## 5 Required Features

System Definition

| Component   | Spec                                                                                              |
|-------------|---------------------------------------------------------------------------------------------------|
| CPU         | AMD Ryzen AI Max+ 395 (Strix Halo), 16C/32T Zen 5 (Base Clock 3GHz, Max Boost Clock up to 5.1GHz) |
| GPU         | Integrated 8060S RDNA 3.5 with 40 CUs, shared 128GB Unified Memory                                |
| NPU         | Dual XDNA 2, 50+ TOPS (INT8), Copilot+ class compliant                                            |
| Memory      | 128GB Unified LPDDR5X-8000, with 96GB addressable to GPU                                          |
| Storage     | 2TB+2TB (4TB total) PCIe Gen4 SSD (Dual M.2 2280 PCIe Gen4 slots, up to 8TB combined)             |
| Networking  | Qualcomm RZ717 Wi-Fi 7, Bluetooth 5.4, 2.5GbE LAN                                                 |
| Form Factor | ≤ 5L Custom Chassis (low -noise active cooling)                                                   |
| Front I/O   | 2x USB4, 1x USB-A 10Gbps, 1x Combo Audio Jack                                                     |
| OS          | Windows 11 Pro                                                                                    |

## Component Spec

| CPU         | AMD Ryzen AI Max+ 395 (Strix Halo), 16C/32T Zen 5 (Base Clock 3GHz, Max Boost Clock up to 5.1GHz)   |
|-------------|-----------------------------------------------------------------------------------------------------|
| GPU         | Integrated 8060S RDNA 3.5 with 40 CUs,                                                              |
| NPU         | Dual XDNA 2, 50+ TOPS (INT8),                                                                       |
| Memory      | 128GB Unified LPDDR5X-8000, with                                                                    |
| Storage     | combined)                                                                                           |
| Networking  | Qualcomm RZ717 Wi-Fi 7, Bluetooth 5.4, 2.5GbE LAN                                                   |
| Form Factor | ≤ 5L Custom Chassis (low -noise active cooling)                                                     |
| Front I/O   | 2x USB4, 1x USB-A 10Gbps, 1x Combo Audio Jack                                                       |
| OS          | Windows 11 Pro                                                                                      |

## Component Spec

| CPU AMD Ryzen AI                                                      | 385 (Strix Halo), 8C/16T Zen 5 (Base Clock 3.6GHz, Max Boost Clock up to 5GHz)   |
|-----------------------------------------------------------------------|----------------------------------------------------------------------------------|
| GPU                                                                   | Integrated 8050S RDNA 3.5 with 32 CUs,                                           |
| NPU                                                                   | Dual XDNA 2, 50+ TOPS (INT8),                                                    |
| Memory                                                                | 64GB Unified LPDDR5X-8000, with                                                  |
| 1TB PCIe Gen4 SSD (Dual M.2 2280 PCIe Gen4 slots, up to 8TB combined) | Storage                                                                          |
| Networking                                                            | Qualcomm RZ717 Wi-Fi 7, Bluetooth 5.4, 2.5GbE LAN                                |
| Form Factor                                                           | ≤ 5L Custom Chassis (low -noise active cooling)                                  |
| Front I/O                                                             | 2x USB4, 1x USB-A 10Gbps,                                                        |

| Component   | Spec           |
|-------------|----------------|
| OS          | Windows 11 Pro |

## 6 Platform Definition

| Platform ID   | Class   | Chiplet SoC Architecture          |
|---------------|---------|-----------------------------------|
| RT-A395       | AI Halo | Zen 5 CPU + RDNA 3.5 + XDNA 2 NPU |
| RT-A385       | AI Halo | Zen 5 CPU + RDNA 3.5 + XDNA 2 NPU |

## 7 CMF &amp; ID Requirements

## 7.1 Ringtail Visual Example

<!-- image -->

## 7.2 CMF

Please follow the document below

- · Ringtail\_CMF PartsPlan\_xxx
- · Ringtail\_CMFTextureSpec\_xxx
- · Ringtail\_CMF PartsPlan\_[MASTER]\_xxx

<!-- image -->

## RINGTAIL

Parts List

| No   | Part Name                             | Material   | Color                | Texture                | Finish                                                                 | Artwork                                          | Remark                                                                            |
|------|---------------------------------------|------------|----------------------|------------------------|------------------------------------------------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------|
|      | Front Panel                           | PC ABS     | Pantone Black        | Hairline brushed       | Painted / UV Printed Logo Pantone 429c UV Printed Pattern Pantone 7540 | UV printed pattern UV printed Corsair Sails Logo | See texture spec document Texture t0 match existing part                          |
|      | Power button Performance button panel | Mylar      | Transparent PC       | Gloss                  | Pad Printed Icons Pantone 429c                                         | Pad printed icons                                | See texture spec document As existing part                                        |
| 2a   | Power Button Surface                  | Metal AL   | Meteorite (Anodized) | Radial Brushed         | B-Blast Radial Brushed                                                 |                                                  | As existing See CRSR // Meteorite Aluminum 03 part                                |
| 2b   | Performance Button                    | PC         | Transparent          | As existing            | Painted                                                                |                                                  | See texture spec document As existing part                                        |
|      | Main Body                             | Metal AL   | Meteorite (Anodized) | Medium Sandblast (100) | B-Blast Mirror - Like laser engraving                                  | Corsair Ai graphic                               | See texture spec document Indents to be removed See CRSR // Meteorite Aluminum 03 |
|      | Thumb Screws [Not pictured]           | Metal      | Pantone Black        | As existing            | As existing                                                            |                                                  | To use small thumb screws rather than panhead Phillips screws                     |
|      | Back Panel                            | PC ABS     | Pantone Black        | VDI 30                 | Painted                                                                |                                                  | As existing part                                                                  |
|      | Feet                                  | Rubber     | Black                | As existing            | As existing                                                            |                                                  |                                                                                   |

<!-- image -->

## 8 Mechanical Overview

## 8.1 Dimensions

The dimensions of Ringtail should be:

-  97.5mm (W) x 188.4mm (D) x 248.5mm (H)

aster Style(+)

<!-- image -->

## 8.2 Vo lum e &amp; Weight

Volume ≤ 4.6 liter Weight ≤ 3 Kg

## 9 Software &amp; Firmware Requirements

- -Refer to the FSRD for the latest Software and Firmware requirements located in Teams \Systems Core Team\Project Ringtail\Files\FSRD

## 10 Out-of-Box Experience &amp; Packaging Requirements

- · Included: Ringtail unit, power cable
- · Out-of-box includes system + Corsair setup walkthrough
- · Drivers and AI tools pre-installed via desktop link to Corsair AI Software Stack (Ollama, OpenWebUI, Whisper, etc)
- · BIOS pre-configured for 24/7 uptime and thermal performance
- · OS Setup: AI Software with selectable installation, no bloatware
- · Documentation: QR code to digital QSG, Corsair support portal access

## 11 Regulatory Compliance

All parts must meet RoHS, REACH, CP65, Conflict Minerals and flammability requirement.

| Environment   | California     | Proposition 65                                    | ODM shall evaluate RoHS, CP65 and REACH through their sourcing team                                                    |
|---------------|----------------|---------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| United States | Proposition 65 | list Directive                                    | and compliance team, make sure their suppliers can meet environment requirement, and then complete Corsair Doc formats |
| EU            | CE RoHS        | 2011/65/EU with delegated Directive (EU) 2015/863 | as PVT deliverables                                                                                                    |
|               | WEEE           | 2012/19/EU                                        |                                                                                                                        |
|               | REACH          | 1907/2006/EC (REACH and SVHC                      | required upload onto ShareFile.                                                                                        |
| China         | China RoHS     | SJ/T 11363, SJ/T 11364                            |                                                                                                                        |
| Taiwan        | Taiwan RoHS    | Section 5 "Marking of presence" of CNS15663       |                                                                                                                        |

| Corsair ESD Requirement   | Corsair ESD Requirement                 | Corsair ESD Requirement          |
|---------------------------|-----------------------------------------|----------------------------------|
| Requirement               | Discharge Voltage                       | Remark and Performance Criterion |
| Corsair                   | Air/Contact Discharge: ±15kV/ ±8KV Max. |                                  |

## 12 RELIABILITY AND TEST SPECIFICATIONS

For detailed information, please check with Corsair DQA.

## 12.1 Qualification Test

For detail information, please check with Corsair DQA.

## 12.2 Environmental Test

86 00001, Corsair Environmental Specifications.pdf -

86 00002-XX  Restricted Substance Requirements.pdf --

86 00003-XX  Packaging Requirements\_(MMDDYYYY).pdf --

86 00004-XX  Product Marketing and Documentation Requirements.pdf --

12.3 Reliability test specification (TBC)