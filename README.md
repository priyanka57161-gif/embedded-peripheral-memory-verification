
# Embedded Peripheral & Memory Verification Framework

## Project Overview

A C and Python-based software simulation project for verifying basic embedded-system components and peripheral operations through automated tests.

## Features

- Memory read and write verification
- GPIO pin set and read simulation
- UART data transmission and reception simulation
- Timer counter simulation
- Python automated test cases
- GitHub Actions continuous integration

## Technologies Used

- C
- Python
- GCC
- Python unittest
- GitHub Actions
- Git and GitHub

## Project Structure

embedded-peripheral-memory-verification/
├── src/
│   ├── memory_verification.c
│   ├── gpio_simulator.c
│   ├── uart_simulator.c
│   └── timer_simulator.c
├── tests/
│   ├── test_memory.py
│   ├── test_gpio.py
│   ├── test_uart.py
│   └── test_timer.py
└── .github/
    └── workflows/
        └── ci.yml

## Run the Tests

Install GCC and Python 3, then run:

python3 -m unittest discover -s tests -v

## Verification

The Python test suite checks the output and expected behavior of the C-based memory, GPIO, UART, and timer simulations. GitHub Actions runs the automated tests on repository updates.

## Project Scope

This is a software-based learning and verification simulation. It does not perform actual hardware, RTL, FPGA, or silicon verification.
