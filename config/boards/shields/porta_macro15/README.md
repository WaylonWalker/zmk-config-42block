# Porta Macro15 USB calibration shield

3×5 matrix, col2row (diode cathodes to rows). Source row 1 = front Y−8, row 3 = rear Y+30; visual keymap rear row first. Existing nice!nano-compatible GPIO mapping: rows D16/D10/D8, columns D2/D3/D4/D5/D6. Verify the actual purchased controller pin labels and detachable sled connector continuity; this is logical firmware, not purchased-board electrical certification.

Use USB only, battery disconnected, to test all 15 distinct key positions before any final macro keymap or physical power test. Proposed calibration bindings only, not final user macros. Existing pinned ZMK build workflow should compile this shield; do not call the build verified until CI passes.
