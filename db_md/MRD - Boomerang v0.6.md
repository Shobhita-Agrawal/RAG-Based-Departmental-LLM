| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## MARKETING REQUIREMENTS DOCUMENT

| Product Overview.......................................................................................................................................................3   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Product Positioning.....................................................................................................................................................3  |
| North Star Statement..............................................................................................................................................3        |
| Product Description ................................................................................................................................................3      |
| Cost Target &Pricing...............................................................................................................................................3       |
| Desired Schedule ....................................................................................................................................................3     |
| Launch SKUs &Variants ..........................................................................................................................................4          |
| Product Requirements................................................................................................................................................5      |
| Compatibility Requirements....................................................................................................................................5            |
| Motherboard Form Factor Compatibility .............................................................................................................5                       |
| Dimensional Compatibility...................................................................................................................................5              |
| Drive Bay Compatibility .......................................................................................................................................5           |
| PCI Compatibility.................................................................................................................................................5        |
| Radiator Compatibility.........................................................................................................................................6           |
| Fan Compatibility ................................................................................................................................................6        |
| Feature Requirements.............................................................................................................................................7         |
| Dimensional Requirements..................................................................................................................................7                |
| Material Requirements........................................................................................................................................8             |
| Color Requirements.............................................................................................................................................8           |
| Fan Configuration................................................................................................................................................8         |
| LED Feature Requirements..................................................................................................................................8                |
| Fan Control Requirements...................................................................................................................................8               |
| Front I/O Panel Requirements...........................................................................................................................10                  |
| Cable Routing Requirements .............................................................................................................................10                 |
| PSU Shroud Requirements.................................................................................................................................10                 |
| Dust Filter Requirements...................................................................................................................................11              |
| Miscellaneous Requirements.............................................................................................................................11                  |
| iCUE-Specific Hardware Requirements...............................................................................................................12                       |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

<!-- image -->

| Date      |   Rev | Init   | Changes                                                                                                                                                                                                                        |
|-----------|-------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7/11/2024 |   0.1 | MW     | Initial Draft                                                                                                                                                                                                                  |
| 7/23/2024 |   0.2 | MW     | Added requirements for UV Print                                                                                                                                                                                                |
| 7/30/2024 |   0.3 | MW     | Added requirements for top panels, side panels. Removable I/O should be reconfigurable, by default should come preinstalled on front bottom of chassis. Added request for multi-GPU support. Front Panel back lit ORIGIN logo. |
| 8/30/2024 |   0.4 | MW     | Added the requirement to support Project Corusant.                                                                                                                                                                             |
| 9/3/2024  |   0.5 | MW     | Removed the requirement for 140mm and 200mm fan support for the front and 140mm fan support on the side and rear.                                                                                                              |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Product Overview

'Boomerang' is ORIGIN PC take on Project 'Savareen'. Internally 'Boomerang' will match 'Savareen' design and look. 'Boomerang' will be a re-skin of the 'Savareen' chassis adding an exclusive OPC design to the 'Savareen' core chassis.

## Product Positioning

## North Star Statement

Better than the 5000D Airflow in every way.

## Product Description

Standard ATX case with a PSU shroud, fantastic airflow, and attention to detail. Minimalist ID that compliments the Obsidian inspired 4000, 5000, &amp; 7000 series.

## Cost Target &amp; Pricing

| Model    | Target Cost MIC   | Target Cost MIT   | Target MSRP   | Target Margin   |
|----------|-------------------|-------------------|---------------|-----------------|
| Black    |                   |                   |               |                 |
| Gunmetal |                   |                   |               |                 |

## Desired Schedule

| Event/Review         | Date                |
|----------------------|---------------------|
| Tooling Start        | 10/18/2024          |
| Tooling 1            | 11/27/2024          |
| T1 Review            | 12/3/2024           |
| Tooling 2            | 12/11/2024          |
| T2 Review            | 12/17/2024          |
| Tooling Final        | 12/30/2025          |
| Tooling Final Review | 1/8/2025            |
| PVT                  | 1/18/2025-1/21/2025 |
| OOBE                 | 2/14/2025           |
| MP                   | 3/5/2025            |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Launch SKUs &amp; Variants

| Type              | Regions   | Notes         |
|-------------------|-----------|---------------|
| Retail (Black)    | NA        | OPC exclusive |
| Retail (Gunmetal) | NA        | OPC exclusive |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Product Requirements

## Compatibility Requirements

Please specify all the compatibility needs for the product. What does it need to support?

## Motherboard Form Factor Compatibility

| ATX     | Full E-ATX (305mmx330mm)   | Enthusiast E-ATX (305mm x 277mm)   | Micro ATX   | Mini ITX   |
|---------|----------------------------|------------------------------------|-------------|------------|
| Yes     | No                         | Yes                                | Yes         | Yes        |
| Notes : |                            |                                    |             |            |

## Dimensional Compatibility

| Size              | Quantity   | Comments   |
|-------------------|------------|------------|
| PSU Length        | ≥250mm     |            |
| GPU Length        | ≥400mm     |            |
| Max Cooler Height | ≥170mm     |            |
| Cable Routing     | ≥30mm      |            |

## Drive Bay Compatibility

| Size   |   Quantity | Tool Free?   | Comments                      |
|--------|------------|--------------|-------------------------------|
| 5.25"  |          0 | 0            |                               |
| 3.5"   |          1 | No           | Removable HDDTray; Expandable |
| 2.5"   |          4 | No           |                               |

## PCI Compatibility

|                               |   Quantity | Comments                                         |
|-------------------------------|------------|--------------------------------------------------|
| Full-Size PCI Expansion Slots |          7 | PCIE Slots should be rotatable like LANCOOL 216. |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Radiator Compatibility

60mm requirement comes from AIO radiator (≤27mm) plus single fan (≤30mm) for a total of 57mm required. SINGLE SET OF FANS

80mm requirement comes from AIO radiator (≤27mm) plus two fans (≤25mm each) for a total of 77mm required. PUSH/PULL

## Boomerang will follow the same requirements as Savareen.

| Radiators        | Amount/Location               | Comments                                                 |
|------------------|-------------------------------|----------------------------------------------------------|
| Reservoir / Pump | No Special Mounting Locations |                                                          |
| 480mm - 60mm     | NOT SUPPORTED                 |                                                          |
| 420mm - 60mm     | Top                           | Does not need to be concurrent with any other radiators. |
| 360mm - 60mm     | Front/Top/Side                | x2 concurrent mounted in any position.                   |
| 280mm - 60mm     | Front/Top/Side                | x2 concurrent mounted in any position.                   |
| 240mm - 60mm     | Front/Top/Side                | x2 concurrent mounted in any position.                   |
| 480mm - 80mm     | NOT SUPPORTED                 |                                                          |
| 420mm - 80mm     | NOT SUPPORTED                 |                                                          |
| 360mm - 80mm     | Front/Top/Side                |                                                          |
| 280mm - 80mm     | Front/Top/Side                |                                                          |
| 240mm - 80mm     | Front/Top/Side                |                                                          |
| 140mm - 80mm     | Front/Top/Side                |                                                          |
| 120mm - 80mm     | Front/Top/Side /Rear          |                                                          |

## Fan Compatibility

| Location   | Quantity   | Comments                     |
|------------|------------|------------------------------|
| Front      | 3x 120mm   | InfiniRail; Removable Mounts |
| Top        | 3x 120mm   | InfiniRail; Removable Mounts |
| Bottom     | None       |                              |
| Side       | 3x 120mm   |                              |
| Rear       | 1x 120mm   | Slotted w/ Slider if Space   |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Feature Requirements

What features do we want in the product?

## Customizations for Claws

| Color            | Pantone Reference   | Comments   |
|------------------|---------------------|------------|
| Black            |                     |            |
| Red              | 1797                |            |
| Gunmetal         |                     |            |
| Brushed Aluminum |                     |            |
| Pink             | 213 C               |            |
| Yellow           | 109 C               |            |

## Dimensional Requirements

| Chassis Dimensions   | Max Requirement   | Comments                       |
|----------------------|-------------------|--------------------------------|
| Height               | 534mm             | Minimize for max container qty |
| Length               | 557mm             | Minimize for max container qty |
| Width                | 250mm             | Minimize for max container qty |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Material Requirements

|             | Requirement            | Comments                                                                                                        |
|-------------|------------------------|-----------------------------------------------------------------------------------------------------------------|
| Chassis     | Steel & Plastic        |                                                                                                                 |
| Side Panels | Tempered Glass & Steel | 2x screw points; knurled thumbscrew with PH2head. Will need to support Crousant                                 |
| Top Panel   | Steel                  |                                                                                                                 |
| PSU Shroud  | Steel                  | Removable (Like Kessel                                                                                          |
| Front Panel | Steel                  | Support for fans or the option for Project Crousant. Crousant will be an accessory and shipped directly to DUL. |
| Back Panel  | Steel                  |                                                                                                                 |
| Claws       | Steel                  | ORIGIN Text on front left. Removable with screws and customizable (colors)                                      |

## Color Requirements

|                   | Requirement   | Comments   |
|-------------------|---------------|------------|
| Black Interior    | Black SKU     |            |
| Gunmetal Interior | Black SKU     |            |

## Fan Configuration

|       |   Requirement | Comments   |
|-------|---------------|------------|
| 120mm |             0 |            |
| 140mm |             0 |            |

## LED Feature Requirements

|                   | Requirement   | Comments                                                        |
|-------------------|---------------|-----------------------------------------------------------------|
| HDDActivity Color | None          |                                                                 |
| Fan Color         | None          |                                                                 |
| Power LED         | White         |                                                                 |
| LED on/off        | No            |                                                                 |
| LED Strips        | No            | Ability to mount LED strip under case, for under glow lighting. |

## Fan Control Requirements

| Codename    | Product     | Author    | Revision   | Date      |
|-------------|-------------|-----------|------------|-----------|
| Boomerang   | FRAME 5000D | Mike Wall | 0.6        | 7/11/2024 |
|             | Requirement | Comments  | Comments   | Comments  |
| Fan Control | No          | None      |            |           |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Front I/O Panel Requirements

|                        | Requirement        | Comments                                                                                           |
|------------------------|--------------------|----------------------------------------------------------------------------------------------------|
| Mounting Location      | Bottom of the Case | Should be easily accessible while sitting on a desk.                                               |
| USB 3.2 (Type A Gen 1) | 4                  | Make plastic on inside of USB port ORIGIN Red, explore cleaner implementations without folded edge |
| USB 3.2 (Type CGen 2)  | 1                  | Make plastic on inside of USB port ORIGIN Red, explore cleaner implementations without folded edge |
| Headphone Jack         | 1                  | Combined 3.5mm headphone/microphone jack                                                           |
| Microphone Jack        | 1                  | Combined 3.5mm headphone/microphone jack                                                           |
| Power Button           | 1                  | Combined plug for FPIO w/adapter                                                                   |
| Reset Button           | 0                  | Combined plug for FPIO w/adapter                                                                   |

## Cable Routing Requirements

|                                | Requirement   | Comments                                                                                                  |
|--------------------------------|---------------|-----------------------------------------------------------------------------------------------------------|
| Built in Tie downs             | Yes           | Hidden so they are not visible from the inside of the case, only visible when right side panel is removed |
| Built in Cable Routing Feature | Yes           | RapidRoute 2.0; 3x hook & loop straps with CORSAIR logo at minimum.                                       |
| Rear I/O Cable Mgmt Punches    | Yes           | Should have one strap and several cable punches to manage cables that come out the back of PC.            |

## PSU Shroud Requirements

|                        | Requirement        | Comments                                                                      |
|------------------------|--------------------|-------------------------------------------------------------------------------|
| PSU Shroud             | Yes                | Vented; Removable Top                                                         |
| PSU Offset             | Yes                | Push PSU as far into PSU Shroud as possible. Do not center on back ID lineup. |
| PSUShroud Construction | Part of Side-Panel | Make PSU Shroud spare bottom piece a la Kessel EVT1.                          |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Dust Filter Requirements

|              | Requirement        | Comments   |
|--------------|--------------------|------------|
| Dust Filters | Front + PSU + Side | Removable  |

## Miscellaneous Requirements

|                                 | Requirement   | Comments                                                                                                                    |
|---------------------------------|---------------|-----------------------------------------------------------------------------------------------------------------------------|
| STEALTH Motherboard Support     | Yes           | Should support the stealth-type motherboards with connectors on the rear of the board.                                      |
| Side Cover Plate                | Yes           | Pre-Installed; Same as Kessel                                                                                               |
| French Toast External Expansion | 1x Port       | Should have slot for hook/screw for a receptacle to fit.                                                                    |
| Front Panel Reconfigurability   | Yes           | Should be able to go between a mesh/airflow and a glass/fishbowl. Front panel should also support back lit ORIGIN logo.     |
| LINK Controller Position        | Yes           | Should have a dedicated location for a LINK Controller to be mounted.                                                       |
| LINK Loupes                     | Yes           | Should have LINK loupes throughout the case to make routing the thicker gauge LINK cable easier. Minimum rear fan and roof. |
| Front I/O Modularity            | Yes           | Front I/O Panel should be removable. By default, should be place on the front bottom of case.                               |
| Top Panel Reconfigurability     | Yes           | Should be able to go between mesh/airflow and glass/fishbowl.                                                               |
| Multi-GPU Support               | No            | Should be able to support 2 GPUs.                                                                                           |
| Side Panel Reconfigurability    | Yes           | Should be able to support both glass and solid panels                                                                       |

## Accessory Requirements

| Accessory Box         |   Requirement | Comments                                            |
|-----------------------|---------------|-----------------------------------------------------|
| MBD/HDD Screws        |            18 | Black for Black SKU; Silver for White SKU           |
| Washers               |             0 |                                                     |
| QuikTurn Fan Screws   |            16 | Color-Matched to SKU                                |
| SSD Screws            |            12 | Screw from Sides                                    |
| Motherboard Standoffs |             1 | Include center alignment pin; rest are preinstalled |
| Cable Ties            |            12 | Color-Matched to SKU                                |
| FPANEL Adapter        |             1 | Color-Matched to SKU                                |

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## iCUE-Specific Hardware Requirements None.

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Requirements for Customization

- • UV Print on glass

- o Front panel

- ▪ Partial or full print

- o Left Side Glass Panel

- ▪ Partial or full print

## Performance Requirements

## Test Platform

## System Platform:

- •

Motherboard:  Bench Available

- • CPU:

Intel Core i9-13700k

- • CPU Cooler:

'Suramar' Tower Air Cooler

- • GPU/'s:

TBD

- • Memory:

TBD

- • PSU: TBD

## Required Tests

- 1. CPU Torture
- a. Shipping Fan Config
- b. Shipping Fan Config - 36 dBa Normalized
- c. Standardized Fan Config (3x AF120 ELITE @ 100%)
- 2. GPU Torture
- a. Shipping Fan Config
- b. Shipping Fan Config - 36 dBa Normalized
- c. Standardized Fan Config (3x AF120 ELITE @ 100%)

## 3. 3DMark

- a. Shipping Fan Config
- b. Shipping Fan Config - 36 dBa Normalized
- c. Standardized Fan Config (3x AF120 ELITE @ 100%)

## Competitive Comparisons

- 1. NZXT H7 Flow
- 2. Lian Li Lancool II
- 3. Hyte Y40
- 4. Fractal Design NORTH

## ID Requirements

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

Refer to CMF.

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Packaging Engineering Requirements

## Packaging Style and Size

Needs to follow new branding guidelines.

## New User Serviceable Parts for Replacement/Accessory Sales

- · TBD

## Box Contents

- · Retail Box
- o Brown Box (WW/CN)
- · Case
- · Accessory Box
- · Warranty Leaflet

| Codename   | Product     | Author    |   Revision | Date      |
|------------|-------------|-----------|------------|-----------|
| Boomerang  | FRAME 5000D | Mike Wall |        0.6 | 7/11/2024 |

## Example Packaging