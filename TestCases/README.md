# OpenTAP TestCases  
## Validate the FTS Operator GUI

This repository contains **simple OpenTAP TestCases** intended to validate and demonstrate the functionality of the **FTS Operator GUI**. In same time you will get an complete examples how to use the test steps inside a sequence.

The examples are intentionally minimal and rely only on **standard OpenTAP TestSteps**, making them suitable for:
- First-time users
- Installation validation
- Operator GUI verification
- Training and demonstrations

Note:  Even is Serial Number is not required, the Operator GUI expect to have Serial Number set each time before run a sequence of test. The Log window will be cleared following if Serial Number has changed and Test result is Pass

---

# Basic Steps

## BasicStep_900-1001-xxx.TapPlan 

A minimal demonstration test plan that runs without any external hardware. This demo uses only the OpenTAP Basic Steps to show how these steps work within the Operator GUI.

This test case will validate the following test steps: **Dialog**, **Delay**, **Log Output**, and **Time Guard**.

The Results of test sequences could be PASS, FAIL or Error


## BasicStep_900-1002-xxx.TapPlan

On This test plan, we have added dialog with a picture and time limit.

This test case will validate the following test steps: **Dialog**, **Delay**, **Log Output**, Time Guard and Dialog Picture

The Results of test sequences could be PASS, FAIL or Inconclusive.

## BasicStep_900-1003-xxx.TapPlan

On This test plan, we testing the case of Abort and the capacity of the sequence to stop executing steps when abort is raising

The Results of test sequences could be PASS, FAIL or Abort.


## BasicStep_900-1004-xxx.TapPlan

On This test plan, we testing the step **Run Program** by running a small batch file who read and return and Environment Variables.

The Results of test sequences could be PASS or Fail.


Note:  **SCPI**  require instrument for being validated. In this basic TestCases, this step will not being validated


# Flow Control

## StandardFlow_900-1005-xxx.TapPlan

On This Test Plan, the step **Repeat**  is validated by testing if the concept Loop until Pass is working.

The Test Step **If Verdict** is also validated using result to of repeat step


## StandardFlow_900-1006-xxx.TapPlan

On This Test Plan, the step **Parallel**  and  **Sequence** is validated using  a RunProgram step who take around 2 Secs to execute.

In Case of Parallel steps, we launch 3 programs in parallel who will complete in about 2 secs.  When we use the sequences step, the complete take 6 Secs, 2 seconds for each one of the three program.


## StandardFlow_900-1007-xxx.TapPlan

On This Test Plan, the step **Lock** is validated using a RunProgram step who take around 2 Secs to execute.
 
On this sequence, we run test step  in Parallel but whe create a lock to wait for Program A to complete before launching Program B, Program C run normally.   Due to the lock as sequence in parallel who take normally 2 Secs, take now 4 Secs due to the Lock who force the Program B to wait for teh completion of Step A 

## StandardFlow_900-1008-xxx.TapPlan

On This Test Plan, the step **Test Plan Reference** is validated using a Demo TapPlan. This step has capacity to load external TapPlan and execute inside the sequence.   



# Sweep Flow Control

The Sweep flow control will require to load simulation instruments to being able to validate the different Sweep Test Steps.

The Demonstration plugin is required to be installed in openTAP before loading instruments Settings

To install plugin:

* Open Command Terminal and navigate to openTAP installation (normally C:\program Files\OpenTAP)
* Type command:  ./tap.exe package install Demonstration
* Verify if last messages is : Installed Demonstration version 9.xxx

Note: Is possible to install the plugin using the Keysight application Package Manager.


After installation of Demonstration plugin, we could load the associated tapSettings required to being able to run the next TestCase.


On FTS operator GUI, Click on **Settings** and select ***open***, navigate to the TestCase folder and under this folder select TestSettings. Select **DEmoTimeDut.TapSettings** file and wait until loading completed.

## SweepFlow_900-1009-xxx.TapPlan

On This Test Plan, the step **Sweep Loop** is validated using a small RunProgram who take a parameter and return a number. Because the Sweep value could be a string, the instruments are not required to be present. We also use this Test Plan to validate the capacity of **Run Program** to execute a python script.

## SweepFlow_900-1010-xxx.TapPlan

On This Test Plan, the step **Sweep Loop (Range)** is validated using a the Test Step **Time Activity** has recipient for the sweep parameter. the Sweep send a number to Time Activity step and the step will use this mean time number to set a delay. The TestTime is about 16 Secs.


## SweepFlow_900-1011-xxx.TapPlan

On This Test Plan, the step **CSV Sweep** is validated using a the Test Step **Set Temperature** has recipient for the sweep  parameter. On this sequence, the temperature setpoint is extract from a csv file (test_data.csv) and send to simulated temperature chamber define in TestSettings. 

## SweepFlow_900-1012-xxx.TapPlan

On This Test Plan, the step **Sweep Parameter** is validated using a the Test Step **Set Temperature**, **Charge**, **Discharge** and **Rating**.  The Sweep Values will set different values for temperature chamber. For each temperature setpoint, the charge and discharge cycle of the battery will be executed to see if rating time vary following temperature. The TestTime is about 68 Secs.


## SweepFlow_900-1013-xxx.TapPlan

On This Test Plan, the step **Sweep Parameter Range** is validated using a the Test Step  **Charge**, **Discharge** and **Rating**.  The Sweep Values will set different values for charge and discharge current for simulating battery test. The TestTime is about 32 Secs.

---

# InterconnectIO Example

The examples in this section **do not require any hardware DUT** and require only the **InterconnectIO Box** with a serial connection.

These examples allow you to perform basic tests on the InterconnectIO Box to validate the installed software version and perform internal self-tests.

---

## Prerequisites

The **FTS_InterconnectIOBox plugin** must be installed in OpenTAP before loading instrument settings.

### Plugin Installation

**Method 1: Command Line**
1. Open Command Terminal and navigate to the OpenTAP installation directory (normally `C:\Program Files\OpenTAP`)
2. Type command: `./tap.exe package install FTS_InterconnectIOBox`
3. Verify the installation by checking for the message: `Installed FTS_InterconnectIOBox version x.x.x`

**Method 2: Package Manager**
- The plugin can also be installed using the Keysight Package Manager application

After installation, load the associated TapSettings file required to run the test cases.

---

## InterconnectIO_900-1020-xxx.TapPlan

This test plan introduces many test steps available in the **FTS_InterconnectIOBox plugin**.

### Test Steps Included:

- **Get Serial Number** – Prompts the operator to enter the DUT serial number (used for data collection and DUT identification)
- **TAP Settings Selector** – Identifies which TapSettings file to use for the TapPlan
- **Basic Command** – Sends and validates responses from basic SCPI commands (e.g., `*IDN?`, `*TST?`)
- **System Version** – Verifies that the SCPI software version is supported
- **Pico Firmware Version** – Checks the firmware version of the four Raspberry Pi Pico microcontrollers installed on the InterconnectIO Box
- **Read Full Configuration** – Reports the value of each configuration parameter in the log
- **Beeper** – Instructs the beeper to produce a short beep
- **System Error** – Verifies if any SCPI command errors have been raised
- **Clear Serial Number** – Clears the serial number from the session

---


