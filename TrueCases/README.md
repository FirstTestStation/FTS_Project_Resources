# TrueCases

The **TrueCases** section provides complete examples of **production-oriented tests** for low-cost, commercially available modules.

These examples run on the **First Test Station (FTS)** with minimal test equipment. The DUTs (Devices Under Test) are easy to source and widely available.  
Originally developed to validate **I²C and SPI communication** on FTS, the TrueCases also demonstrate best practices for building and executing **OpenTAP** test sequences in a manufacturing environment.

---

## DUT – ADXL345

<img src="Images/Adxl345.jpg" width="200">

The DUT selected for this TrueCase is the **ADXL345 3-Axis Digital Accelerometer Module**.

This module is:
- Low cost  
- Easy to find  
- Supports both **I2C** and **SPI** communication protocols  

These characteristics make it ideal for communication validation TrueCases.

---

## Materials

<img src="Images/FIXT_COM.png" width="400">

*Communication Fixture built for this TrueCase*

### Hardware
- **InterconnectIO Box**  
  https://github.com/FirstTestStation/InterconnectIO_Box

### Fixture
- **FIXT_COM Communication Fixture**  
  https://github.com/FirstTestStation/InterconnectIO_DUT_Fixtures/Com_Fixture

### Module
- **ADXL345 Accelerometer Module**  
  The unit used in this TrueCase was sourced from **AliExpress**

---

## Software

<img src="Images/Operator.jpg" width="400">

*OpenTAP Operator GUI test sequencer*

### Required Software
- **OpenTAP**  
  OpenTAP must be installed on the test computer.

- **Instrument Driver**  
  A driver supporting **serial port communication** to communicate with the InterconnectIO Box.

- **Test Sequencer**  
  An OpenTAP test sequencer must be installed.  
  This TrueCase uses the **Operator GUI** plugin:  
  https://github.com/FirstTestStation/FTS_OperatorGUI

- **FTS Plugin**  
  The test sequence requires the main FTS plugin:  
  https://github.com/FirstTestStation/FTS_InterconnectIOBox_OpenTAP_Plugin

---
---

## I2C TrueCases

This section describes the test of the **ADXL345 DUT** using the **I2C communication protocol**.

---

### I2C Connections

<img src="Images/I2C_adxl345.png" width="400">

The DUT must be connected to the **Communication Fixture** as shown in the diagram above.

- Only **four wires** are required  
- Connections are **one-to-one**  
- The Communication Fixture must be connected to **J1** of the **InterconnectIO Box**

---

## I2C TapPlan

To run the I2C test sequence, **two files are required**:

1. **`FIXT_COM_I2C_ADXL345.TapSettings`**  
   This TapSettings file contains:
   - Instrument configuration  
   - DUT-specific settings  

   TapSettings is a **compressed OpenTAP settings file** used to configure the test environment independently of the test plan.

2. **`I2C_ADXL345_900-1100-010.TapPlan`**  
   This TapPlan defines the **test sequence** executed to validate the DUT over I2C.

Together, these files allow the test to be executed consistently across multiple stations without modifying the test plan itself.

---

### Important Note on TapSettings Loading

In a standard OpenTAP workflow, the `*.TapSettings` file must be loaded **before** the `*.TapPlan`.  
Loading the TapPlan first may result in errors due to missing or incorrect settings during test plan parsing.

To simplify execution and reduce operator errors, a **dedicated test step provided by the InterconnectIO plugin** is used.  
This test step automatically loads the required TapSettings **from within the TapPlan**, allowing the operator to load and execute **only one file**.

---

## Test Execution

To execute the test plan:

1. Launch the **OpenTAP Operator GUI** installed as part of the software solution.
2. Click **File → Open** and select **`I2C_ADXL345_900-1100-010_TapPlan`**.
3. Press the **green Run arrow** to start the test execution.

---

## Result Verification

After execution, verify that the test result is reported correctly in the Operator GUI.

<img src="Images/I2C_test.jpg" width="800">

A successful execution should result in a **PASS** status, indicating that the ADXL345 module responds correctly over the I2C interface.

---
---
## SPI TrueCases

This section describes the test of the **ADXL345 DUT** using the **SPI communication protocol**.

---

### SPI Connections

<img src="Images/SPI_adxl345.png" width="400">

The DUT must be connected to the **Communication Fixture** as shown in the diagram above.

- **six wires** are required  
- Connections are **one-to-one**  
- The Communication Fixture must be connected to **J1** of the **InterconnectIO Box**

---

## SPI TapPlan

To run the I2C test sequence, **two files are required**:

1. **`FIXT_COM_SPI_ADXL345.TapSettings`**  
   This TapSettings file contains:
   - Instrument configuration  
   - DUT-specific settings  

   TapSettings is a **compressed OpenTAP settings file** used to configure the test environment independently of the test plan.

2. **`SPI_ADXL345_900-1101-010.TapPlan`**  
   This TapPlan defines the **test sequence** executed to validate the DUT over SPI.

Together, these files allow the test to be executed consistently across multiple stations without modifying the test plan itself.

---

### Important Note on TapSettings Loading

In a standard OpenTAP workflow, the `*.TapSettings` file must be loaded **before** the `*.TapPlan`.  
Loading the TapPlan first may result in errors due to missing or incorrect settings during test plan parsing.

To simplify execution and reduce operator errors, a **dedicated test step provided by the InterconnectIO plugin** is used.  
This test step automatically loads the required TapSettings **from within the TapPlan**, allowing the operator to load and execute **only one file**.

---

## Test Execution

To execute the test plan:

1. Launch the **OpenTAP Operator GUI** installed as part of the software solution.
2. Click **File → Open** and select **`SPI_ADXL345_900-1101-010.TapPlan`**.
3. Press the **green Run arrow** to start the test execution.

---

## Result Verification

After execution, verify that the test result is reported correctly in the Operator GUI.

<img src="Images/SPI_test.jpg" width="800">

A successful execution should result in a **PASS** status, indicating that the ADXL345 module responds correctly over the SPI interface.

---