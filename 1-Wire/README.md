# 1-Wire

The **1-Wire** is used in the **First Test Station (FTS)** as a simple, reliable, and cost-effective solution for **fixture and DUT identification**.

In a production test environment, identifying *what is connected* to the station is just as important as measuring electrical performance.  
1-Wire provides a robust way to achieve this with **minimal hardware, minimal wiring, and minimal operator interaction**.

---

## Unique Identification

Each 1-Wire device contains a **factory-programmed, globally unique 64-bit ID**.

In FTS, this enables:
- Automatic identification of the connected **fixture**
- Verification of the **DUT type or hardware revision**
- Prevention of running an incorrect test plan on the wrong hardware

This is critical in manufacturing environments where operator errors must be avoided.

---

## Minimal Wiring

1-Wire requires only:
- **One data line**
- **One ground**

This makes it ideal for:
- Fixtures with limited connector pins
- Cable-based or harness-based fixtures
- Retrofitting existing test hardware

In FTS, 1-Wire devices are typically embedded in the **fixture**, not on the DUT.

---

## No Configuration Required

Unlike I2C or SPI:
- No address configuration is required
- No jumpers or pull-up configuration by the operator
- Multiple devices can share the same 1-Wire bus

This enables true **plug-and-play fixtures** with zero manual setup.

---

## Low Cost and High Availability

1-Wire EEPROM devices (such as the **DS2431**) are:
- Very low cost
- Widely available
- Supported by many microcontrollers

This aligns with FTS design goals:
- Low fixture cost
- Easy maintenance
- Long-term component availability

---

## Summary

In the First TestStation architecture, 1-Wire is used because it provides:

- ✔ Automatic fixture identification  
- ✔ Minimal wiring and hardware overhead  
- ✔ Plug-and-play operation  
- ✔ Low cost and high reliability  
- ✔ Strong protection against operator errors  

For these reasons, **1-Wire is a key building block** in FTS for building **robust, scalable, and production-ready test stations**.


---
---

## 1-Wire Programming

The **1-wire EEprom device** need to be programmed before we could use in the FTS environment. A test Step under **InterconnectIO plugin** has been developed to perform  **1-wire programming**


<img src="Images/Write.jpg" width="600">

Image of **1-Wire Write Data** Test Steps


### Preparation

Only the **1-Wire device** should be present on the FTS during programming.
The test step **1-Wire Check** can be used to detect the presence of the 1-Wire device in the link.


### information 
The programming is simple, the information required are:

- **Fixture Name:** Name of the fixture
- **Fixture PartNumber:**  Part number of the fixture
- **Fixture SerialNumber:**  Serial number of the fixture
- **Location:** Where the 1-Wire device will be installed (e.g., J1 or J2)

Note:  The maximum characters is limited to **64**

### Logs

Session Logs example:
```
TestPlan       ; Debug       ; "1-Wire Write Data" PrePlanRun completed. [797 us]
TestPlan       ; Debug       ; PrePlanRun Methods completed [1.51 ms]
TestPlan       ; Information ; "1-Wire Write Data" started.
TestStep       ; Information ; Sending SCPI command: COM:OWIRE:CHECK? 1
InterconnectIO ; Debug       ; SCPI >> COM:OWIRE:CHECK? 1 [720 ms]
InterconnectIO ; Debug       ; SCPI << "VALID_OWID: 2DA01E8320000090"
TestStep       ; Information ; 1-Wire Received response: "VALID_OWID: 2DA01E8320000090"
TestStep       ; Information ; 1-Wire Write string: "2DA01E8320000090, FTS_COM, 550-1011-010, 001, J1"
InterconnectIO ; Debug       ; SCPI >> COM:OWIRE:WRITE "2DA01E8320000090, FTS_COM, 550-1011-010, 001, J1" [4.91 ms]
InterconnectIO ; Debug       ; SCPI >> COM:OWIRE:READ? 1 [932 ms]
InterconnectIO ; Debug       ; SCPI << "[ 2DA01E8320000090, FTS_COM, 550-1011-010, 001, J1 ]"
TestStep       ; Information ; 1-Wire raw readback: "[ 2DA01E8320000090, FTS_COM, 550-1011-010, 001, J1 ]"
TestStep       ; Information ; 1-Wire write/read match.





