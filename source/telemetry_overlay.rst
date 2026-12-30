.. meta::
   :description: Add a Telemetry Box to your overlay, assign a device and line up the data with the video.

.. _telemetry_overlay:

========================================================================
Adding Telemetry to Your Stream
========================================================================

*Last Updated: December 24*

1. Adding a Telemetry Box to your overlay
-----------------------------------------

The **Telemetry Box** is an overlay item that shows your car's live data. Add
it to a custom overlay like any other item (see :ref:`overlay_designer`):

#. Go to **Overlay Designer > Custom Overlays** and open or create an overlay.
#. Click the **+** sign at the position you want.
#. Select **Telemetry Box** as the item type.
#. Choose your tiles, layout and settings (see below), then click **Save Changes**.
#. Click **Save** on the overlay.

.. figure:: _static/images/telemetry/add_widget_type_telemetry.png
    :align: center
    :width: 50%

    Telemetry Box in the Overlay Type list

Tiles
~~~~~

Click **+** next to a tile in **Select Tiles** to add it to **Your Selection**.
Use the arrows to change the order and **×** to remove a tile. A box holds each
tile at most once.

.. figure:: _static/images/telemetry/telemetry_widget_select_tiles.png
    :align: center
    :width: 50%

    Select Tiles: click + to add a tile to your box

+--------------+-------------------------------------------------------------+
| Tile         | Shows                                                       |
+==============+=============================================================+
| Speed        | Vehicle speed.                                              |
+--------------+-------------------------------------------------------------+
| Gear + RPM   | Current gear and an RPM shift bar.                          |
+--------------+-------------------------------------------------------------+
| Water Temp   | Water (coolant) temperature gauge.                          |
+--------------+-------------------------------------------------------------+
| Oil Temp     | Oil temperature gauge.                                      |
+--------------+-------------------------------------------------------------+
| Pedals       | Throttle and brake position.                                |
+--------------+-------------------------------------------------------------+

Layout
~~~~~~

* **Stacked**: tiles in a column, from top to bottom. With 4 tiles you can
  pick **A** (one column) or **B** (two columns, left to right then down).
* **Lined up**: tiles side by side in one row, from left to right.

A preview of the box is shown as you go. Resize the box on the canvas by
dragging its handle, like any other item.

Tile Settings
~~~~~~~~~~~~~

These settings appear only when a tile that uses them is in your box:

* **Speed Unit**: **MPH** (default) or **KPH**.
* **Temperature Unit**: **°F** (default) or **°C**.
* **Gear + RPM**, **Max RPM**: the top of the shift bar. Default 8000, between
  1000 and 20000.
* **Water Temp** and **Oil Temp**, **Warning** and **Severe**: the temperatures
  at which the gauge turns amber and then red. Defaults: water 110 / 118 °C
  (230 / 244 °F), oil 120 / 140 °C (248 / 284 °F). Click a default value to
  use it again.

.. figure:: _static/images/telemetry/add_telemetry_overlay_widget_popup.png
    :align: center
    :width: 50%

    A Lined up box with three tiles, its preview and Tile Settings

These settings belong to this box, so set them to match your car. Changes to
an overlay used in a live stream show on air within about 20 seconds.

2. Assigning a telemetry device to a stream event
-------------------------------------------------

To show your car's data in a stream, the event needs two things: a custom
overlay with a Telemetry Box, and a telemetry device.

#. Create or update your stream event and select your custom overlay in
   **Custom Overlay**.
#. In **Telemetry Device (optional)**, select your device by its name.
   You can also do this later with the edit button of the event's
   **OVERLAY TIMING & TELEMETRY** box.
#. Save.

The **OVERLAY TIMING & TELEMETRY** box of your event now shows the device's
name, its device ID and its data status badge. Once the event is live and your
car is sending data, the badge shows **Receiving Data** and the Telemetry Box
on your overlay fills in.

.. figure:: _static/images/telemetry/overlay_timing_telemetry_box.png
    :align: center
    :width: 70%

    OVERLAY TIMING & TELEMETRY box with a telemetry device

You can change or remove the telemetry device at any time, even while the
stream is live.

Lining up the data with the video
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Your video reaches viewers a little later than the telemetry does. To keep
them in sync, MyRaces.Live holds the telemetry back by **2 seconds** by default.

If the overlay reacts before you see it happen on screen (a gear change,
braking, the rev limiter), increase the delay. If it reacts after, decrease it:

#. Click the device's name in the **OVERLAY TIMING & TELEMETRY** box.
#. Open the **Configuration** tab.
#. In the **Video Sync Delay** card for this stream event, set **Telemetry
   Delay** (0 to 10 seconds, in 0.1 steps) and click **Save**.

The new delay reaches your stream within a few seconds, without restarting
it. It applies to this stream event only.

3. Troubleshooting
------------------

**I can't find the Telemetry Box or the Telemetry Device field.**
    The feature needs a **Premium** or **Pro** subscription.

**All tiles show "--".**
    Check the **OVERLAY TIMING & TELEMETRY** box of your event:

    * Is a telemetry device selected, and is the event live?
    * Does its badge show **Receiving Data**? If not, your car isn't sending
      data, or your telemetry platform account needs attention. A warning
      in the box tells you when it does. See your platform's page.

**Some tiles show "--".**
    That tile's channel isn't recognized. Check the channel mapping on your
    platform's page, for example :ref:`telemetry_podium`.

**Values look wrong (for example, a temperature far too high).**
    The unit your device sends is probably not the one MyRaces.Live assumes.
    Check the **Unit** column in your device's channel mapping. To change the
    units viewers see, edit the Telemetry Box's **Tile Settings**.

**The gauges change color at the wrong time.**
    Set **Max RPM** and the **Warning** / **Severe** temperatures in the
    Telemetry Box's **Tile Settings** to match your car.

**The overlay reacts before or after the video.**
    Adjust the **Video Sync Delay** (see above).

**The badge shows "Status Unavailable".**
    Live device status is temporarily unavailable on our side. If it lasts,
    contact support.
