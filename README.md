# First TestStation - Test Development Resources

A comprehensive collection of examples, documentation, and best practices for developing production test sequences on the First Test Station (FTS) platform using OpenTAP.

This repository provides everything needed to get started with FTS—from basic test step validation to complete production-ready test implementations with intelligent fixture design.



## Repository Structure

### [1-Wire](./1-wire)
Documentation and implementation guide for using 1-Wire EEPROM devices as fixture and DUT identification in the FTS environment.

**Why 1-Wire in FTS:**
- **Automatic Identification:** Each device has a factory-programmed unique 64-bit ID
- **Minimal Wiring:** Requires only one data line + ground
- **Plug-and-Play:** No address configuration, jumpers, or manual setup required
- **Low Cost:** Widely available EEPROM devices (e.g., DS2431 in TO-92 package)
- **Error Prevention:** Validates correct fixture before applying power to DUT

**Programming Workflow:**
1. Connect only the 1-Wire device to FTS
2. Use **1-Wire Check** test step to detect device presence
3. Program fixture information: Name, Part Number, Serial Number, Location (J1/J2)
4. Verify write/read match (maximum 64 characters)

**Use Case:** Enable intelligent fixtures that automatically identify themselves to prevent operator errors and protect expensive DUTs from incorrect test configurations. Critical for production environments requiring hardware-software interlocking.

**Implementation:** Uses InterconnectIO plugin test steps for automated programming and validation with complete logging and verification.

---
### [TestCases](./TestCases)
Simple OpenTAP test cases designed to validate the FTS Operator GUI and demonstrate standard OpenTAP test steps.

**Four Main Categories:**

**1. Basic Steps (900-1001 to 900-1004)**
- Core OpenTAP functionality: Dialog, Delay, Log Output, Time Guard, Run Program
- No hardware required
- Demonstrates all verdict types: Pass, Fail, Error, Abort, Inconclusive

**2. Flow Control (900-1005 to 900-1008)**
- Execution logic: Repeat, If Verdict, Parallel, Sequence, Lock
- Test Plan Reference for external test plan loading
- Validates conditional execution and timing dependencies

**3. Sweep Flow Control (900-1009 to 900-1013)**
- Parameter sweeping: Sweep Loop, Sweep Range, CSV Sweep, Sweep Parameter
- Requires Demonstration plugin installation
- Simulated battery testing and temperature chamber examples

**4. InterconnectIO Examples (900-1020)**
- Validates FTS_InterconnectIOBox plugin functionality
- Tests system version, firmware, configuration, and SCPI commands
- Requires only InterconnectIO Box (no DUT needed)

**Use Case:** Validate FTS Operator GUI installation, train new users on OpenTAP functionality, and provide working examples of test step implementation in production sequences.

**Prerequisites:** OpenTAP installed; specific plugins required per test category (Demonstration, FTS_InterconnectIOBox).

---
### [TrueCases](./TrueCases)
Complete, production-ready test examples for commercially available modules with step-by-step implementation guides.

**Featured Example: ADXL345 3-Axis Digital Accelerometer**
- **Hardware:** Communication Fixture (FIXT_COM) + InterconnectIO Box
- **Protocols Tested:** I2C and SPI communication validation
- **DUT Source:** Low-cost module from AliExpress (~$2-5)

**What's Included:**
- Complete wiring diagrams and connection instructions
- Ready-to-run TapPlan test sequences (900-1100-010 for I2C, 900-1101-010 for SPI)
- Pre-configured TapSettings files for instrument and DUT setup
- Execution logs and pass/fail verification examples

**Key Features:**
- Automated TapSettings loading within TapPlan (single-file execution)
- Minimal equipment requirements
- Production-oriented test flow examples
- Best practices for OpenTAP test sequence development

**Use Case:** Learn end-to-end test implementation from hardware setup through test execution with real, affordable hardware. Perfect for training, proof-of-concept demonstrations, and validating FTS communication capabilities.

**Test Coverage:** Device ID verification, register read/write operations, communication protocol validation, and functional verification.

---
---



## Getting Started

### Prerequisites

- **Hardware:** [InterconnectIO Box](https://github.com/FirstTestStation/InterconnectIO_Box)
- **Software:** OpenTAP framework installed
- **Plugins:** [InterconnectIO Box OpenTAP Plugin](https://github.com/FirstTestStation/FTS_InterconnectIOBox_OpenTAP_Plugin)
- **Test Sequencer:** [Operator GUI](https://github.com/FirstTestStation/FTS_OperatorGUI) (recommended)

### Installation

1. Clone this repository:
```bash
   git clone https://github.com/FirstTestStation/[FTS_Project_Resources].git
```

2. Navigate to the desired folder (1-wire, DutCases, TestCases, or TrueCases)

3. Follow the specific README in each folder for detailed instructions

## Documentation

Each folder contains its own README.md with:
- Detailed setup instructions
- Hardware requirements
- Software configuration
- Step-by-step procedures
- Example logs and results

## Related Resources

- [First Test Station Main Repository](https://github.com/FirstTestStation)
- [InterconnectIO Box](https://github.com/FirstTestStation/InterconnectIO_Box)
- [InterconnectIO DUT Fixtures](https://github.com/FirstTestStation/InterconnectIO_DUT_Fixtures)
- [OpenTAP Documentation](https://www.opentap.io/)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


