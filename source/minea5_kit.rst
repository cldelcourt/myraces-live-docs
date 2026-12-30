.. meta::
   :description: Set up the MyRaces.Live streaming kit: SIM card, data plan, mounting, audio and remote control of the MineA5 camera.

==========================
MyRaces.Live Streaming Kit
==========================

Activating your SIM Card
------------------------

The MineA5 requires a **physical nano-size SIM card**. E-SIMs are not supported.

.. tip::
    You can then set up a data plan subscription with Verizon by going to their store or calling our Verizon partner/reseller Eric Kaul (the less frustrating option).

    .. image:: _static/images/minea5/eric_kaul.avif
        :width: 400px
        :alt: Eric Kaul

Choosing a mobile data plan
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For the best streaming experience, look for a plan that offers:

* **High-speed 4G LTE data**
* **High network priority** — avoid plans that deprioritize data during congestion (e.g., cheap prepaid cards).
* **Sufficient data allowance** — An unlimited plan is ideal if you stream frequently. Live streaming at 720p, 30FPS uses approximately 1–1.3 GB per hour of streaming. A 10 GB plan would allow for roughly 8–10 hours of streaming.

**Tested providers:**

* USA: Verizon, AT&T, T-Mobile
* Australia: Telstra
* Belgium: Spectrum, Proximus, Telenet
* Brazil: Claro

.. warning::
   Bell and Telus SIM cards (Canada) are known **not** to work directly in the MineA5. Canadian users should either use a US SIM with free roaming enabled, or connect the camera to an external hotspot over WiFi (see :ref:`minea5_WiFi_connection`).

If your provider is not listed above, it may still work — the MineA5 is compatible with most 4G LTE networks worldwide. We recommend testing the SIM in the camera before race day.

How to activate
~~~~~~~~~~~~~~~~

Most mobile carriers will not recognize the MineA5's IMEI, so you need to **activate the SIM card against a regular smartphone first**, then transfer it to the camera.

**In-store activation:**

1. Visit your carrier's store (AT&T, Verizon, T-Mobile, or your local provider).
2. Ask for a mobile data plan for your personal phone.
3. Select a 4G LTE plan with high speed and priority.
4. Once the SIM is activated and working in your phone, transfer the nano SIM to the MineA5.

**Online activation:**

1. Go to your carrier's website and choose the "Bring your own phone" option.
2. Use your current smartphone's IMEI to activate the plan.
3. Order a **physical nano SIM** (not an e-SIM).
4. Once the SIM arrives and is activated in your phone, transfer it to the camera.

.. note::
   If your SIM card is locked by a PIN code, remove the PIN before transferring it to the MineA5. Insert the SIM into your phone first, go to the Security settings, and disable the SIM PIN.

Charging the camera
--------------------

Power Supply Requirements: 5V, 2A Required / 8W Max.

.. list-table::
   :widths: 25 15 60
   :header-rows: 1

   * - Charger Specs (Output)
     - Compatible?
     - Notes & Technical Explanation
   * - **5V 2A**
     - **YES**
     - **Perfect Match:** Provides the exact voltage and amperage required to power the camera and charge the 8000mAh battery safely.
   * - **5V 3A (or higher)**
     - **YES**
     - **Safe (Amperage Cushion):** The voltage is correct. The camera will only draw the 1.6A to 2A it needs; a higher available amperage will not harm the device.
   * - **Smart Chargers** *(e.g., 9V/5V)*
     - **YES**
     - **Safe (Auto-Negotiation):** Modern USB-C/Fast chargers default to 5V unless a device requests more. They will safely deliver 5V at the required 2A.
   * - **5V 1A (or lower)**
     - **NO**
     - **Underpowered:** The camera consumes up to 8W (1.6A) at peak usage. A 1A charger cannot keep up, causing the battery to drain even while plugged in.
   * - **12V or higher** *(Dumb Bricks)*
     - **CRITICAL NO**
     - **Overvoltage Danger:** Forcing a higher voltage into a 5V device could damage the camera's internal circuitry. 

.. note::
   **Cable Warning:** Ensure you use the USB cable provided or a high-quality, thick USB cable (24 AWG or rated for fast charging). Thin or excessively long cables cause a **voltage drop**, which can prevent the camera from receiving the required 5V even if the charger plug is correct.


.. _minea5_4G_connection:

Connecting your camera to a 4G network
--------------------------------------

1. Insert your activated SIM card into one of the two available slots (if the card doesn't stay in place, it's likely inserted the wrong way).
2. If you have a MineA5 version 2.0:
    1. Attach your external 4G antennas on the side (L-shaped, or rooftop).
    2. Make sure you attach the antenna to the correct SMA connector:
        1. On some units, the bottom SMA connector is for the SIM Card Slot 1, and on other units, the bottom SMA connector is for SIM Card Slot 2.
        2. The only way to be sure is to look at the signal strength (top left of the touch screen) going from 1 bar to 3/4 bars after you have attached the antenna.
        3. If the signal strength remains at 1 bar, connect the antenna to the other SMA connector.

3. A long press on the power button will turn on the camera and bring you to the main screen area:
4. Wait for the camera to connect to the 4G network and get data service. Look at the 4G network service icon in the top-left corner:
5. Good signal strength should be at least 3 bars.
6. Wait for the dot above the signal bars to turn green (grey or red means there's no data service yet).
7. Check the 4G LED turns solid blue (a blinking blue LED means the camera is trying to connect to the network).

.. figure:: _static/images/minea5/camera.png
        :align: center
        :width: 80%

        MineA5 Camera with external 4G Antennas


.. _minea5_WiFi_connection:

Connecting your camera to a local WiFi
--------------------------------------

If you're using a local WiFi network instead of a 4G network, you can connect your camera to the WiFi as follows:

* Click on the "Settings" (gear icon)
* Navigate to General > Network > WiFi and enable the WiFi
* Select your local WiFi from the list and enter your WiFi password

Mounting the Camera in your car
-------------------------------

1. Mount the camera onto the roll cage using the provided clamp
2. If you decide to mount the camera upside down, make sure to flip the video in the camera settings.


.. _minea5_audio_setup:

Setting Up the Audio
-------------------------------
1. Plug in the external microphone to the side (microphone input)
2. Click on the "Audio Level" bars (left side of the touch screen) to enter the audio settings 
3. Under External Mic: set volume to 80%, make sure it's "ON" (red color)
4. Under Inner Mic: make sure it's OFF (not red)
5. Make sure the "Audio Level" bars are moving up when you talk into the external mic

.. tip::
    Secure the microphone away from any wind flow using the rubber band or zip ties (avoid squeezing the cable too much)

.. tip::
   Position the microphone somewhere in the car that is less exposed to wind. 

.. note::
   The audio from the external microphone will be used in the live stream, while the audio from the internal mic will be recorded locally on the camera and can be used as a backup


Controlling the Camera Remotely
-------------------------------


See :ref:`minea5-mlive` for instructions on how to control your camera remotely using the MLive app.

You can also control your camera remotely **from the MyRaces.Live portal** — the same portal you use for your stream events — by connecting your MLive account: see :ref:`minea5-mlive-portal` (recommended).

Streaming with the MyRaces.Live platform
-----------------------------------------

See :ref:`getting_started` for instructions on how to stream to the MyRaces.Live platform.

Setting Up Auto-Recording
--------------------------

The MineA5 can record a local backup of the video footage on a Micro SD/TF card, 
which is highly recommended as a backup in case of any streaming issues. 

See :ref:`minea5_auto_recording` for instructions on how to set up auto-recording.




