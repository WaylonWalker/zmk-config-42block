# 42block and Porta John handwiring guide

42block and Porta John share the same 12-column, 4-row GPIO matrix. The [matrix overlay](config/boards/shields/42block/42block.overlay) is the electrical source of truth; Porta John includes it directly. There are 42 switches and 42 diodes. The diagrams below describe the default tap bindings in [the configured keymap](config/42block.keymap), not the shield's fallback keymap. Hold behaviors and layers are omitted.

## Matrix orientation

Top view (typing side), left to right:

```
R0  Tab C0      Q C1        W C2        E C3        R C4        T C5        Y C6        U C7        I C8        O C9        P C10       Bksp C11   
R1  Esc C0      A C1        S C2        D C3        F C4        G C5        H C6        J C7        K C8        L C9        ; C10       ' C11      
R2  Shift C0    Z C1        X C2        C C3        V C4        B C5        N C6        M C7        , C8        . C9        / C10       Hyper C11  
R3                                      GUI C3      Alt C4      Ctrl C5     Enter C6    Space C7    Shift C8                                       
```

Bottom view (turn the board over left-to-right, keeping the top edge at the top):

```
R0  Bksp C11    P C10       O C9        I C8        U C7        Y C6        T C5        R C4        E C3        W C2        Q C1        Tab C0     
R1  ' C11       ; C10       L C9        K C8        J C7        H C6        G C5        F C4        D C3        S C2        A C1        Esc C0     
R2  Hyper C11   / C10       . C9        , C8        M C7        N C6        B C5        V C4        C C3        X C2        Z C1        Shift C0   
R3                                      Shift C8    Space C7    Enter C6    Ctrl C5     Alt C4      GUI C3                                         
```

The bottom view reverses columns and does not renumber the electrical nets. Row 3 uses columns 3 through 8 only. Confirm actual socket positions and orientation on the physical keyboard before soldering.

## Controller connections

The build targets nice!nano-compatible nRF52840 controllers. Use the GPIO names as authoritative; the Pro Micro labels below are conventional positions and must be verified on your actual clone. Do not use bare-chip package pin numbers as header pin numbers.

| Matrix net | GPIO | Pro Micro position |
|---|---|---|
| C0 | P1.11 | D14 |
| C1 | P1.13 | D15 |
| C2 | P1.15 | D18/A0 |
| C3 | P0.02 | D19/A1 |
| C4 | P0.29 | D20/A2 |
| C5 | P0.31 | D21/A3 |
| C6 | P0.17 | D2 |
| C7 | P0.20 | D3 |
| C8 | P0.22 | D4/A6 |
| C9 | P0.24 | D5 |
| C10 | P1.00 | D6/A7 |
| C11 | P0.11 | D7 |
| R0 | P0.10 | D16 |
| R1 | P0.09 | D10/A10 |
| R2 | P1.04 | D8/A8 |
| R3 | P1.06 | D9/A9 |

## Switch and diode connections

The overlay sets `diode-direction = "col2row"`, active-high columns and active-high rows with pull-downs. Wire each switch and its diode in series:

```
Column GPIO ---- switch ---- diode anode ---- diode cathode (band) ---- Row GPIO
```

The switch and diode may exchange places in the series circuit, but diode polarity must remain column-to-row. Do not bypass the switch or connect the diode anodes directly to the columns if the switch is between them. Each row and each column is a separate net; avoid shorts between nets.

1. Wire one switch terminal to its column net.
2. Wire its other terminal to the diode anode, then the banded cathode to its row net.
3. Join the corresponding row and column wires across the keyboard and connect the 16 nets to their GPIOs.
4. Leave RC(3,0–2) and RC(3,9–11) empty.
5. Verify diode polarity, continuity and absence of shorts before connecting the controller or battery.

Power and reset connections are separate from the switch matrix. Follow the actual controller manufacturer's battery/charging pinout; clone labels vary. Do not infer a safe battery connection from RAW or VCC labeling alone.

## Porta John visualization

[config/portajohn.json](config/portajohn.json) contains the CAD-derived switch layout at 19 mm pitch, with individual center rotation pivots, including six thumb positions. It is separate from the original 42block visualization. It does not alter firmware, GPIOs, key bindings, or matrix order. The physical mapping is inferred from top-view key order and still needs a physical continuity check.

## Ironhorse View: wireless split peripheral

Ironhorse is the **central** and is the only part paired to a computer or
phone. View is a ZMK BLE split **peripheral**: it sends its nine switch
positions to Ironhorse and does not advertise or pair as an independent host
keyboard. Its SSD1306 is local to View; do not expect it to show Ironhorse's
active layer, host Bluetooth profile, or host connection state.

Flash `ironhorse-central` to Ironhorse and `ironhorse-view-peripheral` to
View. Do not interchange them.

Ironhorse reserves one BLE connection and bond for View, while retaining ten
host profiles (`BT_MAX_CONN` and `BT_MAX_PAIRED` are both 11).

### View wiring: top view, 3 × 3

Wire one terminal of **each** switch to the listed GPIO and the other terminal
to a shared GND rail. These are direct active-low inputs using internal
pull-ups: there is **no matrix and no diode**.

| Physical position | Switch function | Pro Micro position | nRF52840 GPIO |
|---|---|---:|---|
| top left | GAME / L1 | D4 | P0.22 |
| top middle | MIC | D5 | P0.24 |
| top right | RECORD | D6 | P1.00 |
| middle left | SCREENSHOT | D7 | P0.11 |
| middle | media previous | D8 | P1.04 |
| middle right | media next | D18 / A0 | P1.15 |
| bottom left | Android Home | D19 / A1 | P0.02 |
| bottom middle | Android Back | D20 / A2 | P0.29 |
| bottom right | Signal launcher | D21 / A3 | P0.31 |

```
                View, top/use-side view
       +-----------+-----------+-----------+
       | GAME / L1 |    MIC    |  RECORD   |
       | D4 P0.22  | D5 P0.24  | D6 P1.00  |
       +-----------+-----------+-----------+
       | SCREENSHOT| MEDIA PREV| MEDIA NEXT|
       | D7 P0.11  | D8 P1.04  | D18 P1.15 |
       +-----------+-----------+-----------+
       | ANDR HOME | ANDR BACK |  SIGNAL   |
       | D19 P0.02 | D20 P0.29 | D21 P0.31 |
       +-----------+-----------+-----------+
```

Nice!nano-compatible clone silkscreen can vary. Verify the Pro Micro location
and GPIO against the actual controller before soldering.

### View OLED wiring

| Function | Pro Micro position | nRF52840 GPIO | Connect to |
|---|---:|---|---|
| OLED SDA | D2 | P0.17 | SSD1306 SDA |
| OLED SCL | D3 | P0.20 | SSD1306 SCL |
| OLED power | VCC | 3.3 V | SSD1306 VCC |
| Ground | GND | — | SSD1306 GND and switch common rail |

Use an SSD1306 128×64 display at I2C address `0x3C`. Supply and I2C pull-ups
must be 3.3 V only; never connect 5 V supply or pull-ups to these pins.

### Key behavior

The first View key selects layer 3 from every layer except layer 3 itself; on
layer 3 it selects layer 1. Ironhorse keys retain their existing positions
0–41 and reversed physical transform. View occupies positions 42–50.

| View key | ZMK output | Intended Android/host action |
|---|---|---|
| GAME / L1 | `&to 3`; on layer 3, `&to 1` | gaming layer / layer 1 |
| MIC | F13 | Key Mapper mic trigger |
| RECORD | F14 | Key Mapper record trigger |
| SCREENSHOT | F15 | Key Mapper screenshot trigger |
| media previous | Consumer Previous Track | standard media previous |
| media next | Consumer Next Track | standard media next |
| Android Home | F16 | Key Mapper Home trigger |
| Android Back | F17 | Key Mapper Back trigger |
| Signal | F18 | Key Mapper Signal-launch trigger |

On a stock Pixel 6, configure Key Mapper bindings for F13–F18. Android and/or
Key Mapper may not distinguish every extended F-key on every keyboard or OS
version; if a trigger cannot be distinguished, substitute a keycode Key Mapper
does recognize. Key Mapper's Accessibility service must remain enabled and may
be interrupted by Android battery optimization or accessibility policy.
Android can restrict screen recording, microphone control, Home, Back, and app
launches; their final behavior depends on Key Mapper permissions, Android
version, lock state, and the target app. The firmware sends only the listed HID
events and cannot bypass those restrictions.

### First split boot and host pairing

1. If View was previously flashed as the standalone macropad, or either
   controller has an old split bond, first complete the reset procedure below.
   Otherwise flash the corresponding central and peripheral images above.
2. With neither half carrying an incompatible split bond, power Ironhorse and
   View at the same time. The unbonded View automatically bonds to the central;
   it is not shown as a host-pairable keyboard.
3. After the split is connected, put Ironhorse in its normal host-pairing mode
   using its existing keymap/profile controls, then pair **Ironhorse** from
   Android's Bluetooth settings. Do not look for or pair View.
4. Select the intended Ironhorse Bluetooth profile and test a View key. When
   Ironhorse is USB-powered, select Bluetooth output before testing Android
   BLE input if its existing configuration defaults to USB output.

### Recovery: validated settings reset

This repository builds two named copies of ZMK's supported `settings_reset`
shield: `ironhorse-central-reset` and `ironhorse-view-peripheral-reset`. They
are intentionally built **without** `ironhorse` or `ironhorse_view`; this is
the pinned ZMK procedure. Each runs once to clear the controller's persistent
settings partition, including split bonds, host Bluetooth bonds/profiles,
output selection, and other saved settings.

Use this procedure when migrating from the former standalone View firmware or
when the halves fail to pair after confirming the normal images are on the
correct controllers:

1. Put both controllers in bootloader mode.
2. Flash `ironhorse-central-reset` to Ironhorse and
   `ironhorse-view-peripheral-reset` to View.
3. Flash `ironhorse-central` to Ironhorse and
   `ironhorse-view-peripheral` to View immediately afterwards.
4. Power both halves together so they make a new split bond, then forget the
   old Ironhorse keyboard on every host and pair Ironhorse again.

The reset firmware has Bluetooth disabled, so neither half is pairable until
its normal firmware has been restored. Resetting either half alone is not a
split-pairing recovery; reset both halves, and expect all host bonds to be
lost.
