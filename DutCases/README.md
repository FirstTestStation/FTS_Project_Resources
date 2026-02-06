# DUTCases

The **DUTCases** section explains the concept of the **DUT (Device Under Test)** within the First TestStation ecosystem and how it relates to physical hardware interfaces.

## The Bridge: Fixture vs. DUT
In the traditional test environment, a **Fixture** acts as the physical and electrical bridge connecting the DUT to the Test Station. In the standard **OpenTAP** environment, however, the fixture is often not a natively defined object, leading to potential gaps in hardware tracking.

## 🛠️ Best Practice: The "Intelligent Fixture"
A core goal of the First TestStation is to share best practices learned over years of industry experience. One of these primary goals is the capacity to design **Intelligent Fixtures**.

By adding a **Fixture ID device** (such as a 1-Wire EEPROM) to every fixture attached to the station, we gain the ability to validate hardware programmatically. 



**Why this is critical:**
* **Cost Savings:** Prevents damage to expensive DUTs and station electronics.
* **Safety Interlock:** The system can refuse to apply power if the detected Fixture ID does not match the expected configuration.
* **Reliability:** Ensures that high-voltage or high-current test steps are never executed on a low-power communication fixture.

## OpenTAP Implementation
Within the OpenTAP environment, the **Fixture ID** has been defined as a core property of the **DUT Class**. We have implemented multiple fields and validation checkmarks to cover various Fixture ID deployment cases.

* **TapSettings:** Fortunately, the DUT definition (including its required Fixture ID) can be saved in a `.TapSettings` file. 
* **Pre-Execution Loading:** This allow the specific configuration to be loaded automatically before running a test plan.



> **Note on Scalability:** While this solution works effectively, we are currently evaluating the workflow to determine if a unique `TapSettings` file is required for every individual DUT type, or if a more centralized configuration method will be needed as the project library grows.

---
# DUT Fixture Template

<img src="Images/DUT_Empty.jpg" width="800">

The **DUT Fixture Template** (shown above) is organized into specific sections that should be populated based on the complexity and "intelligence" of the hardware interface.

---

## Common Section
These fields are mandatory for all configurations and are included in the test execution metadata:

* **ID:** The unique DUT Identifier. This is a standard field used to name and identify the specific device instance.
* **Comment:** Additional descriptive text for the device. This provides context for the metadata reports.

---

## Fixture Information Options
This section configures how the Test Station interacts with hardware identification devices:

* **A: Smart1Wire:** Enable this if a 1-Wire identification chip is present on the **Fixture** (typically located on the J1 and/or J2 connectors).
* **B: Dut1Wire:** Enable this if the 1-Wire chip is located on the **DUT board** itself rather than the fixture.
* **C: 1-wire J1:** Specifies that the 1-Wire device is physically connected to the **J1 connector**.
* **D: 1-wire J2:** Specifies that the 1-Wire device is physically connected to the **J2 connector**.
* **E: Check ID:** Enter the specific **substring** used to validate that the expected fixture is correctly attached to the Test Station.

> **Note:** The configuration of these checkboxes determines which of the following sections become mandatory.

---

##  Manual Fixture Information
This section must be completed if no 1-Wire device is present (**Steps A and B are unchecked**). In this scenario, fixture data must be entered manually:

* **Name:** The descriptive name of the fixture.
* **Number:** The specific part number or model number of the fixture.
* **Serial:** The unique serial number of the fixture (optional).

*These fields are recorded during data collection to assist in long-term data analysis and station tracking.*

---

##  Manual DUT Information
Defines the specific product details required to identify the Device Under Test correctly:

* **ProductName:** The commercial or technical name of the DUT.
* **ProductNumber:** The internal part number or SKU for the DUT.

---

##  Status
The **Status** section displays the **Serial Number** of the current DUT. This is a critical field for distinguishing between individual units within a production batch.

---

##  DUT Address
Defines the communication parameters for the hardware:

* **I2C Address:** Specifies the hex address used to communicate with the DUT.
* **Usage:** In our environment, this is primarily used to define the I2C address for the **SelfTest board** or specific sensors.

---

# DUTCase #1: DUT is Selftest Board

<img src="Images/DUT_Selftest.jpg" width="800">

In this scenario, the **DUT is considered "Intelligent."** It does not provide a separate Fixture ID; instead, it provides its own **Product Name**, **Part Number**, and **Serial Number** directly. 

All metadata required for data collection is programmed into 1-Wire devices located on the board itself. These are read and validated by a specific test step **before** the main power is applied to the system.

---

##  Implementation & Validation

To implement this check, add the **1-Wire DUT Validation** Test Step from the InterconnectIO plugin and select **FTS_DUT** as the target. This enables the system to poll the 1-Wire bus for the embedded identity data.

### Example: Successful Execution Log
The following log shows a valid execution where the system detects two 1-Wire devices (one for the J1 interface and one for J2):

* **Action:** `TestPlan "1-Wire DUT validation" started.`
* **Command:** `Sending SCPI command: COM:OWIRE:READ? 2`
* **Response:** `1-Wire response: "[ 2D4CE282200000CC, FTS_Selftest, 500-1010-021, 000001, J1 ] [ 2DC1C38220000059, FTS_Selftest, 500-1010-021, 000001, J2 ]"`
* **Validation J1:** `1-Wire Partnumber and connector ID is valid for J1.`
* **Validation J2:** `1-Wire PartNumber is valid for J2.`
* **Result:** `[KEY] DUTSerialNumber: 000001`


## Programming the DUT Identity

The 1-Wire identity information is provisioned using the **1-Wire Write Data** Test Step from the InterconnectIO plugin. For the **Selftest DUT**, two separate 1-Wire devices are programmed to ensure that both the J1 and J2 communication paths are uniquely identified and matched to the board's serial number.

---

> **Expert Note:** Every 1-Wire device is recognized by a factory-burned 64-bit unique identifier (e.g., `2D4CE282200000CC`). In our architecture, multiple 1-Wire devices can be daisy-chained on the same bus to identify the connector, the fixture, and the DUT simultaneously. 
>
> However, a known limitation of the 1-Wire protocol is that while you can discover all IDs on a bus, it is **impossible to determine the physical location** of each device relative to the others when multiple units are present. To ensure the correct data is written to the correct physical location (e.g., ensuring the J1 ID doesn't end up on the J2 chip), **1-Wire devices must be programmed one by one** before being integrated into the final assembly.


# DUTCase #2: 1-wire Fixture ID

<img src="Images/Dut1wire.jpg" width="800">

In this scenario, the **Fixture** is equipped with a 1-Wire identification device. While the DUT itself might be "passive," the fixture provides the **Part Number** and **Connector Mapping** required to verify the test setup. 

By validating the Fixture ID **before** main power is applied, the system ensures that the electrical interface matches the test requirements, protecting the DUT from incorrect voltage or pin assignments.

---

## Execution Analysis: Serial Number & Validation

In this specific implementation, the **DUT Serial Number** is retrieved via a dedicated Test Step (such as a barcode scan or UI input) *prior* to the 1-Wire validation. Once the serial number is established, the 1-Wire check confirms the hardware environment is safe to proceed.

### Example: Successful Execution Log
The log below demonstrates a successful handshake where the system links the manually entered serial number to the validated hardware fixture:

* **SN Entry:** `Serial Number set: 345`
* **Verdict:** `"Get Serial Number" completed with verdict 'Pass'. [4.37 s]`
* **Action:** `TestPlan "1-Wire validation" started.`
* **Command:** `Sending SCPI command: COM:OWIRE:READ? 1`
* **Response:** `1-Wire response: "[ 2DA01E8320000090, FTS_COM, 550-1011-010, 001, J1 ]"`
* **Validation:** `1-Wire Fixture partnumber is valid for: J1`
* **Result:** `Published result for '1-Wire Check' under SerialNumber '345'.`
* **Final Verdict:** `"1-Wire validation" completed with verdict 'Pass'. [279 ms]`



---

> **Expert Note:** Utilizing a 1-Wire fixture is the most effective method for adding hardware security to protect both the DUT and the test station. The 1-Wire EEPROM (such as the DS2431) is available in a compact **TO-92 package**, making it extremely easy to solder and install directly inside the connector shell or the fixture housing.


---

## Configuration Mapping

To use this case, the **DUT Configuration** in OpenTAP should be set as follows:
* **Smart1Wire:** Checked
* **Dut1Wire:** Unchecked (Since ID is on the fixture)
* **Check ID:** `550-1011` (Matches the fixture part number)

---

# DUTCase #3: Passive Fixture

<img src="Images/Dut.jpg" width="800">

In this scenario, the **DUT and Fixture are considered "Non-Intelligent."** There is no electronic identification device (1-Wire) present on either the hardware bridge or the product itself. 

As a result, all identification data must be entered manually into the **FTS-DUT Template** within OpenTAP to ensure the test results are correctly associated with the product and hardware version.

---

## Required Manual Entry
When using a passive fixture, the following fields must be populated to ensure accurate data for **post-test analysis**:

* **Fixture Name/Number:** Defines which physical interface is currently attached to the InterconnectIO Box.
* **Product Name/Number:** Defines the specific version/SKU of the board being tested.
* **Serial Number:** Must be entered manually or scanned via barcode at the start of the sequence.



---

## 🚦 Operational Risks
Unlike Case #1 and Case #2, this configuration lacks a **Hardware-Software Interlock**. 

* **No Automated Validation:** The system cannot verify if the physical cable attached to the J1/J2 ports matches the settings defined in the software.
* **Human Error:** There is a higher risk of applying the wrong test parameters if the operator selects an incorrect `.TapSettings` file.

---

> **Expert Note:** The majority of basic test fixtures are passive and do not contain onboard intelligence. In these cases, the safety of the DUT and the integrity of the station are **entirely in the hands of the operator**. It is highly recommended to clearly label passive fixtures with physical tags that match the "Fixture Number" field in OpenTAP to minimize human error.

---

## Configuration Mapping
To use this case, the **DUT Configuration** in OpenTAP should be set as follows:

* **Smart1Wire:** Unchecked
* **Dut1Wire:** Unchecked
* **Manual Fixture Info:** Populated with Name, Number, and Serial.



