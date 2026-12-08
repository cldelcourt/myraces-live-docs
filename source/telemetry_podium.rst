.. _telemetry_podium:

========================================================================
Podium
========================================================================

*Last Updated: December 7*

MyRaces.Live supports devices that send live data to **Podium**, the AutoSport
Labs telemetry platform (for example Podium Connect or a RaceCapture device).

Prerequisites
-------------

* A **Podium Pro** account. This is your Podium plan and is separate from your
  MyRaces.Live subscription. Podium Pro accounts have API access enabled by
  default, so you do not need to request it from Podium.
* Your device already set up in Podium and sending live data to it.

1. Connecting your Podium account
---------------------------------

#. In the portal sidebar, go to **STREAMING > My Telemetry** and open the
   **Podium** tab.
#. Under **Connected Accounts**, click **Connect Podium**.
#. In **Podium Account**, enter the Podium account you are about to sign in
   with, for example its login email. This is only a label so you can tell
   which account is connected.
#. Click **Continue To Podium**. You are sent to podium.live.
#. Sign in to Podium and approve the access request. MyRaces.Live only gets
   **read-only** access to your devices and live telemetry, and your Podium
   password is never shared with MyRaces.Live.
#. You are brought back to **My Telemetry**. The Podium badge now shows
   **Connected**, along with the time of the last device sync.

.. Note::
    Each MyRaces.Live account can connect one Podium account, and a Podium
    account can only be connected to one MyRaces.Live account at a time. If
    you see "This Podium account is already connected to another MyRaces.Live
    account", disconnect it from the other MyRaces.Live account first, then
    click **Reconnect**.

Disconnecting your Podium account
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Click **Disconnect** under **Connected Accounts** and confirm. All of your
Podium devices are removed from your device list. Upcoming stream events that
use one of these devices lose their telemetry device, and the confirmation
window lists them first. If you reconnect later, your devices sync again, but
your custom channel mappings and device names are not restored.

You cannot disconnect while a **live** stream event is using one of your
Podium devices. Remove the telemetry device from that event first.

2. Device discovery
-------------------

You don't need to add your Podium devices by hand. As soon as your account is
connected, MyRaces.Live looks up every device on your Podium account and adds
it to the device list on the **Podium** tab. The counter above the list shows
how many devices you have, for example "2 of 50 Podium devices (synced
automatically)".

Each device in the list shows:

* **Its name**, taken from Podium. This is how you recognize your device.
* **Its device ID**, starting with ``POD``. Quote it if you contact support.
* **A data status badge**: **Receiving Data**, **No Data**, or **No Data Yet**
  (never received any data).

To see live data from a device, click it in the list while the car is sending
data to Podium. The device status shows the live values within a few seconds.

Adding a new device or renaming one in Podium
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Devices are synced when you connect your account. If you add a device to
Podium later, or rename one, click **Refresh Devices** under **Connected
Accounts**. The line below it shows when your devices were last synced.

A device renamed in Podium is renamed here too, unless you have already given
it your own name with **Update**.

Devices removed from Podium
~~~~~~~~~~~~~~~~~~~~~~~~~~~

If a device is no longer on your Podium account, it is kept in your list with a
**Stale** badge and the message "No longer on your Podium account". A stale
device cannot be used on stream events, and a live stream event using it stops
receiving its data. You can remove it with **Unbind**. A device used in a live
or upcoming stream event cannot be unbound until you remove it from those
events.

3. Checking your channels and mapping them to overlay tiles
-----------------------------------------------------------

Your device may send many channels to Podium. The overlay uses seven of them,
one per telemetry tile: **Speed**, **RPM**, **Gear**, **Throttle**, **Brake**,
**Water Temp** and **Oil Temp**. MyRaces.Live recognizes the usual Podium
channel names automatically. If your channels have other names, you can map
them yourself.

Seeing your live data
~~~~~~~~~~~~~~~~~~~~~

On **My Telemetry**, click your device. The **Status** tab shows the live values
received from your device, refreshed every few seconds, while the car is
sending data to Podium.

Checking the channel mapping
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Open the **Configuration** tab. The **Overlay Channels** card lists each overlay
tile and the Podium channel that feeds it:

* **Overlay Tile Channel**: the tile on your overlay.
* **Your Podium Channel**: **Auto (OilTemp)** means the channel was recognized
  automatically. **Auto (not recognized)** means no matching channel was
  found, and that tile will show "--" on air.
* **Unit**: the unit your device sends this channel in.

The list comes from your device's newest Podium session. If the card says "No
Podium session data seen yet", run the car in a Podium session first, then
click **Refresh**. If you change your device's configuration, the list updates
after the car has run a new session.

Channels your device sends that don't feed any tile are listed under the table.

Mapping a channel yourself
~~~~~~~~~~~~~~~~~~~~~~~~~~

#. In the **Your Podium Channel** dropdown, pick the channel to use for that
   tile. Each option shows the channel's unit, for example "OilTemp (degF)".
#. If a **Unit** dropdown appears, check that it matches the unit your device
   really sends.
#. Click **Save Mapping**. The change reaches the overlay within about 10
   seconds, even during a live stream.

A pencil icon marks the tiles you've mapped yourself. **Reset To Defaults**
removes all your custom mappings for that device.

.. Note::
    The **Unit** column is about what your device *sends*, not what viewers
    see. You choose the units shown on the overlay (for example km/h or mph)
    in the Telemetry Box options. See :ref:`telemetry_overlay`.

Brake from a pressure sensor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Brake tile shows a percentage. If your brake channel is a pressure
reading (psi, bar, ...), enter the pressure that equals 100% brake in the
**100% =** field.

Warnings
~~~~~~~~

A warning under a row means that tile may show wrong values or "--". For
example, "Declared unit ... is not recognized; pick the right unit below"
means MyRaces.Live couldn't read the unit your device declares. Choose the
right one in the **Unit** dropdown and save.

.. TODO: 4. Troubleshooting (Podium-specific) -- not drafted yet.
