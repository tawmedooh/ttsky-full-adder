# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_full_adder(dut):
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 1
    dut.uio_in.value = 0

    for inputs in range(8):
        a = inputs & 1
        b = (inputs >> 1) & 1
        cin = (inputs >> 2) & 1
        dut.ui_in.value = inputs
        await Timer(100, unit="ns")

        expected = a + b + cin
        actual = int(dut.uo_out.value)
        assert actual == expected, f"A={a} B={b} Cin={cin}: expected {expected}, got {actual}"
        assert int(dut.uio_out.value) == 0
        assert int(dut.uio_oe.value) == 0
        dut._log.info("PASS A=%d B=%d Cin=%d -> Sum=%d Cout=%d", a, b, cin, actual & 1, actual >> 1)

    dut._log.info("All 8 full-adder input combinations passed")
